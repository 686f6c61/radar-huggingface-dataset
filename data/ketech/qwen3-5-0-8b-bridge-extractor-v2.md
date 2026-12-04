# Ketech/qwen3.5-0.8b-bridge-extractor-v2

## Resumen

Ketech/qwen3.5-0.8b-bridge-extractor-v2 es un ajuste fino especializado del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario Ketech. No se trata de un modelo de propósito general, sino de un extractor de entidades puente y subconsultas (bridge entity & subquery extractor) diseñado para pipelines de RAG (generación aumentada por recuperación) sobre Wikipedia con razonamiento de dos saltos (2-hop). El modelo recibe una consulta y debe identificar la entidad intermedia y la subconsulta necesarias para resolverla mediante dos recuperaciones encadenadas.

El modelo hereda la arquitectura multimodal del Qwen3.5-0.8B base, con 852.985.920 parámetros totales según los pesos en safetensors, y se distribuye bajo licencia cc-by-sa-4.0, condicionada por las licencias de los datasets de entrenamiento (JEMHopQA, auto-wiki-qa y fragmentos de Wikipedia en japonés, todos CC BY-SA 4.0). El pipeline declarado es image-text-to-text, aunque su función entrenada es la extracción estructurada de consultas para RAG.

Es relevante porque aborda un problema concreto y a menudo infravalorado en sistemas RAG: la descomposición de consultas multi-salto. Un modelo pequeño de menos de mil millones de parámetros puede desplegarse en hardware modesto y ejecutarse como componente especializado dentro de un pipeline mayor, en lugar de emplear un LLM grande para esta tarea. El entrenamiento se describe como "classifier-free", es decir, sin un clasificador auxiliar en el proceso de extracción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda de Qwen3.5-0.8B); pipeline image-text-to-text |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin GGUF) |
| Idiomas soportados | no disponible (los datasets de entrenamiento incluyen contenido en japonés) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revisión 2fc06364715b967f1860aea9cf38778875588b17), un transformer multimodal de aproximadamente 853 millones de parámetros. El ajuste fino se orienta a una tarea de extracción estructurada: dado un enunciado de consulta, el modelo debe producir la entidad puente y la subconsulta para un razonamiento de dos saltos sobre Wikipedia. La model card lo describe como "classifier-free", lo que sugiere que la extracción se realiza directamente mediante generación condicionada, sin un clasificador discriminativo separado.

El entrenamiento utiliza tres fuentes de datos, todas bajo CC BY-SA 4.0: JEMHopQA (filtrado y reformateado), cl-nagoya/auto-wiki-qa (preguntas-respuestas de dos saltos generadas con Qwen/Qwen3.5-0.8B y filtradas) y fragmentos de Wikipedia distribuida del dataset bumbuboon/llm-course-final-2026, derivado de Wikipedia en japonés. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Extracción de entidades puente y subconsultas para RAG de dos saltos sobre Wikipedia.
- Generación de texto y razonamiento de consultas en el dominio de descomposición de preguntas.
- Procesamiento image-text-to-text por herencia del modelo base (pipeline declarado), aunque el ajuste se centra en texto.
- Capacidades multilingües: no confirmadas; el entrenamiento incluye datos en japonés, pero no se declaran idiomas soportados.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no documentado; el modelo está pensado como componente de un pipeline, no como agente autónomo.
- Modo thinking: no disponible.

## Casos de uso

- RAG de dos saltos sobre Wikipedia: el modelo recibe la pregunta del usuario y devuelve la entidad intermedia y la subconsulta, que el pipeline usa para una primera recuperación y una segunda consulta encadenada.
- Descomposición de consultas en asistentes de preguntas y respuestas: integrado como paso previo a un recuperador vectorial, permite resolver preguntas que requieren encadenar dos hechos sin emplear un LLM grande.
- Enriquecimiento de pipelines de búsqueda empresarial: para consultas que exigen identificar una entidad puente (por ejemplo, autor de una obra o sede de una organización) antes de recuperar el dato final.
- Preprocesado de consultas en sistemas de atención al cliente con bases de conocimiento estructuradas en varios saltos.
- Componente de bajo coste en arquitecturas multi-modelo: al tener menos de mil millones de parámetros, puede ejecutarse en paralelo a un generador principal sin competir por recursos de GPU.
- Investigación en evaluación de RAG multi-salto: sirve como extractor reproducible y ligero para experimentos con JEMHopQA y auto-wiki-qa.
- Filtrado y generación de datos sintéticos de dos saltos: la model card indica que auto-wiki-qa se generó con Qwen3.5-0.8B, por lo que este ajuste puede emplearse en tareas similares de construcción de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 2-3 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB de pesos; en 4 bits, unos 0,5 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, con holgura, incluidas GPUs de gama media y algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: al no publicarse GGUF, las vías directas son transformers, vLLM o TGI con los pesos safetensors; llama.cpp y Ollama requerirían conversión previa a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ketech/qwen3.5-0.8b-bridge-extractor-v2 | 852.985.920 | no disponible | Extracción de entidades puente para RAG 2-hop | cc-by-sa-4.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Modelo multimodal generalista | Apache-2.0 | Hugging Face |
| cl-nagoya/auto-wiki-qa (dataset, no modelo) | no aplica | no aplica | Dataset de QA 2-hop | cc-by-sa-4.0 | Hugging Face |

No se dispone de información sobre otros modelos especializados comparables en la misma tarea y tamaño; los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (extracción de entidades puente y subconsultas); su rendimiento fuera de ese dominio no está documentado y probablemente sea limitado.
- Licencia cc-by-sa-4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir a los datasets de entrenamiento (JEMHopQA, auto-wiki-qa y Wikipedia japonesa).
- El entrenamiento se apoya en datos en japonés; el comportamiento en castellano u otros idiomas no está validado.
- Riesgo de alucinación en la extracción de entidades: al ser un modelo generativo, puede producir entidades o subconsultas inexistentes, lo que degrada el pipeline RAG si no se valida la salida.
- No se publican pesos cuantizados ni formato GGUF, lo que limita el despliegue en entornos sin soporte para safetensors.
- El modelo base Qwen3.5-0.8B es de licencia Apache-2.0, pero el ajuste cambia a cc-by-sa-4.0; conviene revisar las obligaciones de atribución antes de un uso en producción.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al ser un ajuste de nicho con 28 descargas, la validación comunitaria es prácticamente inexistente.
- La longitud de contexto no está especificada; para consultas largas o documentos extensos conviene verificar el límite real del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ketech/qwen3.5-0.8b-bridge-extractor-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset de chunks de Wikipedia: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
