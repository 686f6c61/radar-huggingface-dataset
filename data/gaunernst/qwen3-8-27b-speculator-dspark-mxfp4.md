# gaunernst/Qwen3.8-27B-speculator.dspark-MXFP4

## Resumen

Este repositorio no contiene un modelo generativo completo, sino un *drafter* (modelo especulador) para decodificación especulativa del método DSpark, pensado para acelerar la inferencia de Qwen/Qwen3.8-27B. Lo publica el usuario gaunernst como cuantización MXFP4 del drafter original de Red Hat AI (RedHatAI/Qwen3.8-27B-speculator.dspark). Su función es proponer varios tokens candidatos por paso que el modelo objetivo verifica en paralelo, reduciendo el coste por token generado sin alterar la distribución de salida del modelo grande.

El checkpoint pesa 1.2 GB y contiene 1.057.820.417 parámetros en safetensors, de los cuales solo una parte (las capas lineales del decodificador y la proyección `fc`, en torno a 1,86B según la model card) está cuantizada a MXFP4; el resto (cabeza de Markov, cabeza de confianza y normalizaciones) permanece en BF16. Se distribuye con licencia Apache 2.0 y está pensado para cargarse directamente en vLLM mediante su soporte nativo de Quark.

Es relevante ahora porque la decodificación especulativa se ha consolidado como la técnica estándar para abaratar la inferencia de modelos grandes, y las variantes cuantizadas del drafter reducen el coste de memoria y el ancho de banda necesario para sostener la fase de propuesta, que es la que limita el *speedup* en GPUs con poca VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa DSpark (decodificador con cabeza de Markov y cabeza de confianza); no es un modelo autónomo |
| Parametros totales | 1.057.820.417 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (E2M1 con escala E8M0 por grupo de 32) en decodificador y `fc`; activaciones MXFP8 (E4M3) dinámicas; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato OCP MX de AMD Quark) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa del método DSpark, diseñado para emparejarse con Qwen/Qwen3.8-27B. Su arquitectura incluye un decodificador con proyecciones `q/k/v/o_proj` y `gate/up/down_proj`, una proyección `fc`, una cabeza de Markov (`markov_w1`, `markov_w2`) y una cabeza de confianza. Los embeddings (`embed_tokens`) y la cabeza de salida (`lm_head`) no se duplican: se comparten con el modelo objetivo, lo que explica que el checkpoint ocupe solo 1.2 GB pese a declarar más de mil millones de parámetros.

La cuantización se aplica directamente sobre los pesos BF16 del drafter original, sin datos de calibración, siguiendo la regla de escala de la especificación OCP MX: el exponente compartido de cada bloque se calcula como floor(log2(amax)) − 2 leído de los bits de exponente del fp32, de modo que los valores escalados por encima de 6 saturan; el redondeo es al más cercano con empates a par. El script `quantize_mxfp4.py` incluido en el repositorio reproduce el checkpoint exactamente. Los detalles de entrenamiento del drafter original (datos, número de tokens, objetivo de entrenamiento) no se recogen en la información disponible y remiten a la model card de Red Hat AI.

## Capacidades

- Decodificación especulativa: propone hasta 7 tokens candidatos por paso (`num_speculative_tokens: 7`) que el modelo objetivo verifica en paralelo.
- Aceleración de inferencia de Qwen/Qwen3.8-27B en BF16 o en cualquier checkpoint cuantizado que vLLM soporte.
- Integración nativa con vLLM a través del soporte incorporado de Quark, sin flags adicionales más allá de la configuración especulativa.
- Cabeza de confianza para estimar la aceptación de las propuestas generadas.
- No genera texto de forma autónoma, no soporta tool calling ni agentes por sí mismo y no tiene capacidades multimodales: hereda el comportamiento del modelo objetivo únicamente como acelerador.
- Capacidades multilingües: no disponibles como capacidad propia del drafter.

## Casos de uso

- Servicio de chat de baja latencia sobre Qwen3.8-27B: desplegar el modelo objetivo con este drafter en vLLM reduce el tiempo por token en cargas interactivas, donde la latencia percibida es crítica.
- Reducción de coste por token en producción: al aumentar los tokens aceptados por paso, se necesitan menos pasos del modelo de 27B para la misma salida, lo que baja el coste de GPU por petición.
- Despliegue en GPUs con VRAM ajustada: el drafter ocupa 1.2 GB en MXFP4, por lo que cabe junto al modelo objetivo cuantizado en aceleradores donde un drafter en BF16 no dejaría margen.
- Generación de código en pipelines de CI/CD: acelera la producción de parches y documentación técnica con el modelo grande manteniendo exactamente la distribución de salida del objetivo.
- Procesamiento por lotes de documentos largos: combinado con el contexto del modelo objetivo, mejora el throughput en tareas de resumen y extracción sobre grandes volúmenes.
- Evaluación comparativa de técnicas de aceleración: sirve como referencia para medir la tasa de aceptación de DSpark frente a otras propuestas especulativas sobre el mismo modelo base.
- Servicios autohospedados con vLLM: se integra en despliegues existentes de Qwen3.8-27B añadiendo solo el bloque `speculative-config` a la orden de servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptación, *speedup* medido ni comparaciones de throughput.

## Requisitos de hardware

- VRAM para el drafter: aproximadamente 1.2 GB en MXFP4, más el espacio de trabajo de activaciones en MXFP8.
- VRAM total: la del modelo objetivo Qwen3.8-27B (BF16 o cuantizado) más el drafter; en BF16 el objetivo ronda los 54 GB de pesos, por lo que se necesitan GPUs de 80 GB o configuraciones multi-GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para el objetivo en BF16; con un checkpoint cuantizado del objetivo puede intentarse en GPUs de 48 GB.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB junto al modelo objetivo en BF16; sí es viable con cuantizaciones agresivas del objetivo, aunque no hay datos publicados de rendimiento en ese escenario.
- Despliegue: vLLM con soporte Quark y `--speculative-config '{"model":"gaunernst/Qwen3.8-27B-speculator.dspark-MXFP4","num_speculative_tokens":7,"method":"dspark"}'`; no se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gaunernst/Qwen3.8-27B-speculator.dspark-MXFP4 | 1.057.820.417 | no disponible | safetensors MXFP4 | Apache 2.0 | Hugging Face, vLLM |
| RedHatAI/Qwen3.8-27B-speculator.dspark | no disponible | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3.8-27B (modelo objetivo) | 27B (nominal) | no disponible | safetensors | no disponible en la información | Hugging Face |

La comparación relevante es con el drafter original en BF16: esta versión reduce el peso del checkpoint a 1.2 GB y mantiene la misma interfaz de uso, a costa de una posible pérdida de tasa de aceptación por la cuantización a 4 bits, extremo que no está cuantificado en la información disponible.

## Limitaciones y advertencias

- No es un modelo utilizable de forma autónoma: sin el modelo objetivo Qwen3.8-27B no produce salidas válidas.
- La cuantización MXFP4 sin calibración puede degradar la tasa de aceptación del drafter; no se publican métricas que lo cuantifiquen.
- La saturación de valores escalados por encima de 6 en la regla de escala OCP MX puede introducir error en pesos con valores atípicos.
- Sesgos conocidos: no disponibles; al heredar la distribución del modelo objetivo, reproduce los sesgos de este.
- Riesgo de alucinación: equivalente al del modelo objetivo, ya que la verificación preserva su distribución; el drafter no añade corrección factual.
- Idiomas y longitud de contexto del drafter: no disponibles en la información.
- Dependencia de vLLM y de su soporte Quark; no hay garantía de compatibilidad con otros motores de inferencia.
- Repositorio con 17 descargas y 0 likes en el momento de la consulta: validación comunitaria muy limitada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gaunernst/Qwen3.8-27B-speculator.dspark-MXFP4
- Modelo base: https://huggingface.co/RedHatAI/Qwen3.8-27B-speculator.dspark
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentación de AMD Quark: https://quark.docs.amd.com/
