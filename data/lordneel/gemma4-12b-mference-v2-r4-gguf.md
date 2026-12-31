# LordNeel/gemma4-12b-mference-v2-r4-GGUF

## Resumen
Mezzo 12B es un ajuste fino (fine-tune) del modelo multimodal Gemma 4 12B IT de Google, desarrollado por LordNeel para su uso en Mference, un asistente de escritorio orientado a macOS sobre Apple silicon. El modelo parte de los 11.907.350.576 parámetros del Gemma 4 12B IT y se distribuye en formato GGUF, lo que facilita su ejecución en equipos de consumo, en particular con chips de la serie M de Apple.

La especialización de este ajuste se centra en tareas de asistente generalista: respuestas conversacionales, búsqueda de información en archivos locales y ejecución de tareas que requieren herramientas (tool calling). El autor publica una batería de evaluaciones simuladas propias en las que Mezzo mejora al modelo base en preguntas dentro de la aplicación (+12,22 puntos), recados en línea (+10,56) y conversación (+7,41), con un ligero retroceso en GSM8K (-0,25).

Es relevante ahora porque combina una arquitectura multimodal (pipeline image-text-to-text) con un formato de pesos cuantizado listo para inferencia local en Apple silicon, un nicho con demanda creciente de asistentes privados y ejecutables sin nube. La licencia indicada es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, lo que conviene verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de Gemma 4 12B IT; detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (metadatos del Hub) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (enlace de licencia a los términos de Gemma 4 de Google) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Mezzo es un ajuste fino del modelo Gemma 4 12B IT de Google, con relación de modelo base declarada como "finetune". El pipeline del repositorio es image-text-to-text, lo que indica que el modelo base es multimodal (entrada de imagen y texto). Los metadatos no detallan la arquitectura interna (número de capas, tipo de atención, dimensión de embeddings), por lo que esa información figura como no disponible.

El autor indica que modificó los pesos y la plantilla de chat (chat template) respecto al modelo base. No se proporcionan datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, más allá de una nota cualitativa del autor según la cual Mezzo generó 1,62 veces más tokens de salida que Gemma en las pruebas de recados (errands), lo que sugiere un ajuste orientado a respuestas más elaboradas en tareas de asistente.

## Capacidades
- Generación de texto conversacional en modo chat, con plantilla de chat propia modificada por el autor.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento y tareas cotidianas, evaluado por el autor con conjuntos propios de "everyday tasks", "online errands" e "in-app questions".
- Soporte de tool calling / function calling, evaluado con BFCL v3 single-turn (84,13% en Mezzo frente a 79,93% de Gemma).
- Seguimiento de instrucciones estrictas, medido con IFEval strict (94,39%).
- Aritmética y problemas matemáticos, cubiertos por GSM8K (96,00% en Mezzo).
- Gestión de conversaciones multi-turno, evaluada con el conjunto "Conversation".
- Peticiones de privacidad y aclaración, evaluadas en "Privacy & clarification".
- Ejecución en Apple silicon mediante GGUF; compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso
- Asistente de escritorio local en macOS: el modelo está diseñado para Mference sobre Apple silicon y puede resolver preguntas dentro de la aplicación con un 91,11% de acierto en las pruebas del autor, superior al 78,89% del modelo base.
- Búsqueda y resumen de información en archivos locales: la evaluación de tareas cotidianas (90,10%) y de preguntas in-app sugiere capacidad para localizar datos en documentos y archivos del usuario sin salir del equipo.
- Automatización de recados en línea con herramientas: el soporte de function calling (BFCL v3, 84,13%) permite integrar el modelo en flujos que invocan APIs o acciones simuladas, donde obtuvo el +10,56 puntos frente al base.
- Generación de borradores de correo y respuestas: la mejora en conversación (88,66% frente a 81,25%) y en seguimiento de instrucciones (IFEval 94,39%) lo hacen adecuado para redactar respuestas en nombre del usuario.
- Asistentes con gestión de privacidad y aclaraciones: la puntuación de 93,33% en "Privacy & clarification" indica que puede pedir confirmación antes de acciones sensibles.
- Resolución de problemas matemáticos básicos en asistentes locales: GSM8K del 96,00% lo sitúa a la par del base para cálculos en flujos de asistencia.
- Inferencia privada sin nube: al distribuirse en GGUF y ejecutarse en Apple silicon, permite desplegar el asistente en el propio dispositivo del usuario, con los datos fuera de servidores externos.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card. Las cuatro primeras filas cubren 348 tareas simuladas, ejecutadas tres veces cada una; las pruebas se realizaron antes de la conversión a GGUF.

| Benchmark | Intentos | Gemma 4 | Mezzo |
|---|---:|---:|---:|
| In-app questions | 180 | 78,89% | 91,11% |
| Online errands | 360 | 79,44% | 90,00% |
| Everyday tasks | 414 | 87,92% | 90,10% |
| Privacy & clarification | 90 | 92,22% | 93,33% |
| Conversation | 432 | 81,25% | 88,66% |
| IFEval · strict | 1.623 | 93,90% | 94,39% |
| GSM8K | 400 | 96,25% | 96,00% |
| BFCL v3 · single-turn | 1.500 | 79,93% | 84,13% |

En conjunto, Mezzo supera 945 de 1.044 intentos simulados (90,52%) frente a 875 de Gemma (83,81%). Las mayores ganancias se dan en preguntas in-app (+12,22 puntos) y recados en línea (+10,56). El único retroceso es GSM8K (-0,25 puntos). También se señala que Mezzo consumió 1,62 veces más tokens de salida que Gemma en la prueba de recados. No hay resultados independientes publicados en la información disponible.

## Requisitos de hardware
- Repositorio de 7,5 GB en cuantizaciones GGUF; el tamaño exacto de cada archivo no está disponible.
- VRAM estimada: no disponible de forma explícita. Con cerca de 12.000 millones de parámetros, el orden de magnitud en GGUF cuantizado de 4 bits se sitúa en torno a 6-8 GB de memoria; con cuantizaciones de 8 bits o sin cuantizar sería mayor.
- Orientado a Apple silicon: el autor indica que Mezzo está pensado para Mference en Macs con chips de Apple; los modelos de chip concretos no se detallan.
- GPU NVIDIA/AMD: no se mencionan requisitos; el formato GGUF permite inferencia con llama.cpp y runtimes compatibles, pero no hay datos de soporte en tarjetas concretas.
- Opciones de despliegue: llama.cpp (compatible con GGUF), Ollama y runtimes basados en GGUF; el tag endpoints_compatible indica compatibilidad con endpoints estándar. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mezzo 12B (este modelo) | 11.907.350.576 | No disponible | 90,52% en intentos simulados Mference; BFCL v3 84,13% | Apache 2.0 (enlace a licencia Gemma 4) | GGUF en Hugging Face |
| Gemma 4 12B IT (modelo base) | No disponible en la información | No disponible | 83,81% en intentos simulados Mference; BFCL v3 79,93% | Términos de Gemma 4 de Google | Hugging Face (google/gemma-4-12B-it) |

No se dispone en la información proporcionada de datos de otros modelos comparables de 12B. Las diferencias entre Mezzo y el modelo base en el resto de benchmarks (IFEval, GSM8K) son pequeñas (del orden de ±0,5 puntos), por lo que la ventaja se concentra en las tareas configuradas por el autor para su aplicación.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el autor no documenta evaluación de sesgos.
- Riesgo de alucinación: no evaluado de forma explícita; las evaluaciones publicadas son de tarea propia y no miden factualidad general.
- Lenguas: no disponibles; el modelo base de Google suele ser multilingüe, pero el autor no especifica idiomas ni calidad por lengua.
- Contexto: la longitud de contexto no está documentada, lo que impide garantizar conversaciones largas o documentos extensos.
- Licencia: la model card declara Apache 2.0 pero el enlace apunta a https://ai.google.dev/gemma/docs/gemma_4_license, los términos de Gemma 4 de Google. Es un ajuste fino de Gemma 4 con "weights modificados" y "chat template modificada"; conviene revisar la compatibilidad de ambos marcos legales antes de uso comercial.
- Marcas: Gemma es una marca de Google LLC; Google no respalda Mference.
- Benchmarks propios: las evaluaciones publicadas son internas del autor, sobre tareas simuladas y no verificadas de forma independiente; en ellas Mezzo consumió 1,62 veces más tokens de salida en recados y perdió 0,25 puntos en GSM8K.
- Reputación del modelo: 412 descargas y 0 likes en el Hub, con creación y actualización en diciembre de 2026; limitada evidencia de uso comunitario.
- Compatibilidad: el modelo se distribuye en GGUF y está etiquetado para Apple silicon y endpoints compatibles; no se documenta soporte para GPUs dedicadas ni para servidores de alta concurrencia (vLLM/TGI).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LordNeel/gemma4-12b-mference-v2-r4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Sitio de Mference: https://mference.app/
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
