# flintglass/PrismPydantic-9B-GGUF

## Resumen

PrismPydantic-9B-GGUF es la versión cuantizada en formato GGUF del modelo flintglass/PrismPydantic-9B, un modelo de lenguaje de 9B parámetros (8.953.803.264 pesos según los metadatos del Hub) especializado en la generación de código Python con validación mediante Pydantic v2. Lo desarrolla el usuario flintglass y está publicado bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo está entrenado específicamente para producir código Python que cumpla con esquemas Pydantic v2, un problema recurrente en pipelines de datos, APIs y agentes que necesitan salidas estructuradas y validadas. Según la model card, alcanza un 83,60 % de Pass@1 en la métrica "All-12 Pydantic v2 Exec" sobre el corpus flintglass/PrismPydantic-Hard-Corpus, lo que supone +61 puntos respecto al modelo base, y un 99,80 % en la variante "v2 Clean".

La relevancia de esta versión GGUF radica en que permite ejecutar el modelo en local con llama.cpp u Ollama, con cuantizaciones Q4_K_M (5,29 GB), Q5_K_M (6,05 GB) y Q8_0 (8,87 GB), facilitando su despliegue en equipos de desarrollo sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 9B; no se detalla en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors presumiblemente, no confirmado |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base flintglass/PrismPydantic-9B (tipo de transformer, atención, número de capas, etc.). Se trata de un modelo de 9B parámetros afinado a partir de un modelo base no especificado en la información proporcionada, con un dataset propio denominado flintglass/PrismPydantic-Hard-Corpus orientado a tareas de generación de código Pydantic v2.

La model card reporta que el ajuste produce una mejora de +61 puntos en Pass@1 sobre el modelo base en la métrica All-12 Pydantic v2 Exec, lo que indica un entrenamiento supervisado intensivo sobre ejemplos de esquemas Pydantic y código Python asociado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de código Python, con especial énfasis en la creación de modelos Pydantic v2 y validadores.
- Generación de salidas estructuradas conformes a esquemas Pydantic, con una tasa de éxito del 83,60 % en el benchmark All-12 Pydantic v2 Exec y del 99,80 % en v2 Clean.
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el uso de Pydantic sugiere integración con agentes que requieren salidas estructuradas.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de modelos Pydantic para APIs: el modelo puede producir clases Pydantic v2 a partir de descripciones en lenguaje natural, reduciendo el tiempo de definición de esquemas de validación en servicios REST.
- Validación de respuestas de LLM en pipelines de agentes: al generar objetos Pydantic válidos, permite forzar salidas estructuradas en flujos donde el modelo actúa como componente de parseo.
- Extracción de datos estructurados de texto: el modelo puede convertir texto no estructurado en instancias Pydantic con tipos y restricciones, útil en procesos ETL.
- Generación de código de validación en CI/CD: integrado en pipelines que verifican que las salidas de otros modelos o servicios cumplen un esquema antes de pasar a producción.
- Asistencia en desarrollo de backends Python: generación de modelos de datos para FastAPI, SQLModel o similares, con validación incluida.
- Ejecución local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (5,29 GB) y Q5_K_M (6,05 GB), puede ejecutarse con Ollama o llama.cpp en portátiles con 8-16 GB de RAM, sin depender de APIs externas.
- Prototipado de esquemas en notebooks: generación rápida de clases Pydantic para experimentación con datos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparativa |
|---|---|---|
| All-12 Pydantic v2 Exec Pass@1 | 83,60 % | +61,00 pts vs modelo base |
| Pydantic v2 Clean | 99,80 % | no disponible frente a base |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para Q4_K_M, 6,1 GB para Q5_K_M y 8,9 GB para Q8_0, más overhead de contexto KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M/Q5_K_M (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); para Q8_0 se recomienda 12 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y GPUs Apple Silicon con memoria unificada de 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismPydantic-9B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF (LM Studio, koboldcpp, etc.). vLLM y TGI no se mencionan en la información disponible para esta versión GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia general de la categoría (modelos de ~9B especializados en código), cabría considerar alternativas como CodeLlama-7B, DeepSeek-Coder-6.7B o Qwen2.5-Coder-7B, pero no se han encontrado datos comparativos en la información disponible y no se inventan cifras.

## Limitaciones y advertencias

- El modelo está entrenado y orientado al inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La especialización en Pydantic v2 puede implicar un rendimiento inferior en tareas generales de generación de texto o razonamiento fuera del dominio de código Python.
- La longitud de contexto no está documentada; no se debe asumir una ventana amplia sin verificar el modelo base.
- Riesgo de alucinación en la generación de código: aunque el Pass@1 es alto en el benchmark propio, no hay garantía de corrección en esquemas complejos o dominios no vistos.
- El benchmark reportado (All-12 Pydantic v2 Exec) es sobre un corpus propio del autor; no es directamente comparable con benchmarks estándar de la industria.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución y el aviso de cambios.
- La información sobre el modelo base (arquitectura, contexto, datos de entrenamiento) no está disponible, lo que dificulta evaluar riesgos de sesgo heredados.
- El número de descargas y likes es 0 en el momento de la consulta, lo que indica que el modelo es muy reciente y no ha sido ampliamente validado por la comunidad.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/flintglass/PrismPydantic-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismPydantic-9B
- Dataset de entrenamiento/evaluación: https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus
- Documentación de llama.cpp: https://github.com/ggerganov/llama.cpp
- Documentación de Ollama: https://ollama.com
