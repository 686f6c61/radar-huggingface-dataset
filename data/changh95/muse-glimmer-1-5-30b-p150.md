# changh95/Muse-Glimmer-1.5-30B-p150

## Resumen

Muse-Glimmer-1.5-30B-p150 es un paquete de despliegue de terceros (cuenta `changh95`) que porta el modelo multimodal denso Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs, a una única tarjeta Tenstorrent Blackhole p150. Incluye el binario precompilado `tt-lab-muse-glimmer` v1.4, escrito en C++20 con firmware RISC-V BRISC/TRISC embebido, que se ejecuta en Linux sobre metal desnudo sin Python, PyTorch, tt-metal ni Docker. El modelo base tiene 29,8B parámetros (27,85B de LLM de texto más 1,92B de codificador de percepción ViT-G/14 de 50 capas) y una ventana de contexto nativa de 1.048.576 tokens.

El paquete es relevante porque demuestra inferencia de un modelo multimodal de 30B con contexto de 1M y decodificación especulativa DFlash-2 sobre hardware no-GPU (aceleradores Tensix de Tenstorrent), con perfiles de servicio explícitos para un solo usuario y para batching continuo multi-usuario, además de codificación restringida por gramática JSON Schema 2020-12 y soporte de imagen y vídeo en el propio dispositivo.

Es un port no oficial, sin afiliación ni respaldo de Meta. Los pesos se descargan sin modificar de los repositorios upstream bajo licencia Apache-2.0, sujeta a la política de uso de Meta (`USAGE_POLICY.md`). El repositorio de Hugging Face ocupa 0,0 GB porque los pesos no se alojan allí: se obtienen en el primer arranque desde `meta-models/Muse-Glimmer-1.5-30B` (59,6 GB) y `meta-models/Muse-Glimmer-1.5-30B-assistant` (5,54 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal multimodal denso: 52 capas de texto con esquema `[SWA, SWA, SWA, Global]` (39 capas SWA con ventana deslizante de 2.048 y NeoX-RoPE; 13 capas Global NoPE de contexto completo) más codificador visual ViT-G/14 de 50 capas |
| Parametros totales | 29,8B (27,85B LLM de texto + 1,92B codificador de percepción) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | BFP8 en las 13 capas Global NoPE KV; BF16 en los anillos SWA-2048; imágenes de pesos en dispositivo de 18,48 GiB (`default`) y 14,89 GiB (`fast`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (sujeta a `USAGE_POLICY.md` de Meta) |
| Formato de pesos | Checkpoint upstream en safetensors convertido localmente a imágenes de pesos de dispositivo propietarias del runtime `tt-lab-muse-glimmer` |

Dimensiones internas del LLM: `H = 6.656`, SwiGLU `I = 19.968`, GQA con 32 cabezas Q y 2 KV, `head_dim = 128`, vocabulario de 202.048 tokens, atención con salida con compuerta, QK-RMSNorm sin escala y logit softcap de 20,0.

## Arquitectura y entrenamiento

El LLM de texto combina atención de ventana deslizante y atención global en un patrón `[SWA, SWA, SWA, Global]`: tres de cada cuatro capas usan ventana de 2.048 tokens con RoPE NeoX, y una de cada cuatro mantiene contexto completo sin posición (NoPE). Las capas SWA almacenan su KV en anillos BF16 de 2.048 entradas (39 anillos), mientras que las capas globales usan KV en BFP8 (13 capas). Este reparto es lo que permite sostener 1M de tokens en memoria de dispositivo sin crecimiento lineal del coste de atención. El codificador visual ViT-G/14 de 50 capas se ejecuta íntegramente en el dispositivo.

El paquete añade decodificación especulativa DFlash-2 con el modelo borrador oficial `Muse-Glimmer-1.5-30B-assistant` (`block_size = 16`), un motor de prefill v2, carga de pesos por DMA PCIe con 8 canales en paralelo, almacenamiento en caché de prefijos en dispositivo y en host (hasta 6 GiB de instantáneas) y decodificación restringida por gramática JSON Schema 2020-12. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO, etc.) no están disponibles en la información proporcionada: la model card remite a la ficha original de Meta. La conversión a imágenes de dispositivo se hace en CPU una sola vez por perfil, es determinista, no requiere calibración y es reanudable (~4 minutos).

## Capacidades

- Generación de texto, razonamiento con `reasoning_effort` configurable, código y matemáticas en el modelo base.
- Comprensión de imagen en el dispositivo: TTFT de 985–992 ms sobre una imagen de 448 x 448.
- Comprensión de vídeo nativa en el dispositivo: TTFT extremo a extremo de 1.054–1.078 ms sobre un GIF animado de 3 s y 6 fotogramas de 224 x 224, lista de fotogramas o vídeo H.264 MP4, con agrupación temporal exacta `Time: {ts:.1f}s`.
- Decodificación especulativa DFlash-2 en el dispositivo con un solo comando (`block_size = 16`).
- Generación estructurada con gramática restringida JSON Schema 2020-12.
- Llamada a herramientas y flujos agénticos (uso previsto declarado: *agentic tool calling*).
- Contexto ultralargo de 1.048.576 tokens, validado con Needle-in-a-Haystack a 142K mediante prefill a 416 tok/s.
- Batching continuo multi-usuario con hasta 8 solicitudes simultáneas (máximo configurable 16) y aceleración automática híbrida `active == 1`.
- Compatibilidad con clientes de API OpenAI y Anthropic.
- Multilingüe: no disponible (no se declaran idiomas soportados).

## Casos de uso

- Análisis de documentos largos: el modelo procesa hasta 1.048.576 tokens por petición, con prefill de 814 tok/s a 32K y 416 tok/s a 142K en Needle-in-a-Haystack, lo que permite resumir o interrogar expedientes, normativa o bases de código completas sin trocear el contexto.
- Asistencia de programación con llamada a herramientas: el soporte de *tool calling* y de decodificación restringida por JSON Schema 2020-12 permite integrar el modelo en flujos donde la salida debe validar contra un esquema fijo (interfaces de herramientas, parches estructurados, configuraciones).
- Servicio local sin GPU: el binario en C++20 se ejecuta sobre metal desnudo en Linux x86-64 con AVX2 y glibc 2.35+, sin Python ni PyTorch, con una RSS del servidor tras el arranque de 166 MiB; encaja en entornos offline o restringidos donde no se admite un stack de ML convencional.
- Atención al cliente automatizada multi-turno: con 8 solicitudes concurrentes se obtienen 121,0–139,5 tok/s agregados y paridad exacta 8/8 en decodificación codiciosa, lo que da latencia predecible y salida reproducible para soporte automatizado.
- Inspección visual y de vídeo en inspección de calidad o análisis de contenido: el codificador ViT-G/14 en dispositivo da TTFT de ~1 s por imagen de 448 x 448 y sobre vídeo de 6 fotogramas, suficiente para clasificar o describir ráfagas de material audiovisual sin mover los datos a otra máquina.
- Evaluación de modelos de investigación con contexto ultralargo: el parche de 1M tokens y el almacenamiento en caché de prefijos en dispositivo y en host (hasta 6 GiB) permiten experimentos repetidos sobre el mismo prefijo largo sin recomputarlo.
- Despliegue en el borde con un solo acelerador: todo el modelo cabe en una única Blackhole p150 con 120 tiles Tensix utilizables, lo que simplifica arquitecturas de nodo único en laboratorio o prototipado.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K y similares) en la model card; remite a la ficha del modelo original. Las cifras disponibles son de rendimiento del runtime:

| Metrica | Valor |
|---|---|
| Prefill HTTP en frío, 8K | 1.058 tok/s |
| Prefill raw del dispositivo (PF2) | 1.202 tok/s |
| Prefill a 32K | 814 tok/s |
| Prefill a 142K (Needle-in-a-Haystack) | 416 tok/s |
| TTFT imagen 448 x 448 | 985–992 ms |
| TTFT vídeo 3 s / 6 fotogramas 224 x 224 | 1.054–1.078 ms |
| Decodificación DFlash-2 perfil `default` | 61,5–71,1 tok/s |
| Decodificación DFlash-2 perfil `fast` | 70,4 tok/s |
| Batching, solicitud aislada (`active == 1`) | 50,8–62,3 tok/s |
| Batching, agregado con 8 solicitudes concurrentes | 121,0–139,5 tok/s |
| Paridad codiciosa con 8 solicitudes | 8/8 exacta |
| RSS del servidor tras arranque | 166 MiB (130 MiB anónima; pico 714 MiB con 142K y visión) |
| Carga de pesos | DMA PCIe de 8 canales en paralelo |

## Requisitos de hardware

- Acelerador obligatorio: una Tenstorrent Blackhole p150 (120 tiles Tensix utilizables) con el driver tt-kmd 2.10 o posterior; por defecto abre el chip 0 (`/dev/tenstorrent/0`), reconfigurable con `-- --device N` o `MG_DEVICE=N`.
- No es compatible con GPU NVIDIA ni AMD: el runtime es específico para Tensix. No aplica el cálculo de VRAM por cuantización de llama.cpp o vLLM.
- Memoria de dispositivo: las imágenes de pesos de 18,48 GiB (`default`) o 14,89 GiB (`fast`) viven en el dispositivo; las imágenes de DFlash-2 en caché suman 1,45 GiB.
- Host: Linux x86-64 con AVX2 y glibc 2.35+ (Ubuntu 22.04 o posterior); 16 GB de RAM mínimo y 32 GB recomendados; una página de 1 GiB de hugepage libre por servidor (`hugepages-1048576kB/free_hugepages >= 1`), obligatoria como búfer DMA.
- Disco: unos 86 GiB para el perfil `default` y 82 GiB para `fast`, incluyendo el checkpoint base (59,6 GB), el borrador DFlash-2 (5,54 GB, opcional con `--no-dflash`) y las imágenes convertidas en `~/.cache/tt-model/muse-glimmer-1.5-30b-p150/device-images/`.
- Perfiles de servicio: `default` y `fast` con `--single-user` (batch fijo 1); `batch` y `batch-fast` con `--batch --max-batch 8` (hasta 16).
- Despliegue: `tt-model pull` / `serve` / `check` / `stop` mediante tt-model-manager v6, o bien `install.sh` y `run.sh` con bash. No se soportan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; la conversión inicial en CPU lleva ~4 minutos por perfil y el primer arranque descarga los checkpoints.

## Comparativa con modelos similares

No hay datos suficientes para comparar con modelos comparables. La información proporcionada no incluye resultados de benchmarks del modelo base frente a alternativas, y el formato de despliegue (imágenes de pesos para Tensix) no es directamente trasladable a stacks de GPU.

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-p150 | 29,8B (denso) | 1.048.576 | Tenstorrent Blackhole p150 | Apache-2.0 (con `USAGE_POLICY.md` de Meta) | Paquete de terceros en Hugging Face; pesos vía repositorios upstream |
| Muse-Glimmer-1.5-30B (upstream) | 29,8B (denso) | 1.048.576 | No especificado en la información disponible | Apache-2.0 | `meta-models/Muse-Glimmer-1.5-30B` |
| Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | No aplica (borrador DFlash-2) | Apache-2.0 | `meta-models/Muse-Glimmer-1.5-30B-assistant` |
| Alternativas de 30B de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El paquete es un port de terceros no afiliado ni avalado por Meta; los problemas de compatibilidad o calidad deben atribuirse a `changh95`, no al modelo base.
- La licencia Apache-2.0 queda sujeta a la política de uso de Meta (`USAGE_POLICY.md`); es necesario revisarla antes de cualquier uso comercial.
- Los pesos no forman parte del repositorio: el primer arranque descarga 59,6 GB más 5,54 GB opcionales y requiere ~86 GiB de disco en el perfil `default`.
- Requiere hardware exclusivo: no hay camino de ejecución en GPU ni en CPU, y sin una página hugepage de 1 GiB el servidor se niega a arrancar.
- Construcción del binario limitada a `GLIBC_2.35`: no funciona en distribuciones más antiguas que Ubuntu 22.04.
- No se declaran idiomas soportados; no hay evidencia en la información disponible sobre cobertura multilingüe.
- No se publican benchmarks académicos del modelo en esta ficha; el rendimiento en razonamiento, código o matemáticas no está verificado de forma independiente aquí.
- Riesgo de alucinación y sesgos: no disponible (la model card no aporta análisis).
- El modo de contexto completo (1M) depende de los 13 anillos BFP8 globales y de hasta 6 GiB de caché de prefijos en host; el pico de RSS crece hasta 714 MiB en escenarios de 142K con visión.
- El batching continuo requiere activar explícitamente `--batch`; en los perfiles `batch` la aceleración híbrida `active == 1` solo se aplica cuando queda una solicitud aislada.
- La decodificación especulativa usa un borrador opcional: si se desactiva con `--no-dflash`, los valores de throughput de la tabla no son aplicables.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/changh95/Muse-Glimmer-1.5-30B-p150
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Código fuente incluido en el paquete: `extra_code/tt_lab_muse_glimmer/`
