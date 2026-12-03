# johnlockejrr/Inkling-2-Mini-DSFlash-vision-loom

## Resumen

Inkling-2-Mini-DSFlash-vision-loom es un paquete de inferencia multimodal publicado por johnlockejrr para el runtime hrx-loom (version 0.3.0) sobre hardware AMD Strix Halo. Se construye a partir del finetune de razonamiento Jackrong/Inkling-2-Mini-DSFlash, un modelo derivado de la familia Inkling-2 Mini con modo de cadena de pensamiento (CoT) y decodificacion especulativa DSFlash. El paquete anade capacidad de vision mediante un proyector multimodal (`mmproj-F16.gguf`) y pesos de texto cuantizados en UD-Q4_K_XL.

El modelo resuelve un problema muy concreto: ejecutar un modelo multimodal con razonamiento y decodificacion especulativa en GPUs integradas AMD (Strix Halo, arquitectura APU con memoria unificada) sin depender de CUDA ni de GPUs discretas. Para ello se distribuye en formato GGUF y se sirve con `loom-serve`, exponiendo una API compatible con OpenAI (`/v1/chat/completions`) que acepta partes `image_url`.

La relevancia actual es doble: por un lado demuestra que el stack de inferencia open source para AMD (Loom) puede superar a llama.cpp en este hardware en las metricas publicadas por el autor (prefill 2180,8 frente a 228,7 tok/s); por otro, empaqueta vision, thinking mode y speculative decoding en un unico artefacto listo para servir. El tamano exacto de parametros no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT CLS + proyector GELU-ERF + LLM base con CoT); detalles completos del LLM base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (configuracion de referencia en las pruebas con llama.cpp) |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto); mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos de texto + `mmproj-F16.gguf`), empaquetado como paquete Loom (`model.json`) |

## Arquitectura y entrenamiento

El modelo base es un finetune de Jackrong sobre Inkling-2-Mini-DSFlash, orientado a razonamiento con cadena de pensamiento y con soporte de decodificacion especulativa (drafter DSFlash). Sobre ese LLM, este paquete anade una torre de vision basada en un ViT con token CLS, alineacion por padding y fusion de parches 2x2 en la capa externa, compatible con la implementacion `build_patch_merge_permute` de llama.cpp. El proyector multimodal usa activacion GELU-ERF. El chat integra las imagenes como bloques `<|content_image|>` por parte del mensaje, con inyeccion configurable del esfuerzo de razonamiento (thinking-effort).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el finetune original uso RLHF o DPO. La innovacion tecnica principal de este paquete no esta en el entrenamiento sino en el runtime: integra en un solo artefacto la ruta de vision, el drafter de decodificacion especulativa y el motor Loom optimizado para la memoria unificada de Strix Halo, con un pool de memoria de tipo fijo (`--pool_backing=fixed`) y un bucle de finalizacion con spin (`completion_spin_ns=4294967295`).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (CoT) inyectable por nivel de esfuerzo.
- Comprension de imagenes: identificacion de contenido visual simple (el smoke test del autor detecta colores solidos: rojo, verde y azul).
- Decodificacion especulativa mediante drafter DSFlash, que acelera la generacion en el runtime Loom.
- Servido mediante API compatible con OpenAI Chat Completions, con soporte de partes `image_url`.
- Conversacion multi-turno con contexto de hasta 32768 tokens en la configuracion de referencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: implicito por el modo CoT, pero no documentado explicitamente.

## Casos de uso

- Asistente local multimodal en estaciones de trabajo con APU AMD Strix Halo: el modelo se sirve con `loom-serve` sobre `amdgpu://` y permite consultas texto+imagen sin GPU discreta, aprovechando la memoria unificada de la APU.
- Analisis de capturas y documentos escaneados en local: gracias al soporte de `image_url` en la API compatible con OpenAI, se puede integrar en herramientas internas que envian imagenes y reciben descripciones o respuestas razonadas.
- Razonamiento asistido con trazas de pensamiento: el modo CoT con esfuerzo configurable es util para tareas de analisis donde interesa inspeccionar el razonamiento intermedio, ajustando `max_tokens` para cubrir pensamiento y respuesta.
- Prototipado de aplicaciones de vision en entornos sin CUDA: al estar empaquetado para Loom y AMD, sirve para validar pipelines multimodales en hardware de bajo consumo antes de migrar a produccion.
- Servicio de inferencia multiusuario ligero: la configuracion de referencia usa `-np 4 --kv-unified` y el autor reporta 106,2 tok/s agregados con 4 streams en Loom, adecuado para pequenos equipos internos.
- Evaluacion comparativa de runtimes: el paquete incluye metricas reproducibles frente a llama.cpp, por lo que es util como banco de pruebas para medir el impacto de la decodificacion especulativa y del motor Loom en hardware AMD.
- Clasificacion visual simple y verificacion de preprocesado: el smoke test de colores permite validar rapidamente que la ruta de vision (ViT, merge de parches, proyector) funciona tras un despliegue.

## Benchmarks y rendimiento

Datos publicados por el autor en Strix Halo (llama.cpp con FA off, `-c 32768 -np 4 --kv-unified`, GGUF sin procesar, frente a Loom):

| Metrica | llama.cpp (omp) | Loom |
|---|---:|---:|
| Decode (tok/s) | 24,9 | 48,9 (omp) |
| 4 streams agregado (tok/s) | 49,3 | 106,2 (c4_steady) / 99,3 (omp x4) |
| Prefill (tok/s) | 228,7 | 2180,8 (omp) |

Smoke test cualitativo: texto `4`; imagenes de color solido rojo, verde y azul devuelven `Red`, `green` y `Blue` respectivamente.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (APU con memoria unificada); el autor recomienda ejecutar un unico servidor ligado a GPU en este hardware.
- VRAM estimada: no disponible de forma explicita; al ser una APU con memoria unificada, el modelo reside en memoria del sistema compartida. El repo pesa 0.0 GB en Hugging Face, lo que sugiere pesos servidos externamente o un empaquetado minimo.
- GPU recomendadas: AMD Strix Halo (objetivo declarado). No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo NVIDIA; el paquete esta disenado para el runtime Loom sobre `amdgpu://`.
- Despliegue: `pipx install "hrx-loom[hf]>=0.3.0"`, `loom-fetch huggingface:johnlockejrr/Inkling-2-Mini-DSFlash-vision-loom`, `loom-serve --model=./model.json '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`. No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp con este paquete concreto (llama.cpp solo aparece como referencia comparativa).
- Latencia y throughput: decode 48,9 tok/s en un stream y 106,2 tok/s agregados con 4 streams; prefill 2180,8 tok/s en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-DSFlash-vision-loom | no disponible | 32768 | GGUF + paquete Loom | Apache 2.0 | Vision + CoT + speculative decoding en AMD Strix Halo |
| Inkling-2-Mini-DSFlash-GGUF (base del paquete) | no disponible | no disponible | GGUF | Apache 2.0 (segun este paquete) | Solo texto; misma familia y cuantizacion UD-Q4_K_XL |
| Jackrong/Inkling-2-Mini-DSFlash | no disponible | no disponible | safetensors (presumible, no confirmado) | no disponible | Finetune CoT/DSFlash original |
| llama.cpp sobre el mismo GGUF | no disponible | 32768 | GGUF | MIT (runtime) | Referencia de rendimiento: 24,9 tok/s decode, 228,7 tok/s prefill |

No se dispone de datos de benchmarks que permitan comparar calidad frente a modelos de la misma categoria.

## Limitaciones y advertencias

- Paquete muy especializado: depende del runtime hrx-loom >= 0.3.0 y de hardware AMD Strix Halo; no es portable a otros stacks sin conversion.
- La model card marca `inference: false` en los metadatos, lo que puede indicar que el paquete no se sirve directamente mediante la Inference API de Hugging Face.
- La validacion visual publicada es minima (colores solidos); no hay evidencia de rendimiento en tareas de vision complejas (OCR, diagramas, escenas).
- No se documentan idiomas soportados ni calidad multilingue.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El autor advierte de ejecutar un solo servidor ligado a GPU en Strix Halo; ignorarlo puede degradar el rendimiento o provocar fallos.
- El GGUF estandar `Q4_K_M` de Jackrong no es el objetivo del IR de Loom; hay que usar el companero UD-Q4_K_XL indicado.
- El repo aparece con tamano 0.0 GB, por lo que los pesos podrian no estar alojados completamente en el repositorio; conviene verificar la descarga antes de desplegar.
- Licencia Apache 2.0 declarada en este paquete, pero la licencia del modelo base Jackrong/Inkling-2-Mini-DSFlash no se especifica en la informacion disponible; conviene confirmarla antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Inkling-2-Mini-DSFlash-vision-loom
- GGUF companero (texto + mmproj): https://huggingface.co/johnlockejrr/Inkling-2-Mini-DSFlash-GGUF
- Modelo base (finetune CoT/DSFlash): https://huggingface.co/Jackrong/Inkling-2-Mini-DSFlash
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
