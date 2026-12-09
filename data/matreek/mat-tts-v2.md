# matreek/mat-tts-v2

## Resumen

Mat-TTS v2 es un modelo de síntesis de voz (text-to-speech) en ruso desarrollado por el usuario matreek, sucesor de Mat-TTS v1. Se trata de un modelo entrenado desde cero sobre 1.110,7 horas de audiolibros de estudio, voz moderna limpia y diálogos emocionales, y emplea una arquitectura propia denominada NCM-CFM (Next-Concept Modeling con Conditional Flow Matching). Genera audio a 24 kHz mediante el vocoder Vocos y predice 894 tokens acústicos discretos en nueve escalas de grueso a fino.

El modelo destaca por su velocidad de inferencia: funciona entre 9 y 10 veces más rápido que el tiempo real en una RTX 4070 (RTF de 0,096 a 0,110) y supera el tiempo real en CPU con cuantización INT8 (RTF de 0,77). Además, incorpora clonación de voz zero-shot sin necesidad de transcripción de referencia, un prior de 168 narradores de estudio para generar voces reproducibles mediante semilla, y soporte explícito de acentuación rusa con override manual.

Con 353,9 millones de parámetros y un tamaño de repositorio de 3,1 GB, es un modelo ligero y desplegable en hardware de consumo. Su relevancia actual reside en que combina generación paralela de tokens acústicos, flow matching y múltiples formatos de despliegue (FP32, BF16, INT8 y ONNX INT8) en un único paquete, lo que facilita su integración tanto en entornos con GPU como en inferencia CPU sin PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NCM-CFM (Next-Concept Modeling con Conditional Flow Matching), generacion paralela multiescala con tokens acusticos discretos y vocoder Vocos |
| Parametros totales | 353.945.538 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada de texto por fragmentos, sin ventana de contexto declarada) |
| Tipos de cuantizacion | FP32, BF16, INT8 (PyTorch) y ONNX INT8-hybrid |
| Idiomas soportados | Ruso (ru) |
| Licencia | openrail |
| Formato de pesos | safetensors (FP32, BF16, INT8) y ONNX (INT8-hybrid) |

## Arquitectura y entrenamiento

Mat-TTS v2 emplea la arquitectura NCM-CFM, que combina Next-Concept Modeling con Conditional Flow Matching. El modelo predice 894 tokens acústicos discretos organizados en nueve escalas de grueso a fino ([2, 4, 8, 16, 32, 64, 128, 256, 384]) de forma paralela, con un mecanismo dual de autoclasificación CTC que reordena candidatos (`n_candidates`). La síntesis final se realiza con el vocoder Vocos a 24 kHz. El front-end de texto utiliza RUAccent (turbo3.1) y un G2P determinista Avanesov con 60 fonemas, con soporte de overrides de acentuación explícitos mediante el símbolo `+`.

El modelo se entrenó desde cero sobre 1.110,7 horas de audio, compuestas por audiolibros de estudio, voz moderna limpia y diálogos emocionales, con datasets como Vikhrmodels/ToneBooksPlus, lab260/biggest_ru_book_balalaika, lab260/espeech_balalaika y langswap/dialogs-ru-emotional-conversations. La clonación de voz zero-shot extrae un vector de identidad de 512 dimensiones mediante WeSpeaker CAM++ LM y un prompt acústico de 32 tokens con un Perceiver; el codificador de etapa 1 (stage1_encoder) está embebido directamente en el checkpoint CFM. No se detalla en la información disponible si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de voz en ruso a 24 kHz con vocoder Vocos.
- Generación paralela multiescala de tokens acústicos con autoclasificación CTC dual.
- Clonación de voz zero-shot sin transcripción de referencia, a partir de clips limpios de 3 a 10 segundos en `.wav`, `.flac` o `.mp3`.
- Prior de 168 narradores de estudio para generar voces masculinas o femeninas reproducibles mediante `--voice-seed` y `--gender`, sin audio de referencia.
- Control explícito de acentuación rusa mediante el símbolo `+` (por ejemplo, `з+амок` frente a `зам+ок`).
- Conversión de texto a fonemas con RUAccent (turbo3.1) y G2P determinista Avanesov de 60 fonemas.
- Inferencia en CPU sin PyTorch mediante el formato ONNX INT8-hybrid.
- No se declaran capacidades de tool calling, agentes, visión, audio de entrada distinto a la referencia de clonación ni modo de razonamiento.

## Casos de uso

- Audiolibros y narración larga: el modelo se entrenó sobre audiolibros de estudio y ofrece 168 voces de narrador reproducibles mediante semilla, lo que permite mantener una voz coherente a lo largo de capítulos extensos.
- Locución de noticias y boletines: con RTF de 0,096 a 0,110 en RTX 4070, puede generar boletines completos en segundos y encaja en pipelines de publicación automatizada.
- Clonación de voz para doblaje y contenido personalizado: a partir de un clip de referencia de 3 a 10 segundos y sin transcripción, se puede replicar la identidad de un locutor concreto para vídeos, pódcasts o demos.
- Asistentes de voz en ruso para atención al cliente: el modelo sintetiza respuestas con voces estables y acentuación controlada, adecuado para integrarse en sistemas de IVR o chatbots de voz.
- Accesibilidad y lectura de textos: conversión de documentos, artículos o libros a audio en ruso con control de pronunciación mediante overrides de acento, útil para lectores de pantalla y aplicaciones de accesibilidad.
- Generación de diálogos emocionales para videojuegos y formación: el entrenamiento incluye diálogos emocionales, lo que permite producir líneas de personaje con distintos narradores y géneros.
- Despliegue en entornos sin GPU: el formato ONNX INT8-hybrid (RTF de 0,51 a 0,66 en CPU) permite servir TTS en servidores sin acelerador gráfico o en dispositivos de borde.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| RTF en RTX 4070 | 0,096 – 0,110 | FP32/BF16, `n_candidates` por defecto |
| RTF en CPU (INT8) | 0,77 | `n_candidates=1` |
| RTF en CPU (ONNX INT8-hybrid) | 0,51 – 0,66 | Inferencia sin PyTorch |
| Velocidad relativa | 9 – 10x tiempo real | RTX 4070 |
| Pasos CFM en benchmark | 16 | `cfm_steps=16` |
| Candidatos en benchmark | 6 | `n_candidates=6` |

No se han publicado resultados de benchmarks objetivos de calidad (MOS, WER, similitud de hablante) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se declara un pico de VRAM por bundle en la informacion disponible; los tamanos de checkpoint son 1,29 GB (FP32), 675 MB (BF16), 383 MB (INT8) y 584 MB (ONNX INT8-hybrid).
- GPU recomendadas: RTX 4070 como referencia declarada para RTF de 0,096 a 0,110; el modelo es lo bastante ligero para GPUs de consumo de gama media.
- Cabe en GPU de consumo: si, dado el tamano de los checkpoints (inferior a 1,3 GB en FP32).
- Opciones de despliegue: PyTorch con safetensors (FP32, BF16, INT8) y ONNX Runtime para CPU sin PyTorch.
- Latencia y throughput: RTF de 0,096 a 0,110 en RTX 4070; RTF de 0,77 en CPU con INT8 (`n_candidates=1`); RTF de 0,51 a 0,66 en CPU con ONNX INT8-hybrid.

## Comparativa con modelos similares

No se dispone de datos de benchmarks objetivos ni de comparaciones directas con otros modelos TTS en la informacion proporcionada. Como referencia cualitativa de categoria (TTS en ruso con clonacion zero-shot), podrian considerarse alternativas como Silero TTS o modelos multilingues tipo XTTS, pero no se han aportado cifras comparables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mat-TTS v2 | 353.945.538 | no disponible | openrail | Hugging Face (safetensors, ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ruso; no se declaran capacidades multilingues.
- Es un modelo TTS, no un modelo de lenguaje: no admite tool calling, agentes ni razonamiento multi-paso.
- La clonacion zero-shot requiere clips limpios de 3 a 10 segundos; audio ruidoso o de baja calidad puede degradar la similitud de la voz clonada.
- Riesgo de alucinacion acustica y de pronunciacion incorrecta en palabras ambiguas; el control de acento mediante `+` es manual y no automatico.
- No se han publicado metricas objetivas de calidad (MOS, WER, similitud de hablante) en la informacion disponible, lo que dificulta evaluar su robustez en produccion.
- La licencia openrail impone condiciones de uso; debe revisarse antes de un uso comercial, especialmente en lo relativo a clonacion de voz y datos de entrenamiento.
- El uso de clonacion de voz plantea riesgos de suplantacion de identidad y requiere consentimiento explicito del hablante de referencia.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos del repositorio; conviene verificar la vigencia de los enlaces y pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matreek/mat-tts-v2
- Modelo predecesor Mat-TTS v1: https://huggingface.co/matreek/mat-tts-v1
- Dataset Vikhrmodels/ToneBooksPlus: https://huggingface.co/datasets/Vikhrmodels/ToneBooksPlus
- Dataset lab260/biggest_ru_book_balalaika: https://huggingface.co/datasets/lab260/biggest_ru_book_balalaika
- Dataset lab260/espeech_balalaika: https://huggingface.co/datasets/lab260/espeech_balalaika
- Dataset langswap/dialogs-ru-emotional-conversations: https://huggingface.co/datasets/langswap/dialogs-ru-emotional-conversations
- Muestras de audio FP32: https://huggingface.co/matreek/mat-tts-v2/resolve/main/samples/fp32/02_female_audiobook.wav
- Muestras de audio BF16: https://huggingface.co/matreek/mat-tts-v2/resolve/main/samples/bf16/02_female_audiobook.wav
- Muestras de audio INT8: https://huggingface.co/matreek/mat-tts-v2/resolve/main/samples/int8/02_female_audiobook.wav
- Clip de referencia para clonacion: https://huggingface.co/matreek/mat-tts-v2/resolve/main/samples/ref/ref_dima.wav
