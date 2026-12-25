# ASPal8/ajoy-150m-bn-punct

## Resumen

ajoy-150m-bn-punct es un modelo de lenguaje de 149,06 millones de parámetros especializado en la restauración de puntuación y formato en transcripciones de ASR (reconocimiento automático del habla) en bengalí. Lo desarrolla el usuario ASPal8 como parte de la serie Nadi y se construye mediante ajuste fino del modelo base ajoy-150m-base, un Qwen3 entrenado desde cero para bengalí. Su tarea concreta es insertar signos como `।`, `,`, `?`, `!`, `:`, `;`, `-`, `—` y `"` en texto sin puntuar procedente de sistemas como Whisper, IndicConformer o Google STT.

El problema que resuelve es habitual en pipelines de ASR: la salida bruta carece de puntuación y resulta difícil de leer o de procesar aguas abajo (subtitulado, resumen, traducción, TTS). El modelo aborda esta tarea con un enfoque de generación texto a texto y ofrece además un guardián de preservación de palabras ("Word-Preserving Guard") que mantiene el 99,99 % de las palabras originales.

Es relevante porque combina un tamaño compacto (150M) con licencia Apache 2.0 y un artefacto ONNX cuantizado en QUInt8 para despliegue en CPU o navegador con Transformers.js, lo que facilita su integración en aplicaciones de bengalí sin depender de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, serie Nadi) |
| Parametros totales | 149.059.584 (~149,06 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card recomienda troceado con ventana deslizante para transcripciones de más de 120 palabras) |
| Tipos de cuantizacion | ONNX dinámico QUInt8 (`onnx/model_quantized.onnx`); pesos PyTorch en bfloat16 |
| Idiomas soportados | Bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX cuantizado, tokenizador SentencePiece (`spm.model`) y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, entrenado desde cero para bengalí dentro de la serie Nadi del autor y con 149,06 M de parámetros. Se ajustó sobre ajoy-150m-base usando aproximadamente 90.000 pares autosupervisados de tipo `(raw_asr, punctuated)` en bengalí, con enmascaramiento de pérdida `-100` sobre el prompt para que el modelo aprenda únicamente a generar la respuesta puntuada ("answer-only"). Los corpus de origen declarados son Wikimedia Wikipedia, Wikimedia Wikisource y HuggingFaceFW/fineweb-2.

La innovación operativa destacable es el guardián de preservación de palabras incluido en `scripts/infer_punct.py`, que combina el modelo con un troceador de ventana deslizante para transcripciones largas y garantiza que las palabras del ASR no se alteren. En la evaluación, este guardián eleva la tasa de preservación de palabras (WPR) del 99,20 % al 99,99 % y la coincidencia exacta de palabras del 90,0 % al 99,5 %, con un Macro-F1 Core-4 de 0,5932.

## Capacidades

- Restauración de puntuación en bengalí con nueve marcas: `।`, `,`, `?`, `!`, `:`, `;`, `-`, `—` y `"`.
- Formateo de transcripciones ASR procedentes de Whisper, IndicConformer o Google STT.
- Generación de texto condicionada por prompt de chat con etiquetas de rol (`im_start`/`im_end`) y decodificación determinista (`do_sample=False`).
- Preservación verbatim del contenido léxico mediante el guardián de palabras incluido en los scripts.
- Procesamiento de transcripciones largas mediante troceado en ventana deslizante (recomendado por encima de 120 palabras).
- Despliegue en navegador o CPU mediante el ONNX QUInt8 y `tokenizer.json` con Transformers.js.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Posprocesado de subtítulos ASR: insertar puntuación y mayúsculas de frase en las transcripciones de vídeo o audio en bengalí para que los subtítulos sean legibles antes de publicarlos.
- Normalización de transcripciones de reuniones: limpiar la salida de Whisper de actas o llamadas en bengalí para que los resúmenes posteriores y los buscadores puedan segmentar oraciones correctamente.
- Preprocesado para TTS: añadir comas y puntos de cierre para que un sistema de síntesis de voz en bengalí pueda generar pausas y entonación naturales.
- Enriquecimiento de corpus para entrenamiento: puntuar grandes volúmenes de transcripciones sin puntuar antes de usarlos como datos de entrenamiento de modelos de lenguaje o de traducción automática.
- Despliegue en el navegador: el artefacto ONNX QUInt8 permite ejecutar la restauración de puntuación en cliente con Transformers.js sin servidor, útil en aplicaciones web de dictado o accesibilidad en bengalí.
- Integración en pipelines de transcripción médica o legal en bengalí: aporta legibilidad y estructura oracional con licencia Apache 2.0, sin restricciones comerciales.
- Búsqueda y recuperación sobre transcripciones: la segmentación en oraciones facilita la indexación y la coincidencia de fragmentos en sistemas de búsqueda sobre audio transcrito.

## Benchmarks y rendimiento

| Modo | Macro-F1 Core-4 (`।`, `,`, `?`, `!`) | Macro-F1 Full-9 | WPR (%) | Exact Word Match (%) | Velocidad |
|---|---|---|---|---|---|
| Generación directa | 0,5917 | 0,4420 | 99,20 % | 90,0 % | 27,9 palabras/s |
| + Guardián de preservación de palabras | 0,5932 | 0,4417 | 99,99 % | 99,5 % | 27,9 palabras/s |

Desglose por marca (modo con guardián):

| Marca | Nivel | Precisión | Recuperación | F1 |
|---|---|---|---|---|
| `।` | Core-4 | 0,8144 | 0,8776 | 0,8448 |
| `,` | Core-4 | 0,7179 | 0,5826 | 0,6432 |
| `?` | Core-4 | 0,6818 | 0,6977 | 0,6897 |
| `!` | Core-4 | 0,5000 | 0,1212 | 0,1951 |
| `:` | Rich-5 | 0,7222 | 0,7647 | 0,7429 |
| `;` | Rich-5 | 0,0000 | 0,0000 | 0,0000 |
| `-` | Rich-5 | 0,7071 | 0,5691 | 0,6306 |
| `—` | Rich-5 | 0,1429 | 0,0909 | 0,1111 |
| `"` | Rich-5 | 0,3333 | 0,0714 | 0,1176 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 300 MB en bfloat16 para los 149,06 M de parámetros; alrededor de 150 MB con el ONNX QUInt8.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo, incluidas RTX 3060, RTX 4060, RTX 4090 y portátiles con GPU integrada, y también en CPU.
- Opciones de despliegue: Hugging Face Transformers (PyTorch, bfloat16), Transformers.js con el ONNX QUInt8, y endpoints compatibles de text-generation-inference según los tags del repositorio.
- Rendimiento declarado: 27,9 palabras por segundo en el modo de generación evaluado (hardware no especificado en la model card).
- Contexto efectivo: la model card recomienda troceado con ventana deslizante para transcripciones de más de 120 palabras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| ajoy-150m-bn-punct | 149,06 M | No disponible | Puntuación ASR bengalí | Apache 2.0 |
| ajoy-150m-base | 149,06 M | No disponible | Modelo base bengalí Qwen3 | Apache 2.0 (según modelo base) |
| Otros modelos de puntuación en bengalí | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información proporcionada modelos comparables de restauración de puntuación para bengalí con datos públicos de rendimiento.

## Limitaciones y advertencias

- Entrenado sobre corpus bengalí limpio autosupervisado (Wikipedia, Wikisource, FineWeb-2); las transcripciones con disfluencias marcadas (`উম`, `আহ`) o con código mezclado banglish pueden requerir una limpieza previa.
- Riesgo de alucinación y alteración de palabras: en generación directa la coincidencia exacta de palabras es del 90,0 %; se recomienda usar el guardián de preservación de palabras para garantizar la fidelidad al ASR.
- Rendimiento muy bajo en marcas poco frecuentes: F1 de 0,0000 en `;`, 0,1111 en `—`, 0,1176 en `"` y 0,1951 en `!`; para esos signos no es fiable.
- En transcripciones de más de 120 palabras no se garantiza el comportamiento sin el troceado en ventana deslizante documentado.
- Soporte limitado a bengalí (bn); no está entrenado para otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones y atribuciones del modelo base ajoy-150m-base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; el modelo es muy reciente (creado el 25 de diciembre de 2026) y carece de validación externa.
- No se han publicado evaluaciones con conjuntos de referencia independientes ni comparativas frente a otros modelos de puntuación.

## Enlaces

- Hugging Face: https://huggingface.co/ASPal8/ajoy-150m-bn-punct
- Modelo base: https://huggingface.co/ASPal8/ajoy-150m-base
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Wikisource: https://huggingface.co/datasets/wikimedia/wikisource
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
