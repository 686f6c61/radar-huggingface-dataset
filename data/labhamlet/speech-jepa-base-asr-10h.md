# labhamlet/speech-jepa-base-asr-10h

## Resumen

Speech-JEPA Base ASR 10h es un modelo de reconocimiento automatico del habla (ASR) desarrollado por labhamlet, consistente en un encoder Speech-JEPA preentrenado de forma autosupervisada y ajustado posteriormente para CTC a nivel de caracter sobre solo 10 horas de audio etiquetado de Libri-light. El modelo resuelve el problema de la transcripcion de voz en ingles con recursos etiquetados muy limitados, demostrando que un objetivo de prediccion en el espacio latente (JEPA) sirve como base eficaz para ASR de bajo recurso.

Con 89,7 millones de parametros y un vocabulario de salida de 29 simbolos (26 letras mayusculas, apostrofo, delimitador de palabra y blank de CTC), el modelo procesa audio a 16 kHz y emite un frame de logits cada 20 ms. Su relevancia radica en que forma parte de una familia de checkpoints con distintos volumenes de datos etiquetados (10 min, 1 h, 10 h, 100 h y 960 h), lo que permite estudiar la curva de escalado del ajuste fino sobre una misma representacion preentrenada.

El preentrenamiento se realizo sin etiquetas sobre 960 horas de LibriSpeech durante 375.000 actualizaciones. La licencia BSD-3-Clause facilita su uso comercial e investigador, aunque el soporte linguistico se limita al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech-JEPA (encoder transformer con objetivo de prediccion en espacio latente) + cabeza CTC |
| Parametros totales | 89.674.525 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; frames cada 20 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (con codigo custom: `modeling_speech_jepa.py`, `configuration_speech_jepa.py`) |

## Arquitectura y entrenamiento

El modelo sigue la estela de wav2vec 2.0 y HuBERT en cuanto a preentrenamiento autosupervisado de representaciones de voz, pero sustituye el objetivo por uno tipo JEPA: predecir representaciones latentes de porciones enmascaradas de la senal en lugar de tokens discretos. El encoder se entreno sobre 960 horas de LibriSpeech a 16 kHz durante 375.000 actualizaciones, sin ninguna transcripcion.

El ajuste fino para ASR se realizo sobre el split Libri-light 10 h (2.763 enunciados) con 20.000 actualizaciones. Durante las primeras 10.000 el transformer permanecio congelado y el encoder de caracteristicas estuvo congelado en todo momento. Se uso Adam con betas (0.9, 0.98), learning rate pico de 1e-4 y schedule tri-stage (10% warm-up, 40% constante, 50% decaimiento), con precision mixta bf16 en una sola GPU y lotes de hasta 480 s de audio. Se aplico enmascaramiento temporal (`mask_time_prob=0.065`, spans de 10 frames, minimo 2 por enunciado) y de canales (`mask_feature_prob=0.004`, spans de 64 canales). La seleccion del checkpoint se hizo por menor WER greedy en dev-other.

## Capacidades

- Transcripcion de voz en ingles a nivel de caracter mediante CTC.
- Procesamiento de audio a 16 kHz con normalizacion por enunciado.
- Decodificacion por lotes con `padding=True`; los frames de relleno se decodifican como blank, de modo que un enunciado produce la misma transcripcion en batch que de forma aislada.
- Salida con vocabulario restringido: 26 letras mayusculas, apostrofo, delimitador de palabra `|` y `<pad>` como blank de CTC.
- No dispone de tool calling, capacidades de agente, vision, audio de entrada multimodal ni modo de razonamiento explicito.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Transcripcion de bajo recurso: util para escenarios donde solo se dispone de pocas horas de audio etiquetado y se quiere evaluar la calidad de un encoder preentrenado tipo JEPA frente a alternativas como wav2vec 2.0.
- Investigacion en preentrenamiento autosupervisado: sirve como punto de comparacion controlado dentro de la familia de checkpoints (10 min, 1 h, 10 h, 100 h, 960 h) para estudiar curvas de escalado del ajuste fino.
- Prototipado rapido de ASR en ingles: con 89,7 M de parametros y un repo de 0,4 GB, se puede desplegar en entornos de desarrollo sin infraestructura pesada.
- Pipeline de transcripcion por lotes: la decodificacion CTC con padding permite procesar grandes colecciones de audios cortos en una sola GPU.
- Base para ajuste fino en dominios especificos: al estar entrenado con solo 10 h etiquetadas, es un punto de partida razonable para adaptar a jerga o acentos concretos con pocos datos adicionales.
- Evaluacion de tecnicas de enmascaramiento: las recetas de time masking y channel masking documentadas permiten reproducir experimentos de robustez frente a oclusiones de la senal.
- Docencia y experimentacion: la licencia permisiva y el tamano reducido lo hacen adecuado para cursos y talleres de speech processing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la seleccion del checkpoint se baso en el menor WER greedy en dev-other, sin reportar el valor numerico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 89,7 M de parametros; en la practica, unos 2-4 GB contando activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU moderna; cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, incluidas GPUs de gama media y posiblemente CPU para audios cortos.
- Opciones de despliegue: `transformers` con `AutoModelForCTC` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (estos motores estan orientados a LLM y no a CTC de speech).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| labhamlet/speech-jepa-base-asr-10h | 89,7 M | audio variable | en | BSD-3-Clause | JEPA + CTC, 10 h etiquetadas |
| facebook/wav2vec2-base-960h | ~95 M | audio variable | en | Apache-2.0 | Referencia clasica de ASR autosupervisado |
| facebook/hubert-base-ls960 | ~95 M | audio variable | en | Apache-2.0 | Objetivo de prediccion de clusters |
| labhamlet/speech-jepa-base-asr-960h | 89,7 M | audio variable | en | BSD-3-Clause | Mismo modelo con 960 h etiquetadas |

La comparacion de rendimiento numerico entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce ingles; no hay soporte multilingue.
- Entrenado con solo 10 horas etiquetadas, por lo que se espera un WER notablemente superior al de los checkpoints con 100 h o 960 h de la misma familia.
- Vocabulario de salida restringido a mayusculas, apostrofo y delimitador de palabra; no produce puntuacion ni minusculas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar `modeling_speech_jepa.py` antes de usarlo en produccion.
- Riesgo de alucinacion y errores en audio con ruido, acentos no vistos o solapamiento de hablantes; no se documentan evaluaciones de robustez.
- No se han publicado sesgos conocidos ni evaluaciones de equidad en la informacion disponible.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y manteniendo el aviso de copyright, pero no ofrece garantias.
- El modelo esta pensado para audio a 16 kHz; otra frecuencia de muestreo degradara los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/labhamlet/speech-jepa-base-asr-10h
- Modelo preentrenado base: https://huggingface.co/labhamlet/speech-jepa-base
- Checkpoint 10 min: https://huggingface.co/labhamlet/speech-jepa-base-asr-10min
- Checkpoint 1 h: https://huggingface.co/labhamlet/speech-jepa-base-asr-1h
- Checkpoint 100 h: https://huggingface.co/labhamlet/speech-jepa-base-asr-100h
- Checkpoint 960 h: https://huggingface.co/labhamlet/speech-jepa-base-asr-960h
- Codigo y recetas: https://github.com/labhamlet/SpeechJEPA
- Dataset: https://huggingface.co/datasets/openslr/librispeech_asr
