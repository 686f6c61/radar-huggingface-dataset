# hiro0904/qwen3.5-0.8b-multihop-rag-bridge-reader

## Resumen

El modelo `hiro0904/qwen3.5-0.8b-multihop-rag-bridge-reader` es un ajuste fino de tipo LoRA SFT (posteriormente fusionado en los pesos) sobre el modelo base Qwen3.5-0.8B de Alibaba. Lo desarrolla el usuario hiro0904 en el contexto del curso "LLM講座2 2026 最終課題", centrado en la construcción de un sistema RAG sobre Wikipedia en japonés. No es un modelo de propósito general: es un componente especializado dentro de un pipeline de cuatro modelos para responder preguntas multi-hop (multi-salto).

Su función concreta es actuar como "bridge reader": recibe la primera subpregunta descompuesta de una consulta multi-hop junto con los siete fragmentos (chunks) recuperados del índice, y devuelve en formato JSON la respuesta a esa primera subpregunta y el identificador del chunk que la sustenta. De este modo se identifica la entidad puente que permite formular la segunda subpregunta y continuar la cadena de recuperación.

Con 852.985.920 parámetros reales (según los pesos en safetensors) y una arquitectura idéntica a Qwen3.5-0.8B, el modelo es extremadamente ligero y está pensado para ejecutarse como una etapa intermedia de bajo coste dentro de un sistema mayor. Su relevancia radica en mostrar cómo modelos muy pequeños pueden especializarse mediante SFT para tareas estructuradas de extracción dentro de pipelines RAG complejos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `max_model_len=8192` |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-generation |
| Libreria | transformers |
| Tamano del repo | 1,7 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tipo de ajuste | LoRA SFT fusionado en los pesos (modelo completo, sin adaptador) |

## Arquitectura y entrenamiento

La arquitectura es idéntica a la del modelo base Qwen3.5-0.8B: un transformer decoder-only de la familia Qwen3.5. El autor indica explícitamente que "solo cambiaron los valores de los parámetros" respecto al base, por lo que no hay modificaciones estructurales. Aunque la clase guardada es `Qwen3_5ForConditionalGeneration` (etiquetada como image-text-to-text en Hugging Face), este pipeline la emplea únicamente para inferencia de texto.

El entrenamiento consistió en un SFT con LoRA en dos etapas. La primera se realizó sobre datos de QA extractivo construidos a partir de JSQuAD (JGLUE, Yahoo Japan). La segunda se centró en datos de extracción de respuestas de primer salto, construidos a partir de JEMHopQA y de los chunks de Wikipedia distribuidos para la competición, con descomposición de preguntas y reformateo mediante reglas deterministas. Los adaptadores LoRA se fusionaron posteriormente en los pesos, de modo que el artefacto publicado es un modelo completo que no requiere cargar ningún adaptador. No se documentan detalles sobre número de tokens de entrenamiento, mezcla exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Extracción de respuestas a subpreguntas de primer salto a partir de un conjunto de siete chunks recuperados.
- Generación de salida estructurada en JSON con los campos `answer` y `chunk_id`.
- Selección de la entidad puente necesaria para encadenar la siguiente subpregunta en un pipeline multi-hop.
- Comprensión lectora extractiva en japonés (QA sobre pasajes de Wikipedia).
- Formato conversacional (pipeline `text-generation`, tag `conversational`).
- No soporta tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento extendido de forma documentada.
- Capacidad multilingüe limitada al japonés según la model card.
- Incluye un constructor de prompt (`prompt.py` con `make_prompt` y `output_schema`) para reproducir el formato exacto de entrada.

## Casos de uso

- Etapa de bridge reading en un pipeline RAG multi-hop: el modelo recibe la primera subpregunta y los siete chunks recuperados, y devuelve la entidad puente y el chunk de soporte para formular la segunda subpregunta. Es su uso principal y para el que fue entrenado.
- Sistemas de pregunta-respuesta sobre Wikipedia en japonés: integrado como primer eslabón de un pipeline de cuatro modelos, permite resolver consultas que requieren encadenar dos saltos de conocimiento.
- Extracción estructurada de evidencia: al devolver JSON con `chunk_id`, facilita la trazabilidad y la citación de fuentes en aplicaciones de QA documental.
- Prototipado de pipelines RAG educativos o de investigación: su tamaño reducido (0,85 B parámetros) permite iterar rápidamente sobre la lógica de descomposición de preguntas sin coste elevado de cómputo.
- Filtrado y atribución de chunks: puede emplearse para seleccionar, entre varios fragmentos recuperados, cuál contiene la respuesta a una subpregunta concreta.
- Evaluación de sistemas de recuperación: al devolver el `chunk_id` que sustenta la respuesta, sirve como señal para medir la calidad del retrieval en experimentos controlados.
- Despliegue en entornos con recursos limitados: al ser un modelo de menos de mil millones de parámetros, puede ejecutarse en GPUs de consumo para tareas de extracción acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,7 GB solo para los pesos, más overhead de activaciones y KV cache (el repo ocupa 1,7 GB).
- Cabe holgadamente en GPUs de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, así como en GPUs de datacenter (A100, H100) sin problema.
- Despliegue documentado con vLLM (`LLM(model=..., dtype="float16", max_model_len=8192)`).
- Compatible con transformers mediante `AutoModelForImageTextToText` y `AutoTokenizer`.
- No se documentan opciones con llama.cpp, Ollama ni TGI, ni datos de latencia o throughput.
- Etiquetado como `endpoints_compatible`, lo que sugiere compatibilidad con endpoints de inferencia gestionados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| hiro0904/qwen3.5-0.8b-multihop-rag-bridge-reader | 0,85 B | no disponible (ejemplo a 8192) | Apache-2.0 | Bridge reader especializado en RAG multi-hop japonés |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache-2.0 | Modelo generalista multilingüe |
| Otros modelos de extracción QA de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, licencia y enfoque de especialización.

## Limitaciones y advertencias

- Modelo especializado: el autor advierte explícitamente que está diseñado para este pipeline concreto y para producir respuestas cortas o JSON compacto; no es apto para uso generalista.
- Idiomas: solo se declara soporte de japonés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación: al ser un modelo de extracción, puede generar respuestas o `chunk_id` no sustentados en los fragmentos proporcionados; conviene validar la salida contra los chunks de entrada.
- Sesgos: no se documentan análisis de sesgo; al entrenarse con Wikipedia en japonés y datasets de JGLUE/JEMHopQA, puede heredar los sesgos de esas fuentes.
- Licencia: los pesos son Apache-2.0, pero los datasets de entrenamiento (JSQuAD, JEMHopQA y los chunks de Wikipedia) están bajo CC BY-SA 4.0, con obligaciones de atribución y share-alike que el usuario debe respetar.
- Dependencia del prompt: el formato de entrada debe reproducirse con `prompt.py`; desviarse del formato esperado puede degradar la calidad de la salida.
- Longitud de contexto: no se especifica en la model card; el ejemplo de vLLM fija `max_model_len=8192`, pero no se confirma que sea el máximo entrenado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/hiro0904/qwen3.5-0.8b-multihop-rag-bridge-reader
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE, Yahoo Japan): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
