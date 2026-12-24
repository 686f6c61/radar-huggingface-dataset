# aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1 es un paquete de inferencia optimizado (core) publicado por el usuario aliasocracy para el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo Mixture-of-Experts (MoE) multimodal de Mistral con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token (denominacion A7B). No es un modelo nuevo entrenado desde cero, sino una preparacion especifica del checkpoint para ejecutarse en una unica NVIDIA DGX Spark con GPU GB10 (arquitectura Blackwell, `sm_121`) mediante el runtime Hyperflare (`flare`), con paralelismo tensor TP=1.

El paquete destaca por su optimizacion agresiva para hardware de escritorio de gama alta: reduce el peso cargado en memoria unificada a 60,92 GiB, habilita una ventana de contexto de 1.048.576 tokens con un pool KV de 8,30 millones de tokens, integra vision Pixtral y utiliza decodificacion especulativa MTP-7 con cabezal de borrador cuantizado en MXFP8. La version v4 del core anade prefill empaquetado multi-peticion, kernels de streaming L2 especificos para SM121 y una reduccion del 2,3x en latencia de OCR de Pixtral (483 ms).

Es relevante ahora porque demuestra que un modelo MoE de 95B con contexto de un millon de tokens y capacidad multimodal puede servirse de forma local en un unico dispositivo GB10 con 121,6 GiB de memoria unificada, alcanzando 243,3 tok/s en lote de 16 peticiones y 5.504 tok/s de prefill en frio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal; modelo base Mistral 5 (tag `mistral5`) con vision Pixtral |
| Parametros totales | 95B (segun denominacion del modelo base) |
| Parametros activos | ~7B (segun denominacion A7B) |
| Longitud de contexto | 1.048.576 tokens (chunk de prefill de 4.096 tokens con `--packed-prefill`) |
| Tipos de cuantizacion | BF12 (lm_head sin perdida), MXFP8-GDP (con BF16 `w_decay_beta`), MXFP8 en `draft_head`; el modelo base admite cuantizaciones adicionales no detalladas en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | other (no se detalla el texto de la licencia en la informacion disponible) |
| Formato de pesos | safetensors (repositorio de 230,1 GB; 56,4 GiB almacenados en el core) |
| Hardware objetivo | 1x NVIDIA DGX Spark GB10 (`sm_121`, 121,6 GiB RAM unificada) |
| Paralelismo | TP=1 (1 rank); existe variante TP=2 + DCP=2 |
| Concurrencia maxima | 16 peticiones (`speculative_token_capacity = 128`) |
| Decodificacion especulativa | MTP-7 con anchuras adaptativas 1, 2, 4, 8; 121 grafos preparados |
| Vision | Pixtral Vision activada (`image_concurrency = 4`, OCR verificado en 483 ms) |
| Libreria / runtime | Hyperflare (`flare`) v0.7.6+ / v0.7.10+ |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts multimodal de Mistral (tag `mistral5`) con 95B parametros totales y ~7B activos, lo que permite inferencia de un modelo de gran escala con coste computacional por token propio de un modelo de 7B. Incluye un encoder de vision Pixtral para tareas de imagen y OCR. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

La contribucion especifica de este repositorio es el core de inferencia Hyperflare para GB10, construido sobre `NVIDIA/hyperflare-inference` (post-v0.7.10), `local-inference-lab/flashinfer` y `hyperflare-blackwell-recipes`, con PRs verificados en CUDA para SM121. Innovaciones tecnicas destacadas: cabezal de borrador MTP-7 en MXFP8 (coseno ~0,9992 frente a ~0,995 del NVFP4 de v3) para eliminar perdida de aceptacion especulativa en generacion estructurada; prefill empaquetado multi-peticion (Contract 3 `--packed-prefill`) con snapshots h0-only y cubins podados de 45,63 MiB; 26 kernels de streaming `L2::evict_first` / `ld.cs` en MoE, GDP decode, indexador DSA, routers y proyecciones de vocabulario; muestreo `raw_lse` en una sola pasada y shortlist ascendente; y fusion de LayerNorm DSA con cuantizacion MXFP8. El `lm_head` se mantiene en BF12 bit-exacto para logits sin perdida.

## Capacidades

- Generacion de texto y razonamiento en contexto largo: ventana de 1.048.576 tokens con needle-in-a-haystack verificado hasta 292K tokens.
- Generacion de codigo: rendimiento especifico medido en Python (52,4 tok/s a temperatura 1.0, 65,2 tok/s greedy en C=1) y en tareas estructuradas.
- Generacion estructurada: JSON y tareas de conteo con mejoras de aceptacion especulativa del +12,7% y +11,7% respectivamente.
- Vision multimodal: encoder Pixtral activado con OCR verificado en 483 ms y concurrencia de imagen de 4.
- Decodificacion especulativa MTP-7 adaptativa (anchuras 1, 2, 4, 8) con opcion `--include-no-mtp`.
- Procesamiento por lotes de hasta 16 peticiones concurrentes con escalado medido hasta 243,3 tok/s agregados.
- Prefill de alta velocidad: 5.504 tok/s en 19K de contexto y 5.004 tok/s en 292K.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos y codigo base completo: con 1.048.576 tokens de contexto y prefill de ~5.000 tok/s, el modelo puede ingerir repositorios enteros o contratos legales de cientos de miles de tokens en menos de un minuto y responder consultas sobre ellos con needle-in-a-haystack verificado hasta 292K.
- Asistente de codigo local en estacion de trabajo: la variante TP=1 cabe en una DGX Spark con 60,92 GiB cargados; con 52-65 tok/s en Python en C=1 y decodificacion especulativa MTP-7, es viable como copiloto de codigo en un entorno sin conexion a la nube.
- Extraccion estructurada y generacion de JSON a escala: la mejora del +12,7% en JSON y +11,7% en tareas de conteo con el cabezal MXFP8 lo hace adecuado para pipelines de extraccion de datos, con 67,1 tok/s en C=1 y escalado a 243,3 tok/s en lote de 16.
- Procesamiento OCR y comprension de imagenes: el encoder Pixtral con OCR en 483 ms permite digitalizar y comprender documentos escaneados, facturas o capturas en flujos locales con concurrencia de 4 imagenes.
- Servidor de inferencia local multi-usuario: con 16 peticiones concurrentes y 243,3 tok/s agregados en C=16, puede atender a un pequeno equipo de desarrollo o un laboratorio de investigacion desde un unico dispositivo GB10.
- Investigacion sobre decodificacion especulativa y kernels Blackwell: el core incluye 121 grafos preparados, kernels SM121 especificos y configuracion reproducible, lo que lo convierte en una plataforma para experimentar con MTP, prefill empaquetado y cuantizacion MXFP8.
- Evaluacion de modelos MoE de 95B en entornos con memoria unificada: sirve como referencia para medir el rendimiento real de un MoE de 95B/A7B en hardware de escritorio frente a soluciones en la nube.

## Benchmarks y rendimiento

Rendimiento de decodificacion verificado en 1x NVIDIA DGX Spark (GB10, 121,6 GiB) con `flare run --max-concurrency 16`:

| Carga de trabajo | Notas | temp=1.0 (realista) | temp=0.0 (referencia) |
|---|---|---:|---:|
| No-MTP (C=1) | decode base | 38,5 tok/s | 38,6 tok/s |
| C=1 Prosa | 256 tok | 44,1 tok/s | 43,3 tok/s |
| C=1 Python | 256 tok | 52,4 tok/s | 65,2 tok/s |
| C=1 JSON / Count | 65,1 / 69,2 | 67,1 tok/s | 66,8 tok/s |
| C=1 (75K ctx) | contexto largo | 45,5 tok/s | 44,7 tok/s |
| C=4 Batch | 29,5/req | 115,4 tok/s | 110,2 tok/s |
| C=8 Batch | 21,7/req | 166,0 tok/s | 172,0 tok/s |
| C=16 Batch | 16,0/req | 243,3 tok/s | 241,7 tok/s |

Prefill en frio:

| Longitud de prompt | Prefill en frio (tok/s) | Notas |
|---|---:|---|
| 19K ctx | 5.504 tok/s | 19.449 tok en 3,53 s, needle PASS |
| 78K ctx | 5.434 tok/s | 77.626 tok en 14,28 s, needle PASS |
| 157K ctx | 5.250 tok/s | 156.506 tok en 29,81 s, needle PASS |
| 292K ctx | 5.004 tok/s | 292.383 tok en 58,42 s, needle PASS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: 60,92 GiB cargados en memoria unificada (56,4 GiB en disco); pool KV de 8,30 millones de tokens ocupando 50,3 GiB, con 1.164 snapshots (8,36M en modo No-MTP).
- GPU recomendada: 1x NVIDIA DGX Spark GB10 (`sm_121`, 121,6 GiB de RAM unificada) para la variante TP=1; existe variante TP=2 + DCP=2 para 2x DGX Spark con 25,71M de pool KV, 98,1 tok/s en C=1 y 643,3 tok/s pico en C=32.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, RTX 5090 con 32 GB) por el tamano del modelo; requiere hardware con memoria unificada o multiples GPU de datacenter.
- Opciones de despliegue: runtime Hyperflare (`flare`) v0.7.6+ / v0.7.10+, con soporte para `--packed-prefill`, `--include-no-mtp`, `--draft-head-quantization mxfp8` y `--verify-weights`. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput: warm boot de 20,3 s (34,9 s con `--verify-weights`); 38,5 tok/s en C=1 sin especulacion y hasta 67,1 tok/s en C=1 con MTP-7; 243,3 tok/s agregados en C=16; OCR de Pixtral en 483 ms.
- Concurrencia: maxima de 16 peticiones; Flare v0.7.10+ selecciona 8 peticiones concurrentes por defecto en configuracion de un solo dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1 | 95B totales / ~7B activos (MoE) | 1.048.576 | other | Hugging Face (aliasocracy) | Core optimizado para 1x DGX Spark GB10; vision Pixtral; MTP-7 |
| NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2 | 95B totales / ~7B activos (MoE) | 1.048.576 | other | Hugging Face (aliasocracy) | Variante TP=2 + DCP=2 para 2x DGX Spark; 25,71M KV; 643,3 tok/s pico en C=32 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos (MoE) | no disponible | no disponible | Hugging Face (Mistral) | Checkpoint base del que deriva este core |
| Otros MoE de ~100B (p. ej. Mixtral 8x22B, Qwen MoE) | ~140B / ~39B activos | hasta 64K-128K | variable | Hugging Face | No disponibles datos comparativos directos en la informacion proporcionada |

La comparativa con modelos de terceros no puede completarse con datos verificados de la informacion disponible; los unicos datos confirmados son los del propio ecosistema NemoChonk-Nano.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo base de Mistral, hereda los sesgos del checkpoint original, no documentados aqui.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasa de alucinacion; el modelo puede generar contenido plausible pero incorrecto, especialmente en contextos muy largos.
- Limitaciones de contexto o idioma: el contexto maximo es de 1.048.576 tokens, pero el needle-in-a-haystack solo esta verificado hasta 292K tokens; los idiomas soportados no estan documentados.
- Restricciones de licencia: la licencia figura como "other" sin texto detallado en la informacion disponible; es imprescindible revisar los terminos del modelo base (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) antes de cualquier uso comercial.
- Dependencia de hardware y runtime: el core esta compilado y optimizado exclusivamente para GB10 (`sm_121`) con Hyperflare; no es portable a otras GPU sin recompilacion. Requiere Flare v0.7.6+ (recomendado v0.7.10+).
- Memoria: 60,92 GiB cargados dejan poco margen en un dispositivo de 121,6 GiB si se anaden otros procesos; el pool KV de 8,30M tokens ocupa 50,3 GiB.
- Concurrencia: el maximo es de 16 peticiones; por encima de ese valor no hay datos de rendimiento y la latencia por peticion degrada (16,0 tok/s por peticion en C=16 frente a 44-67 tok/s en C=1).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado en diciembre de 2026) sin validacion de la comunidad.
- Modelo en estado "Preview": el propio nombre indica que el checkpoint base no es una version final estable.

## Enlaces

- Hugging Face (este core): https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1
- Variante TP=2: https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- FlashInfer: https://github.com/local-inference-lab/flashinfer
- Recetas Blackwell: https://github.com/local-inference-lab/hyperflare-blackwell-recipes
