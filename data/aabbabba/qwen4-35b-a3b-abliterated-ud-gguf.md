# aabbabba/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF derivada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario aabbabba (con referencias en la model card al espacio SC117). Se trata de una variante "abliterated": se han modificado quirurgicamente 78 proyecciones de escritura del flujo residual en las capas L8-L33 para eliminar el comportamiento de rechazo (refusal), manteniendo el resto de tensores byte-identicos al modelo oficial de Unsloth.

El modelo base es un Mixture-of-Experts de 35B parametros totales con 3B activos, complementado con 20.5B de parametros de embeddings n-gram por capa (PLE), vision y decodificacion especulativa multi-token (MTP). La cuantizacion usa el esquema dinamico de Unsloth con imatrix oficial, preservando los tipos GGML por capa del original.

Es relevante para investigadores en seguridad y red-teaming que necesitan un modelo sin alineamiento de rechazo para estudiar comportamientos, evaluar robustez o generar datos adversarios, con la ventaja de mantener la fidelidad de cuantizacion del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con PLE n-gram por capa, vision y MTP |
| Parametros totales | 35B (34.531.328 segun safetensors del repo) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible (el tag indica long-context, sin cifra concreta) |
| Tipos de cuantizacion | GGUF dinamico Unsloth (9 tiers publicados), tipos GGML por capa preservados |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama-cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token, enrutamiento disperso y una innovacion adicional: 20.5B parametros de embeddings n-gram por capa (PLE) que se suman al flujo residual. Incorpora ademas un modulo de vision (pipeline image-text-to-text) y decodificacion especulativa multi-token (MTP) para acelerar la generacion. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

La intervencion "abliterated" consiste en un transplante de tensores directo sobre el checkpoint BF16 sin perdidas: se identifican 78 proyecciones de escritura del residual stream en las capas L8-L33 (26 capas x 3 escritores) y se modifican para suprimir la direccion de rechazo, recuantizando esos tensores con la imatrix oficial de Unsloth al tipo GGML original de cada capa. Los 834 tensores restantes de los 912 totales permanecen byte-identicos al modelo oficial, verificado con auditoria BLAKE2b sin errores. El delta de tamano es de 0 bytes y la decadencia de cuantizacion reportada es inferior a 0.0011 en Q5_K con alpha_off = 1.75.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento (reasoning) segun los tags del modelo.
- Capacidades de vision: pipeline image-text-to-text, procesa imagenes junto con texto.
- Generacion de codigo y matematicas (heredadas del modelo base Qwen4, aunque no se detallan metricas).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: probable por la naturaleza del base, pero no documentado en la model card.
- Multilingue limitado a ingles y chino.
- Modo "uncensored": comportamiento de rechazo suprimido mediante abliteration, orientado a red-teaming.
- Decodificacion especulativa MTP para acelerar inferencia.
- Contexto largo (tag long-context, sin cifra publicada).

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que el modelo base rechazaria, util para construir conjuntos de datos adversarios y medir la robustez de filtros de seguridad en pipelines de moderacion.
- Investigacion sobre alineamiento: comparar las respuestas del modelo abliterated con las del Qwen4-35B-A3B oficial para aislar el efecto de la direccion de rechazo en el espacio residual.
- Generacion de datos sinteticos sin restricciones: producir corpus de texto en ingles y chino para entrenamiento o aumentacion donde el modelo base filtraria contenido.
- Analisis de contenido sensible en entornos controlados: clasificacion y estudio de material que requiere que el modelo no se niegue a procesarlo, siempre con supervision humana.
- Inferencia local con vision: al ser GGUF y con tiers que caben en GPUs de consumo, permite prototipar aplicaciones image-text-to-text en estaciones de trabajo sin infraestructura cloud.
- Despliegue en llama.cpp / Ollama: integracion en herramientas de escritorio o servidores ligeros para experimentacion con MoE de 3B activos, con throughput alto gracias a la activacion dispersa.
- Evaluacion comparativa de cuantizaciones: los 9 tiers publicados permiten estudiar el impacto de la cuantizacion dinamica en un MoE abliterated frente al oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del tier GGUF. Con 35B totales, los tiers Q4-Q5 rondan 20-24 GB; Q8 cerca de 37 GB; el repo completo ocupa 265.8 GB (todos los tiers).
- GPU recomendadas: A100 40/80 GB o H100 para los tiers altos y contexto largo; RTX 4090 (24 GB) para tiers Q4/Q5 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4/Q5; en GPUs de 16 GB solo con tiers bajos o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles. La activacion de solo 3B parametros por token y la decodificacion MTP deberian favorecer el throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD (este) | 35B | 3B | no disponible | Apache-2.0 | GGUF | Abliterated, vision, MTP |
| Qwen4-35B-A3B (oficial) | 35B | 3B | no disponible | Apache-2.0 | safetensors/GGUF | Base alineado, con rechazo |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | 3B | no disponible | Apache-2.0 | GGUF | Cuantizacion oficial sin abliteration |

## Limitaciones y advertencias

- La abliteration elimina el rechazo de forma no selectiva: el modelo puede generar contenido danino, ilegal o inseguro sin filtro, lo que lo hace inadecuado para despliegues de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion y de afirmaciones falsas con tono seguro, agravado por la supresion de rechazo.
- Solo soporta ingles y chino; el rendimiento en castellano no esta garantizado.
- La intervencion modifica 78 tensores del residual stream: puede degradar capacidades del modelo base (razonamiento, coherencia) de forma no medida, ya que no hay benchmarks publicados.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal del contenido generado recae en el desplegador.
- Repo de 265.8 GB: requiere descarga selectiva del tier deseado.
- Sin datos de contexto maximo confirmados; asumir el del modelo base Qwen4 sin verificar.
- Modelo con 0 descargas y 0 likes: sin validacion comunitaria de su calidad o estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/aabbabba/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
