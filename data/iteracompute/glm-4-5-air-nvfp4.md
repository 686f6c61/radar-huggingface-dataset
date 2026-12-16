# IteraCompute/GLM-4.5-Air-NVFP4

## Resumen

IteraCompute/GLM-4.5-Air-NVFP4 es una versión cuantizada en NVFP4 (W4A16) del modelo GLM-4.5-Air de zai-org, un transformer MoE de 106.000 millones de parámetros totales con 12.000 millones activos por token. La cuantización reduce el checkpoint de 205,77 GiB en BF16 a 72,17 GiB (un 64,9 % menos), lo que permite servir el modelo en una única GPU de 80 GB (H100/A100) o en una RTX PRO 6000 Blackwell de 96 GB, en lugar de requerir cuatro GPU de 80 GB.

La propuesta de IteraCompute es una cuantización selectiva: solo se cuantizan las proyecciones de expertos y la MLP densa de la capa 0 (17.283 matrices), manteniendo en BF16 nativo todas las capas de atención (46 capas), los expertos compartidos, los routers MoE, las normas RMSNorm, los embeddings y la cabeza de predicción multi-token (MTP) de la capa 46. El resultado es un checkpoint con una fidelidad media de 20,437 dB de SQNR, orientado a despliegues de razonamiento, agentes y generación de código con contexto de 128K.

Es relevante porque demuestra que un MoE fronterizo de más de 100.000 millones de parámetros puede caber en una sola GPU sin sacrificar las partes sensibles del modelo (atención y routing), lo que reduce drásticamente el coste de infraestructura para inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Glm4MoeForCausalLM), 46 capas de backbone + 1 capa MTP inline, 128 expertos enrutados + 1 experto compartido por capa |
| Parámetros totales | 106B (106.000 millones) |
| Parámetros activos | 12B (12.000 millones) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantización | NVFP4 E2M1 (group_size=16) con escalas de bloque FP8-E4M3, W4A16; atención, expertos compartidos, routers, MTP y embeddings en BF16 nativo |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (formato compressed-tensors, 17 shards, 52.895 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 46 capas de backbone más una capa adicional de Multi-Token Prediction (MTP) en la capa 46, que actúa como cabeza especulativa para decodificación acelerada. Cada capa MoE dispone de 128 expertos enrutados y un experto compartido, con enrutamiento mediante `mlp.gate` y `e_score_correction_bias`. El contexto nativo es de 128K tokens.

La cuantización de IteraCompute aplica NVFP4 (W4A16) exclusivamente a las 17.283 matrices de expertos y a la MLP densa de la capa 0 (45 capas MoE × 128 expertos × `{gate_proj, up_proj, down_proj}` más la MLP densa), con escalas de bloque FP8-E4M3 y `weight_global_scale` co-fusionada de forma idéntica en bits para `gate_proj` y `up_proj`. Todo el resto del modelo permanece en BF16: las 46 capas de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj` y sesgos QKV), los 45 expertos compartidos, los 45 routers, la capa MTP completa, los embeddings no ligados (`embed_tokens` y `lm_head` de 151,5K) y todas las RMSNorm. El proceso se realizó mediante cuantización en streaming desde el commit fijado `a24ceef6ce4f3536971efe9b778bdaa1bab18daa`, con validación estructural y sumas SHA256 verificables. No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 128K tokens.
- Razonamiento (modo thinking, con etiquetas think) y razonamiento multi-paso.
- Generación de código y tareas de programación (el modelo base está etiquetado como "coding").
- Capacidades agénticas: soporte de tool calling / function calling y flujos de agentes.
- Multilingüe: inglés, chino y otros idiomas (etiqueta "multilingual").
- Decodificación especulativa mediante la capa MTP de la capa 46, preservada en BF16.
- No se han documentado capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de 128K tokens, lo que permite mantener el historial completo de una sesión larga sin truncar; el despliegue en una sola H100 reduce el coste por instancia.
- Generación de código en producción: soporta tool calling y razonamiento, por lo que puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o corrección automática de errores.
- Agentes autónomos multi-paso: la combinación de razonamiento, tool calling y ventana de 128K lo hace adecuado para agentes que ejecutan cadenas de herramientas y mantienen estado extenso.
- Asistentes de análisis documental en inglés y chino: el contexto de 128K permite procesar informes o contratos completos en una sola pasada, con soporte nativo de ambos idiomas.
- Servicio de inferencia en una sola GPU: al ocupar 72,17 GiB, puede desplegarse en una H100 de 80 GB o una RTX PRO 6000 de 96 GB con vLLM, evitando la infraestructura de cuatro GPU del BF16.
- Evaluación e investigación de cuantización: el checkpoint incluye artefactos de validación (SHA256SUMS, quantization-run.json) que permiten reproducir y auditar el proceso de cuantización en estudios de fidelidad NVFP4.
- Despliegue en estaciones de trabajo Blackwell: la RTX PRO 6000 de 96 GB permite ejecutar el modelo en local para prototipado de agentes y código antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica de calidad reportada es la fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio (lineal) | 20,437 dB |
| SQNR mínimo | 20,41 dB |
| RMSE | ≈ 9,51 % |
| Tamaño del checkpoint | 72,17 GiB (77,50 GB) |
| Reducción frente a BF16 | -64,9 % (desde 205,77 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 72,17 GiB de pesos; con overhead de KV cache y activaciones, se recomienda una GPU de 80 GB o superior para contexto largo.
- GPU recomendadas: 1× H100 de 80 GB, 1× A100 de 80 GB, 1× RTX PRO 6000 Blackwell de 96 GB, o 2× GPU de 48 GB.
- Cabe en GPU consumer: no en tarjetas de 24 GB; sí en configuraciones de 2× 48 GB (por ejemplo, dos RTX 6000 Ada o similares).
- Opciones de despliegue: vLLM (librería declarada del repo, con soporte compressed-tensors), y presumiblemente backends compatibles con NVFP4 en Blackwell; no se documentan llama.cpp ni Ollama para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/GLM-4.5-Air-NVFP4 | 106B totales / 12B activos | 128K | 72,17 GiB | MIT | Cuantización NVFP4 W4A16, SQNR 20,437 dB, 1× 80 GB |
| zai-org/GLM-4.5-Air (BF16) | 106B totales / 12B activos | 128K | 205,77 GiB | MIT | Modelo base sin cuantizar, requiere 4× 80 GB |
| IteraCompute/GLM-4.5-Air-MXFP4 | 106B totales / 12B activos | 128K | 69,27 GiB | MIT | Variante MXFP4, SQNR 18,999 dB, compatible con Blackwell, Marlin y ROCm |

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión en las proyecciones de expertos (RMSE ≈ 9,51 %); aunque la atención y el routing están en BF16, el rendimiento real frente al BF16 no está verificado con benchmarks.
- El formato NVFP4 está orientado a GPU NVIDIA Blackwell (RTX PRO 6000, B200) y H100; en hardware sin soporte nativo de FP4 puede requerir kernels específicos o no funcionar.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos de evaluación que cuantifiquen este riesgo en la versión cuantizada.
- El soporte multilingüe está declarado para inglés, chino y "multilingual", pero no se detallan los idiomas adicionales ni su calidad.
- La licencia MIT permite uso comercial, pero el modelo base proviene de zai-org y conviene verificar las condiciones del modelo original.
- El repositorio tiene muy pocas descargas y likes (1 descarga, 0 likes en el momento de la consulta), por lo que la validación comunitaria es limitada.
- No se dispone de información sobre sesgos conocidos del modelo base ni sobre el entrenamiento (datos, RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/GLM-4.5-Air-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- Variante MXFP4: https://huggingface.co/IteraCompute/GLM-4.5-Air-MXFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
