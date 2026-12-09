# ai-v5/Qwen4-35B-A3B-Ascend-MXFP4-SFT

## Resumen

Qwen4-35B-A3B-Ascend-MXFP4-SFT es un ajuste fino supervisado (SFT) del modelo Qwen4-35B-A3B-FP8 de Alibaba Qwen, publicado por el usuario ai-v5 en Hugging Face. Se trata de una variante orientada al hardware Ascend de Huawei, con pesos cuantizados en formato MXFP4 (microscaling FP4, formato de coma flotante de 4 bits con escalado por bloques definido en la especificación OCP). El modelo conserva la arquitectura MoE del original, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun indica el sufijo A3B del nombre.

El modelo resuelve el problema de desplegar un LLM de gran tamano en infraestructura Ascend con requisitos de memoria reducidos, manteniendo el comportamiento del ajuste fino original. Es relevante ahora porque la cuantizacion MXFP4 permite comprimir los pesos a 4 bits por parametro, lo que reduce drasticamente la huella de memoria frente a FP8 o BF16, y porque el ecosistema Ascend esta ganando traccion como alternativa a las GPU NVIDIA en entornos de produccion. El repositorio tiene un tamano de 51,9 GB, coherente con pesos en 4 bits mas metadatos.

La informacion publica disponible es muy limitada: el repositorio no incluye model card detallada, no hay datos de benchmarks ni descripcion del dataset de SFT, y el acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B, inferido del nombre) |
| Parametros activos | aproximadamente 3.000 millones (3B, inferido del sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4 bits con escalado microscopico); el base esta en FP8 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |
| Tipo de ajuste | SFT (supervised fine-tuning) |
| Hardware objetivo | Ascend (Huawei) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 51,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen4-35B-A3B de Alibaba Qwen, un transformer con capas Mixture-of-Experts en el que solo se activan aproximadamente 3.000 millones de parametros por token de los 35.000 millones totales. Esta configuracion permite un coste de computo por token comparable a un modelo denso de 3B mientras se dispone de la capacidad representacional de un modelo mucho mayor. El modelo base sobre el que se construye esta variante esta en FP8, lo que sugiere que el original se entreno y distribuyo con cuantizacion de 8 bits.

Sobre ese base, el autor ai-v5 aplico un ajuste fino supervisado (SFT) y posteriormente convirtio los pesos a MXFP4 para su uso en Ascend. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de SFT, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco hay datos sobre innovaciones tecnicas especificas del ajuste (por ejemplo, decodificacion especulativa o atencion lineal) mas alla de las que pueda incorporar el modelo base Qwen4. La eleccion de MXFP4 como formato de cuantizacion es la innovacion mas destacable de esta publicacion: el formato microscaling FP4 agrupa bloques de valores y comparte un exponente de escala, lo que reduce el error de cuantizacion frente a FP4 ingenuo y esta pensado para aceleradores que lo soportan en hardware, como los Ascend recientes.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y respuesta a instrucciones, heredados del ajuste SFT sobre el base.
- Capacidad de mezcla de expertos con activacion dispersa (3B activos de 35B), lo que reduce el coste de inferencia.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende de las capacidades del base Qwen4-35B-A3B, pero el repositorio no lo documenta.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues limitadas a en y zh segun los tags del repositorio.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue en infraestructura Ascend: el formato MXFP4 esta disenado para aceleradores que lo soportan en hardware, por lo que el caso principal es servir el modelo en clusters con NPU Ascend de Huawei reduciendo el consumo de memoria frente a FP8.
- Generacion de texto bilingue en y zh: adecuado para productos dirigidos a mercados angloparlantes y chinos, con un unico modelo y sin necesidad de enrutado por idioma.
- Servicio de chat con alta concurrencia: al activar solo 3B parametros por token, el coste de computo por peticion es bajo, lo que permite mayor throughput en un mismo nodo.
- Ajuste fino posterior: al estar bajo licencia Apache 2.0 y en safetensors, puede servir como punto de partida para nuevos SFT o LoRA en dominios especificos.
- Investigacion sobre cuantizacion MXFP4: util para evaluar la perdida de calidad de FP8 a MXFP4 en un MoE de 35B, comparando con el base.
- Prototipado de asistentes tecnicos en ingles y chino: con contexto suficiente (no confirmado) podria usarse para resumir documentacion o responder consultas sobre codigo, aunque la falta de benchmarks obliga a validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tabla de evaluacion, y no hay datos que permitan comparar la calidad del ajuste SFT ni la degradacion introducida por la cuantizacion MXFP4 frente al base FP8.

## Requisitos de hardware

- VRAM estimada: con pesos MXFP4 (4 bits), los 35B parametros ocupan aproximadamente 17,5 GB solo en pesos; anadiendo overhead de escalado microscopico, KV cache y activaciones, el consumo realista se situa en torno a 20-24 GB para contexto corto y crece con la longitud de contexto.
- GPU/NPU recomendadas: el modelo esta orientado a Ascend (Huawei), por lo que el hardware natural son NPU Ascend que soporten MXFP4 en hardware. En GPU NVIDIA, la inferencia en MXFP4 no es nativa en la mayoria de generaciones y requeriria kernels especificos.
- Cabe en GPU de consumo: en teoria, con 24 GB de VRAM (RTX 4090, RTX 3090) podria caber si el runtime soporta MXFP4; no obstante, la falta de soporte nativo en CUDA hace que esta ruta no este garantizada.
- Opciones de despliegue: no disponible en la informacion proporcionada. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato MXFP4 limita los runtimes aplicables.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ascend-MXFP4-SFT | 35B | aprox. 3B | no disponible | MXFP4 | Apache 2.0 | gated |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B | aprox. 3B | no disponible | FP8 | Apache 2.0 | no disponible |
| Qwen4-35B-A3B sin cuantizar (si existe) | 35B | aprox. 3B | no disponible | BF16/FP16 | Apache 2.0 | no disponible |

La comparativa se limita al modelo base y sus variantes de cuantizacion, ya que no se dispone de datos de benchmarks ni de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de model card: no hay documentacion sobre el dataset de SFT, hiperparametros ni evaluacion, lo que impide conocer el comportamiento real del ajuste.
- Riesgo de degradacion por cuantizacion: el paso de FP8 a MXFP4 puede introducir perdida de calidad; sin benchmarks no es posible cuantificarla.
- Sesgos: no documentados; al entrenarse sobre el base Qwen, hereda los sesgos de sus datos, no descritos en el repositorio.
- Riesgo de alucinacion: inherente a los LLM; no hay evaluacion que lo acote.
- Idiomas: solo en y zh segun los tags; el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated exige aceptar condiciones adicionales en Hugging Face que pueden imponer restricciones de uso.
- Hardware: el formato MXFP4 esta pensado para Ascend; en GPU NVIDIA el soporte es limitado o inexistente, lo que restringe la portabilidad.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Contexto desconocido: no se puede planificar el despliegue sin conocer la ventana de contexto del base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-MXFP4-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Especificacion MXFP4 (OCP Microscaling Formats): https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
