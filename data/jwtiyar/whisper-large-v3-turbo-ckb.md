# jwtiyar/whisper-large-v3-turbo-ckb

## Resumen

Whisper Large v3 Turbo Central Kurdish (`ckb`) es un ajuste fino mediante LoRA del modelo `openai/whisper-large-v3-turbo` de OpenAI, desarrollado por el usuario jwtiyar, especializado en reconocimiento automático del habla (ASR) para kurdo central o sorani. El modelo parte de la arquitectura Whisper large-v3-turbo (transformer encoder-decoder con ~809 millones de parámetros, de los cuales solo 4 capas de decoder), cuyo ajuste se ha fusionado en pesos independientes para su distribución. Resuelve un problema concreto: Whisper no dispone de token de idioma nativo para kurdo, por lo que el autor ha adaptado el modelo para transcribir sorani con etiquetas Unicode formales y una convención de decodificación específica (idioma `fa`).

El ajuste se realizó durante 2 épocas sobre el conjunto Mozilla Common Voice 28.0 en kurdo central (~113.000 clips limpios, partición 95/5 disjunta por hablante). El resultado es un WER normalizado del 19,83% y un CER del 4,56% sobre 500 clips de desarrollo, una mejora sustancial frente al modelo `whisper-small-ckb` del mismo autor (20,15% WER / 7,59% CER) y muy superior a `razhan/whisper-small-ckb` (62,90% WER). El repositorio incluye pesos en tres formatos (safetensors FP16, CTranslate2 int8 y GGUF F16 v3) y aplicaciones de dictado de escritorio (Deng y Deng Blood) para uso offline.

Su relevancia radica en que cubre un idioma de bajos recursos con licencia MIT, formatos listos para producción y un conjunto de benchmarks reproducible; además, el autor mantiene el repositorio como versión rodante que se actualiza in situ a medida que mejora el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) base `whisper-large-v3-turbo`, ajustado con LoRA y fusionado en pesos standalone |
| Parametros totales | No disponible (modelo base `openai/whisper-large-v3-turbo`; el recuento del repositorio no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de 30 s por segmento, típica de Whisper; no se indica explícitamente en la información) |
| Tipos de cuantizacion | FP16 (safetensors), CTranslate2 int8, GGUF F16 v3 (transcribe.cpp) |
| Idiomas soportados | `ckb` (kurdo central / sorani); decodificación con `language="fa"`, `task="transcribe"` |
| Licencia | MIT |
| Formato de pesos | safetensors (root, FP16, ~1,54 GB), CTranslate2 int8 (`ct2/`, ~782 MB), GGUF F16 v3 (`gguf/`, ~1,55 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper large-v3-turbo de OpenAI: encoder-decoder transformer con decoder reducido a 4 capas (frente a 32 en large-v3), lo que reduce la latencia de decodificación manteniendo la calidad del encoder. El ajuste se realizó con LoRA (técnica de adaptación de bajo rango) y los pesos resultantes se fusionaron en un checkpoint independiente con `transformers`. Se entrenó durante 2 épocas sobre Mozilla Common Voice 28.0 en kurdo central, aproximadamente 113.000 clips limpios, con partición estricta 95/5 disjunta por hablante (`SEED = 42`).

Una innovación destacable es el tratamiento de las etiquetas: todas las transcripciones de entrenamiento se normalizaron al alfabeto Unicode formal del kurdo central (por ejemplo, `ھ` U+06BE para consonante /h/ y `ە` U+06D5 para vocal /æ/), sustituyendo `ي` U+064A por `ی` U+06CC y `ك` U+0643 por `ک` U+06A9, eliminando tatweel y diacríticos árabes, y filtrando filas corruptas producidas por teclados árabes (uso de `ه` en lugar de `ە`). La partición de desarrollo se mantuvo sin filtrar para permitir una comparación justa. Whisper carece de token de idioma para kurdo, de modo que el autor documenta la decodificación con `language="fa"` y `task="transcribe"`; en la evaluación solo se pliega `ھ`→`ه` durante el cálculo de la métrica. No se indica explícitamente si hubo RLHF o DPO en el proceso.

## Capacidades

- Reconocimiento automático del habla en kurdo central (sorani) con audio de entrada a 16 kHz mono, en segmentos de hasta 30 s por ventana (arquitectura Whisper).
- Transcripción de audio con normalización de etiquetas al Unicode formal sorani.
- Soporte de decodificación mediante la convención de idioma `fa` y tarea `transcribe`.
- Distribución en tres formatos: `transformers` (safetensors FP16), `faster-whisper` (CTranslate2 int8) y `transcribe.cpp` (GGUF F16 v3).
- Integración en aplicaciones de escritorio offline: Deng (Qt 6, CTranslate2 int8) y Deng Blood (Linux nativo, CTranslate2 int8 y GGUF v3).
- Decodificación estable en CPU int8 (se demuestra en los ejemplos de predicción del autor).
- Capacidades de tool calling, agentes, visión, audio adicional o modo thinking: no disponibles (modelo específicamente de ASR).

## Casos de uso

- Dictado de texto offline para usuarios de sorani: las aplicaciones Deng y Deng Blood empaquetan los pesos CTranslate2 int8 y GGUF v3 para dictado local sin conexión, adecuado para quienes priorizan privacidad y ejecución en CPU.
- Transcripción de medios o entrevistas en kurdo central: el modelo convierte audio a texto con WER medido del 19,83% sobre 500 clips de evaluación, útil para archivado y subtitulado de contenido en sorani.
- Atención al ciudadano y servicios públicos en el área kurda: transcripción de llamadas o mensajes de voz en kurdo central con una licencia MIT que permite uso comercial y no restringe la integración en productos.
- Investigación ASR en idiomas de bajos recursos: el modelo y sus benchmarks reproducibles (CV28, 500 clips disjuntos, SEED 42) sirven como línea base para experimentos de ajuste fino y técnicas como LoRA.
- Pipelines de accesibilidad: transcripción automática de audios para generar subtítulos en kurdo central mediante `faster-whisper` en servidores sin GPU, usando el paquete int8.
- Integración en flujos de datos: transcripción por lotes de grabaciones en sorani en pipelines ETL o de análisis con `transformers` como paso de preprocesamiento.
- Prototipado rápido en notebooks: el repositorio ofrece un `demo.ipynb` en Colab/Kaggle para probar el modelo sin infraestructura propia.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index); los valores de WER y CER están normalizados y medidos en FP16 sobre 500 clips de Common Voice 28 en kurdo central (partición disjunta por hablante, `SEED = 42`):

| Modelo | Épocas | WER dev (menor es mejor) | CER dev (menor es mejor) |
|---|---:|---:|---:|
| `razhan/whisper-small-ckb` | CV15 | 62,90% | no disponible |
| `jwtiyar/whisper-small-ckb` | 3 (CV28) | 20,15% | 7,59% |
| **`jwtiyar/whisper-large-v3-turbo-ckb`** | **2 (CV28)** | **19,83%** (20,05% eval Trainer) | **4,56%** (4,70% eval Trainer) |

En 8 clips de dictado kurdo cotidiano no vistos y evaluados en CPU int8, el autor reporta:

- `jwtiyar/whisper-small-ckb` (LoRA-83 personal): 25,64% WER (15,38% sin puntuación), 9,18% CER, ~1,9 s por clip.
- `whisper-large-v3-turbo-ckb`: 12,82% WER (7,69% sin puntuación), 3,57% CER, ~6,7 s por clip.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; el repositorio distribuye safetensors FP16 (~1,54 GB), CTranslate2 int8 (~782 MB) y GGUF F16 v3 (~1,55 GB), por lo que el consumo de memoria es proporcional al formato elegido.
- GPU recomendadas: no disponible en la información; por tamaño de pesos, el formato int8 de ~782 MB puede residir en GPUs consumer (por ejemplo, RTX 4090) junto con el resto del runtime, aunque el autor no aporta cifras de VRAM medidas.
- Cabida en GPU consumer: no documentada explícitamente; el autor sí demuestra ejecución en CPU con el paquete CTranslate2 int8.
- Opciones de despliegue: `transformers` (safetensors FP16), `faster-whisper` (CTranslate2 int8), `transcribe.cpp` (GGUF F16 v3) y las aplicaciones de escritorio Deng y Deng Blood.
- Latencia y throughput estimados: en CPU int8, ~6,7 s por clip para 8 clips de dictado no vistos con el modelo grande, frente a ~1,9 s por clip de `whisper-small-ckb`; no se reportan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER/CER (CV28 dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jwtiyar/whisper-large-v3-turbo-ckb` | no disponible (base large-v3-turbo) | no disponible | 19,83% / 4,56% | MIT | HF + Deng/Deng Blood + GGUF + CTranslate2 |
| `jwtiyar/whisper-small-ckb` | no disponible (familia small) | no disponible | 20,15% / 7,59% | no disponible | HF |
| `razhan/whisper-small-ckb` | no disponible (familia small) | no disponible | 62,90% / no disponible | no disponible | HF |
| `openai/whisper-large-v3-turbo` (base, sin ajuste kurdo) | no disponible | ventana de 30 s (arquitectura Whisper) | no disponible en kurdo central (no tiene token de idioma ckb) | MIT (según modelo base, no explícito en la información) | HF |

La comparativa se limita a los modelos con resultados reportados en la información disponible; no se conocen otros modelos de ASR en kurdo central evaluados en el mismo conjunto.

## Limitaciones y advertencias

- Whisper no dispone de token de idioma nativo para kurdo: hay que decodificar con `language="fa"` y `task="transcribe"`; usar otro idioma puede degradar la transcripción.
- Los resultados de WER/CER son del autor y aparecen con `verified: false` en el model-index; deben considerarse no verificados de forma independiente.
- Los ejemplos del modelo no discriminan entre variantes dialectales del sorani; el entrenamiento se limitó a Common Voice 28, lo que puede introducir sesgos de acento, género de locutores y dominio del corpus.
- Riesgo de alucinación: como cualquier Whisper, puede generar texto plausible en segmentos de silencio o audio ruidoso; conviene usar detección de voz y umbrales de confianza en producción.
- Limitación de contexto/longitud: Whisper procesa ventanas de 30 s; los audios largos requieren segmentación previa (aunque no se documenta explícitamente la longitud de contexto en la información).
- El repositorio se actualiza in situ como versión rodante ("rolling"), por lo que los pesos pueden cambiar entre descargas sin cambiar el ID; conviene fijar revisiones concretas en producción.
- El formato `gguf/` corresponde a `transcribe.cpp` GGUF v3, no al `.bin` legado de `whisper.cpp`; no es directamente interoperable con los runtimes basados en el formato antiguo.
- No se documentan restricciones adicionales de licencia MIT para uso comercial; sin embargo, conviene revisar la licencia del modelo base (`openai/whisper-large-v3-turbo`) si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jwtiyar/whisper-large-v3-turbo-ckb
- Demo notebook: https://huggingface.co/jwtiyar/whisper-large-v3-turbo-ckb/blob/main/demo.ipynb
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo relacionado (`whisper-small-ckb`): https://huggingface.co/jwtiyar/whisper-small-ckb
- Aplicación de escritorio Deng: https://github.com/jwtiyar/deng
- Aplicación de escritorio Deng Blood: https://github.com/jwtiyar/deng-blood
