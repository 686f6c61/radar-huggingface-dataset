# Kawlyn/granite-4.0-h-tiny-q4_k_m-loom

## Resumen

Kawlyn/granite-4.0-h-tiny-q4_k_m-loom es un bundle nativo del runtime HRX Loom v0.3.0 que empaqueta los pesos Q4_K_M de ibm-granite/granite-4.0-h-tiny, un modelo hibrido de IBM que combina capas Mamba2 (SSM) con atencion NoPE GQA y una mezcla de expertos de 64 expertos. El bundle incluye presets de ejecucion (`chat` y `chat-8gb`) y kernels compilados especificamente para GPU AMD RDNA 4 (`gfx1201`, RX 9070 XT) y RDNA 3 (`gfx1103`, Radeon 780M / Ryzen Z1 Extreme).

Su relevancia radica en que demuestra inferencia de un modelo MoE hibrido Mamba2 sobre GPUs AMD consumer mediante un runtime alternativo a llama.cpp, con mejoras declaradas de hasta +16% en decodificacion y 2,2-3,7x en prefill frente a Vulkan, manteniendo paridad de tokens greedy del 100%. El tamano total es de 6.939.037.248 parametros (~7B) con aproximadamente 1B activos, y el repositorio ocupa 4,2 GB.

La ficha documenta el bundle GGUF-compilado; el modelo base IBM Granite 4.0-H-Tiny aporta capacidades conversacionales y de generacion de codigo, mientras que este artefacto esta orientado a despliegue especifico en hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 36 capas Mamba2 (SSM) + 4 capas NoPE GQA, con MoE de 64 expertos |
| Parametros totales | 6.939.037.248 (~7B) |
| Parametros activos | ~1B (modelo MoE) |
| Longitud de contexto | 16.384 tokens (preset `chat`); 8.192 tokens (preset `chat-8gb`) |
| Tipos de cuantizacion | Q4_K_M (dinamicas Mamba2 y routers MoE en F32) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF compilado para HRX Loom (IREE) |

## Arquitectura y entrenamiento

El modelo base es un hibrido que combina 36 capas Mamba2 (maquina de estados estructurada, SSM) con 4 capas de atencion NoPE GQA, mas una mezcla de expertos de 64 expertos con ~1B de parametros activos sobre ~7B totales. El estado recurrente de Mamba2 ocupa 55,4 MiB por fila, y el pool KV de 32K ocupa 0,2 GiB, lo que explica la eficiencia de memoria frente a transformers densos equivalentes.

El bundle Q4_K_M mantiene en F32 todas las dinamicas recurrentes de Mamba2 (`ssm_a`, `ssm_d`, `ssm_dt.bias`, `ssm_conv1d.{weight,bias}`, `ssm_norm.weight`) y los routers MoE, lo que preserva la precision numerica del estado recurrente. El autor reporta que Q4_K_M (4,21 GB) logra la misma tasa de acierto en Mini-NIAH (3/3) y Usability (4/4) que Q8_0 (7,42 GB) siendo un 15-45% mas rapido segun GPU. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`, `endpoints_compatible`).
- Generacion de texto y codigo (el benchmark mide decodificacion de ensayo y de codigo).
- Razonamiento y recuperacion de contexto largo hasta 16K tokens (validado con Mini-NIAH 3/3 en 1K/4K/8K).
- Ejecucion concurrente de hasta 4 filas en el preset `chat`.
- Capacidades de modelo base IBM Granite 4.0-H-Tiny (tool calling, agentes, multilingue): no confirmadas explicitamente en la informacion del bundle, aunque heredadas del modelo base.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en escritorio AMD: con 16K de contexto y 4 filas concurrentes sobre una RX 9070 XT, el modelo atiende conversaciones multi-turno con 18,4 ms de TTFT y 214,5 tok/s de decodificacion.
- Asistente conversacional en portatil handheld (Legion Go Z1 Extreme): el preset `chat-8gb` con 4,3 GiB de GTT permite ejecutar el modelo en 8-12 GB de memoria con 67 tok/s, adecuado para asistentes de juego o productividad.
- Inferencia en iGPU Radeon 780M con DDR5: con 27,8 tok/s de decodificacion y 757,4 tok/s de prefill, es viable para prototipos, demos y asistentes de baja concurrencia sin GPU dedicada.
- Procesamiento de contexto largo (hasta 16K) en tareas de resumen y QA sobre documentos: la arquitectura Mamba2 con estado recurrente de 55,4 MiB por fila permite mantener contexto largo con huella de memoria pequena.
- Generacion de codigo en entornos de desarrollo local: el benchmark de decodificacion de codigo rinde igual que el de texto (214,5 tok/s en RX 9070 XT), adecuado para autocompletado y generacion asistida en IDE.
- Evaluacion comparativa de runtimes de inferencia en AMD: el bundle forma parte de benchmarks publicados de HRX Loom frente a llama.cpp (Vulkan/ROCm), por lo que sirve como referencia reproducible para medir rendimiento en RDNA 3 y RDNA 4.
- Despliegue con API compatible con endpoints: la tag `endpoints_compatible` y `loom-serve` con `--listen=127.0.0.1:8080` facilitan integraciones locales con clientes HTTP tipo OpenAI.

## Benchmarks y rendimiento

| GPU | Target | Load | TTFT | Decode (ensayo) | Decode (codigo) | Prefill 1K | Prefill 8K | Decode 8K | Mini-NIAH |
|---|---|---|---|---|---|---|---|---|---|
| Radeon RX 9070 XT (16 GB) | `@rdna4` | 2,14 s | 18,4 ms | 214,5 tok/s | 214,5 tok/s | 8.943 tok/s | 13.050 tok/s | 207,0 tok/s | 3/3 |
| Legion Go Z1 Extreme (`chat-8gb`) | `@rdna3` | 2,03 s | 104,8 ms | 67,0 tok/s | 66,9 tok/s | 1.212,5 tok/s | no disponible | no disponible | no disponible |
| Radeon 780M iGPU (DDR5) | `@rdna3` | 2,43 s | 218,5 ms | 27,8 tok/s | 28,0 tok/s | 757,4 tok/s | no disponible | no disponible | no disponible |

Comparado con llama.cpp en RX 9070 XT, HRX Loom reporta +16% de decodificacion y 2,2-3,7x de prefill frente a Vulkan, y +91% de decodificacion y 2,3-2,8x de prefill frente a ROCm (b12973), con 100% de paridad de tokens greedy.

## Requisitos de hardware

- VRAM/GTT estimada: ~9 GB de presupuesto con el preset `chat` (16K contexto, 4 filas) y ~4,3 GiB de GTT con `chat-8gb` (8K contexto, 1 fila). El archivo GGUF Q4_K_M pesa 4,21 GB.
- GPU recomendadas: AMD Radeon RX 9070 XT (16 GB, `gfx1201`/RDNA 4) en el preset `chat`; Ryzen Z1 Extreme / Radeon 780M (`gfx1103`/RDNA 3) en `chat-8gb` o con `--memory_bytes=10500000000`.
- Cabe en iGPU consumer RDNA 3 (780M) con memoria unificada DDR5 y en portatiles handheld con 8-12 GB de memoria compartida.
- Opciones de despliegue: HRX Loom v0.3.0 (`loom-serve --device=amdgpu://0 --model=./model.json --preset=chat`). No es un GGUF generico directo para llama.cpp u Ollama; esta compilado para IREE/HRX Loom.
- Latencia y throughput: TTFT de 18,4 ms en RX 9070 XT y decodificacion de 214,5 tok/s; en Z1 Extreme 104,8 ms y 67,0 tok/s; en 780M 218,5 ms y 27,8 tok/s. Carga del modelo entre 2,03 y 2,43 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kawlyn/granite-4.0-h-tiny-q4_k_m-loom | ~7B totales / ~1B activos | 8K-16K (segun preset) | 214,5 tok/s en RX 9070 XT | Apache 2.0 | Bundle HRX Loom para AMD RDNA 3/4 |
| ibm-granite/granite-4.0-h-tiny (base) | ~7B totales / ~1B activos | no disponible en esta ficha | Base sin cuantizar; mismo modelo | Apache 2.0 | Hugging Face (pesos originales) |
| ibm-granite/granite-4.0-h-tiny-GGUF (Q8_0) | ~7B totales / ~1B activos | no disponible | 7,42 GB; 15-45% mas lento que Q4_K_M segun GPU | Apache 2.0 | GGUF generico para llama.cpp |
| llama.cpp sobre RX 9070 XT (Vulkan/ROCm) ejecutando el mismo modelo | ~7B / ~1B activos | hasta 16K | -16% en decode y 2,2-3,7x peor prefill frente a HRX Loom (segun el autor) | Apache 2.0 | Multiplataforma CPU/GPU |

## Limitaciones y advertencias

- Artefacto especifico de HRX Loom v0.3.0 compilado para `gfx1201` y `gfx1103`: no es portable a otras GPU NVIDIA, Apple ni a otros runtimes sin recompilacion.
- El GGUF no es un GGUF generico estandar: la libreria `hrx-loom` y el formato `model.json` obligan a usar el runtime HRX Loom.
- Los datos de rendimiento proceden del propio autor (kawlyn/rx9070xt-loom-models); no hay validacion independiente en la informacion proporcionada.
- Riesgo de alucinacion inherente a modelos generativos de ~1B activos: en tareas de conocimiento factual conviene validar salidas.
- Idiomas soportados no confirmados en la ficha del bundle; para uso multilingue hay que verificar el modelo base IBM.
- Contexto maximo de 16K en el preset `chat`; el preset `chat-8gb` reduce a 8K, lo que limita tareas sobre documentos extensos en hardware de baja memoria.
- Uso comercial permitido por licencia Apache 2.0, pero el bundle hereda las condiciones del modelo base IBM Granite (Apache 2.0) y del runtime HRX Loom; revisar licencia del runtime.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay senales de comunidad ni mantenimiento continuado.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Kawlyn/granite-4.0-h-tiny-q4_k_m-loom
- Modelo base IBM: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- GGUF oficial: https://huggingface.co/ibm-granite/granite-4.0-h-tiny-GGUF
- Runtime HRX Loom: https://github.com/loom-fun/loom
- Benchmarks y kernels Mamba2: https://github.com/kawlyn/rx9070xt-loom-models
- Dashboard interactivo: https://kawlyn.github.io/rx9070xt-loom-models/
