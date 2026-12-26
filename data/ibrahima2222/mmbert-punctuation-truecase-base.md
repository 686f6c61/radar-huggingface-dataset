# ibrahima2222/mmbert-punctuation-truecase-base

## Resumen

mmbert-punctuation-truecase-base es un modelo de clasificación de tokens desarrollado por ibrahima2222 sobre la base de jhu-clsp/mmBERT-base, diseñado para realizar de forma conjunta la restauración de puntuación (punto, coma, interrogación, exclamación, dos puntos, punto y coma y guion) y el truecasing (recuperación de mayúsculas y minúsculas) en texto sin procesar. Resuelve un problema típico del postprocesado de transcripciones ASR: los sistemas de reconocimiento de voz devuelven texto sin puntuar y en minúsculas, lo que degrada su legibilidad y su uso en producción.

La principal aportación es que un único modelo de 307,5 millones de parámetros resuelve ambas tareas en una sola pasada, frente a los modelos clásicos de restauración de puntuación que superan los 560 millones de parámetros y solo tratan la puntuación. Además, el modelo hereda el contexto nativo de 8.192 tokens de la familia ModernBERT y ofrece exportaciones verificadas en ONNX en FP32 e INT8 con una coincidencia de tokens del 100 % respecto a PyTorch.

El modelo cubre más de 20 idiomas (inglés, español, francés, alemán, italiano, portugués, ruso, neerlandés, polaco, turco, árabe, chino, japonés, coreano, hindi, ucraniano, vietnamita, indonesio, sueco y checo), se distribuye bajo licencia Apache-2.0 y está pensado para integrarse en pipelines de ASR y en despliegues con Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder bidireccional basado en transformer, familia mmBERT) |
| Parametros totales | 307.548.696 (307,5 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32 e INT8 verificados |
| Idiomas soportados | Multilingüe: en, es, fr, de, it, pt, ru, nl, pl, tr, ar, zh, ja, ko, hi, uk, vi, id, sv, cs |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT con soporte nativo de contexto de 8.192 tokens y tokenización multilingüe. La tarea se plantea como clasificación de tokens con etiquetas compuestas que combinan el nivel de capitalización (minúscula, Title Case, mayúscula total) y la etiqueta de puntuación en una única salida, por lo que un solo modelo y una única pasada resuelven las dos tareas.

El entrenamiento se realizó sobre 140.000 párrafos multilingües extraídos de OpenAssistant/oasst2 y CohereLabs/aya_dataset, ambos con licencia Apache-2.0. El autor declara que la evaluación se llevó a cabo sobre un conjunto de 4.500 párrafos estrictamente separados de las fuentes de entrenamiento, sin solapamiento entre train y test. No se especifican en la información disponible detalles como el número de tokens efectivos, la composición exacta por idioma ni el uso de técnicas de ajuste fino mediante RLHF o DPO.

## Capacidades

- Restauración conjunta de puntuación (`.` `,` `?` `!` `:` `;` ` -`) y de capitalización (minúsculas, Title Case y mayúsculas totales) en una sola pasada.
- Clasificación de tokens mediante pipeline estándar de transformers (token-classification).
- Postprocesado de transcripciones ASR para convertir texto en minúsculas y sin puntuar en texto legible.
- Cobertura multilingüe de más de 20 idiomas, incluyendo idiomas con escrituras latina, cirílica, árabe y CJK.
- Exportaciones ONNX listas para Transformers.js y despliegues en navegador o en CPU sin GPU.
- Compatibilidad con endpoints de Hugging Face.

## Casos de uso

- Postprocesado de transcripciones ASR en producción: el modelo convierte la salida en bruto de un sistema de voz a texto (en minúsculas y sin puntuación) en texto con puntuación y mayúsculas correctas, aprovechando su contexto de 8.192 tokens para mantener coherencia entre frases largas.
- Subtitulación automática: restaura puntuación y nombres propios capitalizados en subtítulos generados por modelos de reconocimiento de voz, mejorando su legibilidad sin un paso adicional de truecasing.
- Generación de actas y notas de reuniones: tras la transcripción de una llamada, el modelo segmenta y puntúa el texto para facilitar su revisión y archivado por parte de personas.
- Integración en navegador con Transformers.js: la exportación ONNX INT8 (641,1 MB) permite ejecutar el postprocesado en cliente sin depender de un servidor, útil en aplicaciones web de dictado o accesibilidad.
- Normalización de texto para motores de búsqueda o indexación: recupera mayúsculas en entidades y nombres propios para mejorar la coincidencia y la presentación en resultados.
- Limpieza de corpus para entrenamiento de modelos: permite puntuar y recapitalizar texto sintético o transcripciones antes de construir datasets, con la ventaja de disponer de un único pase por documento.
- Postprocesado en pipelines de voz para asistentes: enviar al modelo la transcripción completa de una consulta para activar segmentación por frases antes de pasar la solicitud a un LLM.

## Benchmarks y rendimiento

Evaluación del autor sobre 4.500 párrafos estrictamente reservados de OpenAssistant/oasst2 (validación) y CohereLabs/aya_dataset (test):

| Benchmark / Metrica | Ours small (141M) | Ours base (307M) | oliverguhr XLM-R large (560M) |
|---|---:|---:|---:|
| Parametros | 140,7 M | 307,5 M | 558,8 M |
| Rendimiento en H100 (docs/s) | 625,2 | 771,2 | 779,8 |
| Todos los idiomas: macro F1 puntuación principal (`. , ?`) | 0,8316 | 0,8208 | 0,7125 |
| Todos los idiomas: micro F1 con las 7 puntuaciones | 0,8314 | 0,8186 | 0,6734 |
| EN / DE / FR / IT: macro F1 puntuación principal | 0,8679 | 0,8705 | 0,8100 |
| EN / DE / FR / IT: F1 del punto (`.`) | 0,9156 | 0,9213 | 0,8317 |
| EN / DE / FR / IT: F1 de la coma (`,`) | 0,8489 | 0,8557 | 0,7621 |
| EN / DE / FR / IT: F1 del signo de interrogación (`?`) | 0,8392 | 0,8344 | 0,8361 |
| Más allá de 4 idiomas (ES/RU/PT/ZH/AR/TR/...): macro F1 puntuación principal | 0,7908 | 0,7672 | 0,5977 |
| Exactitud de palabra en truecasing (minúscula / Título / MAYÚSCULA) | 0,9781 | 0,9764 | N/A |
| F1 de palabras capitalizadas en truecasing | 0,8948 | 0,8845 | N/A |

Exportaciones ONNX:

| Artefacto | Tamano | Acuerdo de tokens vs PyTorch | Latencia CPU (128 tokens, 4 hilos) |
|---|---:|---:|---:|
| `onnx/model.onnx` (FP32) | 1230,8 MB | 100,00 % | 122,61 ms |
| `onnx/model_quantized.onnx` (INT8) | 641,1 MB | 100,00 % | 128,47 ms |

## Requisitos de hardware

- El repo ocupa 2,5 GB en total; los pesos en FP32 ocupan aproximadamente 1,2 GB y la versión ONNX INT8 pesa 641,1 MB.
- Inferencia en GPU: una RTX 4090, A100 o H100 ejecuta el modelo con margen amplio; el autor reporta 771,2 documentos por segundo en H100 (tanto los párrafos como la latencia se miden sobre lotes de documentos).
- Inferencia en CPU: 122,61 ms para 128 tokens con 4 hilos en FP32, y 128,47 ms en INT8, por lo que el modelo es viable en CPU sin GPU dedicada.
- Cabe sin problemas en GPU de consumo como RTX 3060 (12 GB), RTX 4070 o superiores.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, Transformers.js y Hugging Face Inference Endpoints.
- No se proporcionan datos de latencia por token individual ni de trhoughput en vLLM, llama.cpp u Ollama, ya que la arquitectura es encoder de clasificación de tokens y no de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto nativo | Puntuación (macro F1 principal) | Truecasing | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| mmbert-punctuation-truecase-base | 307,5 M | 8.192 tokens | 0,8208 (todos los idiomas) | Sí (0,9764 de exactitud de palabra) | Apache-2.0 | Hugging Face |
| mmbert-punctuation-truecase-small | 140,7 M | 8.192 tokens | 0,8316 (todos los idiomas) | Sí (0,9781) | Apache-2.0 | Hugging Face |
| oliverguhr XLM-R large (560 M) | 558,8 M | No disponible | 0,7125 (todos los idiomas) | No | No disponible en la información | Hugging Face |

La versión base prioriza rendimiento en los cuatro idiomas principales (EN/DE/FR/IT) mientras la versión small obtiene mejores métricas en el agregado multilingüe; la comparación con XLM-R large muestra una mejora de 0,10 puntos en macro F1 frente a un modelo de aproximadamente el doble de tamaño.

## Limitaciones y advertencias

- Los benchmarks provienen exclusivamente del autor y del conjunto de evaluación declarado, sin verificación independiente.
- El modelo se ha entrenado sobre datos con licencia Apache-2.0, pero no se especifican posibles sesgos de los datasets de origen (OpenAssistant/oasst2 y CohereLabs/aya_dataset).
- La restauración de puntuación es probabilística y puede producir alucinaciones estructurales, como insertar puntos o comas donde el texto original no los tenía.
- El contexto nativo es de 8.192 tokens, pero la función de ejemplo del autor trunca a 512 tokens (`max_length=512`), por lo que la ventana larga debe gestionarse explícitamente en el código de integración.
- Los idiomas con menor representación (uk, vi, id, sv, cs) tienen métricas agregadas inferiores (0,7672 en macro F1 para idiomas más allá de EN/DE/FR/IT en la versión base).
- La salida del modelo es a nivel de palabra con etiquetas compuestas; no conserva la puntuación original ni la capitalización previa, por lo que es un modelo de restauración y no de verificación.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el usuario debe verificar la licencia de los datasets consumidos si los redistribuye o reutiliza en entrenamiento derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-punctuation-truecase-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano (small): https://huggingface.co/ibrahima2222/mmbert-punctuation-truecase-small
- Código reproducible: https://github.com/ibusnowden/cookbook
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset de entrenamiento: https://huggingface.co/datasets/CohereLabs/aya_dataset
