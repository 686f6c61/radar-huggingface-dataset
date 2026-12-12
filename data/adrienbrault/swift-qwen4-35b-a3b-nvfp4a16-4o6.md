# AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6

## Resumen

Swift-Qwen4-35B-A3B-NVFP4A16-4o6 es una cuantizacion W4A16 de tipo Four-Over-Six NVFP4, sin datos de calibracion, del modelo ukisai/Swift-Qwen4-35B-A3B. La publica AdrienBrault y aplica la receta NVFP4 a las 40 capas de expertos enrutados del modelo base, manteniendo en BF16 el resto de componentes (capas densas, atencion, GDN, vision y MTP). El resultado es un checkpoint de 46,87 GB con 56.823 millones de parametros totales, empaquetado con compressed-tensors y pensado para servirse con vLLM.

El modelo base es un MoE multimodal de tipo image-text-to-text (etiqueta de pipeline) con arquitectura qwen4_moe, que incorpora atencion GDN, una tabla N-gram PLE de 20B parametros en FP8 y una cabeza MTP para decodificacion especulativa. Esta version cuantizada reduce el peso de los expertos a 18,1 GB y deja el resto en BF16 (8,3 GB), con la tabla PLE (20,5 GB) alojada en RAM del host. En total ocupa 26,3 GB de VRAM en configuracion TP2, unos 12,94 GiB por GPU.

La relevancia practica esta en el ahorro de memoria y el rendimiento: frente a su hermano de precision mixta FP8 (50,43 GB), recorta 3,56 GB de VRAM, amplia la reserva KV de 512K en un 14,9% (de 3,19M a 3,67M tokens) y sirve entre un 3% y un 8% mas rapido con 4-16 flujos concurrentes. Todo ello con una divergencia KL media frente al BF16 original de 0,0184 (frozen) y 0,0428 (sampled), lo que lo hace atractivo para despliegues en GPUs consumer de gama alta como la RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE con atencion GDN, vision y MTP) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | 512K (reserva KV de 3,67M tokens con 524K de contexto) |
| Tipos de cuantizacion | NVFP4 W4A16 (4/6, grupo 16) en expertos; BF16 en densas/atencion/GDN/vision/MTP; FP8 E4M3 en tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, 8-bit) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas de expertos enrutados, atencion GDN (Gated DeltaNet, atencion lineal), torre de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction) orientada a decodificacion especulativa. Incorpora ademas una tabla N-gram PLE de 20B parametros distribuida en 128 shards, que en esta version se almacena en FP8 E4M3 con escala por tensor y reside en RAM del host, no en VRAM.

Esta ficha es exclusivamente una cuantizacion: no se ha reentrenado ni ajustado el modelo. La receta Four-Over-Six NVFP4 (paper arXiv:2512.02010) se aplica de forma data-free sobre las 40 capas de expertos, sin datos de calibracion, y el directorio `recipe/` (licencia MIT) permite reconstruir el checkpoint byte a byte desde el BF16 de origen. Los demas componentes se copian de forma exacta desde el BF16 del modelo base. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modos de razonamiento `low` y `high` (parser `qwen4` en vLLM).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision incluida en BF16.
- Generacion de codigo y matematicas, con categorias de evaluacion especificas (`code`, `math`, `tool` y sus variantes `-think`).
- Tool calling y function calling nativos: soporta `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento dedicado.
- Decodificacion especulativa mediante cabeza MTP y DFlash2 en el serving de referencia.
- Etiquetas think para modos de razonamiento extendido.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de agentes con tool calling en produccion: el modelo integra parser de tool calls y de razonamiento en vLLM, lo que permite construir agentes que alternan llamadas a funciones con razonamiento explicito y mantener conversaciones multi-turno dentro de una ventana de 512K tokens.
- Asistencia sobre documentos largos y multimodal: con 512K de contexto y entrada image-text-to-text, puede resumir o responder preguntas sobre contratos, informes o capturas de pantalla en una sola pasada, sin trocear el contenido.
- Generacion de codigo en pipelines de CI/CD: la categoria `code` mantiene una KL de 0,0215 (96,52% top-1) frente al BF16, suficiente para tareas de autocompletado, revision de parches y generacion de tests integradas en herramientas de desarrollo.
- Razonamiento matematico y analisis cuantitativo: los modos `low`/`high` alcanzan 92/100 y 94/100 en AIME 2025 + MATH-500, adecuados para tutoria, verificacion de calculos o generacion de problemas resueltos.
- Despliegue en estaciones de trabajo con 2x RTX 5090: la receta de serving de referencia cabe en 26,3 GB de VRAM (TP2) y ofrece hasta 5.015 tok/s agregados con 16 flujos, lo que habilita prototipos y demos locales sin infraestructura de centro de datos.
- Atencion al cliente automatizada de alto volumen: con 3,67M tokens de reserva KV y latencias TTFT de 0,1 s en regimen `floor`, soporta muchas conversaciones concurrentes con contexto largo y respuestas rapidas.
- Evaluacion de fidelidad de cuantizacion: util como referencia para investigadores que comparan tecnicas de cuantizacion NVFP4 frente a FP8, ya que publica KL por categoria y una receta reproducible byte a byte.

## Benchmarks y rendimiento

Fidelidad frente al BF16 de Swift-Qwen4 (KL media, top-20 por token_id):

| Checkpoint | VRAM (TP2) | Reserva KV (524K) | KL frozen (1.718 pos) | KL sampled (23.482 pos) |
|---|---|---|---|---|
| NVFP4A16-4o6 (este) | 26,3 GB | 3,67M (7,0x) | 0,0184 (95,46%) | 0,0428 (94,66%) |
| Hermano FP8 15-24 | 29,9 GB | 3,19M (6,1x) | 0,0172 (95,58%) | 0,0369 (95,03%) |

KL sampled por categoria en este checkpoint: `math` 0,0096 (98,56%), `math-think` 0,0144 (97,44%), `tool` 0,0097 (99,00%), `tool-think` 0,0170 (96,37%), `code` 0,0215 (96,52%), `code-think` 0,0318 (94,38%), `chat` 0,0895 (90,40%), `chat-think` 0,0998 (90,10%).

Precision en held-out (560 items): razonamiento AIME 2025 + MATH-500 con `low` 92/100 y `high` 94/100; herramientas BFCL v3 AST con `low` 157/180 (87,2%) y `high` 153/180 (85,0%). Contrato de serving estricto: 46/46 PASS.

Velocidad servida (2x RTX 5090, TP2, contexto 512K, KV NVFP4 + DFlash2):

| Celda | p50 por flujo (tok/s) | Agregado (tok/s) | Prefill (tok/s) | TTFT p50 (s) |
|---|---:|---:|---:|---:|
| floor@c1 (12 req) | 508,9 | 529,9 | — | 0,1 |
| floor@c4 (40 req) | 339,3 | 1.380,6 | — | 0,1 |
| floor@c8 (40 req) | 264,8 | 2.145,5 | — | 0,1 |
| floor@c16 (40 req) | 190,6 | 3.014,1 | — | 0,1 |
| ceiling@c1 | 881,5 | 881,5 | — | 0,1 |
| ceiling@c16 | 314,8 | 5.015,5 | — | 0,8 |
| prefill@4k | 635,2 | — | 21.483,2 | 0,2 |
| prefill@501k | 553,8 | — | 18.219,6 | 13,8 |

## Requisitos de hardware

- VRAM: 26,3 GB en TP2 (12,94 GiB por GPU) para pesos en GPU; la tabla PLE (20,5 GB) requiere 20,5 GB de RAM del host.
- GPUs recomendadas: 2x RTX 5090 (receta de referencia a 512K), A100/H100 de 80 GB para configuraciones TP4 en BF16 de comparacion.
- Cabe en GPU consumer: si, en 2x RTX 5090 con tensor-parallel 2; no esta pensado para una sola GPU consumer por el reparto de expertos y la tabla PLE en RAM.
- Despliegue: vLLM con `--trust-remote-code`, `--tensor-parallel-size 2`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--moe-backend humming`, `--enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT p50 de 0,1 s en regimen floor y 0,8 s en ceiling@c16; prefill de 21.483 tok/s a 4K y 18.219 tok/s a 501K; hasta 5.015 tok/s agregados con 16 flujos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM (TP2) | Reserva KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NVFP4A16-4o6 (este) | 56,8B totales | 512K | 26,3 GB | 3,67M | apache-2.0 | Hugging Face |
| NVFP4A16-4o6-FP8-15-24 (hermano) | 56,8B totales | 512K | 29,9 GB | 3,19M | apache-2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (BF16 base) | 56,8B totales | 512K | no disponible (TP4 BF16 en 4x80 GB para evaluacion) | no disponible | apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria fuera de la familia Swift-Qwen4.

## Limitaciones y advertencias

- La fidelidad no es perfecta: la KL sampled media es 0,0428 y en `chat`/`chat-think` sube a 0,0895/0,0998 (90,40%/90,10% top-1), por lo que las respuestas conversacionales pueden desviarse mas que en matematicas o herramientas.
- Es una cuantizacion data-free: no hay calibracion, de modo que el comportamiento fuera de las categorias evaluadas (chat, code, math, tool) no esta garantizado.
- Requiere vLLM con `--trust-remote-code` y backend `humming`; no hay soporte documentado para otros runners, lo que limita la portabilidad.
- La tabla PLE de 20,5 GB debe residir en RAM del host; en maquinas con poca RAM el despliegue fallara aunque haya VRAM suficiente.
- El modelo base es multimodal y puede heredar sesgos del corpus original; no se documentan sesgos especificos ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en modo `think` largo; conviene verificar salidas en produccion.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue mas alla de lo que herede el modelo base.
- Licencia apache-2.0 permite uso comercial, pero el checkpoint depende del modelo base ukisai/Swift-Qwen4-35B-A3B y de la receta MIT; conviene revisar las condiciones del base antes de redistribuir.
- Creado y actualizado el 2026-12-12, con 0 descargas y 0 likes: no hay validacion de la comunidad ni reportes independientes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Hermano FP8: https://huggingface.co/AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24
- Paper Four-Over-Six NVFP4: https://arxiv.org/abs/2512.02010
- Receta de serving 2x RTX 5090: https://github.com/adrienbrault/qwen4-35b-a3b-2x-rtx5090
