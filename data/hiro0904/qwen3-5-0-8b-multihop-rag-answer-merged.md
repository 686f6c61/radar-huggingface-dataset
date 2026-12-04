# hiro0904/qwen3.5-0.8b-multihop-rag-answer-merged

## Resumen

qwen3.5-0.8b-multihop-rag-answer-merged es un modelo de lenguaje de 852.985.920 parametros derivado de Qwen/Qwen3.5-0.8B mediante fine-tuning con LoRA SFT y posterior fusion de pesos (model merging). Lo desarrolla el usuario hiro0904 en el contexto del curso LLM講座2 2026, cuyo proyecto final consistia en construir un sistema RAG (retrieval-augmented generation) sobre Wikipedia en japones. El modelo ocupa el ultimo eslabon de una pipeline de cuatro modelos encadenados que descompone preguntas multi-hop en subpreguntas, recupera fragmentos y genera la respuesta final.

Su funcion es muy concreta: recibe la pregunta original y cinco fragmentos recuperados y produce un JSON con la respuesta y el identificador del fragmento de procedencia. No es un modelo de proposito general, sino un componente especializado de un sistema mayor. La arquitectura es identica a la del modelo base Qwen3.5-0.8B (clase Qwen3_5ForConditionalGeneration, multimodal image-text-to-text), y solo cambian los valores de los parametros; en esta pipeline se usa exclusivamente para inferencia de texto.

Es relevante como ejemplo de modelo pequeno (sub-1000M) altamente especializado y de como el merging de multiples adaptadores LoRA entrenados con distintas semillas y variantes de datos puede consolidarse en un unico checkpoint desplegable sin necesidad de cargar adaptadores en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (clase Qwen3_5ForConditionalGeneration, image-text-to-text); identica al modelo base |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de despliegue recomendada (max_model_len=8192) |
| Tipos de cuantizacion | pesos almacenados en float32; la model card recomienda cargar con dtype float16; no se documentan otras cuantizaciones |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de la familia Qwen3.5 con capacidad image-text-to-text, aunque en esta pipeline se emplea solo para generacion de texto. Sobre ese punto de partida se aplico un SFT con LoRA para la tarea de generacion de respuesta final a partir de la pregunta original y cinco fragmentos recuperados, con salida en JSON estructurado con los campos "answer" y "chunk_id".

El checkpoint final no es un unico adaptador, sino una media ponderada (model merging) de ocho modelos de respuesta. Cada uno de ellos fue fine-tuneado desde el mismo punto de partida (Qwen3.5-0.8B entrenado previamente sobre JSQuAD) con LoRA SFT sobre datos de generacion de respuestas construidos a partir de JEMHopQA y de los fragmentos de Wikipedia distribuidos para la competicion, usando dos variantes de datos y distintas semillas aleatorias. Los pesos se guardan en float32 y se recomienda cargarlos en float16. El prompt exacto esta definido en el notebook de envio de la competicion (answer_prompt) y no se reproduce en la model card.

## Capacidades

- Generacion de respuestas cortas y extractivas a partir de contexto recuperado (answer span).
- Salida estructurada en JSON con los campos "answer" y "chunk_id".
- Razonamiento multi-hop acotado: el modelo recibe la pregunta original aunque la respuesta dependa de informacion encadenada recuperada en pasos previos de la pipeline.
- Procesamiento de contexto de hasta 8192 tokens, suficiente para la pregunta mas cinco fragmentos.
- Capacidad multimodal heredada del modelo base (image-text-to-text), no utilizada en esta pipeline.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible (la descomposicion la realizan otros modelos de la pipeline).
- Capacidades multilingues: limitadas al japones.

## Casos de uso

- Generacion de respuesta final en sistemas RAG multi-hop sobre Wikipedia en japones: el modelo recibe la pregunta original y cinco fragmentos y devuelve la respuesta junto con el chunk_id de procedencia, lo que permite citar la fuente.
- Componente de respuesta en pipelines de cuatro etapas: encaja como ultimo eslabon tras los modelos de descomposicion de subpreguntas y de respuesta puente, con una interfaz JSON bien definida que facilita la orquestacion.
- Sistemas de preguntas y respuestas con trazabilidad de fuentes: al devolver el identificador del fragmento, permite auditar de donde sale cada respuesta en entornos donde la atribucion es requisito.
- Prototipado de asistentes documentales en japones sobre corpus cerrados: su tamano reducido permite desplegarlo en una sola GPU y iterar rapidamente sobre el prompt y el formato de salida.
- Evaluacion y docencia de arquitecturas RAG: sirve como ejemplo reproducible de merging de adaptadores y de especializacion de modelos pequenos para una tarea concreta.
- Extraccion de respuestas con formato fijo en procesos automatizados: la salida JSON compacta simplifica el parseo en backends de validacion o en pipelines de CI que comprueban el esquema.
- Filtrado y seleccion de evidencia: el chunk_id devuelto puede usarse para descartar recuperaciones irrelevantes y realimentar el recuperador en una segunda pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: en torno a 1,7 GB solo para pesos (852.985.920 parametros x 2 bytes), mas overhead de activaciones y cache KV; con contexto de 8192 tokens el consumo real puede situarse en el rango de 3 a 6 GB segun implementacion.
- Carga en float32 (formato de almacenamiento): aproximadamente 3,4 GB de pesos, coherente con el tamano del repositorio.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en datacenter, A100 o H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: vLLM (recomendado en la model card con dtype float16 y max_model_len 8192), transformers con AutoModelForImageTextToText y AutoTokenizer; llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen3.5-0.8b-multihop-rag-answer-merged | 852.985.920 | 8192 | ja | apache-2.0 | Respuesta final en RAG multi-hop, salida JSON |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | no disponible | apache-2.0 | Modelo generalista image-text-to-text |
| Modelos de la misma pipeline (A, B, C) | no disponible | no disponible | ja | no disponible | Subpreguntas y respuesta puente |

La comparacion con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base, del que este checkpoint hereda arquitectura y licencia pero del que no se detallan especificaciones adicionales.

## Limitaciones y advertencias

- Modelo especializado: la propia model card advierte que no esta pensado para uso generalista; solo genera respuestas cortas o JSON compacto para esta pipeline.
- Dependencia del prompt: el formato exacto (answer_prompt) vive en el notebook de la competicion y no se documenta en la model card, por lo que reproducir el comportamiento requiere localizarlo.
- Idioma: entrenado y evaluado unicamente en japones; el rendimiento en castellano u otros idiomas no esta caracterizado.
- Riesgo de alucinacion: al ser un modelo de 0.8B que debe ceñirse a cinco fragmentos, puede generar respuestas no sustentadas o chunk_id incorrectos si la recuperacion falla.
- Contexto limitado a 8192 tokens: preguntas o fragmentos mas largos requieren truncado.
- Licencia y datos: los pesos son apache-2.0, pero los datasets de entrenamiento (JSQuAD, JEMHopQA y el conjunto de fragmentos de Wikipedia) estan bajo CC BY-SA 4.0, con obligaciones de atribucion y share-alike que el usuario debe respetar.
- Madurez: 7 descargas y 0 likes en el momento de la consulta; sin validacion externa ni benchmarks publicados.
- Formato de pesos en float32: cargar sin convertir a float16 duplica el uso de memoria y puede degradar el throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hiro0904/qwen3.5-0.8b-multihop-rag-answer-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE, Yahoo Japan): https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JEMHopQA: https://github.com/aiishii/JEMHopQA
