# foudryx/NemoChonk-Nano-95B-Preview-Pulse-Mini-25GiB

## Resumen

NemoChonk-Nano-95B-Preview-Pulse-Mini-25GiB es una redistribución cuantizada y empaquetada del checkpoint Preview de Mistral `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE multimodal de 95,2B parámetros totales con 7B activos (A7B) y torre de visión Pixtral de 30 capas. La publica el usuario `foudryx` bajo el runtime propio `pulse-runtime` (versión 2.44.0), con el objetivo de reducir el peso en disco de 58,94 GiB (MXFP4 de referencia) a 26,34 GB mediante compresión sin pérdida de los expertos empaquetados, manteniendo los pesos sin modificar.

El problema que aborda es el despliegue de un MoE multimodal de gran tamaño en GPUs de consumo: el paquete declara caber en una GPU NVIDIA de 16 GB con unos 13,05 GiB de VRAM pico en modo `k_hot` fijo, con decodificación de 29,3 tok/s en HumanEval y 26,8 tok/s en GSM8K sobre una RTX 4060 Ti de 16 GB. La torre de visión se descarga bajo demanda con 1,56 GiB en RAM de CPU y sin VRAM persistente.

Es relevante porque combina una arquitectura MoE de Mistral con soporte imagen-texto, contexto largo y un runtime que permite servir el modelo vía API compatible con OpenAI en hardware de 12–24 GB, algo poco habitual en modelos de esta escala. El check es un Preview: el autor advierte de que los pesos finales de Mistral 5 pueden cambiar y que las releases de Pulse se actualizarán cuando lo haga el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión Pixtral de 30 capas); detalles internos de atención no disponibles |
| Parámetros totales | 95,2B |
| Parámetros activos | 7B (etiqueta A7B del modelo base) |
| Longitud de contexto | No disponible (etiqueta `long-context`; no se especifica cifra) |
| Tipos de cuantización | MXFP4 (base, 58,94 GiB) y slabs comprimidos sin pérdida del paquete Pulse (22,97 GiB texto / 24,53 GiB con visión) |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (licencia `other` en HF) |
| Formato de pesos | Paquete propio de `pulse-runtime` con slabs comprimidos; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral de 95,2B parámetros con 7B activos, etiquetado como Preview de la línea Mistral 5, con torre de visión Pixtral de 30 capas para la tarea `image-text-to-text`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detallan innovaciones de atención (linear attention, decodificación especulativa, etc.) más allá de la propia arquitectura MoE y la torre de visión.

La innovación técnica proviene del empaquetado: los pesos se distribuyen en slabs comprimidos sin pérdida (19,289 GiB para los expertos empaquetados) que `pulse-runtime` descomprime una sola vez al arrancar en modo `ram` usando 8 hilos nativos C, o de forma bajo demanda en modos `mmap` y `direct`. El control se realiza con los parámetros `--expert-io` (`auto`, `ram`, `mmap`, `direct`) y `--k-hot` (número de expertos calientes residentes en GPU). El paquete incluye wheels por plataforma (Windows amd64 y Linux manylinux x86_64) para Python 3.11 y 3.14.

## Capacidades

- Generación de texto y razonamiento extremo a extremo con decodificación por tokens.
- Resolución de problemas matemáticos (GSM8K) y generación de código (HumanEval) verificadas en el paquete.
- Capacidad multimodal imagen-texto a través de la torre de visión Pixtral de 30 capas, servida bajo demanda (`/v1/vision`).
- Contexto largo (según la etiqueta `long-context`; longitud exacta no disponible).
- Servicio API compatible con OpenAI (`/v1/chat/completions`) en el puerto local 8095, consumible desde Open WebUI, LM Studio, `curl` y el SDK `openai`.
- Modo de chat interactivo en terminal mediante `--cli`.
- No se documenta explícitamente tool calling, function calling ni soporte de agentes en la información disponible.

## Casos de uso

- Atención al cliente multimodal en una GPU de 16 GB: el modelo puede recibir capturas o fotos del usuario (facturas, productos, errores de pantalla) y responder con texto, dado que len la torre Pixtral se descarga bajo demanda y solo ocupa 1,56 GiB de RAM de CPU.
- Generación de código asistida en producción: los resultados de HumanEval (16/16) y HumanEval+ (16/16) indican fiabilidad para completar funciones y tests, y el servidor compatible con OpenAI facilita su integración en IDEs o pipelines de CI.
- Asistente matemático en entornos educativos o de análisis: GSM8K con 14/16 exactos y 26,8 tok/s lo hacen utilizable en aplicaciones interactivas de resolución de problemas.
- Inferencia de MoE en estaciones de trabajo domésticas con RTX 4060 Ti 16 GB o RTX 5090: el empaquetado de 26,34 GB y el modo `ram` (22 GiB) permiten desplegar un modelo de 95B sin cloud, algo imposible con el checkpoint MXFP4 original.
- Prototipado e investigación de MoE multimodal: los scripts `pulse-doctor` y `pulse-selftest` y los modos de io de expertos (`direct`, `mmap`, `ram`, `auto`) facilitan la experimentación con la política de caché de expertos (`--k-hot`).
- Servicio local de imagen-texto para automatización de documentos: digitalización y descripción de imágenes mediante `image-text-to-text` con la torre de visión servida bajo demanda.
- Sandbox de despliegue ligero en contenedores o VMs: el paquete incluye wheels por plataforma (Windows y Linux x64) y se instala con `pip`, lo que simplifica la puesta en marcha en entornos reproducibles.

## Benchmarks y rendimiento

| Métrica | Base MXFP4 (58,94 GiB) | Paquete Pulse Mini 25GiB |
|---|---:|---:|
| Tamaño en disco (texto / con visión) | 55,83 / 58,94 GiB | 22,974 / 24,532 GiB (26,34 GB) |
| Expertos empaquetados (comprimidos sin pérdida) | ~51,6 GiB | 19,289 GiB |
| VRAM pico en GPU / limpieza tras cierre | ~15,3 GiB | 13,0524 GiB (`k_hot=224`) / 8,22 MiB |
| HumanEval[0:16] (N=16, thinkcap=256) | — | 16/16 (100,0 %) base y plus, 29,3 tok/s |
| GSM8K[768:784] (N=16, exact match) | — | 14/16 (87,5 %), 26,8 tok/s |
| WikiText-2 PPL (256 / 1024 tokens) | 8,0161 / 4,6119 | 10,3353 / 5,2915 |
| Torre de visión 30L Pixtral | 3,11 GiB BF16 | 1,56 GiB RAM CPU, 0,00 MiB VRAM persistente |

Mediciones realizadas por el autor en una única RTX 4060 Ti de 16 GB, a partir de logs en disco y sin NaN. Los datos comparativos con modelos de terceros no se han publicado en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,05 GiB pico en configuración `k_hot=224`; calculado ~10 GiB en GPU de 12 GB con `--expert-io direct --k-hot 0` (no verificado en tarjeta de 12 GB); calculado ~21,5 GiB en GPU de 24 GB con `--expert-io ram`.
- GPU recomendadas: RTX 4060 Ti 16 GB (medida), GPU de 12 GB (calculada), GPU de 24 GB (calculada), RTX 5090 32 GB (calculada, con `--k-hot 512` para 512/512 expertos residentes).
- Cabe en GPU de consumo: sí, en las configuraciones `direct`, `mmap` y `ram`; en `ram` requiere 48–64 GB de RAM del sistema.
- RAM del host: 16–32 GB NVMe SSD en `direct` (~3,1 GiB); 32 GB en `mmap` (~14–21 GiB); 48–64 GB en `ram` (~22 GiB).
- Opciones de despliegue: `pulse-runtime` (wheels Windows amd64 y Linux x86_64, Python 3.11 y 3.14), `pulse-serve` con API OpenAI en `http://127.0.0.1:8095/v1`, y modo CLI interactivo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29,3 tok/s en HumanEval y 26,8 tok/s en GSM8K sobre RTX 4060 Ti 16 GB en modo `ram` con `k_hot=224`; no se publica latencia de primer token.
- Requisitos de software: PyTorch CUDA (`cu130` verificado en Windows con Python 3.11.9 y 3.14.7; `cu126`/`cu128` no probados), `triton-windows` solo en Windows, y CUDA `sm_75`–`sm_120`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| NemoChonk-Nano-95B-Preview-Pulse-Mini-25GiB | 95,2B totales / 7B activos | No disponible | HumanEval 16/16, GSM8K 14/16, WT2-1024 PPL 5,2915 | mistral-5-ecosystem-open-weight-license | HF (`foudryx`, 0 descargas) |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95,2B totales / 7B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | HF (modelo base) |
| NemoChonk-Nano-95B-Preview-Pulse-Core-29GiB | 95,2B totales / 7B activos | No disponible | WT2-1024 PPL 4,8872 (27,68 GiB texto) | mistral-5-ecosystem-open-weight-license | HF (release hermana) |
| NemoChonk-Nano-95B-Preview-Pulse-Pro-32GiB | 95,2B totales / 7B activos | No disponible | WT2-1024 PPL 4,8349 | mistral-5-ecosystem-open-weight-license | HF (release hermana) |

Otros modelos comparables fuera del ecosistema Pulse: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint Preview: si Mistral publica pesos finales de Mistral 5, este paquete seguirá reflejando exclusivamente los pesos Preview.
- Pérdida de fidelidad de perplejidad respecto al baseline MXFP4: WT2-256 pasa de 8,0161 a 10,3353 y WT2-1024 de 4,6119 a 5,2915, un compromiso explícito del tier Mini de 25 GiB.
- La licencia `mistral-5-ecosystem-open-weight-license` (`other`) no es una licencia estándar; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- El runtime no es interoperable con herramientas habituales: no se documenta exportación a GGUF, safetensors estándar, vLLM, llama.cpp, Ollama ni TGI. Depende de los wheels propios `pulse-runtime 2.44.0`.
- Compatibilidad de drivers CUDA limitada a `cu130` verificado; `cu124` no publica wheels para Python 3.14 en Windows y `cu126`/`cu128` no se han probado.
- Las configuraciones para GPU de 12 GB, 24 GB y RTX 5090 están calculadas pero no verificadas en hardware.
- Riesgo de alucinación no cuantificado; los benchmarks se limitan a 16 muestras de HumanEval y 16 de GSM8K, insuficientes para extrapolar fiabilidad en producción.
- Idiomas soportados no disponibles; no se puede garantizar calidad en castellano ni en otros idiomas fuera del inglés implícito en los benchmarks.
- Longitud de contexto no cuantificada: la etiqueta `long-context` no viene acompañada de una cifra verificable.
- Repositorio recién creado (0 descargas, 0 likes): no hay evidencia de comunidad ni de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/foudryx/NemoChonk-Nano-95B-Preview-Pulse-Mini-25GiB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/foudryx/NemoChonk-Nano-95B-Preview-Pulse-Mini-25GiB/blob/main/LICENSE.md
- Wheels y runtime incluidos en el repositorio del modelo (`wheels/pulse_runtime-2.44.0-py3-none-win_amd64.whl` y `...-manylinux_2_17_x86_64.whl`)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
