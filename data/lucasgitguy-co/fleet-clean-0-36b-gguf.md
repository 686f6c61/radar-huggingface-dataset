# Lucasgitguy-co/Fleet-Clean-0.36B-GGUF

## Resumen

Fleet-Clean-0.36B-GGUF es la distribucion en formato GGUF de Fleet-Clean-0.36B, un modelo de 306.939.648 parametros (aproximadamente 0.36B) desarrollado por Lucasgitguy-co. El modelo resuelve una tarea concreta de postprocesado de voz: recibe audio de entrada y devuelve texto limpio, eliminando disfluencias (muletillas, repeticiones, falsos comienzos) mediante un pipeline de dos etapas que combina un reconocedor de voz (Fleet-2, arquitectura Cactus Whistle) y un etiquetador de tokens basado en modern-bert (mmBERT).

El repositorio GGUF empaqueta tres piezas: los pesos del reconocedor de voz en formato GGUF (F16 y F32), el encoder del etiquetador de limpieza (modern-bert, en Q8_0 y F16) y la cabeza de clasificacion 768→10 con sus etiquetas. La relevancia de esta publicacion esta en que permite ejecutar el pipeline sin Cactus ni PyTorch, usando un port en C++ llamado `whistle-cli` y llama.cpp para el encoder.

El modelo base es Lucasgitguy-co/Fleet-Clean-0.36B, con licencia Apache-2.0 y soporte declarado para ocho idiomas (ingles, aleman, frances, espanol, italiano, neerlandes, polaco y coreano). La model card advierte explicitamente de que la version GGUF es menos precisa que el fichero `.cact` nativo, con diferencias de entre 1.2 y 10.9 puntos porcentuales segun el idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: reconocedor de voz Fleet-2 (arquitectura Cactus Whistle) + etiquetador de tokens modern-bert (mmBERT) con cabeza de clasificacion 768→10 |
| Parametros totales | 306.939.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de hasta 30 s por clip) |
| Tipos de cuantizacion | F32, F16 (reconocedor); Q8_0, F16 (encoder del etiquetador); cabeza en GGUF propia |
| Idiomas soportados | en, de, fr, es, it, nl, pl, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El pipeline consta de dos componentes. El primero es Fleet-2, un modelo de reconocimiento automatico del habla basado en la arquitectura Cactus Whistle, del que se distribuyen pesos en GGUF dequantizados desde el fichero `whistle.cact` original; una comprobacion de re-exportacion confirmo el mapeo de tensores. El segundo es un etiquetador de disfluencias construido sobre un encoder modern-bert (mmBERT, del proyecto jhu-clsp) que produce una representacion de 768 dimensiones y una cabeza lineal de 768→10 que clasifica cada token en una de diez etiquetas de limpieza.

El repositorio incluye directorios de calibracion (`calibration/`) y entrenamiento (`training/`) que documentan el proceso de entrenamiento y el ajuste fino, aunque los detalles concretos (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion disponible. La model card menciona que se probaron beam search, padding, recorte de silencios y activaciones de 8 bits para explicar la brecha de precision entre el motor nativo y el port GGUF, sin que ninguno de estos factores la justificara.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) sobre audio de hasta 30 segundos en formato WAV (PCM de 16, 24 o 32 bits, o float).
- Eliminacion de disfluencias: deteccion y limpieza de muletillas, repeticiones y falsos comienzos mediante etiquetado por token.
- Procesamiento de texto directo para limpieza de disfluencias (modo `--text`), sin necesidad de audio.
- Soporte multilingue en ocho idiomas: ingles, aleman, frances, espanol, italiano, neerlandes, polaco y coreano.
- Salida en formato JSON para la etapa de reconocimiento de voz.
- Ejecucion sin dependencias de Cactus ni PyTorch: el reconocedor corre en `whistle-cli` (C++) y el encoder en llama.cpp.
- No se menciona soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Transcripcion limpia de reuniones: el pipeline recibe el audio de una reunion y devuelve texto sin muletillas ni repeticiones, adecuado para actas y resumenes automaticos; el limite de 30 s por clip obliga a segmentar el audio.
- Generacion de subtitulos: para videos con entrevistas o dialogo informal, el modelo produce subtitulos mas legibles al eliminar disfluencias, con soporte en ocho idiomas.
- Preprocesado para pipelines de NLP: la salida limpia alimenta sistemas posteriores de analisis de sentimiento, extraccion de entidades o resumen, reduciendo el ruido de la transcripcion.
- Limpieza de transcripciones existentes: el modo `--text` permite pasar texto ya transcrito por el etiquetador para eliminar disfluencias sin volver a procesar el audio.
- Despliegue en entornos sin PyTorch: al ejecutarse con `whistle-cli` y llama.cpp, encaja en infraestructura C++ ligera o en equipos de desarrollo sin stack de aprendizaje profundo.
- Investigacion en eliminacion de disfluencias: el repositorio incluye comprobaciones de paridad y scripts de calibracion que sirven de base para experimentos reproducibles sobre limpieza de habla.
- Prototipado de asistentes de voz: la combinacion de reconocimiento y limpieza en un solo pipeline simplifica la integracion en demos de dictado o toma de notas.

## Benchmarks y rendimiento

La model card publica tasas de error por palabra (WER) y de caracteres (CER) comparando el motor nativo `whistle.cact` con los ficheros GGUF abiertos:

| Idioma | Clips | `whistle.cact` (motor nativo) | GGUF F32/F16 (modelo abierto) |
|---|---:|---:|---:|
| Ingles | 100 | 14.5% | 17.6% |
| Aleman | 100 | 22.0% | 25.1% |
| Frances | 30 | 27.4% | 30.7% |
| Espanol | 30 | 11.3% | 12.5% |
| Italiano | 30 | 18.6% | 19.3% |
| Neerlandes | 30 | 32.5% | 36.6% |
| Polaco | 30 | 43.2% | 48.6% |
| Coreano | 30 | 34.4% CER | 45.3% CER |

Comprobaciones de paridad del reconocedor frente al modelo JAX abierto:

| Fichero | Transcripciones identicas | Distribuido |
|---|---:|---:|
| `whistle-fleet2-F32.gguf` | 380/380 | si |
| `whistle-fleet2-F16.gguf` | 378/380 | si |
| `whistle-fleet2-Q8_0.gguf` | 344/380 | no (no supera el umbral) |

Comprobaciones de paridad del etiquetador frente a PyTorch:

| Fichero | Etiquetas identicas | Desajustes de token-id | Distribuido |
|---|---:|---:|---:|
| `fleet-clean-tagger-F16.gguf` | 99.99% | 0 | si |
| `fleet-clean-tagger-Q8_0.gguf` | 99.82% | 0 | si |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo es de reconocimiento de voz y no de generacion de texto general.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 306.939.648 parametros, los pesos en F16 ocupan aproximadamente 0.6 GB y en F32 alrededor de 1.2 GB, a lo que se suma el encoder del etiquetador y la cabeza.
- GPU recomendadas: no se especifican; el reconocedor corre en `whistle-cli` con Accelerate en macOS y OpenBLAS o C++ plano en otras plataformas, por lo que puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, por el tamano reducido del modelo (menos de 1 GB en F16 para el reconocedor), aunque no se detallan modelos concretos.
- Opciones de despliegue: `whistle-cli` (C++, incluido en el repositorio) para el reconocedor; `llama-server --embeddings --pooling none` de llama.cpp para el encoder del etiquetador; `fleet_clean_gguf.py` con numpy para la cabeza de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Fleet-Clean-0.36B-GGUF | 306.939.648 | Audio hasta 30 s | ASR + limpieza de disfluencias | Apache-2.0 | GGUF |
| Fleet-Clean-0.36B (base) | 306.939.648 | Audio hasta 30 s | ASR + limpieza de disfluencias | Apache-2.0 | `.cact` / safetensors |
| Whisper (variantes pequenas) | No disponible en la informacion | No disponible | ASR | MIT (tipicamente) | safetensors, GGUF |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa fiable. La comparativa mas directa es frente al propio modelo base en formato `.cact`, cuyas cifras de WER/CER se recogen en la seccion de benchmarks.

## Limitaciones y advertencias

- La version GGUF es menos precisa que el fichero `whistle.cact` nativo en todos los idiomas evaluados, con diferencias de hasta 10.9 puntos (coreano, CER) y 5.4 puntos (polaco).
- El fichero `whistle-fleet2-Q8_0.gguf` no se distribuye porque no supera el umbral de paridad (344/380 transcripciones identicas).
- El audio de entrada esta limitado a 30 segundos por clip, lo que obliga a segmentar grabaciones largas.
- El rendimiento en polaco (48.6% WER en GGUF) y neerlandes (36.6%) es bajo para uso en produccion sin revision humana.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente en audio con ruido o acentos no representados.
- El encoder del etiquetador requiere una build de llama.cpp con soporte de modern-bert y los ficheros de tokenizer originales de jhu-clsp/mmBERT-base; versiones re-guardadas por transformers 5 no son aceptadas por llama.cpp.
- En F16, algunos tokens con activaciones atipicas ("I", ".") alcanzan una similitud coseno de aproximadamente 0.98 frente a PyTorch, aunque la media es ≥ 0.9999 y las etiquetas de palabra coinciden.
- La licencia Apache-2.0 permite uso comercial, pero `whistle/whistle.cpp` es un port de codigo Cactus tambien bajo Apache-2.0; debe consultarse el fichero NOTICE para las atribuciones.
- No se documentan sesgos especificos del modelo en la informacion disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/Fleet-Clean-0.36B-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Fleet-Clean-0.36B
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Tokenizer de referencia jhu-clsp/mmBERT-base: no disponible como enlace directo en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
