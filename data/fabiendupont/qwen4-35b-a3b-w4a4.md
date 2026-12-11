# fabiendupont/Qwen4-35B-A3B-W4A4

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales de los que solo se activan 3.000 millones por token, lo que lo situa en la gama de modelos eficientes para inferencia. La ficha que nos ocupa, `fabiendupont/Qwen4-35B-A3B-W4A4`, es una cuantizacion W4A4 (pesos y activaciones a 4 bits) del modelo base `Qwen/Qwen4-35B-A3B`, publicada por un tercero y compatible con transformers y motores de servicio como vLLM o SGLang.

La arquitectura combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un esquema hibrido de 40 capas, e incorpora embeddings de n-gramas de gran tamano (hasta 10 millones de bigramas y trigramas) que mejoran la calidad sin incrementar el coste computacional. El contexto nativo alcanza 1.048.576 tokens, pensado para tareas de agente de largo horizonte, generacion de codigo y flujos de trabajo profesionales con documentos extensos.

El modelo es relevante porque representa la generacion Qwen4 orientada a eficiencia: pocos parametros activos, ventana de contexto de un millon de tokens y soporte multimodal imagen-texto. Esta version cuantizada reduce el peso del repositorio a 46,9 GB frente a los aproximadamente 113 GB que ocuparian los pesos en bf16, facilitando el despliegue en infraestructura mas modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con MoE |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido, de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | W4A4 (pesos y activaciones a 4 bits, compressed-tensors); segun tags, tambien 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). La dimension oculta es 2048. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimension de cabeza 256, RoPE de dimension 64 y un indice MQA con 4 cabezas de consulta y 1 compartida, con presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. Ademas incorpora un residual con puerta de 4 ramas y rango de cuello de botella 256, y una capa MTP (Multi-Token Prediction) entrenada con multiples pasos.

El entrenamiento incluye fases de preentrenamiento y postentrenamiento. La model card menciona el uso de tecnicas de entrenamiento alineadas con la serie Qwen4-Max y destaca mejoras en eficiencia de tokens, con razonamiento mas conciso en cada nivel de esfuerzo. No se detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset. Los embeddings de n-gramas (10 millones de bigramas y trigramas en la capa 2) son una innovacion destacable que mejora la calidad sin coste adicional de computo ni memoria de acelerador.

## Capacidades

- Generacion de texto y razonamiento de proposito general en contexto largo.
- Comprension de imagenes y texto (pipeline image-text-to-text con codificador de vision).
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: planificacion multi-paso y ejecucion sostenida de tareas.
- Soporte de tool calling y function calling (integrado en la API oficial de Qwen Cloud).
- Modo de razonamiento con niveles de esfuerzo configurables y etiquetas think.
- Capacidades multilingues: la model card no detalla la lista de idiomas; no disponible.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.

## Casos de uso

- Atencion al cliente automatizada: con un millon de tokens de contexto, el modelo puede mantener historiales de conversacion muy largos y consultar bases de conocimiento completas sin truncar, reduciendo la perdida de informacion en dialogos multi-turno.
- Generacion de codigo en produccion: su soporte de tool calling permite integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatica de errores, con un coste de inferencia bajo gracias a los 3B parametros activos.
- Agentes autonomos de largo horizonte: tareas que requieren decenas de pasos (investigacion, automatizacion de flujos ofimaticos, gestion de incidencias) se benefician del contexto extendido y de la capa MTP para acelerar la decodificacion.
- Analisis de documentos extensos con imagenes: informes, contratos o manuales tecnicos de cientos de paginas junto con diagramas y capturas, procesados en una sola pasada gracias al codificador de vision y al contexto de 1M tokens.
- Desarrollo frontend y creativo: generacion de interfaces, maquetacion y codigo de videojuegos o escenas 3D, donde la model card reporta mejoras especificas.
- Asistente de conocimiento profesional: resumen y extraccion de informacion en flujos de trabajo industriales y profesionales (benchmark Work360), con niveles de esfuerzo ajustables para equilibrar latencia y calidad.
- Despliegue local en infraestructura propia: la cuantizacion W4A4 reduce el peso a 46,9 GB y permite servir el modelo en una sola GPU de 80 GB, algo inviable con los pesos en bf16.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en formato texto en la informacion proporcionada. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 46,9 GB en W4A4; se recomienda al menos 48-50 GB de VRAM para pesos mas cache KV y overhead, aunque el contexto de 1M tokens incrementa la memoria de cache de forma significativa.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o GPU con 48 GB o mas para despliegues con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) solo con cuantizaciones mas agresivas y contextos reducidos; la version W4A4 no cabe holgadamente en 24 GB.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed (recomendados para produccion y alto throughput).
- Latencia y throughput: no disponibles en la informacion proporcionada; la arquitectura con 3B activos y MTP esta disenada para alta eficiencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este, cuantizado W4A4) | 56,8B / 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base bf16) | 35B / 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | API / blog Qwen |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A4 puede degradar la calidad respecto al modelo base en bf16, especialmente en tareas de razonamiento matematico y generacion de codigo; conviene validar en el caso de uso concreto.
- Es un repositorio de terceros (`fabiendupont`), no oficial de Qwen; la trazabilidad y el soporte son limitados (0 descargas, 0 likes en el momento de la consulta).
- Riesgo de alucinacion inherente a los modelos generativos, agravado en contextos muy largos donde la atencion dispersa puede omitir informacion relevante.
- La lista de idiomas soportados no esta disponible en la informacion proporcionada; no se puede garantizar calidad multilingue fuera del ingles y chino sin evaluacion previa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados deben verificarse contra los terminos de Qwen.
- El contexto de 1M tokens exige una gestion cuidadosa de la memoria KV; en produccion puede ser necesario limitar la ventana efectiva para controlar costes.
- No se han publicado cifras de latencia ni throughput para esta cuantizacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fabiendupont/Qwen4-35B-A3B-W4A4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook SGLang Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
