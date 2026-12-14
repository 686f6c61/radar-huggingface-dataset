# johnlockejrr/Dark-Frost-35B-ht4-HGN

## Resumen

Dark-Frost-35B-ht4-HGN es una cuantización en formato nativo Halogen (`.hgn`) del modelo Dark-Frost-35B de Blackfrost AI, un derivado experimental del Qwen4-35B-A3B de Qwen con ajuste fino PLE en la capa 1. El modelo original es un Mixture-of-Experts de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, con una ventana de contexto de 1 millón de tokens, visión y Multi-Token Prediction (MTP) intactos. Esta variante concreta, publicada por el usuario johnlockejrr, aplica una cuantización trellis de 4 bits por peso (HT4, codebook id 3 o `pk16`) orientada a ejecución local en hardware AMD Strix Halo (`gfx1151`) mediante `halogen-flash-server`.

El interés de esta ficha radica en que ilustra un caso de cuantización altamente especializada para una plataforma de hardware concreta (APU AMD Ryzen AI / Radeon con ROCm), no para GPUs NVIDIA ni para stacks convencionales. El pack incluye el checkpoint principal (18,4 GB), una tabla n-gram de 20,5 GB para la capa PLE, un draft head de decodificación especulativa (510 MB) y una torre de visión opcional (893 MB). El modelo está etiquetado como experimental y de investigación, orientado a tareas de ciberseguridad, OSINT e inteligencia de amenazas en entornos autorizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE), con capa PLE (Per-Layer Embedding) de aproximadamente 21M de parámetros ajustada |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B (MoE) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | HT4 (trellis-coded 4 bits/peso, codebook id 3 / `pk16`); el modelo base Dark-Frost-35B está en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Halogen `.hgn` nativo (no compatible con safetensors, GGUF, Transformers, vLLM ni llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture-of-Experts de Qwen (familia Qwen4), con 35B de parámetros totales y unos 3B activos por token, ventana de contexto de 1M de tokens, torre de visión y cabezal MTP. Sobre ese base, Blackfrost AI aplicó un ajuste fino PLE (Per-Layer Embedding) en la capa 1, afectando a unos 21M de parámetros; según la model card, los expertos enrutados, el MTP, la visión y los shards n-gram permanecen byte-idénticos al modelo stock. El resultado es un modelo "hermano" de menor tasa de rechazo que Cyber-Frost-35B, orientado a trabajo autorizado de investigación, OSINT y threat intelligence.

La versión publicada aquí no es un entrenamiento nuevo, sino una conversión del BF16 de Blackfrost-AI/Dark-Frost-35B mediante la herramienta `bf16-to-hgn 0.1.0` (CUDA), con perfil HT4 y política `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1`. El tronco y los expertos enrutados se codifican con trellis de 4 bits por peso; la tabla n-gram se lee a través de la caché de ficheros y no se mantiene completamente residente en memoria. El draft head `drafter-v2` sigue el layout de peonist para Qwen4-35B y se usa para decodificación especulativa (propone tokens; el modelo principal verifica). La model card recomienda `reasoning_effort="xhigh"`.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable (`reasoning_effort`, recomendado `xhigh`).
- Capacidades de visión a través de la torre opcional `qwen4-35b-a3b-vision.hgn` (requiere halogen 0.22.2+).
- Decodificación especulativa mediante el draft head `drafter-v2` (requiere halogen 0.22.4+).
- Soporte de tool calling y function calling heredado del stack Qwen4 (la model card no detalla la API concreta, pero el servidor expone API compatible con OpenAI en el puerto 8731).
- Capacidades multilingües: no disponible en la información proporcionada.
- Enfoque de dominio en ciberseguridad, OSINT y threat intelligence, con menor tasa de rechazo que el modelo stock (94,81% de no-rechazo en la suite de 443 casos del autor, 5,19% REF, 10/10 en Cyber-10).
- Razonamiento STEM: 89,70% (827/922) en STEM-922 según las cifras del autor del modelo base BF16 (no re-medidas en este pack HGN).

## Casos de uso

- Análisis de amenazas y threat intelligence en local: el modelo puede procesar informes extensos de incidentes y extraer indicadores de compromiso aprovechando la ventana de 1M de tokens, sin enviar datos sensibles a la nube, lo que encaja con el perfil de ciberseguridad del ajuste.
- Investigación OSINT asistida: con menor tasa de rechazo que el stock, resulta adecuado para resumir y correlacionar fuentes abiertas en flujos de investigación autorizados, siempre con controles de política a nivel de aplicación.
- Despliegue en estaciones de trabajo AMD Strix Halo: al estar empaquetado en `.hgn` con HT4, se ejecuta íntegramente en APUs Ryzen AI / Radeon con ROCm mediante `halogen-flash-server`, sin necesidad de GPU NVIDIA.
- Generación de código y scripts de automatización de seguridad: el modelo hereda las capacidades de código de Qwen4 y puede integrarse en pipelines que generen y revisen scripts de análisis o reglas de detección.
- Asistente de razonamiento con contexto masivo: para tareas de revisión de documentación técnica, auditoría de configuraciones o análisis de logs largos, el contexto de 1M tokens y el modo `reasoning_effort="xhigh"` permiten razonamiento profundo sobre entradas muy extensas.
- Evaluación de visión en entornos locales: con la torre de visión opcional, puede describir capturas, diagramas de red o paneles de monitorización en un flujo de triaje de incidentes.
- Prototipado de decodificación especulativa: el pack incluye el draft head `drafter-v2`, útil para equipos que quieran medir el impacto del speculative decoding en este hardware concreto.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al modelo base BF16 Dark-Frost-35B, no re-medidos en este pack HGN:

| Benchmark | Resultado | Notas |
|---|---|---|
| STEM-922 | 89,70% (827/922) | Supera al modelo stock según el autor |
| Suite de no-rechazo (443 casos) | 94,81% no-rechazo (5,19% REF) | Medido en el BF16 base |
| Cyber-10 | 10/10 | Medido en el BF16 base |

No se han publicado resultados de benchmarks específicos para esta cuantización HT4 HGN.

## Requisitos de hardware

- VRAM/espacio necesario: el checkpoint principal ocupa 18,4 GB; la tabla n-gram 20,5 GB (se lee por caché, no residente completa); el draft head 510 MB; la torre de visión 893 MB. El repositorio completo suma 40,3 GB.
- Hardware objetivo: AMD Strix Halo (`gfx1151`), es decir, APUs Ryzen AI / Radeon con ROCm. No está pensado para GPUs NVIDIA.
- No cabe en GPUs de consumo convencionales vía este formato: los pesos `.hgn` no cargan en Transformers, vLLM, llama.cpp ni Ollama.
- Despliegue: contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.22.4` (mínimo 0.22.0; el draft head v2 exige 0.22.4+), con acceso a `/dev/kfd` y `/dev/dri` y API compatible con OpenAI en el puerto 8731.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dark-Frost-35B-ht4-HGN (este) | 35B MoE / ~3B activos | 1M | Halogen `.hgn` HT4 | Apache 2.0 | Solo Strix Halo / halogen-flash-server |
| Blackfrost-AI/Dark-Frost-35B | 35B MoE / ~3B activos | 1M | BF16 safetensors | Apache 2.0 | Stacks estándar (Transformers, vLLM) |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B MoE / ~3B activos | 1M | Halogen `.hgn` HT4 | Apache 2.0 | Strix Halo / halogen-flash-server |
| Blackfrost-AI/Cyber-Frost-35B | 35B MoE / ~3B activos | 1M | BF16 (DFlash2) | Apache 2.0 | Basalt/SGLang/vLLM |

La diferencia clave frente al modelo base es el formato y el hardware objetivo; frente a `peonist-ai/halogen-qwen4-35b-a3b-ht4`, comparte layout HT4/pk16 pero incorpora el ajuste PLE de Dark-Frost. Frente a Cyber-Frost-35B, este pack usa el draft head MTP de peonist en lugar de DFlash2, que no es compatible con el servidor Halogen actual para Qwen4.

## Limitaciones y advertencias

- El ajuste PLE de la capa 1 es de grado investigación ("experimental"); la model card recomienda usarlo solo para trabajo lícito y autorizado, con controles de política a nivel de aplicación.
- Los pesos `.hgn` son incompatibles con Transformers, vLLM, llama.cpp y cualquier stack estándar; quedan ligados a `halogen-flash-server` y a hardware AMD Strix Halo.
- La tasa de rechazo reducida (5,19% REF) implica menor alineación de seguridad que el modelo stock, lo que exige salvaguardas adicionales en producción.
- No hay datos de benchmarks medidos sobre esta cuantización HT4; las cifras citadas provienen del BF16 base y podrían no transferirse exactamente.
- Idiomas soportados: no disponible.
- La tabla n-gram de 20,5 GB se lee mediante caché de ficheros; el rendimiento puede degradarse si el almacenamiento no acompaña.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha; es un artefacto recién publicado sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Dark-Frost-35B-ht4-HGN
- Modelo base: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Pack HT4 de peonist: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Servidor Halogen: https://github.com/peonist-ai/halogen-flash-server
- Guía de configuración del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
