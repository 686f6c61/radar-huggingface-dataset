# nakotsuko13/qwen35-0.8b-rag-sft

## Resumen

Qwen3.5-0.8B RAG SFT es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario nakotsuko13 en el contexto de un curso de LLM (LLM講座2 2026, trabajo final). El modelo está especializado en tareas de question answering extractivo sobre recuperación aumentada (RAG) con Wikipedia en japonés: recibe un conjunto de fragmentos de contexto recuperados y debe devolver la respuesta junto con el identificador del fragmento que la contiene, en formato JSON con las claves "answer" y "chunk_id".

La relevancia del modelo es acotada y muy específica: no es un modelo de propósito general, sino un artefacto docente que demuestra un pipeline completo de RAG extractivo en japonés, desde la recuperación BM25 hasta la generación estructurada de la respuesta. Con 873 millones de parámetros (aproximadamente 0,8B) y licencia Apache 2.0, es un modelo pequeño y ligero pensado para entornos con recursos limitados y para servir de base a experimentos de ajuste supervisado (SFT).

La arquitectura es idéntica a la del modelo base Qwen3.5-0.8B (solo se actualizan los pesos), y los datos de entrenamiento provienen de conjuntos de datos japoneses de control de calidad (JSQuAD/JGLUE, NIILC QA, JEMHopQA y auto-wiki-qa), todos bajo licencia CC BY-SA 4.0. El modelo no ha publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (idéntica al modelo base Qwen3.5-0.8B; solo se actualizan pesos) |
| Parametros totales | 873.438.784 (~0,87B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | Japonés (ja) según la model card; resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Qwen3.5-0.8B original; el ajuste fino solo modifica los valores de los pesos, sin cambios estructurales. Se trata por tanto de un transformer decoder-only de aproximadamente 873 millones de parámetros, con soporte multimodal declarado en las etiquetas del repositorio (image-text-to-text), aunque la model card no detalla el uso de la modalidad visual en el ajuste.

El entrenamiento es un SFT (supervised fine-tuning) sobre tareas de question answering extractivo en japonés. Para cada pregunta se construye el contexto a partir de dos fuentes: los fragmentos recuperados mecánicamente mediante BM25 desde el conjunto de fragmentos distribuido (derivado de Wikipedia en japonés) y el fragmento que contiene la cadena de respuesta correcta. El modelo se entrena para emitir, con el mismo formato de prompt que en inferencia, un objeto JSON con las claves "answer" y "chunk_id". Los conjuntos de datos empleados son JSQuAD/JGLUE, NIILC QA, JEMHopQA y cl-nagoya/auto-wiki-qa, todos bajo CC BY-SA 4.0, y el autor indica que no hubo manipulación manual de los datos, solo filtrado mecánico por coincidencia de cadenas. No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Question answering extractivo en japonés sobre contextos recuperados: devuelve la respuesta y el identificador del fragmento que la contiene en formato JSON con las claves "answer" y "chunk_id".
- Integración en pipelines RAG: el prompt de entrenamiento reproduce el formato de inferencia con contexto recuperado por BM25.
- Generación estructurada: salida JSON restringida a las dos claves mencionadas.
- Capacidad multimodal declarada en las etiquetas del repositorio (image-text-to-text), aunque no se detalla su uso ni su calidad.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está especializado en una tarea extractiva de un solo paso.
- Capacidades multilingües: limitadas al japonés según la model card; el resto no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Question answering extractivo sobre Wikipedia en japonés: dado un conjunto de fragmentos recuperados por BM25, el modelo devuelve la respuesta y el identificador del fragmento, lo que permite construir sistemas de búsqueda con cita de fuente verificable.
- Demostración docente de pipelines RAG: sirve como pieza generativa de un sistema completo de recuperación y respuesta en japonés, con formato de salida controlado y trazabilidad del fragmento citado.
- Prototipado de asistentes documentales en japonés: en entornos con recursos limitados, el tamaño de 0,87B permite desplegar el modelo en CPU o GPU de consumo para pruebas de concepto de RAG sobre corpus propios.
- Evaluación de recuperadores: al devolver el "chunk_id", el modelo permite medir de forma automática la calidad del recuperador (si el fragmento citado coincide con el que contiene la respuesta) además de la calidad de la respuesta.
- Extracción de respuestas con cita en bases de conocimiento internas: adaptando el corpus de fragmentos, el modelo puede entrenarse o usarse para localizar respuestas en documentación corporativa japonesa con referencia al fragmento de origen.
- Filtrado y anotación de conjuntos de datos QA: el modelo puede usarse para preanotar pares pregunta-respuesta-fragmento en japonés, que luego se revisan manualmente.
- Base para nuevos ajustes finos: al ser un modelo pequeño con licencia Apache 2.0, es adecuado como punto de partida para SFT en otras tareas extractivas o de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de aproximadamente 3,3 GB de repositorio y 873M de parámetros, la inferencia en fp16 requiere alrededor de 1,8-2 GB de VRAM; en fp32, en torno a 3,5-4 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; tarjetas de consumo como RTX 3060, RTX 4060 o RTX 4090 son suficientes. Para despliegue en servidor, A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de GPU de consumo modernas con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (librería declarada en el repositorio); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-0.8b-rag-sft | ~0,87B | no disponible | QA extractivo RAG en japonés | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Propósito general | no disponible en esta ficha | Hugging Face |
| Otros ajustes RAG en japonés de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada; la comparación se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Modelo especializado: está entrenado exclusivamente para QA extractivo en japonés con formato JSON de dos claves; su comportamiento fuera de ese formato o tarea no está garantizado.
- Riesgo de alucinación: aunque la tarea es extractiva, el modelo puede generar respuestas no presentes en el contexto o citar un "chunk_id" incorrecto; se recomienda validar la respuesta contra el fragmento citado.
- Idiomas: la model card solo declara japonés; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto: no disponible; no se debe asumir una ventana mayor que la del modelo base sin verificación.
- Licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartición derivada sobre el modelo ajustado; conviene revisar la compatibilidad antes de un uso comercial.
- Procedencia: es un modelo de curso (trabajo final), con 55 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa ni de benchmarks publicados.
- Datos de entrenamiento filtrados mecánicamente por coincidencia de cadenas, sin revisión humana, lo que puede introducir ruido en las etiquetas.
- Capacidad multimodal declarada en las etiquetas pero no documentada en la model card; no debe asumirse su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/nakotsuko13/qwen35-0.8b-rag-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
