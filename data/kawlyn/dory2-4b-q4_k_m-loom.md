# Kawlyn/dory2-4b-q4_k_m-loom

## Resumen

Dory 2.0-4B es un modelo base de 4.000 millones de parámetros desarrollado por NVIDIA (NVIDIA Nemotron Labs) con una arquitectura híbrida denominada "looped transformer": combina Householder Gated DeltaProduct con `m=3`, atención GQA sin codificación posicional (NoPE), MLP con activación ReLU² y un acondicionador de bucle recurrente. El checkpoint que nos ocupa no es el modelo original, sino un bundle GGUF cuantizado en `Q4_K_M` (2,69 GB de pesos) publicado por el usuario Kawlyn bajo el formato HRX Loom `v0.3.0`, orientado específicamente a GPUs AMD RDNA 4 (`gfx1201`/`gfx1200`) y RDNA 3 (`gfx1103`).

Este bundle es relevante porque demuestra una vía de despliegue de alto rendimiento sobre hardware AMD consumer e integrado mediante kernels IREE/AMDGpu propios, con optimizaciones de bucle estático y decodificación auto-especulativa sin pesos adicionales (`k=1 → k=4`). Según las mediciones del autor, alcanza 100,3 tok/s en decodificación de código en una RX 9070 XT con el preset `chat-spec`, y 78,2 tok/s con `chat-256k` (6,2× frente a un fork Vulkan de `llama.cpp-dory`), manteniendo una ventana de contexto configurable de hasta 262.144 tokens.

La ficha describe el bundle cuantizado tal como se distribuye; los datos de arquitectura y entrenamiento del modelo base provienen únicamente de lo referenciado en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped hybrid transformer: Householder Gated DeltaProduct (`m=3`) + NoPE GQA + MLP ReLU² + acondicionador de bucle recurrente |
| Parámetros totales | 4B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens según preset (`chat`/`chat-k2`: 131.072; `chat-spec`/`chat-8gb`: 65.536/32.768; `chat-k1`: 262.144) |
| Tipos de cuantización | `Q4_K_M` (GGUF); el bundle incluye `dory2_cond.gguf` con el acondicionador de bucle estático precomputado y matvecs enteros `Q8_1` (`ACT_Q8=1`) |
| Idiomas soportados | No disponible |
| Licencia | `nvidia-open-model-license` |
| Formato de pesos | GGUF + formato propietario HRX Loom (`model.json`, librería `hrx-loom`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles recurrentes: en lugar de apilar capas únicas, reutiliza un bloque de capas varias veces (presets con `k=1`, `k=2` y `k=4` bucles), lo que da lugar a 52, 76 y 124 capas efectivas respectivamente. El bloque combina una recurrencia lineal de tipo Householder Gated DeltaProduct con orden `m=3`, atención GQA sin codificación posicional (NoPE) y un MLP con activación ReLU². El estado KV se gestiona en dos modos: `per_loop` (15 planos KV con `k=4`, 9 con `k=2`, 6 con `k=1`) y `last_loop` (6 planos KV), que reduce el consumo de memoria a costa de no mantener estado por bucle.

El bundle añade optimizaciones de inferencia: acondicionador de bucle estático precomputado en `dory2_cond.gguf`, epílogos fusionados `Q8_1` y recurrencia GDP a 4 workgroups por cabeza en prefill. El preset `chat-spec` implementa decodificación auto-especulativa sin pérdidas (`k=1 → k=4`, borrador `d=3`) sin pesos adicionales. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo "thinking" activado por defecto y conmutalbe mediante `"chat_template_kwargs": {"enable_thinking": false}`.
- Generación de código: el autor reporta pruebas de decodificación de código y paridad de salidas frente a un fork de `llama.cpp`.
- Salidas estructuradas JSON (`8/8` en las pruebas del autor con `last_loop`).
- Llamadas a herramientas (tool calling): `8/8` en JSON/Tool en los presets `chat` y `chat-k2`.
- Seguimiento de instrucciones: `10/10` en IFEval según la tabla del autor.
- Contexto largo con recuperación tipo NIAH (`3/3` a 8K en todas las GPUs y presets).
- Multilingüismo: no disponible.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Asistente de código en estación de trabajo AMD: con el preset `chat-spec` (100,3 tok/s en RX 9070 XT) el modelo puede servir autocompletado y generación de funciones en IDE a partir de un único modelo de 2,69 GB, sin pesos especulativos adicionales.
- Chat de contexto largo en documentación técnica: `chat-256k` permite ventanas de 262.144 tokens con memoria que crece de forma casi plana (5,69 GiB a 1K frente a 9,60 GiB a 128K en RX 9070 XT), útil para consultar repositorios completos o manuales extensos.
- Automatización de salidas JSON: las pruebas de 8/8 en JSON y 10/10 en IFEval permiten usarlo como backend de generación estructurada en pipelines de extracción de datos.
- Agentes con tool calling: el soporte de tool calls en los presets `chat` y `chat-k2` lo hace apto para orquestación multi-paso donde el modelo decide qué herramienta invocar y devuelve argumentos en JSON.
- Despliegue en portátil gaming o consola portátil: con `last_loop`, el modelo ocupa 3,03 GiB y alcanza 16,3 tok/s en Ryzen Z1 Extreme y 6,6 tok/s en Radeon 780M, suficiente para asistentes interactivos offline.
- Servidor local multi-consulta en GPU de 8 GB: `chat-8gb` está dimensionado para 32.768 tokens en una RX 9060 XT (3,29 GiB, 47,3 tok/s), apto para demostraciones y prototipado con presupuesto de memoria reducido.
- Razonamiento con control de coste: `chat-k1` (1 bucle, 52 capas efectivas) sube a 171,8 tok/s en RX 9070 XT, utilizable en tareas de clasificación o extracción donde no se necesita calidad máxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas proporcionadas por el autor son de inferencia y calidad interna del bundle.

| Hardware | Decodificación de código (`last_loop`) | Decodificación (`chat-spec`) | Memoria (`last_loop` / `spec`) | Usabilidad (18 casos) | NIAH 8K |
|---|---:|---:|---|---|---:|
| RX 9070 XT (16 GB) | 78,2 tok/s | 100,3 tok/s | 5,50 / 6,54 GiB | 18/18 / 17/18 | 3/3 |
| RX 9060 XT (8 GB) | 47,3 tok/s | 60,0 tok/s | 3,29 / 4,62 GiB | 18/18 / 17/18 | 3/3 |
| Ryzen Z1 Extreme (12 GB UMA) | 16,3 tok/s | 16,9 tok/s | 3,03 / 4,44 GiB | 18/18 / 17/18 | 3/3 |
| Radeon 780M (iGPU) | 6,6 tok/s | 8,4 tok/s | 3,03 / 4,44 GiB | 18/18 / 17/18 | 3/3 |

Baseline en RX 9070 XT: el fork Vulkan `llama.cpp-dory` rinde 12,6 tok/s en decodificación de código y 151,9 tok/s en prefill de 1K, frente a los 3.132,6 tok/s de prefill de HRX Loom.

Escalado de contexto largo (`chat-256k`, RX 9070 XT):

| Contexto | Tokens de prompt | TTFT | Prefill tok/s | Decode tok/s | VRAM |
|---|---:|---:|---:|---:|---:|
| 1K | 1.025 | 320 ms | 3.206,4 | 76,4 | 5,69 GiB |
| 8K | 8.175 | 2,52 s | 3.240,1 | 67,9 | 5,90 GiB |
| 32K | 32.725 | 11,16 s | 2.932,5 | 60,1 | 6,63 GiB |
| 128K | 130.925 | 68,62 s | 1.908,0 | 36,1 | 9,60 GiB |

## Requisitos de hardware

- VRAM estimada: 3,03-3,29 GiB con `last_loop` y 4,44-5,50 GiB con `per_loop`; 6,54 GiB con `chat-spec` (tomando como referencia las mediciones del autor).
- GPU objetivo oficiales: AMD RX 9070 XT (`gfx1201`, 16 GB), RX 9060 XT (`gfx1200`, 8 GB), Ryzen Z1 Extreme (`gfx1103`, 12 GB UMA) y Radeon 780M (`gfx1103`, iGPU).
- Cabe en GPU consumer AMD de 8 GB con el preset `chat-8gb` (32.768 tokens de contexto). No hay datos de soporte en NVIDIA ni en otras arquitecturas.
- Despliegue: servidor propio `loom-serve` (HRX Loom `v0.3.0`) con IREE/AMDGpu; el prefijo `amdgpu://` indica backend ROCm/IREE. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Rendimiento observado: 100,3 tok/s de decodificación y 3.132,6 tok/s de prefill en RX 9070 XT; 6,6-8,4 tok/s en Radeon 780M. El pack de pesos ocupa 2,7 GB en el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento en la info disponible |
|---|---|---|---|---|---|
| Dory 2.0-4B Q4_K_M (HRX Loom, este bundle) | 4B | Hasta 262.144 tokens según preset | `nvidia-open-model-license` | Repo Hugging Face Kawlyn, librería `hrx-loom` | 100,3 tok/s en RX 9070 XT (`chat-spec`) |
| NVIDIA Nemotron-Labs-Dory2.0-4B-BF16 | 4B | No disponible | `nvidia-open-model-license` | Repo NVIDIA en Hugging Face | No disponible |
| Fork `llama.cpp-dory` (Vulkan, `k=4 per_loop`) | 4B | No disponible | No disponible | No disponible | 12,6 tok/s decode / 151,9 tok/s prefill en RX 9070 XT |

Las alternativas de la misma categoría (otros modelos de 4B con cuantización GGUF) no aparecen en la información proporcionada; no se dispone de datos comparativos.

## Limitaciones y advertencias

- Es un bundle experimental de un autor individual; el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Solo está verificado en AMD RDNA 3 y RDNA 4; no hay evidencia de correctitud en NVIDIA u otras GPUs.
- Las métricas de "usabilidad", "JSON", "IFEval" y "NIAH" proceden del harness del propio autor (18 casos); no sustituyen a benchmarks públicos.
- Riesgo de alucinación estándar en un modelo de 4B; con `chat-k1` la tasa de aciertos baja a 15/18 según el autor.
- El contexto efectivo depende del preset: `chat-spec` baja a 65.536 tokens y `chat-8gb` a 32.768 respecto a `chat-256k` (262.144).
- La licencia `nvidia-open-model-license` impone condiciones adicionales de uso, redistribución y referencia; no asumir uso comercial libre sin revisarla.
- El bundle depende de ejecutable propietario (`hrx-loom`) y de un formato `model.json` no estándar; portar a otras herramientas puede requerir conversión.
- Idiomas soportados no documentados; la calidad en castellano no está garantizada ni medida.
- El autor reporta cero filtraciones de las etiquetas think en las 4 GPUs y todos los presets, pero esto no cubre usos fuera de los casos probados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kawlyn/dory2-4b-q4_k_m-loom
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio de benchmarks del autor: https://github.com/kawlyn/rx9070xt-loom-models
- Dashboard y página del modelo: https://lemoncream.paniclab.org/models/nvidia-dory-2-0-4b/
