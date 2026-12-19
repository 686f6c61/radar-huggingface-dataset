# mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat

## Resumen

Muse-Glimmer-1.5-30B-Humanlike-Chat es un ajuste fino (fine-tune) del modelo Muse Glimmer 1.5 30B Uncensored de OpenUncensored, orientado a conversacion casual, roleplay y personajes con respuestas mas breves e informales que las del modelo base. Lo publica el usuario mmprotest en Hugging Face con pesos completos en BF16 (safetensors) y un total de 29.776.626.688 parametros, lo que lo situa en la categoria de modelos de ~30B densos.

El modelo se presenta como una destilacion de LessThanThreeAI Humanlike Chat 2.0 sobre la arquitectura de Meta Muse Glimmer 1.5 30B, y esta etiquetado como "uncensored", es decir, sin las capas habituales de rechazo conversacional. Su pipeline es text-generation, aunque los tags del Hub incluyen image-text-to-text, lo que sugiere que la arquitectura base podria admitir entrada multimodal; la model card no detalla esta capacidad.

Es relevante ahora porque cubre un nicho concreto: asistentes conversacionales con tono humano y sin filtros de contenido, desplegables con vLLM o SGLang. Su licencia, sin embargo, restringe el uso a investigacion no comercial, lo que limita su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse Glimmer 1.5 (transformer, segun la arquitectura de Meta); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa `--max-model-len 4096` |
| Tipos de cuantizacion | BF16 en este repo; existen versiones GGUF en el repo hermano `Muse-Glimmer-1.5-30B-Humanlike-Chat-GGUF` |
| Idiomas soportados | en (ingles) |
| Licencia | other (`see-license-and-notice`); uso no comercial para investigacion |
| Formato de pesos | safetensors (12 shards, 55,5 GiB en disco; repo de 59,6 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Muse Glimmer 1.5 30B, desarrollada por Meta, segun los enlaces de la model card. No se especifican en la informacion disponible el tipo exacto de transformer, el numero de capas, la dimension de atencion ni si emplea mecanismos como attention lineal o decodificacion especulativa.

El proceso de entrenamiento combina dos fuentes: el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (ya sin filtros de rechazo) y una destilacion desde LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0, que aporta el estilo conversacional humano. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un parametro `reasoning_effort` configurable (con valor `low` recomendado para chat casual) y un `reasoning-parser muse_glimmer` en vLLM, lo que indica soporte de un modo de razonamiento con etiquetas think.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas breves e informales por defecto.
- Roleplay y encarnacion de personajes, con estilo "humanlike" heredado de la destilacion.
- Modo de razonamiento configurable mediante `reasoning_effort` (recomendado `low` para chat casual).
- Comportamiento "uncensored": el modelo base elimina las capas de rechazo, por lo que responde a peticiones que otros modelos declinarian.
- Soporte de plantilla de chat incluida en el repositorio.
- Compatibilidad declarada con vLLM y SGLang (tags del Hub).
- Capacidad multimodal (image-text-to-text) aparece en los tags del Hub, pero no se documenta en la model card; debe tratarse como no confirmada.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Roleplay y compania conversacional: el modelo esta ajustado especificamente para respuestas informales y humanas, con `reasoning_effort` en `low` y temperatura 1.0, top-p 0.95, top-k 20, lo que encaja en aplicaciones de chat de personajes.
- Prototipado de asistentes sin filtros en investigacion: util para estudiar comportamientos de modelos uncensored y comparar estilos conversacionales en entornos academicos no comerciales.
- Generacion de dialogos sinteticos para datasets: su tono informal y breve permite producir corpus de conversacion casual en ingles para entrenamiento o evaluacion.
- Evaluacion de tecnicas de destilacion: al ser una destilacion explicita de Humanlike Chat 2.0 sobre Muse Glimmer 1.5, sirve como caso de estudio de transferencia de estilo entre arquitecturas.
- Despliegue en servidores con vLLM o SGLang: los tags y el ejemplo de `vllm serve` permiten integrarlo en infraestructura de inferencia estandar con `--max-model-len 4096`.
- Experimentos de inferencia cuantizada: el repo hermano con GGUF facilita probar el modelo en equipos de consumo para investigacion de calidad percibida tras cuantizacion.
- Chat local de escritorio: la model card enlaza una guia de configuracion de escritorio junto con los GGUF, orientada a uso personal en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los 12 shards suman 55,5 GiB en disco; en la practica se necesitan aproximadamente 60-65 GiB de VRAM para pesos mas runtime y contexto a 4096 tokens.
- GPU recomendadas para BF16: A100 80GB, H100 80GB o H200; tambien posible en dos GPU de 40-48 GB con tensor parallelism.
- GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB). Con cuantizacion GGUF (Q4/Q5) del repo hermano podria aproximarse a 18-24 GB, aunque no se publican cifras exactas de VRAM para esas variantes.
- Opciones de despliegue: vLLM (con soporte de Muse Glimmer 1.5 y `--reasoning-parser muse_glimmer`), SGLang, y llama.cpp/Ollama mediante los GGUF del repo hermano.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Humanlike-Chat | ~29,8B | no disponible (ejemplo a 4096) | no comercial (investigacion) | Fine-tune uncensored orientado a chat humano |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~30B (no confirmado) | no disponible | no disponible | Modelo base del que deriva este fine-tune |
| LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0 | ~27B (segun nombre) | no disponible | no disponible | Fuente de la destilacion de estilo humanlike |
| Meta Muse-Glimmer-1.5-30B | ~30B (segun nombre) | no disponible | Apache 2.0 (componente upstream) | Arquitectura original de Meta |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: el release es solo para investigacion no comercial, aunque los componentes upstream sean Apache 2.0. Cualquier uso en produccion o comercial requiere contacto con el autor.
- Modelo uncensored: no aplica filtros de rechazo, por lo que puede generar contenido sensible, ofensivo o inapropiado; requiere moderacion externa en cualquier despliegue.
- Solo ingles: el tag de idioma es `en`; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el ajuste hacia respuestas informales y breves puede favorecer afirmaciones no verificadas.
- Contexto limitado en la practica: el ejemplo oficial usa 4096 tokens; no se documenta una ventana mayor.
- Capacidad multimodal incierta: el tag image-text-to-text no esta respaldado por documentacion en la model card.
- Procedencia y trazabilidad: el autor es un usuario individual (mmprotest) con 0 descargas y 0 likes en el momento de la consulta; no hay evaluacion independiente ni benchmarks publicados.
- Fecha de creacion inusual (2026-12-19 en los metadatos del Hub): conviene verificar la integridad de los ficheros con el manifiesto y los checksums SHA-256 incluidos.
- Requisitos de memoria elevados: 55,5 GiB solo en pesos BF16, lo que excluye su despliegue en GPU de consumo sin cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat
- Repo GGUF y ejemplos de chat: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Fuente de la destilacion: https://huggingface.co/LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0
- Arquitectura original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Licencia: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat/blob/main/LICENSE
- Aviso legal: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat/blob/main/NOTICE
- Politica de uso: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat/blob/main/USAGE_POLICY.md
