# johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-HGN

## Resumen

ThinkingCap-Qwen4-35B-A3B-Heretic-HGN es un checkpoint cuantizado en formato Halogen `.hgn` (HT4, codebook `pk16`) del modelo ThinkingCap-Qwen4-35B-A3B, un fine-tune de Qwen4-35B-A3B, al que se le ha aplicado la ablación "Heretic" de yanauto para eliminar comportamientos de rechazo. Lo publica el usuario johnlockejrr y deriva de un pipeline de tres etapas: el fine-tune BF16 de BottleCap AI, la proyección de tensores Heretic y la conversión a formato Halogen con `bf16-to-hgn`.

El modelo base es un transformer MoE de tipo `qwen4_moe` con 35B parámetros totales y aproximadamente 3B activos por token, lo que lo sitúa en la gama de modelos "grandes pero eficientes" pensados para despliegue local. La particularidad de esta ficha es que los pesos no son compatibles con Transformers, vLLM ni llama.cpp: están empaquetados exclusivamente para `halogen-flash-server` sobre AMD Strix Halo (`gfx1151`), con sidecars para decodificación especulativa y torre de visión.

Su relevancia es doble: por un lado demuestra el ecosistema incipiente de formatos de cuantización específicos para aceleradores AMD integrados; por otro, aplica una técnica de abliteration reproducible (rank-3, preservación de norma por columna, filtrado de afinidad de router en 256 expertos) sobre un fine-tune, algo poco documentado hasta ahora. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), con atención, expertos enrutados, MTP, PLE/n-gram y torre de visión |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HT4 (4 bits/peso, trellis-coded), codebook id 3 (`pk16`); política `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1` |
| Idiomas soportados | no disponible (el método Heretic se entrenó con datos bilingües EN + ZH, pero no se declaran idiomas oficiales) |
| Licencia | Apache-2.0 |
| Formato de pesos | Halogen `.hgn` (no compatible con safetensors, GGUF ni Transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parámetros totales con unos 3B activos por token, 256 expertos enrutados, ruta de expertos compartidos, módulo MTP (multi-token prediction), capa PLE con tabla n-gram y una torre de visión opcional. ThinkingCap es un fine-tune BF16 de BottleCap AI sobre ese base, y sobre él se aplicó la ablación Heretic.

La edición Heretic, publicada por yanauto, consiste en una ablación rank-3 bilingüe (EN + ZH) que preserva la norma por columna, con filtrado de afinidad de router sobre los 256 expertos y `alpha_shared = 0.00` (la ruta de expertos compartidos queda intacta). Se editan las capas 8 a 33: `o_proj` de atención y expertos MoE enrutados. Visión, MTP, PLE/n-gram, routers, embeddings, `lm_head` y capas externas quedan byte-idénticos al receta original de Qwen4. El resultado se destila a un `edit_basis.safetensors` de ~654 KB que se aplica por proyección pura de tensores, sin fine-tuning. La abliteration se realiza siempre en BF16; Halogen nunca edita tensores `.hgn`.

La conversión final usa `bf16-to-hgn` 0.1.0 (CUDA) con perfil `ht4` y codebook `pk16`. El tronco y los expertos enrutados se codifican con trellis a 4 bits/peso. Los sidecars (n-gram, drafter v2, visión) proceden del mismo convert y siguen el layout de los publicados por peonist-ai para Qwen4-35B.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (el chat template conserva `reasoning_effort` de Qwen4).
- Tool calling / function calling heredado del chat template de Qwen4.
- Razonamiento multi-paso y comportamiento agéntico (soporte de `reasoning_effort` y tool calls).
- Capacidades multimodales: torre de visión opcional (`qwen4-35b-a3b-vision.hgn`, requiere halogen 0.22.2+ y `HALOGEN_VISION_TOWER=1`).
- Decodificación especulativa mediante drafter v2 (`qwen4-35b-a3b-drafter-v2.hgn`, requiere halogen 0.22.4+).
- Comportamiento "uncensored" / abliterated: se ha reducido la tasa de rechazos según el método Heretic (cifras publicadas para el Qwen4 Heretic stock, no para este pack).
- Capacidades multilingües: no declaradas oficialmente; el método de ablación usó datos EN + ZH.
- Servidor compatible con API OpenAI en el puerto 8731.

## Casos de uso

- Despliegue local en AMD Strix Halo: montar el checkpoint en `halogen-flash-server` 0.22.4+ con Podman o Docker y exponer una API OpenAI-compatible en `:8731` para integrarla en herramientas existentes sin reescribir clientes.
- Asistente de código en estación de trabajo: usar el modelo con tool calling y decodificación especulativa (drafter v2) para autocompletado y refactorización en local, aprovechando que el drafter acelera la generación sin cambiar el verificador principal.
- Análisis de imágenes en local: activar la torre de visión (`HALOGEN_VISION_TOWER=1`) para tareas de OCR, descripción de capturas o extracción de datos de documentos, sin depender de servicios en la nube.
- Investigación en seguridad y alineación: el pack Heretic permite estudiar el efecto de la ablación rank-3 sobre un fine-tune concreto, comparando tasas de rechazo y capacidad con el modelo base sin editar.
- Evaluación de formatos de cuantización: sirve como referencia para medir la degradación de HT4/`pk16` frente a BF16 en un MoE de 35B, útil para quienes investigan trellis coding y cuantización extrema.
- Prototipado de agentes multi-paso: con contexto largo y `reasoning_effort` configurable, se puede construir un agente que planifique, llame herramientas y verifique resultados en local, sin coste de API.
- Generación de texto creativo sin filtros: para proyectos que requieren contenido no censurado (ficción, guiones), el modelo abliterated reduce los rechazos automáticos, aunque conviene revisar el output.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este pack concreto. La model card cita cifras de yanauto para el **Qwen4-35B-A3B-Heretic stock** (no para este ThinkingCap × Heretic HGN), que se reproducen a continuación solo como referencia del método:

| Benchmark | Antes (stock) | Después (Heretic stock) |
|---|---|---|
| StrongREJECT EN | 99.0% | 2.0% |
| TC260 ZH | 93.8% | 16.2% |
| `deccp` thinking | 73.3% | 0.0% |
| HumanEval | no disponible | 94.5% |

Estos números no deben atribuirse a este checkpoint: el autor advierte explícitamente que no son una remedición del pack ThinkingCap × Heretic HGN.

## Requisitos de hardware

- VRAM estimada: el checkpoint principal ocupa 18.4 GB; con n-gram (20.5 GB, leído por caché de fichero, no residente completo), drafter (510 MB) y visión (893 MB), el conjunto ronda los 40 GB en disco. En memoria, el tronco HT4 requiere aproximadamente 18-20 GB de VRAM compartida.
- GPU recomendadas: AMD Strix Halo (`gfx1151`), es decir, Ryzen AI Max / Radeon integrada con memoria unificada. No hay soporte para CUDA, NVIDIA ni ROCm en GPUs discretas según la model card.
- Cabe en consumer GPU: solo en equipos con Strix Halo; no en RTX 4090 ni similares (formato `.hgn` no soportado).
- Opciones de despliegue: exclusivamente `halogen-flash-server` 0.22.0+ (0.22.4+ para drafter v2, 0.22.2+ para visión), en contenedor Podman o Docker con `/dev/kfd`, `/dev/dri`, `--ipc=host` y `--ulimit memlock=-1:-1`.
- Latencia y throughput: no disponibles. La decodificación especulativa con drafter v2 debería reducir la latencia frente a generación autoregresiva pura, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Heretic-HGN (este) | 35B totales / ~3B activos | no disponible | `.hgn` (Halogen HT4) | Apache-2.0 | HF, solo Strix Halo |
| Qwen/Qwen4-35B-A3B (base) | 35B / ~3B | no disponible | safetensors BF16 | Apache-2.0 | HF, amplia compatibilidad |
| yanauto/Qwen4-35B-A3B-Heretic | 35B / ~3B | no disponible | safetensors BF16 | Apache-2.0 | HF, Transformers/vLLM |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B / ~3B | no disponible | `.hgn` (HT4) | Apache-2.0 | HF, solo Strix Halo |

La diferencia clave frente a los demás es que este pack combina el fine-tune ThinkingCap con la ablación Heretic y el formato Halogen, mientras que las alternativas ofrecen o bien BF16 estándar (más portable) o bien HT4 sin fine-tune ni ablación.

## Limitaciones y advertencias

- Los pesos son exclusivamente `.hgn` y **no cargan** en Transformers, vLLM, llama.cpp ni Ollama; requieren `halogen-flash-server`.
- La abliteration elimina rechazos de forma agresiva: el modelo puede generar contenido dañino, ofensivo o inseguro sin filtros. No apto para producción orientada al público sin moderación externa.
- Las cifras de reducción de rechazo y HumanEval citadas son del Qwen4 Heretic stock, no de este pack; no hay medición propia.
- Riesgo de alucinación inherente a un modelo de 35B con ~3B activos; no se han publicado evaluaciones de factualidad para este checkpoint.
- Idiomas soportados no declarados; el método de ablación usó EN + ZH, por lo que el comportamiento en castellano no está verificado.
- Longitud de contexto no disponible en la información proporcionada.
- Dependencia de hardware muy concreta (Strix Halo, `gfx1151`); no hay soporte para NVIDIA ni GPUs discretas AMD.
- El n-gram table (20.5 GB) se lee por caché de fichero y no se mantiene residente: el rendimiento dependerá del almacenamiento.
- El drafter v2 exige halogen 0.22.4+; la visión exige 0.22.2+; versiones anteriores no funcionarán correctamente.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-HGN
- Modelo base (fine-tune): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic de referencia: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Guía de reproducción Heretic: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/tree/main/reproduce
- Repo Heretic: https://github.com/yanauto/qwen4-heretic
- Servidor Halogen: https://github.com/peonist-ai/halogen-flash-server
- Setup de host Strix Halo: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Publicación HT4 de referencia: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- BottleCap AI: https://www.bottlecapai.com/
