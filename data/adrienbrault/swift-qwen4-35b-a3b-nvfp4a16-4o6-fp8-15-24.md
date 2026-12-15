# AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24

## Resumen

Swift-Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24 es una cuantización de precisión mixta calibrada por activaciones del modelo ukisai/Swift-Qwen4-35B-A3B, un ajuste fino de Qwen/Qwen4-35B-A3B orientado a eficiencia de tokens. Lo publica AdrienBrault y combina expertos enrutados en NVFP4 W4A16 (inicializados con el metodo Four-Over-Six y refinados con sign-SGD consciente de activaciones) en las capas 0-14 y 25-39, con expertos en FP8 E4M3 sin datos en las capas 15-24, mientras conserva en BF16 exacto la atención, GDN, router, expertos compartidos, visión, lm_head y MTP.

El resultado ocupa 50,43 GB en total, de los cuales 29,9 GB residen en VRAM y 20,5 GB (tabla PLE de n-gramas de 20B) en RAM del host. Según la model card, mantiene una divergencia KL de 0,0163 nats en el corpus congelado y 0,0348 nats en el muestreado frente al BF16 de referencia, con una tasa de acuerdo top-1 superior al 95 %. Su relevancia radica en que permite servir un MoE multimodal de gran contexto (512K) en dos RTX 5090 con decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, con capas GDN y atención; pipeline image-text-to-text) |
| Parametros totales | No disponible (el recuento del repo no está verificado; el nombre indica 35B totales y 3B activos) |
| Parametros activos | No disponible (el nombre sugiere A3B, 3B activos) |
| Longitud de contexto | 524.288 tokens (512K), según la receta de servicio |
| Tipos de cuantizacion | NVFP4 W4A16 (grupo 16), FP8 E4M3 por canal y por tensor, BF16 sin cambios; formato compressed-tensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (85.867 tensores), librería vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con capas GDN (atención lineal) y expertos enrutados, más un módulo de visión y MTP. La cuantización se aplica solo a los expertos enrutados: las capas 0-14 y 25-39 usan NVFP4 W4A16 inicializado con Four-Over-Six (4/6) y refinado mediante sign-SGD consciente de activaciones de 30 capas (300 pasos, selección por validación por experto) sobre 779 ejemplos públicos de calibración estrictamente disjuntos de la evaluación (1,19M tokens, sin solapamiento de 13-gramas con los corpus de evaluación). Las capas 15-24 se cuantizan a FP8 E4M3 sin datos, con escala por canal.

Todos los tensores BF16 (atención, GDN, router, expertos compartidos, visión, lm_head y MTP) son copias idénticas bit a bit del upstream. La tabla PLE de n-gramas (20B, 128 shards) se almacena en FP8 E4M3 con escala por tensor y se ubica en RAM del host. El proceso es reproducible mediante los scripts `calib_v1.py`, `sgd_experts.py` y `quantize_fp8.py` incluidos en `recipe/`.

## Capacidades

- Generación de texto y razonamiento en modo estándar y con etiquetas think (el parser de razonamiento `qwen4` está soportado en vLLM).
- Generación de código y matemáticas, con KL especialmente baja en las categorías `math` (0,0070) y `tool` (0,0095).
- Tool calling y function calling nativos (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Flujos agénticos multi-paso gracias a la ventana de 512K tokens y a la baja degradación en categorías `tool-think`.
- Entrada de imagen y texto (pipeline image-text-to-text, módulo de visión en BF16).
- Multilingüe: no disponible en la información proporcionada.
- Decodificación especulativa con borrador DFlash2 en la receta de servicio publicada.

## Casos de uso

- Atención al cliente automatizada: con 512K tokens de contexto y 3,19M tokens de pool KV en GPU, puede mantener conversaciones multi-turno muy largas con historial completo y tool calling para consultar sistemas internos.
- Generación de código en producción: el modelo conserva un KL de 0,0174 en `code` y 0,0259 en `code-think`, y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para revisión, parcheo y ejecución de herramientas.
- Asistentes de razonamiento matemático: la categoría `math` muestra un KL de 0,0070 y 98,30 % de acuerdo top-1, adecuado para resolución de problemas con trazas de razonamiento.
- Agentes autónomos con muchas herramientas: el KL de 0,0095 en `tool` y 99,16 % top-1 lo hacen apto para selección de funciones y encadenamiento de llamadas.
- Análisis de documentos e imágenes: al ser image-text-to-text con contexto de 512K, puede procesar capturas, diagramas o PDFs extensos junto a texto.
- Servicio de alto rendimiento en hardware de consumo: con dos RTX 5090 en TP2 alcanza hasta 4.930 tok/s agregados en `ceiling@c16` y 18.061 tok/s de prefill a 501K, útil para despliegues on-premise.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de NVFP4 frente a BF16 en cargas reales de chat, código y herramientas.

## Benchmarks y rendimiento

Divergencia KL frente a ukisai/Swift-Qwen4-35B-A3B@b4be5d49 en BF16 (TP4):

| Checkpoint | Tamano / KV | Frozen KL (Top-1) | Sampled KL (Top-1) | tool KL (Top-1) | code (smp) | math (smp) |
|---|---|---|---|---|---|---|
| Este checkpoint (p10 + 30L SGD) | 50,43 GB / 3,19M | 0,0163 (95,34 %) | 0,0348 (95,09 %) | 0,0095 (99,16 %) | 0,0174 | 0,0070 |
| p10 sin datos previo (68c6a494) | 50,43 GB / 3,19M | 0,0172 (95,58 %) | 0,0369 (95,03 %) | 0,0192 | 0,0201 | 0,0083 |
| Hermano W4A16 puro (4o6, d2c6c824) | 46,87 GB / 3,67M | 0,0184 (95,46 %) | 0,0428 (94,66 %) | 0,0097 | 0,0215 | 0,0096 |

KL por categoría (23.482 tokens, |Δ logprob| medio 0,0882): `tool` 0,0095 (99,16 %), `tool-think` 0,0133 (95,98 %), `math` 0,0070 (98,30 %), `math-think` 0,0119 (97,62 %), `code` 0,0174 (97,14 %), `code-think` 0,0259 (94,60 %), `chat` 0,0687 (91,31 %), `chat-think` 0,0847 (91,10 %).

Rendimiento servido en 2× RTX 5090, TP2, contexto 512K, KV NVFP4 y DFlash2 (puerta de contrato 46/46 PASS):

| Celda | p50 por stream (tok/s) | Agregado (tok/s) | Prefill (tok/s) | TTFT p50 (s) |
|---|---|---|---|---|
| floor@c1 (12 req) | 482,3 | 513,8 | — | 0,1 |
| floor@c4 (40 req) | 328,6 | 1.363,5 | — | 0,1 |
| floor@c8 (40 req) | 270,3 | 2.103,2 | — | 0,1 |
| floor@c16 (40 req) | 180,7 | 2.861,6 | — | 0,1 |
| ceiling@c1 | 911,0 | 911,0 | — | 0,1 |
| ceiling@c16 | 308,2 | 4.930,3 | — | 0,9 |
| prefill@4k | 508,6 | — | 21.525,0 | 0,2 |
| prefill@64k | 561,0 | — | 21.550,5 | 1,6 |
| prefill@256k | 499,8 | — | 19.890,4 | 6,7 |
| prefill@501k | 501,7 | — | 18.061,0 | 14,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 29,9 GB en GPU (14,60 GiB por GPU con TP2) más 20,5 GB de la tabla PLE en RAM del host; total en disco 50,43 GB.
- GPU recomendadas: 2× RTX 5090 para la receta completa con 512K y KV NVFP4; el layout está pensado para GPUs con soporte de FP8 y NVFP4.
- Cabe en GPU de consumo: sí, en dos RTX 5090 (TP2) según la model card; no hay datos de despliegue en una sola GPU de consumo.
- Opciones de despliegue: vLLM (`--trust-remote-code --tensor-parallel-size 2 --kv-cache-dtype nvfp4 --moe-backend humming`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 911 tok/s por stream en `ceiling@c1`, 4.930 tok/s agregados en `ceiling@c16`, prefill de 18.061 tok/s a 501K y TTFT de 14,0 s en ese caso.
- Requiere la corrección #59848 de vLLM para fijar el tamaño exacto de PLE en RAM (19,8 GiB libres en la receta publicada).

## Comparativa con modelos similares

| Modelo | Tamano / KV | Sampled KL | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (p10 + 30L SGD) | 50,43 GB / 3,19M | 0,0348 | Apache-2.0 | Hugging Face (vLLM) |
| p10 sin datos (68c6a494) | 50,43 GB / 3,19M | 0,0369 | Apache-2.0 | Hugging Face |
| Hermano W4A16 puro (4o6) | 46,87 GB / 3,67M | 0,0428 | Apache-2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | No disponible | 0,0000 (referencia) | Apache-2.0 | Hugging Face |

El checkpoint reduce el KL un 5,7 % frente al p10 sin datos y un 18,7 % frente al hermano W4A16 puro, con un tamaño ligeramente mayor que este último (50,43 frente a 46,87 GB) pero menor KL en todas las categorías evaluadas.

## Limitaciones y advertencias

- La cuantización NVFP4/FP8 introduce divergencia respecto al BF16: el KL en `chat` (0,0687) y `chat-think` (0,0847) es hasta diez veces mayor que en `tool` o `math`, con acuerdo top-1 cercano al 91 %, por lo que la degradación es más perceptible en conversación abierta.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks son de divergencia KL, no de exactitud en tareas.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe más allá de la del modelo base.
- Requiere vLLM con soporte de NVFP4, compressed-tensors y el backend `humming`, además de la corrección #59848; no es desplegable en runtimes sin esas capacidades.
- La tabla PLE de 20B debe residir en RAM del host; sin suficiente memoria del sistema el servicio falla o degrada.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del ajuste fino upstream.
- El recuento de parámetros del repositorio no está verificado; los tamaños de 35B totales y 3B activos provienen solo del nombre del modelo.
- Es un artefacto derivado de terceros (AdrienBrault sobre ukisai), con 109 descargas y 0 likes en el momento de la consulta; no es una versión oficial de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano W4A16 puro: https://huggingface.co/AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6
- Receta de servicio 2× RTX 5090: https://github.com/adrienbrault/qwen4-35b-a3b-2x-rtx5090
- Paper Four-Over-Six: https://arxiv.org/abs/2512.02010
