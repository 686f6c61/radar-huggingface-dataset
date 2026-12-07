# keras/qwen3_asr_0.6b

## Resumen

`keras/qwen3_asr_0.6b` es una implementacion en KerasHub del modelo Qwen3ASR, una variante multimodal de la familia Qwen3 orientada a tareas de reconocimiento automatico del habla (ASR) integradas en un decoder de lenguaje causal. El repositorio lo publica la organizacion oficial de Keras en Hugging Face y esta pensado para ejecutarse indistintamente sobre los backends JAX, TensorFlow y PyTorch gracias a la capa de abstraccion de Keras 3.

El modelo combina un codificador de audio convolutional-recurrente de 18 capas (896 dimensiones, 14 cabezas de atencion) con un backbone transformer causal de 28 capas y 1024 dimensiones ocultas, unidos mediante un proyector de downsample a 480 dimensiones. El resultado es un unico modelo capaz de recibir mel-espectrogramas de 128 bins y generar texto autoregresivamente, lo que permite transcribir audio, responder preguntas sobre contenido hablado o ejecutar instrucciones en lenguaje natural sobre una entrada de voz.

Con aproximadamente 0,6 mil millones de parametros, el modelo esta disenado para despliegues con recursos limitados: cabe en GPUs de consumo, se puede cuantizar a 8 o 4 bits y su licencia y datos de entrenamiento no estan documentados en la model card. Es relevante ahora porque consolida el patron de "audio como tokens" dentro del ecosistema Keras, facilitando prototipos rapidos en entornos multi-backend sin depender de un framework especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con codificador de audio integrado |
| Parametros totales | ~0,6 mil millones (segun nombre del repositorio; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible explicitamente; `rope_max_wavelength` = 1.000.000 y `rope_scaling_factor` = 1.0 |
| Tipos de cuantizacion | no disponible en la model card; el repo se distribuye en bfloat16 (1,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos Keras (`.keras` / variables KerasHub); no se observan safetensors ni GGUF |
| Vocabulario | 151.936 tokens |
| Capas del backbone | 28 |
| Dimension oculta | 1.024 |
| Cabezas de atencion (query / KV) | 16 / 8 (GQA) |
| Dimension de cabeza | 128 |
| Dimension intermedia FFN | 3.072 |
| Normalizacion | LayerNorm, epsilon 1e-06 |
| Dropout | 0.0 |
| Tie word embeddings | Si |
| Sliding window | no disponible (valor `None`) |
| Codificador de audio | 18 capas, d_model 896, 14 cabezas, FFN 3.584 |
| Mel bins de entrada | 128 |
| Ventana de audio | `n_window` = 50, `n_window_infer` = 800 |
| Downsample de audio | 480 dimensiones |
| Token de audio | id 151.676 |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder acoplado: un front-end de audio procesa mel-espectrogramas de 128 bins a traves de 18 capas con atencion de 14 cabezas y dimension interna 896, con una ventana de contexto acustico de 50 frames (800 en inferencia) y un proyector que reduce la representacion a 480 dimensiones antes de inyectarla en el backbone de lenguaje. Este backbone es un transformer causal de 28 capas, 1.024 dimensiones ocultas, atencion con 16 cabezas de consulta y 8 de clave/valor (GQA), FFN de 3.072 y embeddings de palabras atados a la salida. Usa RoPE con longitud de onda maxima de 1.000.000, lo que en la practica habilita contextos largos si el autor lo entreno asi, aunque la model card no declara la ventana efectiva.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal. La unica innovacion observable es la integracion nativa del pipeline ASR dentro de KerasHub, con pesos exportables a JAX, TensorFlow y PyTorch desde una unica definicion.

## Capacidades

- Generacion de texto autoregresiva condicionada por audio (transcripcion ASR).
- Procesamiento de mel-espectrogramas de 128 bins como entrada multimodal.
- Respuesta a instrucciones en lenguaje natural sobre contenido hablado (p. ej. resumen o extraccion de entidades de una transcripcion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el vocabulario de 151.936 tokens es compatible con el tokenizer Qwen, pero no se declara cobertura idiomatica.
- Modo thinking explicito: no disponible.
- Vision o audio adicional mas alla del ASR: no disponible.
- Ejecucion multi-backend (JAX, TensorFlow, PyTorch) via KerasHub.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo recibe el mel-espectrograma de la grabacion y devuelve texto; su tamano de 0,6 B permite ejecutarlo en una sola GPU de consumo para procesar horas de audio por lotes.
- Subtitulado automatico de video en pipelines de edicion: al integrarse en KerasHub se puede envolver en un `tf.data` o `torch.utils.data` y generar subtitulos frame a frame con decodificacion greedy o beam search.
- Asistentes de voz embebidos: con cuantizacion a 8 bits el modelo cabe en GPUs de 8-12 GB, lo que lo hace viable para prototipos de asistente local en un portatil con GPU.
- Analisis de llamadas de atencion al cliente: transcripcion mas un prompt de instrucciones para extraer motivos de llamada, sentimiento o datos estructurados directamente en una sola pasada.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva, desplegando el modelo con vLLM o TGI si se exporta a un formato compatible.
- Investigacion en ASR multimodal: al ser una implementacion KerasHub, sirve como banco de pruebas para comparar backends (JAX vs PyTorch) y para fine-tuning sobre dominios acusticos especificos (medico, legal, industrial).
- Preprocesado de corpus hablados para entrenamiento de otros modelos: transcripcion masiva de audio a texto con coste computacional bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 1,2-1,6 GB solo para pesos; con cache KV y buffers de audio, entre 2 y 4 GB para lotes pequenos.
- VRAM estimada en 8 bits: aproximadamente 0,6-0,8 GB de pesos; en 4 bits, 0,3-0,4 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia por lotes a gran escala; RTX 4090, RTX 3090 y RTX 4080 para desarrollo.
- GPU de consumo: si, cabe en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070). Tambien es viable en Apple Silicon con MPS a traves del backend PyTorch de Keras.
- Opciones de despliegue: KerasHub con backend JAX, TensorFlow o PyTorch; exportacion a SavedModel o a formato Torch para servirlo con TorchServe o Triton. vLLM, llama.cpp, Ollama y TGI no soportan directamente pesos Keras, por lo que requeririan conversion previa (no documentada).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keras/qwen3_asr_0.6b | ~0,6 B | no disponible | Audio + texto | no disponible | Hugging Face (KerasHub) |
| Whisper large-v3 (OpenAI) | ~1,55 B | 30 s por ventana | Audio + texto | MIT | Hugging Face, multiples runtimes |
| Qwen2-Audio (Alibaba) | ~7 B | no disponible | Audio + texto | Qwen License | Hugging Face |
| Parakeet / Canary (NVIDIA) | 0,6-1 B | variable | Audio + texto | CC-BY-4.0 (segun variante) | Hugging Face (NeMo) |

La comparacion directa con Whisper es la mas informativa: ambos son modelos ASR de menos de 2 B, pero Whisper declara licencia MIT y contexto fijo de 30 segundos, mientras que este Qwen3ASR no documenta ni licencia ni ventana efectiva. Frente a Qwen2-Audio (7 B) el modelo de Keras es un orden de magnitud menor y no cubre tareas de comprension audio-texto general, solo ASR y generacion condicionada.

## Limitaciones y advertencias

- La model card es autogenerada y no documenta licencia, idiomas ni datos de entrenamiento; no se puede asumir uso comercial sin consultar al autor.
- No hay resultados de benchmarks publicados, por lo que el rendimiento real en WER/CER es desconocido.
- Riesgo de alucinacion en transcripciones con ruido de fondo, acentos no vistos o audio de baja calidad; sin datos de entrenamiento no se puede acotar.
- Sesgos idiomaticos y dialectales desconocidos; el tokenizer Qwen sugiere cobertura amplia pero no confirmada.
- La ventana de contexto efectiva no esta declarada; `rope_max_wavelength` alto no garantiza que el modelo haya sido entrenado con secuencias largas.
- El formato de pesos Keras limita el despliegue a runtimes que lo soporten (KerasHub, TF Serving, conversion manual a Torch); no hay integracion directa con vLLM, llama.cpp u Ollama.
- El pipeline declarado es `text-generation`, no `automatic-speech-recognition`, lo que puede confundir a herramientas de descubrimiento y a pipelines automaticos.
- Al ser una implementacion de referencia, puede carecer de optimizaciones de inferencia (flash attention, decodificacion especulativa) presentes en otras distribuciones del mismo modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/qwen3_asr_0.6b
- Documentacion de Qwen3ASR en KerasHub: https://keras.io/api/keras_hub/models/qwen3_asr
- Keras (sitio oficial): https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
- Documentacion de model cards en Hugging Face: https://huggingface.co/docs/hub/model-cards
- Keras en Wikipedia: https://en.wikipedia.org/wiki/Keras
