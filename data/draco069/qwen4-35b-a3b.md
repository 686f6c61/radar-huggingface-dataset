# Draco069/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por Draco069 en Hugging Face bajo licencia Apache 2.0. Segun la model card, pertenece a la familia Qwen4 y emplea una arquitectura híbrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) con 256 expertos y 8 activos por token. El modelo declara 35B de parametros activos mas 20B en embeddings n-gram y 2B en un modulo MTP, aunque los pesos reales en safetensors suman 56.823.261.843 parametros totales.

El modelo resuelve tareas de razonamiento de largo horizonte, agentes autonomos y generacion de codigo con soporte de vision, apuntando a flujos de trabajo profesionales como desarrollo frontend, modelado 3D o automatizacion de procesos. Su principal reclamo es una ventana de contexto nativa de 1.048.576 tokens con una huella de cache reducida gracias a la atencion lineal, lo que lo hace atractivo para despliegues self-hosted de alto rendimiento.

Es relevante ahora porque la model card lo presenta como parte de la expansion de la serie abierta Qwen4, que hereda tecnicas del modelo insignia Qwen4-Max. No obstante, el repositorio tiene cero descargas y cero likes, y no se han publicado resultados numericos de benchmarks en la informacion disponible, por lo que su validacion practica queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con vision encoder; hibrido de Gated DeltaNet (atencion lineal) y Qwen Sparse Attention; MoE con 256 expertos |
| Parametros totales | 56.823.261.843 (safetensors); la model card declara 35B activos + 20B n-gram + 2B MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 40 capas con un patron de 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). La dimension oculta es 2048. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, 8 enrutados y 1 compartido, con dimension intermedia de 512. Incorpora ademas un residual con compuerta de 4 ramas y rango de cuello de botella 256, embeddings n-gram de 10 millones de bigramas/trigramas en la capa 2, y una capa MTP entrenada con multiples pasos.

La model card indica que el modelo ha pasado por pre-entrenamiento y post-entrenamiento, pero no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las innovaciones tecnicas declaradas son la combinacion de atencion lineal y dispersa para reducir la huella de cache en secuencias largas, los embeddings n-gram para mejorar la calidad sin coste adicional de computo, y la capa MTP para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, orientado a tareas agenticas sostenidas.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante vision encoder.
- Generacion de codigo, con enfasis declarado en frontend, modelado 3D y desarrollo de videojuegos.
- Soporte de tool calling y function calling, segun la orientacion a agentes de la model card.
- Razonamiento multi-paso y ejecucion de tareas prolongadas en entornos profesionales.
- Eficiencia de tokens mejorada: menos rondas de interaccion y modos de pensamiento mas concisos por nivel de esfuerzo.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking) con niveles de esfuerzo diferenciados, segun la model card.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 1.048.576 tokens permite mantener conversaciones multi-turno con historiales extensos y documentacion adjunta sin truncar contexto.
- Generacion de codigo en produccion: el soporte de tool calling y su integracion con vLLM, SGLang y TokenSpeed facilitan su inclusion en pipelines de CI/CD para revision y generacion de parches.
- Agentes autonomos de largo horizonte: el diseno para tareas sostenidas y los benchmarks citados de Terminal Bench y APEX-Agents lo orientan a automatizacion de flujos de trabajo de varias horas.
- Desarrollo frontend asistido: la combinacion de vision y codigo permite interpretar capturas o mockups y generar componentes de interfaz coherentes.
- Analisis de documentos extensos con imagenes: informes, contratos o manuales tecnicos de cientos de miles de tokens que incluyen figuras y tablas pueden procesarse en una sola pasada.
- Modelado 3D y prototipado de videojuegos: la model card menciona soporte para software profesional y herramientas creativas, adecuado para generar scripts y descripciones de escenas.
- Despliegue self-hosted con coste controlado: con 3B de parametros activos por token, es viable en infraestructura propia para equipos que no pueden usar APIs externas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en formato textual en la informacion proporcionada.

No se han publicado resultados de benchmarks en formato tabular en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823.261.843 parametros totales en safetensors, la carga en precision completa requiere aproximadamente 114 GB, lo que excede cualquier GPU consumer.
- En cuantizacion de 8 bits se estiman unos 57 GB, y en 4 bits unos 28-30 GB, aunque estos calculos son estimaciones y no cifras oficiales.
- GPU recomendadas: no disponible en la model card. Por tamano, un despliegue en precision completa requiere multiples A100/H100 (80 GB) o soluciones multi-GPU.
- Cabe en consumer GPU solo con cuantizacion agresiva (4 bits) en tarjetas de 32 GB o mas, como RTX 5090; no se confirma compatibilidad oficial.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B activos, 3B activos por token (56,8B totales) | 1.048.576 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-Max | no disponible | no disponible | no disponible | Referenciado en blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Mencionado en la model card |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no tiene descargas ni likes, y no se han publicado resultados numericos de benchmarks verificables en la informacion disponible.
- La model card no especifica el numero de tokens de entrenamiento ni la composicion del dataset, lo que impide evaluar cobertura y sesgos.
- No se detallan los idiomas soportados, por lo que el rendimiento en castellano es desconocido.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la ausencia de evaluaciones publicas.
- La discrepancia entre los 35B declarados y los 56,8B reales en safetensors debe tenerse en cuenta al planificar recursos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar la procedencia de los datos de entrenamiento antes de un despliegue en produccion.
- El contexto de 1M tokens puede degradar la calidad en el extremo de la ventana si no se gestiona adecuadamente el presupuesto de atencion dispersa.

## Enlaces

- Hugging Face: https://huggingface.co/Draco069/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
