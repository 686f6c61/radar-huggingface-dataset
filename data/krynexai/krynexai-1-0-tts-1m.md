# KrynexAI/KrynexAI-1.0-TTS-1M

## Resumen

KrynexAI-1.0-TTS-1M es un modelo experimental de sintesis de voz (text-to-speech) desarrollado por KrynexAI (KrynexLabs) y publicado en Hugging Face. Pese al sufijo "1M" del identificador, la model card declara 153.089 parametros reales y un fichero de pesos de 1,23 MB (`model.npz`). Convierte texto en ingles en un espectrograma de magnitud logaritmica mediante un perceptron multicapa (MLP) de dos capas ocultas implementado integramente en NumPy, y reconstruye la forma de onda con Griffin-Lim a 40 iteraciones y 16 kHz.

Su relevancia no reside en la calidad del audio, que el propio autor califica de aspera y no comparable con sistemas modernos como VITS, Tacotron o Piper, sino en la transparencia del artefacto: se publican pesos, script de entrenamiento e inferencia en NumPy puro, y el log completo de perdida. El entrenamiento se hizo con hardware muy limitado (entorno movil con CPU Snapdragon 685 y 8 GB de RAM) sobre una submuestra de 300 clips de LJSpeech-1.1 y un vocabulario de caracteres en ingles, lo que lo convierte en una pieza didactica para inspeccionar un pipeline TTS extremo a extremo sin dependencias de PyTorch ni TensorFlow.

Licencia Apache-2.0, idioma unico ingles y cero descargas en el momento de la consulta (27 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas ocultas con activacion ReLU (predictor de espectrograma, sin transformer ni atencion) |
| Parametros totales | 153.089 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica como contexto de tokens; limites fijos: 60 caracteres de texto y 160 frames de audio |
| Tipos de cuantizacion | no disponible (pesos almacenados en `model.npz`, formato de precision no detallado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.npz` (archivo NumPy comprimido) |
| Frecuencia de muestreo | 16.000 Hz |
| Configuracion STFT | `n_fft` = 512, hop length = 256, 257 bins de frecuencia |
| Vocoder | Griffin-Lim, 40 iteraciones |
| Dependencias | NumPy |
| Dimension entrada / oculta / salida | 82 / 256 / 257 |

## Arquitectura y entrenamiento

El modelo es un perceptron multicapa de dos capas ocultas con ReLU que predice un frame de espectrograma de magnitud logaritmica a partir de rasgos de texto y posicion. Los tensores declarados son W1 (82x256, 20.992 parametros), b1 (256), W2 (256x256, 65.536), b2 (256), W3 (256x257, 65.792) y b3 (257), sumando 153.089 parametros. No hay fonemizador, ni modelo de duracion, ni atencion, ni componente autorregresivo.

La entrada combina bag-of-characters normalizado, una ventana local de contexto de caracteres y rasgos de posicion normalizados con funciones seno y coseno. La salida es un espectrograma de magnitud logaritmica no negativo que se convierte en audio con Griffin-Lim.

El entrenamiento se realizo sobre una submuestra de 300 clips de LJSpeech-1.1 (hablante unica, Linda Johnson), con 47.698 frames, 300 epocas, batch de 8, tasa de aprendizaje 0,002 y SGD implementado manualmente en NumPy con recorte de gradiente. La perdida es MSE sobre el espectrograma de magnitud logaritmica normalizado y evoluciono de 0,699201 en la epoca 1 a 0,021708 en la epoca 300. No se aplicaron RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Sintesis de voz en ingles a partir de texto plano, con salida WAV a 16 kHz reconstruida mediante Griffin-Lim (40 iteraciones).
- Modelado de frames de espectrograma de magnitud logaritmica con prediccion directa, sin componentes autorregresivos.
- Ejecucion sin frameworks de deep learning: solo NumPy, con script `train_small.py` para entrenamiento e inferencia.
- Entrenamiento reproducible en CPU, incluido hardware movil modesto.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingues: unicamente ingles.
- Sin thinking mode, vision ni audio de entrada.
- Sin control explicito de hablante, prosodia, velocidad o emocion.

## Casos de uso

- Docencia de pipelines TTS: permite mostrar de forma aislada las etapas STFT, prediccion de espectrograma y reconstruccion Griffin-Lim en 153.089 parametros, sin la opacidad de una red profunda.
- Reproduccion del experimento en hardware modesto: el entrenamiento completo de 300 epocas y 47.698 frames cabe en una CPU movil, util para asignaturas con recursos limitados.
- Auditoria de artefactos de entrenamiento: al publicarse pesos, log de perdida y script, se pueden estudiar curvas de convergencia y comprobar la relacion entre tamano de modelo y calidad perceptiva.
- Prototipos de evaluacion interna: base para generar clips comparativos frente a Piper o VITS y medir la brecha de calidad con metricas propias, aunque el autor no ha publicado MOS, CER ni WER.
- Prueba de concepto de despliegue sin dependencias: al requerir solo NumPy, se puede integrar en entornos restringidos donde no es viable instalar PyTorch.
- Semilla para extensiones: el codigo de entrenamiento acepta un `metadata.csv` propio, por lo que sirve de punto de partida para experimentar con mas datos o mayor dimension oculta.
- No es adecuado para produccion, atencion al cliente, audiolibros ni accesibilidad por la limitada inteligibilidad declarada por el autor.

## Benchmarks y rendimiento

| Metrica | Dataset / split | Valor | Verificado |
|---|---|---|---|
| MSE de perdida de entrenamiento sobre espectrograma de magnitud logaritmica | LJSpeech-1.1 (subconjunto), split train, 300 muestras | 0,021708 | No |
| MOS | no disponible | no disponible | no disponible |
| WER / CER | no disponible | no disponible | no disponible |

El autor declara explicitamente que no se realizo evaluacion MOS, CER ni WER. La unica cifra disponible es la perdida final de entrenamiento, no una metrica perceptual ni de inteligibilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en CPU con NumPy puro. Los pesos ocupan 1,23 MB en disco (`model.npz`).
- GPU recomendadas: no requerida. Fue entrenado en un entorno movil con CPU Snapdragon 685 y 8 GB de RAM.
- Compatibilidad con GPU de consumo: irrelevante; cabe en cualquier CPU, incluidos telefonos.
- Opciones de despliegue: no hay integracion con vLLM, llama.cpp, Ollama ni TGI, ya que la libreria declarada es NumPy. El despliegue se hace ejecutando `python train_small.py --say "texto" --out out.wav`.
- Latencia y throughput estimados: no disponibles. El coste dominante es Griffin-Lim (40 iteraciones) sobre un maximo de 160 frames.
- Entrenamiento: 300 epocas, 47.698 frames, batch 8, en CPU; no se informan tiempos totales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idioma | Licencia | Estado |
|---|---|---|---|---|---|
| KrynexAI-1.0-TTS-1M | MLP NumPy + Griffin-Lim | 153.089 | Ingles | Apache-2.0 | Experimental, 0 descargas |
| Piper | TTS neuronal (VITS-like), ONNX | no disponible en esta ficha | Multilingue | no disponible en esta ficha | Produccion |
| VITS | TTS neuronal end-to-end | no disponible en esta ficha | Multilingue | no disponible en esta ficha | Referencia academica |
| Tacotron 2 | Seq2seq con atencion + WaveNet | no disponible en esta ficha | Ingles | no disponible en esta ficha | Referencia academica |

La model card menciona VITS, Tacotron y Piper como referencias de comparacion cualitativa, sin ofrecer cifras concretas de parametros, contexto ni rendimiento para esos sistemas, por lo que no es posible construir una comparacion numerica con datos verificables.

## Limitaciones y advertencias

- Modelo muy pequeno (153.089 parametros) con arquitectura MLP simple: la calidad del audio es aspera, con ruido y artefactos, segun el propio autor.
- Inteligibilidad limitada; solo funciona razonablemente con entradas cortas en ingles cercanas al dominio de entrenamiento (maximo 60 caracteres).
- Entrenado con 300 muestras de LJSpeech-1.1, no con el dataset completo: alta probabilidad de sobreajuste al hablante y al dominio.
- Griffin-Lim introduce artefactos propios del vocoder, agravados por las 40 iteraciones fijas.
- Ausencia de fonemizador, modelo de duracion y atencion: no hay control de prosodia, ritmo ni duracion.
- Unico idioma: ingles. No hay soporte de otros idiomas ni de codigo mixto.
- Riesgo de alucinacion acustica y de pronunciacion incorrecta en palabras fuera del vocabulario de caracteres observado.
- Sesgos: hablante unica (Linda Johnson) en LJSpeech; no se han evaluado sesgos de genero, acento o edad.
- Licencia Apache-2.0: permite uso comercial, pero el autor restringe el uso previsto a fines educativos y de demostracion; la calidad no hace recomendable su despliegue en produccion.
- No se han publicado MOS, WER ni CER, por lo que no hay evidencia objetiva de inteligibilidad.
- El identificador del repositorio (`KrynexAI-1.0-TTS-1M`) y la URL de citacion (`KrynexLabs/KrynexAI-1.0-TTS`) no coinciden, lo que puede dificultar la trazabilidad.
- Cero descargas y cero likes en el momento de la consulta: sin comunidad que haya validado el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.0-TTS-1M
- Dataset LJSpeech en Hugging Face: https://huggingface.co/datasets/keithito/lj_speech
- Sitio original de LJSpeech: https://keithito.com/LJ-Speech-Dataset/
- Archivo de LJSpeech-1.1: https://data.keithito.com/data/speech/LJSpeech-1.1.tar.bz2
