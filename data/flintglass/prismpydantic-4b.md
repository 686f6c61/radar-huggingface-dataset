# flintglass/PrismPydantic-4B

## Resumen

PrismPydantic-4B es un ajuste fino mediante LoRA SFT de Qwen/Qwen3.5-4B, desarrollado por el usuario flintglass, especializado en la generacion de modelos de datos y validadores de Pydantic v2. El modelo se entrena exclusivamente sobre el corpus sintetico flintglass/PrismPydantic-Hard-Corpus, que contiene datos modernos de Pydantic v2 verificados por ejecucion en 14 dominios de entrenamiento. Su proposito es resolver un problema muy concreto: que un modelo de 4.200 millones de parametros produzca codigo Pydantic v2 valido y ejecutable, evitando la sintaxis obsoleta de Pydantic v1, algo que los modelos base genericos hacen mal de forma sistematica.

La relevancia de este modelo reside en su eficiencia: con un tamano de 4B y licencia Apache-2.0, alcanza un 79,40 % de Pass@1 en la evaluacion All-12 v2 del benchmark PrismPydantic-Hard, frente al 13,00 % del modelo base sin ajustar y por encima de modelos mucho mayores como DeepSeek-V3.2 (71,40 %) o GPT-OSS-120B (50,00 %). Ademas, genera respuestas mas cortas (425,6 tokens de media frente a 642,1 del base), lo que reduce coste y latencia en produccion. El modelo esta disponible en BF16 en safetensors y en cuantizaciones GGUF a traves del repositorio flintglass/PrismPydantic-4B-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, tag qwen3_5_text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en safetensors; cuantizaciones GGUF en flintglass/PrismPydantic-4B-GGUF (tipos concretos no disponibles) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 8,4 GB), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.205.751.296 parametros, y se ajusta mediante LoRA SFT (supervised fine-tuning) sobre el corpus sintetico flintglass/PrismPydantic-Hard-Corpus. El corpus es 100 % sintetico y cubre modelos de datos y validadores de Pydantic v2 modernos verificados por ejecucion en 14 dominios de entrenamiento. La generacion del corpus se realizo con un pipeline "execution-oracle" de doble modelo bajo licencia Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b), y las particiones de entrenamiento, validacion y test usan dominios de software y API estrictamente disjuntos.

El checkpoint seleccionado es la epoca 2, elegido exclusivamente sobre validation.jsonl (300 tareas, mejor val All-12 v2 Pass@1 de 53,33 %). La evaluacion se realizo con temperature=0.0 y max_tokens=1024 en ejecucion aislada de Pydantic v2, rechazando de forma estricta la sintaxis deprecada de Pydantic v1. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo Python especializado en modelos de datos y validadores de Pydantic v2.
- Generacion de salidas estructuradas (structured outputs) y esquemas JSON compatibles con FastAPI y Pydantic v2.
- Razonamiento sobre casos limite y payloads adversariales invalidos: la evaluacion incluye 3 payloads validos visibles, 3 invalidos visibles, 3 casos limite ocultos validos y 3 invalidos adversariales ocultos por tarea.
- Rechazo estricto de sintaxis deprecada de Pydantic v1 (v2 Clean del 99,80 %).
- Generacion de texto conversacional y text-generation en ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (en).
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de modelos Pydantic v2 en pipelines de backend: el modelo puede producir clases BaseModel y validadores ejecutables directamente en un servicio FastAPI, con un 87,20 % de Pass@1 en payloads visibles y un 99,80 % de codigo v2 limpio, lo que reduce la necesidad de correccion manual.
- Validacion de payloads en APIs: dado un esquema y un conjunto de payloads de entrada, el modelo genera validadores que aceptan los casos validos y rechazan los invalidos, incluyendo casos limite y adversariales, gracias a su entrenamiento con oraculo de ejecucion.
- Migracion de codigo Pydantic v1 a v2: el modelo rechaza de forma estricta la sintaxis deprecada de v1, por lo que es adecuado para reescribir modelos existentes a la API moderna de Pydantic v2.
- Generacion de esquemas JSON para documentacion de API: el modelo puede producir esquemas coherentes con modelos Pydantic, util en la generacion automatica de especificaciones OpenAPI para servicios FastAPI.
- Asistente de codigo en IDE o CI/CD: con 4,2B de parametros y cuantizaciones GGUF, puede desplegarse en entornos con recursos limitados para sugerir o validar modelos Pydantic en revisiones de codigo, generando respuestas mas cortas (425,6 tokens de media) que el modelo base.
- Evaluacion automatizada de calidad de datos: el modelo puede usarse como generador de casos de prueba (payloads validos e invalidos) para validar modelos Pydantic en suites de test, aprovechando su conocimiento de casos limite.
- Extraccion estructurada de informacion: al estar orientado a structured outputs, puede emplearse para convertir texto en objetos Pydantic tipados en flujos de procesamiento de datos, aunque su idioma de entrenamiento es exclusivamente ingles.

## Benchmarks y rendimiento

Evaluacion en PrismPydantic-Hard (hard_test, n = 500 tareas / 6.000 payloads JSON, 4 dominios no vistos), temperature=0.0, max_tokens=1024:

| Modelo | All-12 v2 Pass@1 | Visible-6 | Hidden-6 | v2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismPydantic-4B (Ep 2) | 79,40 % | 87,20 % | 81,60 % | 99,80 % | 425,6 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 13,00 % | 17,60 % | 15,40 % | 69,60 % | 642,1 |
| Qwen3.8-27B | 87,40 % | 91,40 % | 90,20 % | 98,00 % | 503,2 |
| Gemma-4-31B-IT | 86,40 % | 90,00 % | 87,40 % | 98,20 % | 506,1 |
| DeepSeek-V3.2 | 71,40 % | 78,80 % | 75,40 % | 92,00 % | 492,0 |
| GPT-OSS-120B | 50,00 % | 56,20 % | 53,20 % | 70,40 % | 580,6 |
| Qwen3.6-35B-A3B | 43,40 % | 51,80 % | 48,00 % | 61,00 % | 533,3 |

Nota del autor: los baselines frontier de OpenRouter se evaluaron zero-shot sin ajuste fino sobre este corpus. El checkpoint se selecciono sobre validation.jsonl (300 tareas, mejor val All-12 v2 Pass@1 de 53,33 %). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB de pesos, por lo que se necesitan alrededor de 10-12 GB de VRAM incluyendo overhead de activaciones y KV cache (estimacion orientativa, no disponible en la model card).
- VRAM estimada con cuantizacion GGUF: no disponible en detalle; las cuantizaciones GGUF del repositorio flintglass/PrismPydantic-4B-GGUF permiten reducir el consumo por debajo de los 8,4 GB de BF16.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo en BF16 cabe en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter como A100 o H100; en cuantizacion GGUF podria caber en GPUs consumer de 8-12 GB.
- Opciones de despliegue: no se especifican en la model card; al ser un modelo de la familia Qwen3.5 con pesos safetensors y GGUF, es compatible con frameworks estandar como llama.cpp, Ollama, vLLM o TGI (compatibilidad no confirmada en la informacion disponible).
- Latencia y throughput estimados: no disponible. Como referencia indirecta, el modelo genera una media de 425,6 tokens por respuesta en la evaluacion, un 33,7 % menos que el modelo base (642,1 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 v2 Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismPydantic-4B | 4,2B | no disponible | 79,40 % | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | 13,00 % | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 71,40 % | no disponible | OpenRouter (baseline evaluado zero-shot) |
| GPT-OSS-120B | 120B (aprox.) | no disponible | 50,00 % | no disponible | OpenRouter (baseline evaluado zero-shot) |

La comparativa se limita al benchmark especifico PrismPydantic-Hard; no hay datos de benchmarks generales que permitan comparar capacidades fuera del dominio Pydantic. Frente al modelo base Qwen3.5-4B, el ajuste mejora el Pass@1 en 66,40 puntos y reduce los tokens medios un 33,7 %. Frente a modelos mucho mayores como DeepSeek-V3.2 o GPT-OSS-120B, el modelo de 4B obtiene mejores resultados en esta tarea concreta, aunque estos baselines se evaluaron zero-shot sin ajuste.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles (language: en); el rendimiento en otros idiomas no esta garantizado.
- Especializacion muy estrecha: el ajuste se limita a Pydantic v2 y dominios sinteticos; no hay evidencia de rendimiento en tareas generales de codigo, razonamiento o conversacion fuera de este dominio.
- Riesgo de sobreajuste al corpus sintetico: el entrenamiento usa datos 100 % sinteticos generados por un pipeline de doble modelo, lo que puede introducir sesgos o patrones propios de ese generador.
- Riesgo de alucinacion en APIs o librerias fuera de Pydantic v2: no disponible informacion sobre evaluaciones fuera del dominio.
- Longitud de contexto no disponible; se desconoce si el ajuste afecta a la ventana de contexto del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se desconoce la licencia del modelo base Qwen/Qwen3.5-4B en la informacion proporcionada, lo que conviene verificar antes de produccion.
- El checkpoint se selecciono sobre validacion con un Pass@1 de 53,33 %, mientras que el resultado en test es de 79,40 %; la diferencia entre validacion y test sugiere que conviene validar el modelo en el dominio concreto de despliegue.
- Los baselines de la comparativa se evaluaron zero-shot sin ajuste fino, por lo que la comparacion no es completamente equivalente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPydantic-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismPydantic-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus
- Dataset relacionado (PrismExtract): https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Dataset relacionado (PrismJSONSchema): https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
