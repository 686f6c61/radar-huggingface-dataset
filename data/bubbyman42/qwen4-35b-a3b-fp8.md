# Bubbyman42/Qwen4-35B-A3B-FP8

## Resumen

Bubbyman42/Qwen4-35B-A3B-FP8 es una version cuantizada en FP8 del modelo Qwen4-35B-A3B de Qwen (Alibaba), un modelo de lenguaje causal multimodal con vision encoder y arquitectura MoE (Mixture of Experts) de tipo disperso. El modelo base cuenta con 35.000 millones de parametros de los que solo se activan 3.000 millones por token, a los que se suman 20.000 millones de parametros de n-gram embeddings y 2.000 millones correspondientes a un modulo MTP (Multi-Token Prediction). Esta pensado para despliegue autoalojado eficiente y aplicaciones agenticas de largo horizonte.

La arquitectura Qwen4 combina linear attention (Gated DeltaNet) con sparse attention, lo que reduce la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo gestiona entradas de imagen y texto, y el modulo MTP acelera la generacion. Esta variante FP8 reduce el peso del repositorio a 60,2 GB frente a los pesos en precision completa, facilitando su ejecucion con motores de inferencia compatibles.

Su relevancia radica en ofrecer capacidades de nivel frontier (razonamiento agentico, codigo, vision, contexto de un millon de tokens) con un coste de activacion de solo 3B parametros por token, bajo licencia Apache 2.0, lo que lo hace atractivo para investigadores y equipos que quieren evaluar o desplegar modelos de ultima generacion en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)) con vision encoder y modulo MTP |
| Parametros totales | 35.000 millones activables + 20.000 millones en n-gram embeddings + 2.000 millones en MTP (56.823.261.843 en metadatos del Hub) |
| Parametros activos | 3.000 millones (MoE: 8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | FP8 (esta variante); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers); compatible con vLLM, SGLang, TokenSpeed y otros |

Datos arquitectonicos adicionales: hidden dimension 2048, token embedding de 248.320 (padded), 40 capas, n-gram embedding de 10.000.000 (bigramas/trigramas en capa 2), Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dimension 128), Qwen Sparse Attention con 16 cabezas Q y 2 KV (dimension 256, RoPE 64) e indexer MQA de 4 cabezas Q y 1 KV compartida (dimension 128) con presupuesto de 512 bloques o 2048 tokens. Gated Residual de 4 ramas con bottleneck de rango 256.

## Arquitectura y entrenamiento

Qwen4-35B-A3B se construye sobre un transformer hibrido que intercala bloques de Gated DeltaNet (linear attention con estado recurrente) y bloques de Qwen Sparse Attention, cada uno seguido de una capa MoE. El patron de layout es 10 repeticiones de 3 bloques Gated DeltaNet-MoE por cada bloque Sparse Attention-MoE. La atencion dispersa emplea un indexer MQA con presupuesto de 512 bloques (2048 tokens), reduciendo el coste de atencion en secuencias largas. Los n-gram embeddings (10 millones de bigramas/trigramas en la capa 2) mejoran la calidad sin incrementar computo ni memoria.

El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el numero de tokens ni la composicion del dataset ni si se emplearon RLHF o DPO. El modulo MTP de 1 capa, entrenado con multiples pasos, funciona como mecanismo de decodificacion especulativa para acelerar la generacion; una actualizacion del 7 de diciembre de 2026 lo mejoro sin cambios en los pesos principales. Ademas, incorpora Gated Residual (4 ramas, bottleneck 256) y una takse de vision encoder para entradas multimodales.

## Capacidades

- Generacion de texto, razonamiento y conocimiento general en el rango de los 35B activables con 3B activos.
- Generacion y comprension de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text con vision encoder).
- Tool calling y function calling para integracion con APIs y herramientas externas.
- Capacidades agenticas de largo horizonte: ejecucion de tareas multi-paso sostenidas, con mejoras de eficiencia en tokens y menos rondas de interaccion.
- Contexto nativo de 1.048.576 tokens para tareas sobre documentos extensos y conversaciones largas.
- Modo de razonamiento con niveles de esfuerzo diferenciados (thinking) segun la model card.
- Decodificacion especulativa mediante el modulo MTP para acelerar la generacion.
- Entendimiento de graficos y documentos visuales (benchmark ChartoGraphy).
- Capacidades multilingues: no disponible el detalle de idiomas.

## Casos de uso

- Desarrollo de frontend asistido: el modelo puede generar componentes de interfaz, HTML, CSS y JavaScript combinando vision y codigo, y usarse en pipelines de generacion de prototipos con contexto de 1M tokens para absorber repositorios completos.
- Automatizacion agentica de flujos de trabajo: con tool calling y razonamiento multi-paso, puede actuar como agente que ejecuta tareas largas de oficina (analisis de documentos, generacion de informes) con menor consumo de tokens que modelos densos equivalentes.
- Atencion al cliente multi-turno: la ventana de 1.048.576 tokens permite retener historiales largos y contexto documental sin truncar, contribuyendo a respuestas coherentes en conversaciones prolongadas.
- Analisis de documentos extensos e imagenes: al soportar image-text-to-text y contexto de un millon de tokens, sirve para extraer informacion de informes, facturas o expedientes escaneados junto a textos muy largos.
- Despliegue autoalojado en produccion: con pesos FP8, compatibilidad con vLLM, SGLang y TokenSpeed, y solo 3B parametros activos, es adecuado para servicios de inferencia con alta concurrencia en hardware propio.
- Generacion de codigo en CI/CD: puede integrarse en pipelines que revisen pull requests, generen tests o propongan parches usando tool calling y un contexto amplio del codigo.
- Investigacion en modelos dispersos y agentes: util para estudiar arquitecturas hibridas linear/sparse attention y el impacto del MTP en la velocidad de generacion.
- Asistentes de escritorio o IDE local: el tamano y la licencia Apache 2.0 permiten empaquetarlo en aplicaciones locales con inferencia en GPU de gama alta.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en el texto de la informacion proporcionada.

| Benchmark | Qwen4-35B-A3B | Referencia |
|---|---|---|
| Terminal Bench 4.1 | no disponible (imagen no extraida) | Artificial Analysis |
| FrontierCode-AA 2.0 | no disponible (imagen no extraida) | Artificial Analysis |
| AA-Briefcase v1.1 | no disponible (imagen no extraida) | Artificial Analysis |
| AutomationBench-AA | no disponible (imagen no extraida) | Artificial Analysis |
| APEX-Agents v1.1 | no disponible (imagen no extraida) | Mercor leaderboard |
| Work360 | no disponible (imagen no extraida) | Benchmark interno |
| ChartoGraphy | no disponible (imagen no extraida) | min_pixels 4096x32x32 |

No se han publicado resultados numericos de benchmarks en el texto disponible de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan aproximadamente 60,2 GB en disco, por lo que en GPU se requiere roughly 60-65 GB de VRAM para cargar pesos y cache KV, sin contar batch adicional. El modelo base en BF16 requeriria mas del doble.
- GPU recomendadas: H100 80GB, A100 80GB, H200 o configuraciones multi-GPU (por ejemplo, 2 x L40S 48GB o 2 x A100 40GB) para cargar los pesos completos en FP8.
- Consumidores: no cabe en una RTX 4090 (24GB) ni en una RTX 5090 (32GB) en FP8 completo; requeriria cuantizaciones mas agresivas (GGUF Q4/Q5) no proporcionadas en esta variante. En una sola RTX 4090 solo cabria con cuantizacion agresiva adicional y offloading.
- Opciones de despliegue: vLLM, SGLang, TokenSpeed, Transformers; la model card recomienda motores de serving dedicados para produccion.
- Latencia y throughput estimados: no disponibles; la model card indica que varian significativamente segun el framework y recomienda usar las ultimas versiones. El modulo MTP aporta aceleracion de generacion via decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Vision | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Si | Hugging Face |
| Bubbyman42/Qwen4-35B-A3B-FP8 (esta ficha) | 35B + 20B + 2B (FP8) | 3B | 1.048.576 | Apache 2.0 | Si | Hugging Face (0 descargas) |
| Qwen4-Max (flagship) | no disponible | no disponible | no disponible | no disponible | no disponible | API/cloud Qwen |

No se dispone de datos de benchmarks ni de especificaciones de otras alternativas comparables en la informacion proporcionada, por lo que no es posible completar la comparativa con cifras de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; los modelos entrenados con grandes volumenes de datos web suelen heredar sesgos.
- Riesgo de alucinacion: no se documenta una evaluacion especifica, aunque el razonamiento agentico de largo horizonte puede acumular errores en tareas multi-paso.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se detalla el soporte multilingue ni los idiomas cubiertos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de Qwen Cloud si se usa la API oficial.
- Es una cuantizacion FP8 realizada por un usuario de la comunidad (Bubbyman42, 0 descargas, 0 likes): no hay validacion externa publicada de la fidelidad respecto al modelo base.
- El repositorio fue creado y actualizado el 31 de diciembre de 2026, por lo que su madurez y soporte comunitario son limitados.
- El modo thinking y los niveles de esfuerzo pueden incrementar la latencia y el coste de tokens; la model card afirma que Qwen4 reduce el pensamiento por ronda.
- La model card recomienda motores dedicados (vLLM, SGLang, TokenSpeed) y las ultimas versiones para un rendimiento optimo; otras combinaciones pueden degradar el throughput.

## Enlaces

- Hugging Face: https://huggingface.co/Bubbyman42/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Qwen4-35B-A3B Overview: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
