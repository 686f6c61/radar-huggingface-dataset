# flintglass/Gemma-4-26B-A4B-PrismGraphQL-GGUF

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismGraphQL-GGUF` es la version cuantizada en formato GGUF del modelo `flintglass/Gemma-4-26B-A4B-PrismGraphQL`, un ajuste fino de un modelo de la familia Gemma 4 con arquitectura Mixture-of-Experts (indicada por el sufijo A4B, con aproximadamente 4.000 millones de parametros activos sobre un total de unos 25.230 millones). Lo publica el usuario `flintglass` bajo licencia Apache-2.0 y esta orientado a tareas de generacion de GraphQL para backends y APIs.

El modelo esta especializado en la generacion de consultas y esquemas GraphQL, y segun la model card alcanza un 91,40 % de Pass@1 en el benchmark All-3-Fixture del corpus `flintglass/PrismGraphQL-Hard-Corpus`, con una tasa de validez de esquema del 98,00 % y una mejora de 8 puntos respecto al modelo base. Se distribuye unicamente en una cuantizacion Q4_K_M de 15,64 GB, pensada para ejecucion en `llama.cpp` y Ollama.

Su relevancia practica radica en que combina un modelo grande con activacion dispersa (MoE) y una cuantizacion de 4 bits que cabe en hardware de consumo de gama alta, ofreciendo un modelo especializado en GraphQL con licencia permisiva Apache-2.0 y despliegue sencillo via Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Gemma 4, sufijo A4B) |
| Parametros totales | 25.233.142.046 (~25,2 mil millones) |
| Parametros activos | ~4 mil millones (inferido del sufijo A4B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada, 15,64 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de un modelo base de la familia Gemma 4 con arquitectura Mixture-of-Experts, identificado por el sufijo A4B que sugiere aproximadamente 4.000 millones de parametros activos sobre un total de 25.230 millones. El ajuste fino se ha realizado sobre el modelo `flintglass/Gemma-4-26B-A4B-PrismGraphQL`, que a su vez deriva de un modelo Gemma 4 original (no se detalla cual en la informacion proporcionada).

El entrenamiento de especializacion utiliza el dataset `flintglass/PrismGraphQL-Hard-Corpus`, orientado a generacion de GraphQL para APIs y backends. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card unicamente reporta la mejora obtenida: 91,40 % de Pass@1 en All-3-Fixture frente al modelo base, y 98,00 % de validez de esquema.

## Capacidades

- Generacion de texto especializada en GraphQL: consultas, mutaciones, esquemas y resolucion de problemas de API GraphQL.
- Generacion de codigo para backends y APIs, con enfasis en sintaxis y validacion de esquema GraphQL.
- Razonamiento multi-paso orientado a tareas de GraphQL (el benchmark All-3-Fixture evalua resolucion de problemas complejos).
- Capacidad conversacional (tag `conversational`).
- Soporte de cuantizacion GGUF para ejecucion local con llama.cpp y Ollama.
- Capacidad multilingue: limitada al ingles segun los metadatos (`language: en`).
- No se documentan capacidades de vision, audio, tool calling o modo thinking en la informacion disponible.

## Casos de uso

- Generacion automatica de consultas GraphQL en herramientas de desarrollo: el modelo puede producir consultas validas contra un esquema dado, aprovechando la tasa de validez de esquema del 98 % reportada, para integrarse en IDE o editores de API.
- Asistentes de desarrollo de APIs GraphQL: un backend puede usar el modelo para sugerir mutaciones y resolvers a partir de descripciones en lenguaje natural, reduciendo el tiempo de escritura manual de esquemas.
- Validacion y correccion de consultas GraphQL: dado que el modelo esta entrenado en un corpus de problemas "hard", puede usarse en pipelines de revision para detectar y corregir consultas invalidas o ineficientes.
- Generacion de tests y fixtures GraphQL: el modelo puede producir casos de prueba a partir de un esquema, util en pipelines de CI/CD para validar cambios de API.
- Migracion y refactorizacion de esquemas: el modelo puede reescribir consultas existentes cuando cambia un esquema, manteniendo la validez sintactica.
- Prototipado rapido de clientes GraphQL: en entornos de desarrollo local con Ollama, un equipo puede lanzar un asistente de consultas sin depender de servicios en la nube, gracias a la cuantizacion Q4_K_M de 15,64 GB.
- Educacion y documentacion tecnica: generacion de ejemplos de consultas y explicaciones sobre GraphQL en documentacion interna.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card:

| Benchmark | Resultado | Notas |
|---|---|---|
| All-3-Fixture Pass@1 (PrismGraphQL-Hard-Corpus) | 91,40 % | +8,00 puntos frente al modelo base |
| Schema-Valid | 98,00 % | Tasa de validez de esquema |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 16-18 GB, considerando un archivo de 15,64 GB mas overhead de contexto y KV cache.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o RTX 3090 (24 GB) para ejecucion completa en una sola GPU; A100 40/80 GB y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 4090, RTX 3090, RTX 4080 Super no alcanza). En GPUs de 16 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismGraphQL-GGUF:Q4_K_M`), y servidores compatibles con la API de llama.cpp. No se indica soporte para vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de modelos MoE de ~25B parametros totales con ~4B activos, comparable en tamano a otros modelos MoE de esa escala, pero no se han proporcionado resultados que permitan una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismGraphQL-GGUF | ~25,2B totales / ~4B activos | no disponible | Apache-2.0 | GGUF | Especializado en GraphQL |
| Modelo base Gemma-4-26B-A4B-PrismGraphQL | ~25,2B totales / ~4B activos | no disponible | Apache-2.0 | no disponible | Sin ajuste GraphQL; -8 pts en Pass@1 |
| Otras alternativas MoE de ~25B | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de un modelo Gemma, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir consultas GraphQL sintacticamente plausibles pero semanticamente incorrectas; la tasa de validez de esquema del 98 % implica un 2 % de salidas invalidas.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta disponible, lo que impide evaluar su idoneidad para esquemas GraphQL extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, con atribucion y manteniendo el aviso de licencia; no hay restricciones adicionales documentadas.
- Caveat de produccion: el modelo esta especializado exclusivamente en GraphQL y no se recomienda para tareas generales; la unica cuantizacion publicada es Q4_K_M, lo que introduce perdida de precision respecto al modelo original en safetensors (no publicado aqui).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria amplia.
- El modelo base original en safetensors no se incluye en este repositorio; para otras cuantizaciones habria que consultar el repositorio del modelo base.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGraphQL-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGraphQL
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
