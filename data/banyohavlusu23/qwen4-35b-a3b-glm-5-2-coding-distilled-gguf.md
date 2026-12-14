# banyohavlusu23/Qwen4-35B-A3B-GLM-5.2-Coding-Distilled-GGUF

## Resumen

Qwen4-35B-A3B-GLM-5.2-Coding-Distilled-GGUF es un ajuste fino (finetune) del modelo Qwen4-35B-A3B de Qwen, orientado a tareas de programacion y depuracion de codigo. Lo publica el usuario banyohavlusu23 en Hugging Face y se distribuye unicamente en formato GGUF para su uso con llama.cpp y herramientas compatibles. La receta consiste en un LoRA nativo en BF16 de una sola epoca sobre el modelo base, destilado a partir de trayectorias generadas por GLM-5.2 en tareas de codigo y debugging.

El modelo parte de una arquitectura MoE (mezcla de expertos) con 35.896.231.808 parametros totales, de los que solo una fraccion se activa por token (el sufijo A3B sugiere unos 3.000 millones de parametros activos). Incorpora una tabla de embeddings por capa (PLE/Engram) de 20.500 millones de parametros que no se modifica durante el ajuste y que se distribuye como shard independiente, de modo que el backbone se exporta con `--no-ple` y se reutiliza la misma tabla entre distintos modelos de la familia.

Su relevancia practica esta en que ofrece un modelo de codigo de gran tamano con licencia Apache 2.0, cuantizado en Q4_K_M, IQ4_XS y Q3_K_M, listo para ejecutarse en llama.cpp con soporte de tool calling nativo mediante plantilla Jinja y etiquetas XML. El repositorio acumula 3.077 descargas y 3 likes, y se integra en una coleccion mas amplia de destilaciones (Fable 5, DeepSeek-V4.1-Flash, Kimi K3) sobre la misma base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y capas GatedDeltaNet; tabla PLE/Engram por capa |
| Parametros totales | 35.896.231.808 (incluye tabla PLE de 20.500 millones) |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B; dato no desglosado en la model card) |
| Longitud de contexto | 65.536 tokens en el ejemplo de despliegue de llama.cpp |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q3_K_M (backbone); PLE en Q8_0 o IQ4_NL; adaptador LoRA en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone y PLE) y safetensors (adaptador LoRA BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE que combina capas de atencion con capas GatedDeltaNet, una variante de atencion lineal con estado recurrente. Ademas, incorpora una tabla de embeddings por capa (PLE, tambien llamada Engram) de 20.500 millones de parametros que se consulta en CPU y que no forma parte del backbone exportado a GGUF. El ajuste fino se aplica solo a la atencion, las capas GatedDeltaNet y el experto compartido (`shared_expert`), manteniendo congelados los routers del MoE y la tabla PLE.

El entrenamiento consiste en un LoRA en BF16 de rango 32 y alpha 32, con tasa de aprendizaje 5e-5, decaimiento coseno y batch efectivo de 8, durante una sola epoca sobre 400 trayectorias curadas del dataset `greghavens/glm-5.2-coding-and-debugging-traces` (longitud maxima de secuencia 4096, con mascara de perdida solo sobre tokens del asistente). La perdida pasa de 0,4617 a 0,4843 en 50 pasos de optimizador. La fusion se realiza shard a shard con acumulacion en FP32 y volcado a safetensors BF16. El adaptador LoRA resultante se publica como `adapter_bf16.safetensors`.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion, con enfasis en tareas de depuracion.
- Razonamiento multi-paso orientado a agentes de codigo (agentic coding).
- Soporte de tool calling / function calling nativo mediante plantilla Jinja y etiquetas XML `<tool_call><function=...>`.
- Modo de razonamiento configurable: la model card menciona la opcion `reasoning_effort` (por ejemplo, `low` para turnos mas rapidos con menos VRAM) y la etiqueta `--no-reasoning-preserve`.
- Integracion con clientes de agentes como OpenCode, Cline y Roo.
- Capacidades multilingues: no disponible (no se especifican idiomas en la model card).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente de depuracion en el IDE: el modelo puede analizar trazas de error y proponer parches concretos, aprovechando su entrenamiento especifico sobre trayectorias de debugging de GLM-5.2.
- Agente de codigo autonomo en OpenCode o Cline: con tool calling nativo y contexto de 65.536 tokens, puede encadenar lecturas de ficheros, ediciones y ejecuciones de tests dentro de un mismo turno.
- Generacion de tests y refactorizacion: util para producir parches pequenos y verificables en pipelines de integracion continua, con la ventaja de ejecutarse en local mediante llama.cpp.
- Revision de codigo automatizada: el modelo puede recibir un diff y devolver comentarios o correcciones, apoyandose en el modo de razonamiento de bajo esfuerzo para revisiones rapidas.
- Despliegue en estaciones de trabajo sin GPU dedicada de gran tamano: al ser MoE con unos 3.000 millones de parametros activos, la inferencia es mas ligera que la de un modelo denso de 35.000 millones, lo que permite usarlo en portatiles con GPU consumer.
- Reproduccion de experimentos de destilacion: el adaptador LoRA BF16 publicado permite reaplicar el ajuste sobre el modelo base o combinarlo con otras destilaciones de la misma coleccion.
- Entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin las restricciones de otros modelos de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el backbone Q4_K_M ronda los 20-22 GB, el IQ4_XS algo menos y el Q3_K_M alrededor de 16-18 GB; a ello hay que sumar el shard PLE, que en Q8_0 ocupa unos 20,8 GB y en IQ4_NL unos 11,5 GB.
- En total, un despliegue completo en Q4_K_M con PLE Q8_0 requiere del orden de 40-45 GB de memoria, repartibles entre GPU y RAM del sistema.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX 4090 24 GB (con offload parcial de capas o del PLE a RAM), RTX 3090 24 GB.
- Cabe en GPU consumer de 24 GB solo con cuantizaciones bajas y offload del PLE a CPU; en 16 GB no es viable sin descargar capas a RAM.
- Opciones de despliegue: llama.cpp (`llama-server`), y por compatibilidad de formato, cualquier frontend que consuma GGUF (Ollama, LM Studio, KoboldCpp). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GLM-5.2-Coding-Distilled (este) | 35,9 B totales / ~3 B activos | 65.536 | Apache 2.0 | GGUF + LoRA safetensors | Destilado de GLM-5.2 en codigo y debugging |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled | 35,9 B totales / ~3 B activos | no disponible | Apache 2.0 | GGUF (Q8_0 a IQ2_XXS) | Misma base y receta, profesor Fable 5 |
| Qwen4-35B-A3B-DeepSeek-V4.1-Flash-Coding-Distilled | 35,9 B totales / ~3 B activos | no disponible | Apache 2.0 | GGUF | Profesor DeepSeek-V4.1-Flash, enfocado a codigo competitivo |
| Qwen4-35B-A3B-Kimi-K3-Coding-Distilled | 35,9 B totales / ~3 B activos | no disponible | Apache 2.0 | GGUF | Profesor Kimi K3 |

## Limitaciones y advertencias

- El ajuste se realizo sobre solo 400 trayectorias y una epoca, con 50 pasos de optimizador; el riesgo de sobreajuste al estilo del dataset es alto y la mejora frente al modelo base puede ser limitada fuera del dominio de debugging.
- La perdida de entrenamiento aumenta ligeramente (de 0,4617 a 0,4843), lo que sugiere que el ajuste no reduce la perdida de validacion de forma clara.
- Los routers del MoE y la tabla PLE estan congelados, por lo que el modelo no aprende nuevas rutas de expertos ni representaciones de embeddings especificas del dominio.
- Riesgo de alucinacion en codigo: como cualquier modelo generativo, puede producir APIs inexistentes o parches que compilan pero no resuelven el problema; es imprescindible validar con tests.
- Idiomas soportados no documentados; el comportamiento fuera del ingles y del codigo no esta garantizado.
- El shard PLE es obligatorio y debe descargarse por separado; usar el backbone sin `--ple` producira errores o resultados incorrectos.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del dataset de destilacion (`greghavens/glm-5.2-coding-and-debugging-traces`) y del modelo base antes de un uso comercial a gran escala.
- El modelo se distribuye solo en GGUF y adaptador LoRA; no hay pesos completos en safetensors para entrenamiento adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-GLM-5.2-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de destilacion: https://huggingface.co/datasets/greghavens/glm-5.2-coding-and-debugging-traces
- Shard PLE Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Coleccion Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Coleccion Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Coleccion Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Modelo hermano Fable 5: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo hermano DeepSeek-V4.1-Flash: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-DeepSeek-V4.1-Flash-Coding-Distilled-GGUF
- Modelo hermano Kimi K3: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Kimi-K3-Coding-Distilled-GGUF
- Modelo hermano Unbound Lucid: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Unbound-Lucid-GGUF
