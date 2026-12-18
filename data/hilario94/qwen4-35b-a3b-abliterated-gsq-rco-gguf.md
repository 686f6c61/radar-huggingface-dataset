# Hilario94/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF

## Resumen

Hilario94/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF es una cuantizacion en formato GGUF de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones de parametros activos, derivado de la familia Qwen4. El modelo ha sido sometido a un proceso de "abliteration" (eliminacion selectiva de direcciones de rechazo en los pesos) para reducir las restricciones de censura, y posteriormente cuantizado con la tecnica GSQ-RCO en precision mixta (etiquetas IQ3_S, IQ3_XXS e IQ2_S en la model card).

El autor del repositorio es Hilario94, que actua como redistribuidor de una cuantizacion creada originalmente por SC117 a partir del modelo base ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF. El repositorio ocupa 46,5 GB y esta orientado a inferencia local mediante llama.cpp. Su relevancia radica en ofrecer una variante sin censura de un MoE de gran tamano pero bajo coste de activacion, lo que permite ejecutarlo en hardware de consumo con cuantizaciones agresivas.

La informacion disponible es limitada: el repositorio no incluye resultados de benchmarks, detalles de entrenamiento ni especificaciones completas de contexto. Esta ficha documenta exclusivamente los datos verificables de la model card y las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; incluye MTP (multi-token prediction) segun etiquetas |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con precision mixta GSQ-RCO (etiquetas IQ3_S, IQ3_XXS, IQ2_S) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 46,5 GB |
| Modelo base | ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales de los que solo 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Las etiquetas del repositorio indican la presencia de MTP (multi-token prediction), una tecnica que permite predecir varios tokens por paso y acelerar la decodificacion. La cuantizacion GSQ-RCO aplica precision mixta, asignando distintos niveles de cuantizacion (IQ3_S, IQ3_XXS, IQ2_S) a diferentes capas o tensores para equilibrar tamano y calidad.

El proceso de abliteration consiste en identificar y eliminar las direcciones de activacion asociadas al rechazo de peticiones, lo que produce un modelo "uncensored" con menor tendencia a negarse a responder. La model card menciona tambien "tensor-transplant", lo que sugiere que la transferencia de tensores entre variantes fue parte del pipeline de creacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y respuesta a instrucciones con un modelo de tipo MoE de gran capacidad total.
- Comportamiento "uncensored": menor tasa de rechazo ante peticiones sensibles gracias a la abliteration.
- Soporte de MTP (multi-token prediction) para acelerar la generacion.
- Compatible con llama.cpp para inferencia local.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware de consumo: al activar solo 3.000 millones de parametros por token y estar cuantizado en precision mixta (IQ3/IQ2), el modelo puede ejecutarse en GPUs con 16-24 GB de VRAM mediante llama.cpp, algo inviable para un modelo denso de 35B.
- Investigacion sobre seguridad y alineacion: la variante abliterated permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, util para analizar sesgos y riesgos de modelos uncensored en entornos controlados.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido que otros modelos rechazan por politicas de contenido, en contextos donde el operador asume la responsabilidad legal.
- Prototipado de asistentes conversacionales en ingles y chino: el soporte bilingue permite construir demos de atencion al cliente o chatbots para mercados angloparlantes y sinofonos.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve para medir la perdida de calidad entre niveles IQ3_S, IQ3_XXS e IQ2_S frente al modelo base en tareas de generacion.
- Despliegue en entornos con recursos limitados: al ocupar 46,5 GB el repositorio completo (y menos por archivo individual de cuantizacion), es adecuado para servidores modestos o estaciones de trabajo sin GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del archivo de cuantizacion elegido; con niveles IQ2/IQ3 el modelo completo de 35B puede ocupar aproximadamente entre 12 y 18 GB, aunque no se dispone de cifras exactas por archivo en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, GPUs consumer de 16-24 GB (RTX 4080, RTX 4090) serian candidatas para cuantizaciones agresivas, y GPUs de datacenter (A100, H100) para cuantizaciones mayores.
- Cabe en GPU consumer: probablemente si, con cuantizaciones IQ2/IQ3, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp (formato GGUF, etiqueta llama-cpp); vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hilario94/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Variante abliterated, cuantizacion GSQ-RCO |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF | Modelo base sin abliteration |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF | Repositorio original de la cuantizacion abliterated |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF | Variante con cuantizacion UD (Unsloth Dynamic) |

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal; no es apta para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion propio de los modelos de lenguaje; no hay datos de evaluacion que lo cuantifiquen.
- Soporte linguistico limitado a ingles y chino; no se garantiza un buen rendimiento en castellano.
- La cuantizacion agresiva (IQ2_S, IQ3_XXS) puede degradar la calidad respecto al modelo original en tareas de razonamiento y codigo.
- Aunque la licencia declarada es Apache-2.0, el proceso de abliteration y la redistribucion por parte de un tercero pueden plantear dudas sobre el cumplimiento de las condiciones del modelo base; conviene revisar la licencia del modelo original antes de uso comercial.
- No hay informacion sobre longitud de contexto, por lo que no se puede garantizar el rendimiento en conversaciones largas.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hilario94/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio original de la cuantizacion: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante UD: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
