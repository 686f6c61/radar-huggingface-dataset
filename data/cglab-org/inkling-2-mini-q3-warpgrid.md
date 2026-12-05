# cglab-org/Inkling-2-Mini-Q3-warpgrid

## Resumen

Inkling-2-Mini-Q3-warpgrid es una cuantización híbrida de 3,25 bits por peso (bpw) del modelo thinkingmachines/Inkling-2-Mini, publicada por cglab-org. El esquema combina 18 capas MoE en Q3 de grupo 64 y 6 capas MoE interiores en Q2 de grupo 64, dando un peso en disco de 12,85 GiB frente a los 18,0 GiB del checkpoint original. Está diseñada específicamente para ejecutarse en Macs Apple Silicon de 16 GB mediante el motor de inferencia C++20/Metal warpgrid, sin dependencias de Python, PyTorch ni MLX.

El modelo base es un transformer con arquitectura MoE y mecanismo de bucle (loop) interno, según se deduce de los nombres de capas del tensor layout (prelude, loop entry/mid/exit, coda). La cuantización preserva atención, controladores de bucle, embeddings, normas y router en precisión original, y descarta la torre de visión para liberar aproximadamente 1,1 GiB de RAM y maximizar el espacio de caché KV en equipos de 16 GB.

Su relevancia actual reside en que demuestra que un MoE con vision y bucle puede caber y ser usable en hardware de consumo de gama alta (Apple M4 Mac mini), con una retención de codificación del 93,8 % respecto al original (45/50 frente a 48/50 en HumanEval Pass@1) y una salida de razonamiento idéntica token a token en el test Canary 323.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle interno (prelude, loop, coda); capas densas en atención, controladores y router |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo (flag `--max-seq-len 32768`); 16.384 en las mediciones de rendimiento |
| Tipos de cuantizacion | Híbrida 3,25 bpw: 18 capas MoE `Q3_G64` (3,5 bpw asimétrica) + 6 capas MoE `Q2_G64` (2,5 bpw asimétrica); proyecciones densas en W8A16 FP8 E4M3 en carga |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio de warpgrid (tensores `q3_lo`, `q3_hi`, `q3_scale`, `q3_min`, `q2_weight`, `q2_scale`, `q2_min`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento, no un modelo entrenado desde cero. El esquema de cuantización asigna Q3 de grupo 64 (3,5 bpw, layout bit-split 2+1 con 28 bytes por cada 64 pesos: 16 B de 2 bits bajos, 8 B de 1 bit alto, 2 B de escala FP16 y 2 B de mínimo FP16) a 18 capas MoE que cubren el preludio completo (L0–L5), la entrada, parte media y salida del bucle (L6, L11–L12, L15–L17) y la coda completa (L18–L23, originalmente MXFP8 en L20–L23). Las 6 capas MoE interiores del bucle (L7–L10, L13–L14) se cuantizan a Q2 de grupo 64 (2,5 bpw).

La calibración usa una matriz de activación `imatrix` de 8.192 tokens de código y documentación sobre la proyección `w13`, con refinamiento alternado Lloyd-Max. La dequantización es `w = ((lo | (hi << 2)) * scale) + min` para Q3 y `w = (q * scale) + min` para Q2. Las copias densas en BF16 y el tensor `unembed_w` se liberan automáticamente en GPUs con menos de 24 GiB. El motor warpgrid implementa decodificación especulativa DFlash 2 con `k=6`, prevención de bucles DRY nativa en GPU con latencia inferior a 5 µs, muestreo `min_p` y RadixPrefixCache con checkpoints de cola.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de bucle interno (etiquetas think gestionadas por el motor).
- Generación de código: 90,0 % Pass@1 en los primeros 50 problemas de HumanEval con decodificación greedy.
- Razonamiento con salida determinista verificable: Canary 323 idéntico token a token respecto al modelo original.
- Tool calling y function calling: no confirmado explícitamente en la información disponible; el motor expone API compatible con OpenAI (`/v1`), lo que facilita su integración.
- Capacidades multimodales de visión: el modelo base las soporta, pero esta cuantización elimina la torre de visión, por lo que no están disponibles en este checkpoint.
- Capacidades multilingües: no disponible.
- Servido local con API OpenAI-compatible en el puerto 8888, con manejo de `context_length_exceeded` (HTTP 400 JSON) para compactación automática del cliente.

## Casos de uso

- Asistente de código local en Mac de 16 GB: el modelo alcanza 90 % Pass@1 en HumanEval y 25,45 tok/s con decodificación especulativa DFlash 2 en tareas de Python, lo que permite autocompletado y generación de funciones en un portátil o mini de escritorio sin GPU dedicada.
- Desarrollo en entornos sin conectividad o con requisitos de privacidad: al ejecutarse íntegramente en local con warpgrid (sin Python ni PyTorch), el código y los prompts no salen del equipo, adecuado para sectores regulados.
- Automatización de tareas de documentación técnica: la `imatrix` de calibración incluye documentación, y el contexto de 32.768 tokens permite procesar ficheros README, manuales o especificaciones completas en una sola pasada.
- Prototipado de agentes con razonamiento encadenado: el modo de bucle interno y la prevención de bucles DRY en GPU facilitan cadenas de razonamiento largas sin repeticiones patológicas, útil para pipelines de varios pasos.
- Servicio de inferencia ligero en flota de Macs: la API compatible con OpenAI permite desplegar el modelo detrás de herramientas existentes (clientes OpenAI, LangChain, etc.) en un parque de equipos Apple Silicon sin infraestructura CUDA.
- Evaluación y comparación de cuantizaciones: al conservar la salida Canary 323 exacta, sirve como referencia para medir el impacto de esquemas Q2/Q3 en otras tareas de código y razonamiento.
- Generación de código en CI/CD: el binario único y la descarga vía `hf download` permiten integrarlo en runners macOS para tareas de revisión automática o generación de tests.

## Benchmarks y rendimiento

HumanEval Pass@1 sobre los primeros 50 problemas de `openai/openai_humaneval`, decodificación greedy (`temperature=0.0`, `max_tokens=2048`), tests oficiales de OpenAI:

| Modelo | Tamano en disco | HumanEval Pass@1 (50) | Retencion de codigo | Canary 323 |
|---|---:|---:|---:|---|
| Original (NVFP4/MXFP8) | 18,0 GiB | 48/50 (96,0 %) | 100,0 % | Baseline |
| Q3 (este modelo) | 12,85 GiB | 45/50 (90,0 %) | 93,8 % | Identico token a token |

Rendimiento en Apple M4 Mac mini de 16 GB (99,22 GB/s), sin contención, con `--max-slots 1 --max-chunk 256 --max-seq-len 16384`:

| Configuracion | Throughput | Huella pico | Notas |
|---|---:|---:|---|
| `llama-server` (UD-IQ2_XXS.gguf, 7,9 GiB) | 16,1 tok/s | — | Baseline (14 formatos GGML) |
| warpgrid Q3 (raw) | 20,64 tok/s | 13,40 GiB | Canary 323 exacto (48,46 ms/tok) |
| warpgrid Q3 + DFlash 2 (`k=6`, Canary 323) | 20,65 tok/s | 13,76 GiB | `mean_a = 4,00`, ~2,19 GiB de páginas libres |
| warpgrid Q3 + DFlash 2 (`k=6`, código Python) | 25,45 tok/s | 13,76 GiB | +58 % frente a `llama-server`, `mean_a = 4,65 tok/step` (61,3 % de aceptación) |

En Apple M5 Max, el motor warpgrid v0.4.8 reporta hasta 3.125 tok/s de prefill a 4K y 87,5 tok/s de decodificación en bruto (dato del motor, no específico de este checkpoint).

## Requisitos de hardware

- VRAM/RAM unificada estimada: 13,40 GiB en decodificación raw y 13,76 GiB con DFlash 2 en un Mac de 16 GB; el peso en disco es de 12,85 GiB (repo de 13,8 GB).
- Hardware objetivo: Apple Silicon con Metal 3.1 (M3/M4) o Metal 4 (M5); el caso de referencia es un Apple M4 Mac mini de 16 GB con 11,84 GiB de working set de GPU.
- GPU dedicadas: no se documenta soporte CUDA en la información disponible; el motor warpgrid es específico de macOS arm64. En GPUs con menos de 24 GiB se liberan automáticamente las copias densas BF16 y `unembed_w`.
- Cabe en GPU de consumo: sí, en Macs de 16 GB; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: warpgrid v0.4.8 (binario precompilado macOS arm64 o compilación con `make -j`); no compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propio.
- Latencia y throughput: 48,46 ms/token en raw (20,64 tok/s) y 25,45 tok/s en código Python con DFlash 2 en M4 Mac mini; prefill de hasta 3.125 tok/s a 4K en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval Pass@1 (50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Q3-warpgrid (este) | no disponible | 32.768 | 45/50 (90,0 %) | Apache 2.0 | Hugging Face, formato warpgrid |
| Inkling-2-Mini original (NVFP4/MXFP8) | no disponible | no disponible | 48/50 (96,0 %) | Apache 2.0 | Hugging Face, 18,0 GiB |
| Inkling-2-Mini UD-IQ2_XXS (GGUF) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, 7,9 GiB, vía llama.cpp |

No se dispone de datos de benchmarks de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión está eliminada: este checkpoint no procesa imágenes aunque el modelo base sea multimodal.
- La retención de codificación es del 93,8 %: se pierden 3 de 50 problemas de HumanEval respecto al original, por lo que en tareas de código críticas conviene validar contra el modelo completo.
- El formato de pesos es propietario de warpgrid: no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni transformers sin conversión, que no está documentada.
- Solo funciona en macOS 15+ sobre Apple Silicon arm64; no hay soporte para Linux, Windows ni GPUs NVIDIA/AMD.
- El rendimiento depende del motor: las cifras de tok/s son específicas de warpgrid v0.4.8 y del M4 Mac mini; en otros equipos variarán.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad factual en la información disponible; al ser una cuantización agresiva (Q2 en 6 capas), puede degradar tareas de razonamiento distintas del código.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe más allá de lo que herede del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el motor warpgrid deben verificarse por separado; la licencia del motor no se detalla en la información disponible.
- El límite de contexto práctico está acotado por la RAM: con 13,76 GiB de huella pico en un equipo de 16 GB, contextos muy largos reducen el espacio disponible para caché KV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cglab-org/Inkling-2-Mini-Q3-warpgrid
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del motor warpgrid: https://github.com/cglab-public/warpgrid
- Release warpgrid v0.4.8: https://github.com/cglab-public/warpgrid/releases/tag/v0.4.8
- Modelo draft DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Dataset de evaluación HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
