# hipfire-models/qwen4-35b-a3b

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Qwen (Alibaba). La ficha que nos ocupa, `hipfire-models/qwen4-35b-a3b`, no es el modelo original, sino una cuantizacion del mismo realizada por el autor hipfire-models para su uso con la libreria hipfire, orientada a GPUs AMD con arquitectura RDNA (concretamente gfx1151). El archivo contiene unicamente la parte de texto: la torre de vision del modelo base no esta incluida.

La relevancia de esta publicacion es doble. Por un lado, demuestra la viabilidad de ejecutar un MoE de 35B parametros totales (con 3B activos) en hardware AMD consumer mediante un formato de cuantizacion propio (HFQ, con variante MQ4-XTS-RTN-SYM). Por otro, incluye los 128 shards de n-gramas PLE en Q8 dentro del propio fichero, asi como la cabeza MTP nativa, lo que simplifica el despliegue al evitar sidecars adicionales.

El modelo se distribuye bajo licencia Apache-2.0, la misma que el checkpoint fuente, y se marca como experimental. No se han publicado datos de benchmarks de tareas en la informacion disponible; el autor solo reporta metricas de divergencia (KLD) frente al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer con atencion dispersa y capas GDN; incluye cabeza MTP nativa |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base, sufijo A3B) |
| Longitud de contexto | 4096 tokens evaluados; presupuesto de atencion dispersa de 2048 tokens |
| Tipos de cuantizacion | MQ4-XTS-RTN-SYM (expertos enrutados); Q8F16 (embeddings y proyecciones de atencion/GDN); MQ6G256V2 (lm_head); BF16 (mixers de hiperconexion y conectores MTP); Q8 (shards PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | HFQ (fichero unico `qwen4-35b-a3b.mq4-xts-rtn-sym`, 42.74 GB / 39.80 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token. La model card menciona capas GDN (probablemente variantes de atencion lineal o gated), atencion dispersa con un presupuesto de 2048 tokens, mixers de hiperconexion y una cabeza MTP (Multi-Token Prediction) nativa. La version distribuida aqui es una cuantizacion, no un reentrenamiento: no se aportan datos sobre el corpus de entrenamiento original, numero de tokens, ni si hubo RLHF o DPO.

La innovacion tecnica de esta ficha reside en el proceso de cuantizacion. Los expertos enrutados (20.992 matrices) se cuantizan con RTN simetrico sin calibracion GPTQ: gate/up con MQ4G256V2 y down con MQ4G128V2. Los embeddings y las proyecciones de atencion/GDN usan Q8F16, el lm_head MQ6G256V2, y los mixers de hiperconexion y conectores MTP se mantienen en BF16. Los 128 shards PLE (n-gramas) en Q8, que suman 21.76 GB, van embebidos en el fichero, igual que los 31 tensores `mtp.*`. El comando de produccion es `hipfire-quantize --qwen4-flash-next --qwen4-expert-grid symmetric`, generado con hipfire beta `abaac28ed`.

## Capacidades

- Generacion de texto y decodificacion autoregresiva con cache, validada en prefill y decode.
- Renderizado de chat: el autor reporta 6 de 7 casos identicos al tokenizador oficial `encoding_qwen4.py`; el septimo caso es el tratamiento del texto literal de las etiquetas think en un mensaje de usuario, que se tokeniza como token especial.
- Razonamiento multi-paso: la presencia de cabeza MTP sugiere soporte de decodificacion especulativa, aunque el autor no reclama calidad en ese modo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida; la torre de vision del modelo base no esta en el fichero.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPUs AMD RDNA (gfx1151): el formato HFQ y la libreria hipfire estan disenados especificamente para este hardware, lo que permite ejecutar un MoE de 35B en equipos con GPU integrada o dedicada de gama consumer AMD.
- Prototipado de pipelines de texto sin dependencia de la nube: al ser un fichero unico de 42.74 GB con PLE y MTP embebidos, se simplifica el despliegue en entornos de investigacion con recursos limitados.
- Evaluacion de estrategias de cuantizacion: el autor publica metricas KLD frente al BF16, lo que permite comparar el impacto de RTN simetrico sin calibracion GPTQ en expertos enrutados.
- Generacion de texto en espanol y otros idiomas: el modelo base es multilingue, aunque esta ficha no documenta los idiomas soportados; conviene validar el rendimiento por idioma antes de usarlo en produccion.
- Chat conversacional multi-turno: el renderizado de chat esta validado contra el tokenizador oficial, lo que facilita integrarlo en interfaces de conversacion con contexto de hasta 4096 tokens.
- Experimentacion con decodificacion especulativa: la cabeza MTP nativa incluida permite probar tecnicas de prediccion multi-token, aunque el autor no garantiza su calidad.
- Base para fine-tuning o destilacion sobre hardware AMD: al estar en formato HFQ, no es directamente compatible con ecosistemas como vLLM o llama.cpp, pero sirve como referencia para estudiar el comportamiento del modelo cuantizado.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo reporta metricas de divergencia frente al modelo BF16 original sobre WikiText-2 (4 chunks por contexto, segunda mitad de cada chunk puntuada, top-256 KLD):

| Contexto | Ruta | KLD medio | Acuerdo top-1 | PPL (cuantizado) | PPL (profesor BF16) |
|---|---|---:|---:|---:|---:|
| 2048 | prefill | 0.0688 | 0.894 | 7.109 | 7.058 |
| 2048 | decode con cache | 0.0673 | 0.894 | 7.076 | 7.058 |
| 4096 | prefill | 0.0753 | 0.896 | 5.734 | 5.669 |
| 4096 | decode con cache | 0.0751 | 0.900 | 5.726 | 5.669 |

Las filas de 4096 puntuan posiciones 2048-4094, mas alla del presupuesto de atencion dispersa de 2048 tokens. El propio autor advierte que el KLD es una distancia al profesor BF16 en ese corpus, no una medida de precision en tareas.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 42.74 GB (39.80 GiB); se necesita al menos esa cantidad de memoria unificada o VRAM para cargarlo completo, mas overhead de activaciones y cache KV.
- GPU objetivo: AMD RDNA con gfx1151 (el autor valida explicitamente en esta arquitectura). No se reclama soporte multi-GPU.
- GPU consumer: el modelo esta pensado para hardware AMD consumer con memoria suficiente; no se documenta compatibilidad con GPUs NVIDIA en esta ficha.
- Opciones de despliegue: libreria hipfire (beta `2562595ae` + PR #1290 para las pruebas de calidad). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para este modelo, por lo que la comparativa se limita a caracteristicas estructurales frente al modelo base y a alternativas genericas de la misma categoria.

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| hipfire-models/qwen4-35b-a3b | 35B | 3B | 4096 (evaluado) | Apache-2.0 | HFQ |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | safetensors (presumiblemente) |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Modelo marcado como experimental por el autor; no apto para produccion sin validacion adicional.
- Solo texto: la torre de vision del modelo base no esta incluida.
- No se reclama calidad de decodificacion especulativa ni soporte multi-GPU.
- Los expertos enrutados usan RTN simetrico sin calibracion GPTQ, lo que puede degradar la calidad frente a las variantes `mq4-xts` estandar del ecosistema hipfire (que usan GPTQ o AWQ).
- El KLD reportado (0.067-0.075) y el acuerdo top-1 (0.894-0.900) indican una divergencia no trivial respecto al BF16; el impacto en tareas concretas no esta medido.
- El contexto evaluado es de 4096 tokens, con atencion dispersa limitada a 2048; no se documenta el contexto maximo real del modelo.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero al ser una cuantizacion experimental conviene revisar `provenance.json` y los terminos del modelo base.
- El formato HFQ no es compatible con ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita su portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hipfire-models/qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: `849378c8db0d4537b7c6731738147378729d8920`
- Tokenizador oficial de referencia: `encoding_qwen4.py` (mencionado en la model card, sin URL)
- Libreria hipfire: no se proporciona URL en la informacion disponible
- Paper, blog o demo: no disponibles en la informacion proporcionada
