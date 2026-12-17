# johnlockejrr/Inkling-2-Mini-vision-loom

## Resumen

Inkling-2-Mini-vision-loom es un paquete de inferencia para el modelo multimodal Inkling-2-Mini de Thinking Machines, publicado por el usuario johnlockejrr. No se trata de un entrenamiento nuevo, sino de un rebuild en formato GGUF y alineado con el runtime Loom (hrx-loom 0.3.0) que anade soporte de entrada de imagen al modelo de texto original mediante el proyector compartido `mmproj-F16.gguf`.

El paquete esta disenado especificamente para hardware AMD Strix Halo (APU con memoria unificada) y utiliza decodificacion especulativa con un modelo borrador `dspark-Inkling-2-Mini-Q8_0.gguf` procedente de unsloth. La cuantizacion principal es UD-Q4_K_XL, lo que reduce el espacio en memoria a costa de una ligera perdida de precision.

Su relevancia radica en que permite ejecutar un modelo multimodal (texto e imagen) en hardware de consumo AMD sin GPU dedicada de gran VRAM, algo poco habitual en el ecosistema open source, donde la mayoria de los paquetes vision-lenguaje se orientan a CUDA y a GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con proyector de vision (CLS ViT, patch-outer merge 2x2, GELU-ERF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (modelo principal), Q8_0 (modelo borrador especulativo), F16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF + formato propietario Loom (`.loom`) |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling-2-Mini de Thinking Machines, del que no se dispone de detalles de entrenamiento en la informacion proporcionada. El paquete de johnlockejrr no entrena el modelo: reconstruye los pesos oficiales mediante un pipeline `convert_hf_to_gguf.py` -> cuantizacion UD -> alineacion con Loom, y anade la ruta de vision.

La arquitectura de vision emplea un ViT con token CLS, empaquetado de imagenes alineado a pad, fusion de parches 2x2 con ordenacion patch-outer compatible con `build_patch_merge_permute` de llama.cpp, y un proyector GELU-ERF. Las caracteristicas de imagen se recogen en `g_embed` y se omite `tok_norm` sobre ellas. El paquete tambien inyecta el parametro de esfuerzo de razonamiento en el `chat_begin` de la ruta de vision.

La inferencia usa decodificacion especulativa con un borrador Q8_0 (`dspark-Inkling-2-Mini-Q8_0.gguf`) para acelerar la generacion en Strix Halo.

## Capacidades

- Generacion de texto y razonamiento (con modo de razonamiento configurable via `reasoning_effort`).
- Comprension de imagenes: entrada multimodal con `image_url` en estilo OpenAI.
- Respuesta a preguntas sobre imagenes (color dominante, descripcion, etc.).
- Conversacion multi-turno mediante API compatible con `/v1/chat/completions`.
- Decodificacion especulativa integrada para mayor throughput.
- Soporte de modo sin razonamiento (`reasoning_effort: "none"`) para respuestas directas.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Asistente visual local en Strix Halo: el modelo puede responder preguntas sobre capturas de pantalla o fotos sin salir del equipo, aprovechando la memoria unificada del APU.
- Clasificacion y etiquetado de imagenes en lote: mediante peticiones a `/v1/chat/completions` con `image_url`, util para triage de imagenes medicas o industriales en entornos sin conexion.
- Accesibilidad: descripcion de imagenes para usuarios con discapacidad visual en aplicaciones de escritorio, con latencia baja al ejecutarse en local.
- Prototipado de agentes visuales: servir el modelo con `loom-serve` como backend OpenAI-compatible para probar pipelines de vision-lenguaje antes de migrar a GPU dedicada.
- Analisis de documentos escaneados: extraccion de informacion de facturas o formularios combinando OCR externo con comprension visual del modelo.
- Educacion y demostraciones: ejecutar un modelo multimodal en un portatil o mini-PC con Strix Halo para talleres y pruebas de concepto sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; el paquete esta pensado para Strix Halo con memoria unificada y cuantizacion UD-Q4_K_XL (mas proyector F16 y borrador Q8_0).
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada). No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en APUs Strix Halo; no se indica compatibilidad con GPUs consumer NVIDIA.
- Despliegue: `hrx-loom >= 0.3.0` con `loom-fetch` y `loom-serve`, usando `--device=amdgpu://` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; se recomienda `completion_spin_ns=4294967295` para mejor throughput en Strix Halo y ejecutar un solo servidor GPU-bound a la vez.
- Nota: en hrx-loom 0.3.x no anadir `--parameter_mode=preload`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-vision-loom | no disponible | no disponible | si | Apache 2.0 | GGUF + Loom |
| Inkling-2-Mini (texto, GGUF) | no disponible | no disponible | no | Apache 2.0 | GGUF |
| Alternativas multimodales (p. ej. LLaVA, Qwen-VL) | no disponible en la informacion | no disponible | si | variable | GGUF/llama.cpp |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- El paquete esta optimizado exclusivamente para Strix Halo y hrx-loom; no es portable a vLLM, llama.cpp estandar ni Ollama sin trabajo adicional.
- La cuantizacion UD-Q4_K_XL introduce perdida de precision frente a los pesos originales en safetensors.
- El rebuild fue necesario porque los injertos de vision directos sobre el snapshot UD de Unsloth no daban comportamiento listo para produccion en Loom, lo que sugiere fragilidad en la integracion multimodal.
- No se documentan idiomas soportados ni sesgos conocidos.
- El modelo puede emitir razonamiento antes de la respuesta final; conviene aumentar `max_tokens` si el razonamiento esta activado.
- Ejecutar solo un servidor GPU-bound a la vez en el host.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos de terceros (unsloth) deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Inkling-2-Mini-vision-loom
- Modelo base GGUF: https://huggingface.co/johnlockejrr/Inkling-2-Mini-GGUF
- Modelo oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador especulativo: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Apoyo al autor: https://ko-fi.com/johnlockejrr
