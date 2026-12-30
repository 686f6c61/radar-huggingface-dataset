# Kawlyn/granite-4.0-h-tiny-q4_k_m-loom

## Resumen

Kawlyn/granite-4.0-h-tiny-q4_k_m-loom es un bundle de pesos GGUF Q4_K_M del modelo IBM Granite-4.0-H-Tiny, empaquetado para el runtime HRX Loom v0.3.0. Se trata de una cuantizacion a 4 bits (4,21 GB) de un modelo hibrido de 7.000 millones de parametros totales con 1.000 millones activos, combinando arquitectura Mamba2 con capas de atencion GQA sin codificacion posicional (NoPE) y un bloque MoE de 64 expertos.

El objetivo del paquete no es solo distribuir los pesos, sino ofrecer una compilacion optimizada para GPUs AMD RDNA 4 (gfx1201, RX 9070 XT) y RDNA 3 (gfx1103, Radeon 780M / Ryzen Z1 Extreme), con kernels especificos para las operaciones recurrentes de Mamba2 (SSD). Incluye dos presets de ejecucion (`chat` con 16K de contexto y `chat-8gb` con 8K) pensados para escritorio con 16 GB de VRAM y para consolas portatiles con APU de 8-12 GB.

Su relevancia radica en que los modelos SSM+MoE hibridos mantienen un estado recurrente muy pequeno (55,4 MiB por fila) frente a la cache KV de un transformer equivalente, lo que permite contexto largo con huella de memoria reducida. El autor reporta mejoras del 16 % en decodificacion y de 2,2-3,7 veces en prefill frente a llama.cpp sobre Vulkan en RX 9070 XT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 + NoPE GQA + MoE; 36 capas Mamba2 y 4 capas NoPE GQA |
| Parametros totales | 7B (6.939.037.248 segun metadatos del Hub) |
| Parametros activos | 1B (MoE de 64 expertos) |
| Longitud de contexto | 16.384 tokens (preset `chat`); 8.192 tokens (preset `chat-8gb`); pool KV de 32K declarado |
| Tipos de cuantizacion | Q4_K_M (4,21 GB); en los GGUFs de Granite la dinamica Mamba2 y los routers MoE permanecen en F32 |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, empaquetado como bundle HRX Loom (`model.json` + pesos) |

## Arquitectura y entrenamiento

El modelo base, Granite-4.0-H-Tiny de IBM, es un hibrido de 40 capas: 36 capas Mamba2 (SSM con atencion selectiva y estructura de descomposicion de estado, SSD) y 4 capas de atencion Grouped Query Attention sin codificacion posicional (NoPE). Sobre esa columna vertebral se inserta un bloque de mezcla de expertos con 64 expertos y 1B de parametros activos de un total de 7B. El estado recurrente ocupa 55,4 MiB por fila y la cache KV se declara en 0,2 GiB para un pool de 32K.

En la cuantizacion publicada, el autor mantiene integramente en F32 la dinamica recurrente de Mamba2 (`ssm_a`, `ssm_d`, `ssm_dt.bias`, `ssm_conv1d.weight`, `ssm_conv1d.bias`, `ssm_norm.weight`) y los routers MoE, una decision que evita la degradacion tipica de los SSM con cuantizacion agresiva. No se proporcionan en la informacion disponible datos sobre tokens de entrenamiento, composicion del corpus ni si hubo RLHF o DPO en la construccion del modelo base.

La innovacion del paquete reside en el runtime: kernels personalizados de Mamba2 SSD para RDNA 3 y RDNA 4, con compilacion IREE/AMDGpu y presets que ajustan contexto, numero de filas concurrentes y tamano de chunk de prefill.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational` y `endpoints_compatible` en el Hub).
- Capacidad de proceso multi-paso y agentes: el perfil de modelo base y la compatibilidad con endpoints permiten integrarlo en flujos de function calling, aunque la model card no documenta de forma explicita el soporte de tool calling.
- Razonamiento con contexto largo hasta 16K tokens en modo `chat`, con degradacion controlada segun el test Mini-NIAH reportado (3/3 en 1K, 4K y 8K).
- Ejecucion concurrente: el preset `chat` admite 4 filas simultaneas (4 sesiones paralelas) con chunk de prefill de 1024.
- Multilingue: no documentado en la informacion disponible.
- Modo vision o audio: no disponible.
- Modo de reflexion o etiquetas think: no mencionado en la informacion disponible.

## Casos de uso

- Asistente conversacional en escritorio con GPU AMD: con el preset `chat` (16K de contexto y 4 filas concurrentes) se pueden atender varias sesiones de usuario en una RX 9070 XT con un TTFT de 18,4 ms y 214,5 tokens/s de decodificacion.
- Inferencia local en consolas portatiles: el preset `chat-8gb` reduce el presupuesto a unos 4,3 GiB de GTT, lo que permite ejecutar el modelo en Ryzen Z1 Extreme a 67 tokens/s, adecuado para aplicaciones de asistencia offline sin conexion.
- Procesamiento de documentos largos: el contexto de 8K-16K combinado con el estado recurrente de 55,4 MiB por fila hace viable resumir o extraer informacion de articulos y contratos en un equipo con 8 GB de APU.
- Generacion de codigo asistida en local: con 214,5 tokens/s en RDNA 4 y hardware AMD de gama media consta un rendimiento de ~28 tokens/s en Radeon 780M, suficiente para autocompletado interactivo en IDE.
- Backend de API interna compatible con endpoints: el tag `endpoints_compatible` y la exposicion via `loom-serve` en `127.0.0.1:8080` permiten desplegarlo como servicio HTTP de baja latencia dentro de una red local.
- Evaluacion de tareas de recuperacion en contexto (needle-in-a-haystack): util para validar pipelines RAG antes de moverlos a produccion, con el test Mini-NIAH como referencia de fiabilidad.
- Prototipado de agentes multi-paso: la combinacion de 16K de contexto, 4 filas concurrentes y decodificacion sostenida de 207 tokens/s a 8K permite orquestar cadenas de llamadas a herramientas en local sin coste por token.

## Benchmarks y rendimiento

El autor publica los siguientes resultados con `hrx-loom 0.3.0` y kernels Mamba2 SSD propios:

| GPU | Target | Carga | TTFT | Decode (ensayo) | Decode (codigo) | Prefill 1K | Prefill 8K | Decode 8K | Mini-NIAH |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Radeon RX 9070 XT (16 GB) | @rdna4 | 2,14 s | 18,4 ms | 214,5 tok/s | 214,5 tok/s | 8.943 tok/s | 13.050 tok/s | 207,0 tok/s | 3/3 |
| Legion Go Z1 Extreme (`chat-8gb`) | @rdna3 | 2,03 s | 104,8 ms | 67,0 tok/s | 66,9 tok/s | 1.212,5 tok/s | no disponible | no disponible | no disponible |
| Radeon 780M iGPU (DDR5) | @rdna3 | 2,43 s | 218,5 ms | 27,8 tok/s | 28,0 tok/s | 757,4 tok/s | no disponible | no disponible | no disponible |

Comparativas declaradas por el autor frente a llama.cpp en RX 9070 XT: +16 % de decodificacion y 2,2-3,7 veces el prefill sobre Vulkan, y +91 % de decodificacion y 2,3-2,8 veces el prefill sobre ROCm (b12973), con paridad de tokens 100 % en modo greedy. Entre Q4_K_M y Q8_0, el autor reporta identico resultado (3/3 Mini-NIAH, 4/4 en usabilidad) con un 15 % mas de velocidad en RX 9070 XT, 26 % en Z1 Extreme y 45 % en Radeon 780M a favor de Q4_K_M.

## Requisitos de hardware

- VRAM estimada: 4,2-4,3 GiB para Q4_K_M en el preset `chat-8gb` (1 fila, 8K de contexto); alrededor de 9 GB de presupuesto para el preset `chat` (4 filas, 16K, chunk de prefill 1024).
- GPU recomendadas: AMD Radeon RX 9070 XT (gfx1201, RDNA 4) como objetivo de maximo rendimiento; Radeon 780M y Ryzen Z1 Extreme (gfx1103, RDNA 3) como objetivos de gama integrada. No es una compilacion para NVIDIA ni para CPUs sin GPU AMD.
- GPU de consumo: si cabe en una RX 9070 XT de 16 GB (214,5 tok/s) y en iGPU con 8-12 GB de memoria compartida (27,8 tok/s en 780M).
- Opciones de despliegue: `loom-serve` de HRX Loom v0.3.0 con flags `--device=amdgpu://0`, `--preset=chat` o `--preset=chat-8gb` y `--memory_bytes`; los pesos derivan del GGUF oficial `ibm-granite/granite-4.0-h-tiny-GGUF`, por lo que tambien son ejecutables en otros runtimes GGUF (no testados por el autor en este bundle).
- Latencia y throughput: TTFT de 18,4 ms en RX 9070 XT, 104,8 ms en Z1 Extreme y 218,5 ms en Radeon 780M; prefill de 8.943-13.050 tok/s en RX 9070 XT; carga inicial en torno a 2 s en todas las plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR/decod. | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Kawlyn/granite-4.0-h-tiny-q4_k_m-loom | 7B totales / 1B activos | 16K (`chat`) | 214,5 tok/s en RX 9070 XT | Apache 2.0 | Bundle HRX Loom, 862 descargas |
| ibm-granite/granite-4.0-h-tiny (base) | 7B totales / 1B activos | no disponible | depende del runtime | Apache 2.0 | Hugging Face, pesos safetensors |
| ibm-granite/granite-4.0-h-tiny-GGUF | 7B totales / 1B activos | no disponible | llama.cpp Vulkan/ROCm: ~16 % decod. y 2,2-3,7x prefill por debajo del bundle Loom (datos del autor) | Apache 2.0 | Hugging Face, GGUF |
| Q8_0 del mismo bundle | 7B totales / 1B activos | igual | 15-45 % mas lento que Q4_K_M segun hardware (datos del autor) | Apache 2.0 | 7,42 GB |

## Limitaciones y advertencias

- Dependencia de plataforma: los kernels IREE y los binarios compilados estan dirigidos a AMD RDNA 3 y RDNA 4 (`gfx1103`, `gfx1201`). No se garantiza el funcionamiento en NVIDIA, Intel ni CPUs sin recompilacion.
- Sesgos: no hay informacion sobre sesgos ni sobre un proceso de alineacion (RLHF/DPO) en la documentacion proporcionada.
- Alucinacion: como todo modelo de 7B con 1B activos, el riesgo de alucinacion es apreciable en tareas de conocimiento factual; se recomienda validar en el dominio de uso.
- Idiomas: la model card no declara cobertura idiomatica; no se debe asumir soporte de calidad en castellano sin pruebas previas.
- Licencia: Apache 2.0 permite uso comercial, pero el bundle incluye binarios propios del autor y el modelo base converge hacia la licencia de IBM, de aplicacion superior si se distribuye.
- Contexto: el preset `chat-8gb` recorta el contexto a 8K y limita a una fila; superar ese limite requiere la configuracion de escritorio.
- Cuantizacion: incluso en Q4_K_M, los pesos de dinamica Mamba2 y los routers MoE se mantienen en F32, de modo que el bundle es mas grande que un Q4 puro de 7B parametros.
- Reproducibilidad: los benchmarks proceden del propio autor y no existe un tercero independiente que los haya replicado en la informacion disponible.
- Madurez: el repositorio se creo el 27 de diciembre de 2026 y no tiene valoraciones en el Hub, asi que no hay retroalimentacion comunitaria acumulada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kawlyn/granite-4.0-h-tiny-q4_k_m-loom
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- GGUF oficial de IBM Granite 4.0 H Tiny: https://huggingface.co/ibm-granite/granite-4.0-h-tiny-GGUF
- Runtime HRX Loom: https://github.com/loom-fun/loom
- Benchmarks y kernels Mamba2 del autor: https://github.com/kawlyn/rx9070xt-loom-models
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
