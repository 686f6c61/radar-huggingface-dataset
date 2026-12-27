# kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF

## Resumen

Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF es una cuantización en formato GGUF del modelo Ornith-1.5-35B-A3B, un transformer de tipo mezcla de expertos (MoE) de 34.660.610.688 parámetros totales con aproximadamente 3.000 millones activos por token. El modelo original lo desarrolla ornith-ai; la versión "abliterated" (con las capas de rechazo eliminadas) procede de huihui-ai, PocketAiHub generó el GGUF base en BF16 y kingjones777 ha producido esta cuantización específica para GPUs AMD.

La relevancia de esta variante radica en que utiliza el formato ROCmFP4 (4,5 bits por peso, dos escalas por cada 32 pesos), un formato de cuantización de 4 bits diseñado para GPUs AMD, con la cabeza de salida (`output.weight`) y los embeddings de tokens protegidos en q6_K (6,56 bits por peso). El repositorio incluye dos backends en un mismo binario (ROCm y Vulkan) y mediciones sobre Ryzen AI Max+ 395 (gfx1151, Strix Halo), con hasta 64,51 tok/s en decodificación con Vulkan y 1.838,8 tok/s de prellenado.

La ficha cubre un caso de uso muy concreto: ejecutar un MoE de 35B en GPUs AMD de consumo/estación de trabajo con memoria unificada, manteniendo una calidad razonable a ~4,58 bits por peso y un tamaño de archivo de 18,5 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); el repositorio menciona capas recurrentes y expertos compartidos |
| Parametros totales | 34.660.610.688 |
| Parametros activos | ~3B (denominación A3B; dato no desglosado en la información proporcionada) |
| Longitud de contexto | 131.072 tokens (contexto cargado en las mediciones; 32.768 recomendado en los comandos de ejemplo) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso) para expertos, atención y capas recurrentes; Q6_K (6,56 bits/peso) para cabeza de salida y embeddings de entrada; FP32 para routers y capas recurrentes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file `Q4_0_ROCMFP4_COHERENT`, 18,5 GiB, 4,58 BPW) + `mmproj-Ornith-1.5-35B-A3B-Abliterated-F16.gguf` (FP16, 0,9 GB) |

## Arquitectura y entrenamiento

El modelo base es Ornith-1.5-35B-A3B, un transformer de mezcla de expertos con 34,66B parámetros totales y ~3B activos por token (nomenclatura A3B). La cuantización se ha realizado a partir del GGUF BF16 de PocketAiHub, que a su vez deriva de la versión "abliterated" de huihui-ai, que elimina las direcciones de rechazo del modelo alineado original de ornith-ai.

La aportación técnica de este repositorio es la cuantización con ROCmFP4 (formato de 4 bits específico para AMD, 4,5 bits por peso con dos escalas cada 32 pesos), que protege la cabeza de salida y los embeddings de tokens en q6_K (~0,83 GB) y mantiene routers y capas recurrentes en FP32 (~89 MB). Un mismo binario expone dos backends seleccionables por flag de ejecución (`-dev Vulkan0` o `-dev` HIP/ROCm). No hay información en la model card sobre el número de tokens de entrenamiento, composición del dataset ni métodos de alineamiento (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Modo de razonamiento ("thinking") activable por petición mediante `chat_template_kwargs.enable_thinking` (el comando de ejemplo lo desactiva con `--think off`).
- Soporte de tool calling / function calling (medido: 7/8 en modo obligatorio y 7/8 en modo automático).
- Aptitud para generación de código (medición específica con dos prompts de código, 70,0 tok/s medios).
- Capacidad de caching de prompt entre turnos (medido: 6.962 tokens en caché de 6.986 del prompt en el turno 2).
- Capacidades multilingües: no disponibles.
- Visión: no soportada en esta build, pese a incluirse el archivo mmproj FP16.
- Variante "abliterated"/"uncensored": el modelo original de alineamiento de rechazo fue eliminado por huihui-ai.

## Casos de uso

- Asistente local en GPU AMD: usar el binario de Super Roc o llama.cpp con backend Vulkan para ejecutar conversaciones de contexto largo (32K–131K) en un Ryzen AI Max+ 395, obteniendo 64,51 tok/s de generación sin depender de la nube.
- Agentes locales sobre Vulkan: el soporte de tool calling (7/8 en las pruebas) y el cómputo en una sola tarjeta unificada permiten bucles agenticos de varios pasos que caben en ~20–21 GiB de VRAM/GTT a 32K de contexto.
- Generación de código en estación de trabajo: los 70,0 tok/s en prompts de código y la cabeza q6_K protegida hacen viable un asistente de programación local con respuesta rápida frente a un MoE de 35B no cuantizado.
- Prellenado masivo de documentos: con 1.738,8 tok/s en p1k y 1.835,3 tok/s en p8k de prellenado, resulta adecuado para indexar documentos largos antes de responder pregunta-respuesta sobre el contenido.
- Despliegue en GPUs AMD con poca memoria: el modo de capas en memoria del sistema permite ejecutar el modelo en tarjetas RDNA 3/RDNA 4 con menos VRAM que el modelo completo, a costa de velocidad.
- Integración con Lemonade: la configuración `llamacpp.rocm_bin` descrita en la model card permite arrastrar el modelo a un cliente local (Lemonade) y usarlo como backend de chat/agentes.
- Evaluación de inferencia AMD: el repositorio sirve como referencia medible para comparar backends ROCm frente a Vulkan (+14,4 % de ganancia de decodificación en este archivo).

## Benchmarks y rendimiento

Se presentan los datos medidos por el autor (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una petición a la vez, medido el 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 3 |
| Prompt tok/s (p1k, ROCm) | 1738,8 |
| Prompt tok/s (p8k, ROCm) | 1835,3 |
| Generacion tok/s (p1k, ROCm) | 69,92 |
| Generacion tok/s (p8k, ROCm) | 64,48 |
| Generacion de codigo tok/s | 70,0 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 (cached / prompt tokens) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Decode (Vulkan) | 64,51 tok/s |
| Decode (ROCm) | 56,38 tok/s |
| Prefill (ROCm) | 395 tok/s |
| Prefill (Vulkan) | 249 tok/s |
| Ganancia Vulkan sobre ROCm | +14,4 % |
| Tamano / BPW | 18,5 GiB / 4,58 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/GTT estimada a 32K de contexto: ~20–21 GiB (según la model card).
- Archivo principal: 18,5 GiB (single-file `Q4_0_ROCMFP4_COHERENT`); `mmproj` FP16 añade 0,9 GB; repo completo 20,7 GB.
- GPU recomendada y plataforma de referencia: Ryzen AI Max+ 395 (gfx1151, Strix Halo, 128 GB de memoria unificada).
- Otras GPUs AMD compatibles (build de vista previa): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). Sin velocidades publicadas para esos chips.
- GPUs con menos memoria que el modelo completo: pueden mantener capas en memoria del sistema con menor velocidad.
- No se especifican GPUs NVIDIA ni requisitos de VRAM para ellas; no disponible.
- Opciones de despliegue: Super Roc (motor principal para Strix Halo), llama.cpp/llama-server (backend Vulkan o HIP/ROCm), Lemonade (con configuración `llamacpp.rocm_bin`). No se mencionan vLLM, Ollama ni TGI.
- Ejemplos de ejecución: llama-server con `-dev Vulkan0 -fa on -ngl 999 -fit off -np 1 -ctk q8_0 -ctv q8_0 -c 32768 -b 8192 -ub 2048`.
- Latencia y throughput: decodificación 64,51 tok/s en Vulkan y 56,38 tok/s en ROCm; prellenado 395 tok/s en ROCm y 249 tok/s en Vulkan.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada, más allá de las propias variantes de cuantización del mismo modelo.

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF | 34,66B (MoE, ~3B activos) | 131.072 | 64,51 tok/s Vulkan / 56,38 tok/s ROCm (Strix Halo) | Apache 2.0 | Hugging Face |
| Ornith-1.5-35B-A3B-Abliterated-GGUF (PocketAiHub) | 34,66B (MoE) | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |
| Huihui-Ornith-1.5-35B-A3B-abliterated | 34,66B (MoE) | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |
| Ornith-1.5-35B-A3B (ornith-ai) | 34,66B (MoE) | no disponible | no disponible | Apache 2.0 (según este repo) | Hugging Face |

## Limitaciones y advertencias

- El modelo es una variante "abliterated": se han eliminado los mecanismos de rechazo del modelo alineado, lo que aumenta el riesgo de generar contenido no deseado o inapropiado y de perder adherencia a las políticas del modelo original.
- No se han publicado benchmarks estándar de calidad (MMLU, HumanEval, GSM8K), por lo que el impacto real de la cuantización a 4,58 BPW sobre la calidad no está cuantificado.
- La visión no está soportada en esta build, pese a incluirse el archivo mmproj.
- Los idiomas soportados no están documentados.
- La cuantización ROCmFP4 es un formato experimental: Hugging Face no reconoce los tipos de tensor, por lo que la etiqueta de precisión del Hub puede mostrar una cifra distinta de la real (4,58 BPW).
- Los datos de velocidad corresponden a una única plataforma (Ryzen AI Max+ 395, gfx1151) y a una sola petición concurrente; no hay cobertura de otras GPUs AMD ni de GPUs NVIDIA.
- El repo depende de herramientas específicas (Super Roc, ROCmFPX, builds personalizados de llama.cpp) cuyo soporte y mantenimiento no está garantizado.
- El uso en producción con menos memoria obliga a mantener capas en memoria del sistema, con la consiguiente caída de rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base (ornith-ai, huihui-ai) y de las herramientas de cuantización (ROCmFPX, llama.cpp/ggml, MIT).

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Huihui-ai: https://huggingface.co/huihui-ai
- PocketAiHub: https://huggingface.co/PocketAiHub
- ornith-ai: https://huggingface.co/ornith-ai
