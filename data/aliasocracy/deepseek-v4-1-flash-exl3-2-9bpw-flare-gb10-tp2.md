# aliasocracy/DeepSeek-V4.1-Flash-EXL3-2.9bpw-Flare-GB10-TP2

## Resumen

DeepSeek-V4.1-Flash-EXL3-2.9bpw-Flare-GB10-TP2 es un núcleo de ejecución (runtime core) precompilado y firmado para Hyperflare (`flare`), el motor de inferencia de NVIDIA, preparado por el usuario `aliasocracy`. No es un modelo entrenado desde cero, sino un empaquetado listo para servir del checkpoint cuantizado `Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw` (cuantización EXL3 a 2,90 bits por peso) combinado con las tablas de embeddings Engram sin cuantizar del modelo original `deepseek-ai/DeepSeek-V4.1-Flash-1017`. El objetivo es ejecutar el modelo en dos NVIDIA DGX Spark (GB10, `sm_121`) en paralelo de tensores (`TP=2`) sobre ConnectX-7 RoCEv2, sin Python ni recetas de modelo en los hosts de servicio.

El modelo subyacente es un transformer MoE multimodal (texto e imagen) con una ventana de contexto de 1.048.576 tokens, decodificación especulativa DSpark y capas MTP. El paquete ocupa 395 GiB en el repositorio y requiere unos 198 GiB de NVMe interno por cada Spark (unos 103 GiB de pesos por rango más unos 95 GiB de shard Engram respaldado en disco). Es relevante porque demuestra un despliegue de un MoE multimodal de contexto millón en hardware de escritorio de gama alta (dos DGX Spark), con métricas de rendimiento medidas y publicadas.

La licencia es MIT. La cuantización a 2,90 bpw implica una pérdida de calidad medible frente al checkpoint sin cuantizar, algo que el propio autor advierte explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión), con capas DSpark/MTP y embeddings Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 a 2,90 bpw (`mul1`, `out_scales=always`): expertos MoE enrutados a 3 bits (35 capas) y 2 bits (5 capas), capas DSpark/MTP a 4 bits, proyecciones de atención a 5 bits, expertos compartidos a 4-5 bits, indexador DSA `wk` a 8 bits, LM head a 6 bits, torre de visión nativa, embeddings Engram sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (núcleo Hyperflare `flare`, TP=2) |
| Memoria unificada por host | 121,6 GiB (NVIDIA DGX Spark GB10) |
| Asignación fija de dispositivo | 103,37 GiB por Spark (108,25 GiB cargados en runtime) |
| Capacidad de caché KV | 5.082.624 tokens KV (4,2 GiB, 39.708 páginas) |
| Concurrencia máxima | 8 peticiones concurrentes (`prefill_chunk = 2.048`, `image_concurrency = 1`) |
| Decodificación especulativa | DSpark (`draft_tokens = 7`, verificación adaptativa) |
| Tamaño del repositorio | 395 GiB (102,6 GiB rango 0 + 102,6 GiB rango 1 + 188,8 GiB Engram con sharding por rango) |
| Huella en disco por Spark | ~198 GiB (~103 GiB pesos de rango + ~95 GiB shard Engram) |
| Grafos CUDA capturados | 137 grafos (8.513 kernels, autotune `--autotune-effort default` en SM121) |
| Huella de clave de firma SHA-256 | `4a67923aeb2ea39f682502b8e462eed9fc3b23545bf830c8879661708c7101d3` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE multimodal con torre de visión nativa, atención con indexador DSA y tablas de embeddings Engram. El checkpoint base es `deepseek-ai/DeepSeek-V4.1-Flash-1017` (revisión `1bae0e10`), sobre el que `Mia-AiLab` aplicó una cuantización EXL3 EAQ v1 a 2,90 bpw. Este repositorio añade un núcleo Hyperflare firmado con paralelismo de tensores TP=2, grafos CUDA capturados y decodificación especulativa DSpark (`draft_tokens = 7` con verificación adaptativa) más grafos `--mtp-draft-tokens 0`.

La asignación de bits de la cuantización es heterogénea: los expertos MoE enrutados usan 3 bits en 35 capas (`layers.0-17`, `layers.23-39`) y 2 bits en 5 capas (`layers.18-22`); las capas DSpark/MTP (`mtp.0-2`) usan 4 bits; las proyecciones de atención, 5 bits; los expertos compartidos, 4-5 bits; el indexador DSA `wk`, 8 bits; el LM head, 6 bits; la torre de visión queda en precisión nativa; y las tablas Engram se toman sin cuantizar del checkpoint original (188,8 GiB). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor remite a un informe de fidelidad de cuantización de `Mia-AiLab` (EAQ v1) frente a los pesos originales `1bae0e10`, pero el contenido de ese informe no está incluido en la información disponible.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto (`image-text-to-text`) con torre de visión nativa.
- Ventana de contexto de 1.048.576 tokens, con 5.082.624 tokens KV de capacidad en vivo y 1.202 ranuras de snapshot de prefijo compartido.
- Razonamiento y conocimiento general, con la advertencia de que la cuantización a 2,90 bpw degrada las tareas más duras.
- Decodificación especulativa DSpark con 7 tokens de borrador y verificación adaptativa, más grafos MTP opcionales.
- Servicio con hasta 8 peticiones concurrentes (`prefill_chunk = 2.048`).
- Ejecución en paralelo de tensores TP=2 sobre ConnectX-7 RoCEv2 entre dos DGX Spark.
- Servicio únicamente con el binario nativo `flare`, sin runtime de Python ni receta de modelo.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo acepta imagen y texto y dispone de 1.048.576 tokens de contexto, por lo que puede procesar informes extensos con figuras, tablas escaneadas o capturas en una sola pasada sin trocear el documento.
- Asistente de código sobre repositorios completos: con contexto de un millón de tokens y decodificación DSpark, es viable cargar árboles de proyecto enteros y mantener conversaciones multi-turno sobre el código sin recuperación externa agresiva.
- Procesamiento por lotes en local para equipos pequeños: dos DGX Spark con 121,6 GiB de memoria unificada cada uno permiten servir el modelo en infraestructura propia, con 110,6 tok/s agregados a concurrencia 8.
- Evaluación de investigación sobre cuantización: el paquete publica métricas de aceptación de DSpark y perfiles de memoria, lo que lo hace útil como banco de pruebas reproducible de EXL3 a 2,90 bpw frente al checkpoint sin cuantizar.
- Atención al cliente multimodal con contexto largo: la combinación de visión y contexto millón permite gestionar conversaciones multi-turno con historial extenso e imágenes adjuntas, con hasta 8 peticiones concurrentes.
- Extracción de información de documentos escaneados: la torre de visión nativa más el contexto largo facilitan tareas de OCR estructurado y resumen de expedientes, aunque con `image_concurrency = 1` la concurrencia de imágenes está limitada.
- Despliegue en borde o entornos sin Python: al requerir solo el binario `flare` firmado, encaja en entornos con requisitos de reproducibilidad y cadena de suministro estricta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento de inferencia medidas en dos DGX Spark GB10 con NVMe interno y doble raíl ConnectX-7 RoCEv2:

| Métrica | Valor |
|---|---|
| Prefill en frío, ~5.000 tokens | 3.089 tok/s (TTFT 1,64 s) con DSpark; 3.050 tok/s (1,61 s) sin MTP |
| Prefill en frío, ~20.000 tokens | 3.733 tok/s (TTFT 5,38 s) con DSpark; 3.755 tok/s (5,20 s) sin MTP |
| Prefill en frío, ~80.000 tokens | 3.880 tok/s (TTFT 20,67 s) con DSpark; 3.850 tok/s (20,22 s) sin MTP |
| Decode C=1, por petición | 49,0 tok/s con DSpark; 29,8 tok/s sin MTP |
| Decode C=4, agregado | 78,9 tok/s con DSpark; 75,7 tok/s sin MTP |
| Decode C=8, agregado | 110,6 tok/s con DSpark; 106,1 tok/s sin MTP |
| Aceptación DSpark C=1 | 2,74 tok/ronda (76,3 % profundidad 1) |
| Aceptación DSpark C=8 | 2,26 tok/ronda (67,7 % profundidad 1) |
| Arranque en caliente | 18,0 s (102,6 GiB a ~4,4 GiB/s) |
| Primera distribución multi-host sobre CX7 | ~5,4 min (~198 GiB) |

## Requisitos de hardware

- Hardware objetivo: exactamente 2× NVIDIA DGX Spark (GB10, `sm_121`), con 121,6 GiB de memoria unificada por host y TP=2 sobre ConnectX-7 RoCEv2 de doble raíl.
- Asignación fija: 103,37 GiB por Spark; 108,25 GiB cargados en runtime, dejando ~3,8-4,1 GiB de `MemAvailable` para el sistema operativo.
- Almacenamiento: ~198 GiB de NVMe interno por Spark (~103 GiB de pesos de rango y ~95 GiB de shard Engram). El autor advierte explícitamente de no usar SSD USB externo, porque cada Spark emite decenas de miles de lecturas aleatorias de 4 KiB al disco Engram por lote de decodificación.
- Cabe en GPU de consumo: no disponible; el núcleo está compilado para `sm_121` (GB10) y no se documenta soporte para RTX 4090 ni otras GPU de consumo.
- Opciones de despliegue: binario nativo `flare` de Hyperflare (`NVIDIA/hyperflare-inference`); no requiere Python, receta de modelo ni recompilación en los hosts de servicio. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; TTFT de 1,64 s para ~5.000 tokens y 20,67 s para ~80.000 tokens; decode de 49,0 tok/s por petición a C=1 y 110,6 tok/s agregados a C=8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-EXL3-2.9bpw-Flare-GB10-TP2 (este) | no disponible (MoE) | 1.048.576 | 49,0 tok/s C=1; 110,6 tok/s C=8 (2× DGX Spark) | MIT | Hugging Face, núcleo Hyperflare TP=2 |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base sin cuantizar) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los checkpoints base como para establecer una comparativa cuantitativa con alternativas de la misma categoría. Los dos modelos listados son los checkpoints de origen declarados en la model card, no alternativas independientes.

## Limitaciones y advertencias

- La cuantización a 2,90 bpw no es sin pérdidas: el autor advierte de una reducción de calidad medible frente al checkpoint sin cuantizar, especialmente en razonamiento difícil y tareas de conocimiento. Cinco capas (`layers.18-22`) tienen expertos MoE enrutados a solo 2 bits.
- Dependencia estricta de hardware: solo funciona en 2× DGX Spark GB10 (`sm_121`) con TP=2; no hay rutas de despliegue documentadas para otras GPU.
- Requisito de almacenamiento crítico: el shard Engram respaldado en disco genera decenas de miles de lecturas aleatorias de 4 KiB por lote de decodificación; usar SSD USB externo degrada gravemente el rendimiento.
- Margen de memoria del sistema muy ajustado: ~3,8-4,1 GiB de `MemAvailable` tras cargar el modelo.
- Concurrencia de imágenes limitada a 1 (`image_concurrency = 1`).
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; cabe esperar el comportamiento típico de un modelo de lenguaje, agravado por la cuantización.
- Licencia MIT: permite uso comercial, pero el usuario debe asumir la degradación de calidad y verificar la idoneidad del checkpoint cuantizado para su caso de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria publicada.
- La información de parámetros totales y activos no está disponible, por lo que no se puede estimar el tamaño real del modelo ni planificar VRAM alternativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aliasocracy/DeepSeek-V4.1-Flash-EXL3-2.9bpw-Flare-GB10-TP2
- Checkpoint cuantizado de origen: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Motor de inferencia Hyperflare: https://github.com/NVIDIA/hyperflare-inference
