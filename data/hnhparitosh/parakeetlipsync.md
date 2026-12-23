# hnhparitosh/ParakeetLipSync

## Resumen

Parakeet Lip Sync es un modelo de sincronizacion labial automatica para animacion 2D, desarrollado por el usuario hnhparitosh y publicado en Hugging Face. Se trata de un encoder de Whisper-base afinado con un sobremuestreador de tramas 2x aprendido y una cabeza CTC de 41 clases que predice fonemas ARPABET CMU-39 a partir de audio de 16 kHz. El modelo se exporta a ONNX para inferencia con ONNX Runtime.

La propuesta del modelo es convertir audio en una linea temporal de fonemas a 100 fps (resolucion de 10 ms), que despues puede mapearse a formas de boca Preston-Blair o Rhubarb para animacion. Es relevante porque ofrece una alternativa compacta (~20,6 M de parametros en el encoder) y de codigo abierto (MIT) frente a pipelines propietarios de lip-sync, con un formato ONNX portable y un vocabulario de fonemas y mapa de visemas incluidos en el repositorio.

El modelo esta especializado exclusivamente en ingles y en el dominio de animacion 2D; no es un modelo de reconocimiento de voz general ni un generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper-base (6 capas, d_model 512) + sobremuestreador 2x (ConvTranspose1d + GELU + Conv1d) + cabeza lineal CTC (512 a 41) |
| Parametros totales | No disponible en la informacion proporcionada; el encoder tiene aproximadamente 20,6 M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 s por fragmento de audio (480.000 muestras a 16 kHz); audio mas largo se procesa en bloques de 30 s y se concatena |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, batch dinamico) |

## Arquitectura y entrenamiento

El modelo parte del encoder de `openai/whisper-base` (6 capas, dimension de modelo 512) y anade un sobremuestreador de tramas 2x aprendido compuesto por ConvTranspose1d + GELU + Conv1d, seguido de una cabeza lineal de 512 a 41 clases con decodificacion CTC. La entrada es un log-mel de 80 bandas Slaney con ventana Hann de 25 ms (n_fft=400), hop de 10 ms (160 muestras) y normalizacion `(log_mel + 4) / 4`; la salida son logits de forma `[batch, 3000, 41]` a 100 fps (10 ms por trama). El vocabulario tiene 41 clases: `<blank>`=0, 39 fonemas CMU y `<unk>`=40.

El entrenamiento se realizo sobre `speechocean762`, LibriSpeech train-clean-100 alineado con MFA y un subconjunto de Common Voice 17 en ingles. No se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio incluye un mapa de visemas ARPABET a formas de boca Preston-Blair y un ejemplo de inferencia con ONNX Runtime.

## Capacidades

- Reconocimiento de fonemas en ingles a partir de audio de 16 kHz, con salida a 100 fps (10 ms por trama).
- Prediccion de 39 fonemas ARPABET CMU-39 mas las clases `<blank>` y `<unk>`.
- Mapeo de fonemas a visemas Preston-Blair mediante el archivo `viseme_map.json` incluido.
- Procesamiento de audio de duracion arbitraria mediante fragmentacion en bloques de 30 s y concatenacion.
- Inferencia portable con ONNX Runtime (opset 17, batch dinamico).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No es un modelo multilingue: solo ingles.

## Casos de uso

- Sincronizacion labial para animacion 2D: el modelo convierte una pista de voz en una linea temporal de fonemas a 10 ms que se mapea a formas de boca Preston-Blair o Rhubarb, lo que permite generar animaciones de boca sincronizadas con el audio en pipelines de produccion.
- Exportacion a formatos de animacion: la aplicacion completa descrita en la model card genera lineas temporales compatibles con Rhubarb y Papagayo, utiles para estudios de animacion que trabajan con esas herramientas.
- Doblaje y localizacion de contenido animado: al procesar audio en ingles, se puede regenerar la animacion labial de personajes cuando se sustituye la pista de voz original.
- Prototipado rapido en CPU: al ser un modelo ONNX de ~20,6 M de parametros en el encoder, puede ejecutarse con `CPUExecutionProvider` en equipos sin GPU, adecuado para pruebas y desarrollo.
- Generacion de datos de entrenamiento para modelos de visemas: la salida fonemica a 100 fps sirve como pseudo-etiquetado para entrenar o evaluar modelos de animacion labial.
- Integracion en herramientas de creacion de contenido: el ejemplo `inference_example.py` y el esquema de E/S documentado facilitan incrustar el modelo en editores de video o motores de animacion basados en Python.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo alineado de LibriSpeech con hablantes disjuntos (589 enunciados, fronteras pseudo-reales de MFA, no anotacion humana):

| Metrica | Valor |
|---|---:|
| PER nativo | 0,0986 |
| Error de frontera (punto medio) | 24,6 ms |
| F1 de frontera a 20 ms (punto medio / argmax) | 0,978 / 0,986 |
| PER en test L2 (speechocean762) | 0,3579 |
| PER en dev de Common Voice / F1 a 20 ms | 0,3220 / 0,918 (argmax) |

No se han publicado comparativas con otros modelos de lip-sync en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~20,6 M de parametros en el encoder y un grafo ONNX de 0,1 GB, la huella es pequena y cabe en CPU.
- GPU recomendadas: no se especifican; el ejemplo oficial usa `CPUExecutionProvider` de ONNX Runtime.
- Cabe en GPU de consumo: si, por el tamano reducido del modelo, aunque no se documentan requisitos concretos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de lip-sync o reconocimiento de fonemas en la informacion proporcionada. Como referencia estructural, el modelo reutiliza el encoder de `openai/whisper-base` (6 capas, d_model 512) y anade una cabeza CTC de 41 clases; no se han publicado metricas frente a alternativas como Whisper completo, wav2vec2 o modelos comerciales de lip-sync.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado y previsiblemente sera deficiente.
- Las metricas de evaluacion usan fronteras pseudo-reales generadas con MFA, no anotacion humana, por lo que los valores de error de frontera deben interpretarse con cautela.
- El PER en dominios distintos al de entrenamiento sube notablemente (0,3579 en speechocean762 y 0,3220 en Common Voice frente a 0,0986 en LibriSpeech), lo que indica sensibilidad al dominio y al acento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El modelo predice fonemas, no texto: no debe usarse como sistema de reconocimiento de voz.
- La licencia MIT cubre los pesos y la exportacion ONNX, pero las atribuciones de terceros (modelo base y datos de entrenamiento) se detallan en `NOTICE.md` y deben revisarse antes de uso comercial.
- No se documentan cuantizaciones ni requisitos de hardware especificos, lo que limita la planificacion de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/hnhparitosh/ParakeetLipSync
- Modelo base: `openai/whisper-base` (referenciado en la model card)
- Archivos del repositorio: `parakeet-lipsync-whisper-base-ctc-en-10ms.onnx`, `config.json`, `phoneme_vocab.json`, `viseme_map.json`, `NOTICE.md`, `inference_example.py`, `checksums.sha256`, `LICENSE`
