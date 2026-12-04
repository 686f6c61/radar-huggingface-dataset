# Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen022

## Resumen

Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen022 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario Ch1c4g0 en el contexto del curso "LLM講座2 2026" del laboratorio Matsuo-Iwasawa de la Universidad de Tokio. El modelo está especializado en generación de respuestas para un sistema de RAG (retrieval-augmented generation) sobre Wikipedia en japonés: recibe una pregunta junto con siete fragmentos de documentación recuperados y devuelve un JSON con la respuesta y el identificador del fragmento que la respalda.

Se trata de un modelo pequeño, con 873.438.784 parámetros reales (aproximadamente 0,87 mil millones), lo que lo sitúa en la gama de modelos que pueden ejecutarse en hardware de consumo. La arquitectura subyacente es la del Qwen3.5 de 0,8B, un transformer con mecanismos de atención híbridos según la nomenclatura de sus módulos (in_proj_a, in_proj_b, in_proj_qkv, in_proj_z), aunque la model card no detalla la arquitectura interna.

El interés de este modelo es acotado pero concreto: demuestra un flujo completo de ajuste fino con LoRA sobre un modelo base pequeño, entrenado íntegramente en Google Colab sin APIs externas, y orientado a una tarea muy específica de question answering con citación de fuentes. Es relevante como ejemplo reproducible de especialización de modelos pequeños para RAG en japonés, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; módulos de atención con in_proj_a, in_proj_b, in_proj_qkv, in_proj_z) |
| Parámetros totales | 873.438.784 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene safetensors en precisión original) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`) y se obtiene mediante un ajuste fino con LoRA de r=16, alpha=32 y dropout=0,05 aplicado a las capas lineales del modelo de lenguaje (down_proj, gate_proj, in_proj_a, in_proj_b, in_proj_qkv, in_proj_z, k_proj, o_proj, out_proj, q_proj, up_proj, v_proj) durante 2 épocas. Tras el entrenamiento, el delta de LoRA se fusiona en los pesos originales, de modo que la estructura, config, tokenizador, chat template y nombres/formas/tipos de los pesos coinciden con el modelo base.

El entrenamiento es incremental sobre una versión anterior del mismo autor (gen015, revisión `35bcd33645e322ca450d2dd7ecd95557737527dc`), con una tasa de aprendizaje de 5e-05. La tarea de entrenamiento consiste en recibir una pregunta y siete documentos recuperados y producir un JSON con la clave `answer` y `chunk_id` que identifica el fragmento de respaldo. Los datos provienen de JEMHopQA (train, ver1.2), JSQuAD (train, v1.3, 1.000 preguntas muestreadas), auto-wiki-qa (revisión `672dd0d496352282b4064e944a16e00315b796a8`, con 1.710 preguntas multi-salto construidas por reglas de sustitución de cadenas) y fragmentos de Wikipedia japonesa del dataset del concurso `bumbuboon/llm-course-final-2026`. En esta iteración concreta se usaron 700 ejemplos muestreados de gen015 (con 5 documentos) más preguntas nuevas recuperadas con 7 documentos. Todo el proceso se ejecutó en Google Colab, sin APIs externas ni otros LLM.

## Capacidades

- Generación de respuestas extractivas y abstractivas a partir de contexto recuperado (RAG) en japonés.
- Salida estructurada en JSON con dos campos: `answer` (texto de la respuesta) y `chunk_id` (índice del fragmento que la respalda).
- Razonamiento multi-salto limitado: parte del entrenamiento incluye preguntas que requieren encadenar dos artículos de Wikipedia.
- Citación de fuentes: el modelo aprende a señalar el fragmento concreto del contexto que fundamenta la respuesta.
- Manejo de hasta siete documentos de contexto por consulta.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe: únicamente japonés según la model card.

## Casos de uso

- Respuesta a preguntas sobre Wikipedia en japonés con trazabilidad: el modelo devuelve el `chunk_id` del fragmento que respalda la respuesta, lo que permite auditar la fuente y mostrar citas al usuario final en un buscador o asistente documental.
- Evaluación de pipelines RAG: al estar entrenado específicamente para la tarea del concurso, sirve como referencia para medir la calidad de recuperación y generación en un sistema con siete documentos de contexto.
- Prototipado de asistentes documentales en japonés: su tamaño (0,87B) permite desplegarlo en una GPU de consumo para demos y pruebas de concepto sin infraestructura dedicada.
- Generación de respuestas con formato JSON estricto: útil en pipelines donde la salida debe parsearse programáticamente (por ejemplo, para alimentar un sistema de citas o un verificador de hechos).
- Investigación educativa sobre fine-tuning: reproducible en Google Colab, sirve como ejemplo de ajuste LoRA con fusión de pesos y de construcción de datasets sintéticos multi-salto.
- Filtrado y verificación de respuestas: el par `answer`/`chunk_id` puede usarse para descartar respuestas sin respaldo documental en un sistema de control de calidad.
- Experimentos de destilación o comparación de modelos pequeños: como baseline especializado frente a modelos generales del mismo tamaño en tareas de QA japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7-2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB para pesos; en 4 bits, unos 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4). Para mayor throughput, A10, L4 o A100.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida mediante llama.cpp.
- Opciones de despliegue: transformers (con PyTorch), vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen022 | 873 M | no disponible | QA con RAG en japonés, salida JSON con cita | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen015 | ~0,8 B | no disponible | QA con RAG en japonés (iteración previa) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para japonés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Es un ajuste fino muy específico para una tarea concreta (pregunta + siete documentos → JSON con respuesta y chunk_id); fuera de ese formato de entrada y salida su comportamiento no está garantizado.
- Riesgo de alucinación: aunque el entrenamiento busca citar el fragmento de respaldo, el modelo puede generar respuestas no sustentadas por el contexto o asignar un `chunk_id` incorrecto.
- La salida es JSON con un esquema fijo; no se ha validado su robustez ante entradas malformadas o contextos vacíos.
- El modelo se entrenó en Google Colab con 1.280 ejemplos (más los adicionales de esta iteración), un volumen reducido que limita la generalización.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento derivados de JEMHopQA, JSQuAD y auto-wiki-qa están bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir-al-igual sobre obras derivadas; conviene revisar la compatibilidad antes de un uso comercial.
- El modelo base Qwen3.5-0.8B tiene su propia licencia Apache 2.0, pero el autor no documenta evaluaciones de robustez ni de sesgo del modelo fusionado.
- No se distribuyen pesos cuantizados (GGUF, AWQ, GPTQ); habría que generarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen022
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Iteración previa (gen015): https://huggingface.co/Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen015
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset del concurso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Wikipedia en japonés: https://ja.wikipedia.org/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
