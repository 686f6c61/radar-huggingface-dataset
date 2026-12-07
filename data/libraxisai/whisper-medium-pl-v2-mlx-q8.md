# LibraxisAI/whisper-medium-pl-v2-mlx-q8

## Resumen

`whisper-medium-pl-v2-mlx-q8` es un checkpoint de reconocimiento automatico del habla (ASR) en polaco, publicado por LibraxisAI. Se trata de una conversion a formato MLX de 8 bits del modelo `bardsai/whisper-medium-pl-v2`, que a su vez deriva de `openai/whisper-medium` y fue ajustado fino sobre Common Voice 11 y FLEURS en polaco. El objetivo es ofrecer transcripcion local de audio en chino... en polaco sobre hardware Apple Silicon (M1, M2, M3, M4), aprovechando el backend Metal y el espacio unificado de memoria de estos equipos.

La arquitectura es la de Whisper medium: un encoder de 24 capas y un decoder de 24 capas, con `d_model` de 1024, 80 bins mel y un vocabulario de 51865 tokens. El repositorio empaqueta los pesos en un unico fichero `safetensors` de 861,8 MB (821,87 MiB), frente a los 3,06 GB del checkpoint original en FP32 PyTorch. La cuantizacion es de tipo MLX affine de 8 bits con `group_size` 32, aplicada sobre 385 matrices lineales y de embedding, mientras que las convoluciones del encoder, el embedding posicional del decoder y las LayerNorm se mantienen en FP16.

Su relevancia actual reside en la combinacion de un ajuste fino especializado en polaco (WER de 8,71 % y CER de 2,41 % sobre el split de test de Common Voice 11.0, segun el autor del modelo base) con una huella de memoria reducida que permite mantener el modelo residente en equipos de consumo con Apple Silicon. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), `d_model` 1024, 24 capas de encoder, 24 capas de decoder, 80 bins mel, vocabulario de 51865 tokens |
| Parametros totales | no disponible (el checkpoint medium de Whisper ronda los 769 M, pero el autor no lo declara explicitamente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, comportamiento estandar de Whisper; no declarado en la model card) |
| Tipos de cuantizacion | MLX affine Q8 (`bits = 8`, `group_size = 32`, 385 matrices cuantizadas); tensores no cuantizados en FP16 (`encoder.conv1`, `encoder.conv2`, `decoder.positional_embedding`, LayerNorm); existe variante companera GPTQ-Hessian Q4 de 482,9 MB |
| Idiomas soportados | Polaco (`pl`); el autor advierte que el ajuste fino adapta foneticamente palabras extranjeras a la ortografia polaca |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`weights.safetensors`, 861 792 281 bytes); incluye `tokenizer.json`, `mel_filters.npz` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un Whisper medium estandar: encoder y decoder transformer de 24 capas cada uno con `d_model` de 1024, entrada de espectrograma mel de 80 bins y un vocabulario de 51865 tokens. El checkpoint base `bardsai/whisper-medium-pl-v2` fue ajustado fino sobre datos de Common Voice 11.0 y FLEURS en polaco a partir de `openai/whisper-medium`. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles.

La innovacion tecnica de este repositorio es la conversion a formato MLX affine de 8 bits con `group_size` 32, aplicada de forma selectiva: se cuantizan las 385 proyecciones lineales y los embeddings del vocabulario, pero se preservan en FP16 las convoluciones del encoder, el embedding posicional del decoder y todos los parametros de LayerNorm, ademas de mantener `alignment_heads` en I64. Esta estrategia conserva la precision en las capas mas sensibles a la cuantizacion y reduce el peso a 861,8 MB. El autor indica que la conversion se realizo directamente desde el checkpoint original y que existe una variante companera cuantizada a 4 bits mediante GPTQ con informacion de Hessian (482,9 MB).

## Capacidades

- Transcripcion de voz a texto en polaco (`automatic-speech-recognition` con `language="pl"`).
- Dictado local y transcripcion por lotes de audio en Apple Silicon.
- Reconocimiento de habla continua con decodificacion greedy y soporte de VAD (Silero) para filtrar silencios.
- Manejo de habla mixta polaco/ingles con adaptacion fonetica de terminos extranjeros a la ortografia polaca (limitacion mas que capacidad, segun el autor).
- Inferencia local autoalojada, sin dependencia de servicios en la nube.
- Integracion con `mlx_whisper`, `LibraxisAI/mlx-batch-server` y `vetcoders/x9bus` (`x9stt`, `codescribe-whisper-validate`).
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio generativo; es exclusivamente ASR.

## Casos de uso

- Dictado de escritorio en macOS: el modelo se mantiene residente en memoria unificada con solo 861,8 MB de pesos, lo que permite dictado continuo en segundo plano en un MacBook con M1 o superior sin penalizar el resto de aplicaciones.
- Transcripcion por lotes de reuniones y entrevistas en polaco: con `mlx_whisper` o `mlx-batch-server` se pueden procesar colas de ficheros de audio aplicando VAD para segmentar y evitar alucinaciones en silencios.
- Voice-to-agent en pipelines de agentes conversacionales: la baja huella de memoria y la latencia del backend Metal lo hacen adecuado como primer eslabon (ASR) en un pipeline local de voz a texto que alimente a un LLM.
- Subtitulado y generacion de actas: integrado en herramientas de postproduccion para generar transcripciones con marcas temporales de contenido en polaco, revisables por un editor humano.
- Evaluacion comparativa de ASR en polaco: sirve como referencia cuantizada para comparar contra checkpoints multilingues de Whisper en tareas de investigacion sobre precision y coste de memoria.
- Asistentes de accesibilidad en polaco: transcripcion en tiempo real de conversaciones para personas con dificultades auditivas en entornos locales sin conexion, gracias a la licencia Apache 2.0 y a la ausencia de dependencias de red.
- Procesamiento de audio en entornos con requisitos de privacidad: al ejecutarse integramente en local, el audio no sale del dispositivo, lo que encaja en flujos con datos sensibles que no pueden enviarse a APIs externas.

## Benchmarks y rendimiento

El autor del modelo base declara WER de 8,71 % y CER de 2,41 % sobre el split de test de Mozilla Common Voice 11.0 en polaco. La model card de esta conversion incluye ademas una evaluacion cualitativa propia ejecutada con `x9stt` sobre Metal (decodificacion greedy, `language="pl"`, VAD de Silero, sin solapamiento con el audio de calibracion del GPTQ):

| Checkpoint | Pesos | Capas decoder | Logprob medio (numerales aislados) | Logprob medio (habla continua) | Frase mixta PL/EN |
|---|---:|---:|---:|---:|---|
| `whisper-large-v3-turbo-mlx-q8` | 913,7 MB | 4 | -0,22 | -0,31 | `…pracuje z computer use.` |
| `whisper-medium-pl-v2-mlx-q8` | 861,8 MB | 24 | -0,13 | -0,19 | `…pierwsza aplikacja, przy której się pracuje z Computerius.` |
| `whisper-medium-pl-v2-mlx-GPTQ-Hessian-q4` | 482,9 MB | 24 | -0,13 | -0,20 | `…pierwsza aplikacja, przy której się pracuje z Computerius.` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM / memoria unificada estimada: los pesos ocupan 861,8 MB; con overhead de runtime MLX y buffers de audio, se recomienda reservar al menos 1,5-2 GB de memoria unificada.
- Hardware objetivo: Apple Silicon M1, M2, M3 o M4 con backend Metal. No esta pensado para GPU NVIDIA ni AMD.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx_whisper` (Python), `LibraxisAI/mlx-batch-server` y `vetcoders/x9bus` (`x9stt`, `codescribe-whisper-validate`).
- No compatible con `faster-whisper`/CTranslate2 ni `whisper.cpp` GGML, que usan layouts de tensores distintos.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que la ruta de inferencia esta probada en Metal con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `LibraxisAI/whisper-medium-pl-v2-mlx-q8` | ~769 M (no declarado) | no disponible | Polaco | Apache 2.0 | MLX safetensors, 861,8 MB |
| `LibraxisAI/whisper-medium-pl-v2-mlx-GPTQ-Hessian-q4` | ~769 M (no declarado) | no disponible | Polaco | Apache 2.0 | MLX safetensors, 482,9 MB |
| `LibraxisAI/whisper-large-v3-turbo-mlx-q8` | no disponible | no disponible | Multilingue | Apache 2.0 | MLX safetensors, 913,7 MB |
| `bardsai/whisper-medium-pl-v2` | ~769 M (no declarado) | no disponible | Polaco | Apache 2.0 | PyTorch FP32, 3,06 GB |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros checkpoints ASR en polaco en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en polaco; el autor advierte que el ajuste fino adapta foneticamente palabras extranjeras a la ortografia polaca, por lo que no es adecuado para transcripcion en ingles u otros idiomas sin validacion previa.
- Riesgo de alucinacion en segmentos de silencio o audio de baja calidad; el autor recomienda usar VAD (Silero) para mitigarlo.
- No debe usarse para decisiones sanitarias, legales o de seguridad sin revision por expertos del dominio.
- Solo funciona en runtimes MLX; no es compatible con `faster-whisper`/CTranslate2 ni `whisper.cpp` GGML.
- La inferencia alojada en Hugging Face esta deshabilitada (`inference: false`); requiere ejecucion local.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del checkpoint base `bardsai/whisper-medium-pl-v2` y de `openai/whisper-medium`.
- No se han publicado datos sobre sesgos demograficos, acentos o variedades dialectales del polaco cubiertas por el ajuste fino.
- El repositorio tiene 58 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/LibraxisAI/whisper-medium-pl-v2-mlx-q8
- Modelo base: https://huggingface.co/bardsai/whisper-medium-pl-v2
- Variante cuantizada a 4 bits: https://huggingface.co/LibraxisAI/whisper-large-v3-turbo-mlx-q8 (referenciada en la comparativa) y https://huggingface.co/LibraxisAI/whisper-medium-pl-v2-mlx-GPTQ-Hessian-q4
- Repositorio `mlx-batch-server`: https://github.com/LibraxisAI/mlx-batch-server
- Repositorio `x9bus`: https://github.com/vetcoders/x9bus
- Paquete `mlx-whisper`: https://pypi.org/project/mlx-whisper/
