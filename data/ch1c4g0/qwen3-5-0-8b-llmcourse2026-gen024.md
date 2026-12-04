# Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen024

## Resumen

Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen024 es un modelo de generacion de respuestas para sistemas RAG (retrieval-augmented generation) sobre Wikipedia en japones, desarrollado por el usuario Ch1c4g0 como entrega final del curso "LLM講座2 2026" del laboratorio Matsuo-Iwasawa de la Universidad de Tokio. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-0.8B mediante LoRA, orientado especificamente a la tarea de responder preguntas a partir de un conjunto de documentos recuperados.

El modelo no introduce arquitectura nueva: parte de Qwen3.5-0.8B (aproximadamente 873 millones de parametros) y aplica un ajuste supervisado sobre datos de QA en japones. La particularidad de esta version concreta es que sus pesos resultan de la media aritmetica de dos fine-tunings previos del mismo autor (gen022 y gen023), ambos derivados del mismo modelo base, sin entrenamiento adicional posterior a la fusion.

Su relevancia es acotada pero clara: demuestra un flujo completo de ajuste de un modelo pequeno para una tarea estructurada (salida JSON con respuesta y referencia al fragmento fuente) ejecutado integramente en Google Colab, sin APIs externas ni modelos auxiliares. Es util como referencia para pipelines RAG de bajo coste en japones y como ejemplo de model merging sencillo por media de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), fine-tuning LoRA integrado |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Tamano del repositorio | 1,8 GB |
| Tarea (pipeline) | question-answering |
| Entrada | pregunta + hasta 7 documentos recuperados |
| Salida | JSON con campos `answer` y `chunk_id` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B original: un transformer decoder-only de aproximadamente 873 millones de parametros. El autor no modifica la estructura, el config, el tokenizador, la plantilla de chat ni los nombres, formas o tipos de los pesos; unicamente cambian los valores de 186 tensores correspondientes a capas lineales donde se reescribieron los deltas de LoRA.

El entrenamiento se realizo en dos ramas independientes. La primera (gen022) parte de un fine-tuning previo (gen015) y aplica LoRA durante 2 epocas con tasa de aprendizaje 5e-05 sobre 1.280 ejemplos. La segunda (gen023) parte directamente del modelo base y aplica LoRA durante 3 epocas con tasa de aprendizaje 1e-04 sobre 2.372 ejemplos. La version gen024 promedia ambos conjuntos de pesos al 50% en float32 y los devuelve a su tipo original, sin reentrenamiento posterior.

Los datos de entrenamiento combinan JEMHopQA (train v1.2), 1.000 preguntas muestreadas de JSQuAD (JGLUE v1.3) y 1.710 preguntas construidas a partir de auto-wiki-qa, todas ellas reformateadas para incluir documentos recuperados y producir la salida JSON con referencia al fragmento. Los fragmentos de Wikipedia en japones provienen del dataset del curso (bumbuboon/llm-course-final-2026). Todo el proceso se ejecuto en Google Colab sin APIs externas ni otros LLM.

## Capacidades

- Generacion de respuestas extractivas y abstractivas en japones a partir de documentos proporcionados en el contexto.
- Salida estructurada en JSON con dos campos: la respuesta y el identificador del fragmento que la sustenta.
- Manejo de multiples documentos de entrada (hasta 7 fragmentos recuperados) y seleccion del fragmento relevante.
- Razonamiento multi-salto limitado: parte del entrenamiento incluye preguntas que requieren encadenar dos articulos de Wikipedia.
- Tarea de question answering sobre contexto recuperado (RAG), no generacion libre ni conversacion abierta.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al japones segun la model card.

## Casos de uso

- Pipeline RAG sobre Wikipedia en japones: el modelo recibe la pregunta del usuario y los fragmentos recuperados por un retriever y devuelve la respuesta junto con el `chunk_id` de la fuente, lo que permite citar la evidencia y auditar respuestas.
- Sistemas de pregunta-respuesta con trazabilidad: al emitir el identificador del fragmento de soporte, encaja en aplicaciones donde se exige mostrar la fuente de cada afirmacion, como asistentes documentales internos.
- Prototipado educativo de RAG: sirve como referencia completa (datos, entrenamiento, evaluacion) para cursos y talleres sobre ajuste fino de modelos pequenos.
- Extraccion de respuestas en bases de conocimiento: dado un corpus de articulos y una bateria de preguntas, el modelo puede generar pares pregunta-respuesta-fuente de forma automatizada.
- Evaluacion de retrievers: al fijar el generador, permite medir el impacto de distintas estrategias de recuperacion sobre la calidad final de la respuesta.
- Despliegue de bajo coste en entornos con recursos limitados: con menos de mil millones de parametros, puede ejecutarse en una unica GPU de consumo o incluso en CPU con cuantizacion, para volumenes moderados de consultas.
- Generacion de datasets de QA anotados con fuente: util para construir corpus de entrenamiento o evaluacion en japones a partir de Wikipedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 0,5 GB de pesos.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4070 y superiores; tambien en GPUs integradas con suficiente memoria compartida para cuantizaciones agresivas.
- GPU de datacenter: A100, H100 y L4 sobredimensionadas para este tamano; utiles solo por agregacion de muchas instancias.
- Opciones de despliegue: transformers (referencia), vLLM y TGI para servicio con concurrencia, llama.cpp y Ollama para CPU o GPU de consumo (requiere conversion a GGUF, no publicada por el autor).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen024 | 873 M | no disponible | QA extractiva RAG en japones, salida JSON | Apache 2.0 | Hugging Face (32 descargas) |
| Qwen/Qwen3.5-0.8B | ~873 M | no disponible | Modelo base generalista multilingue | Apache 2.0 | Hugging Face |
| Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen022 | ~873 M | no disponible | Fine-tuning LoRA para la misma tarea | Apache 2.0 | Hugging Face |
| Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen023 | ~873 M | no disponible | Fine-tuning LoRA para la misma tarea | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de QA sobre documentos recuperados en japones su rendimiento puede degradarse de forma notable.
- Idioma restringido al japones; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion: aunque el entrenamiento filtra preguntas sin evidencia en los documentos, el modelo puede generar respuestas no sustentadas o asignar un `chunk_id` incorrecto.
- La ventana de contexto no esta documentada, lo que dificulta planificar el numero y tamano de fragmentos en produccion.
- El proceso de fusion por media de pesos no incluye evaluacion publicada; no hay evidencia cuantitativa de que supere a los modelos gen022 o gen023 por separado.
- Sesgos potenciales heredados del modelo base y de los corpus de Wikipedia en japones, sin analisis de sesgo documentado.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento derivan de fuentes con licencia CC BY-SA 4.0 (JEMHopQA, JSQuAD, auto-wiki-qa, Wikipedia), lo que puede imponer obligaciones de atribucion y compartir-igual sobre obras derivadas de esos contenidos.
- Modelo de curso con 32 descargas y sin mantenimiento declarado; no debe tratarse como un componente con garantias de soporte.
- No se han publicado cuantizaciones oficiales; la conversion a GGUF correria a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen024
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo antecesor gen022: https://huggingface.co/Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen022
- Modelo antecesor gen023: https://huggingface.co/Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen023
- Modelo antecesor gen015: https://huggingface.co/Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen015
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset del curso (chunks de Wikipedia en japones): https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Wikipedia en japones: https://ja.wikipedia.org/
