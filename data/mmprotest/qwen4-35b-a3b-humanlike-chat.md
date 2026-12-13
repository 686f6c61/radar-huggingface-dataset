# mmprotest/Qwen4-35B-A3B-Humanlike-Chat

## Resumen

Qwen4-35B-A3B-Humanlike-Chat es un ajuste fino (finetune) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de la arquitectura Qwen4-35B-A3B de Alibaba. Lo publica el usuario mmprotest y esta orientado a conversacion informal de uso cotidiano: respuestas mas cortas, tono coloquial y un estilo "humano" desde el primer turno. Se distribuye en pesos BF16 completos (safetensors) y esta pensado para servir con vLLM o SGLang.

El modelo emplea una arquitectura MoE (mezcla de expertos) con 35B parametros nominales y 3B activos por token, aunque el recuento real de pesos en safetensors es de 56.823.261.843 parametros (unos 56,8B). El repositorio ocupa 113,7 GB y los 33 shards de pesos suman 105,8 GiB en disco. La longitud de contexto no se declara en la model card; los ejemplos de despliegue usan `--max-model-len 4096`.

La relevancia de esta ficha es doble: por un lado, muestra el ecosistema de finetunes comunitarios sobre Qwen4 orientados a roleplay y chat sin censura; por otro, su licencia es "other" (see-license-and-notice) y restringe el uso a investigacion no comercial, pese a que los componentes upstream son Apache 2.0. Esto lo convierte en un modelo de laboratorio mas que en una opcion de produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (familia Qwen4, tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (recuento real en safetensors); nominal 35B segun nombre |
| Parametros activos | 3B (segun denominacion A3B; no verificado en la model card) |
| Longitud de contexto | no disponible (los ejemplos de vLLM usan `--max-model-len 4096`) |
| Tipos de cuantizacion | BF16 en este repo; existen GGUFs en el repo hermano `-GGUF` (tipos concretos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | other / see-license-and-notice; solo investigacion no comercial |
| Formato de pesos | safetensors (BF16, 33 shards, 105,8 GiB) |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Repositorio | 113,7 GB |
| Libreria | transformers |
| Descargas / likes | 176 / 2 |

## Arquitectura y entrenamiento

La arquitectura procede de Qwen/Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) en el que solo se activa una fraccion de los parametros por token (3B segun la nomenclatura A3B). El tag `qwen4_moe` y la presencia de un `reasoning-parser qwen4` en vLLM confirman soporte de modo razonamiento con etiquetas think, desactivable mediante `reasoning_effort: off` en el template de chat.

El entrenamiento es un finetune sobre OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una version sin censura del modelo base. La model card indica que el ajuste se destila de LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0, es decir, se transfieren los patrones de estilo conversacional (respuestas breves, tono informal) de un modelo humanoide de 27B a esta base MoE. No se especifican numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Tampoco se detalla la innovacion tecnica de decodificacion mas alla del parser de razonamiento.

## Capacidades

- Generacion de texto conversacional en ingles con estilo breve e informal.
- Modo razonamiento activable o desactivable (etiquetas think gestionadas por `reasoning-parser qwen4`); recomendado desactivarlo para chat casual.
- Roleplay y personajes (tags `roleplay`, `character`, `humanlike`).
- Generacion sin censura (tag `uncensored`), heredada del modelo base.
- Soporte de inferencia de alto rendimiento via vLLM y SGLang.
- Capacidad multimodal declarada por el tag `image-text-to-text` en Hugging Face; la model card no documenta el pipeline de vision ni su uso.
- Tool calling / function calling: no documentado en la model card.
- Capacidades de agente multi-paso: no documentadas.
- Multilingue: limitado a ingles segun el campo `language`.

## Casos de uso

- Prototipado de chatbots de compania con tono coloquial: el ajuste produce respuestas cortas e informales, adecuado para demos de atencion al cliente donde se busca cercania y no precision formal.
- Roleplay e interaccion con personajes: los tags `roleplay` y `character` y la base sin censura lo hacen util para experimentos de narrativa interactiva y agentes conversacionales con personalidad.
- Investigacion sobre estilos conversacionales: sirve para estudiar como se transfiere un estilo "humano" mediante destilacion desde un modelo de 27B a una base MoE de 35B/3B activos.
- Evaluacion de seguridad y alineamiento: al ser un modelo sin censura, es un caso de estudio para medir comportamientos no filtrados y disenar contramedidas.
- Despliegue de inferencia de alto throughput en laboratorio: con vLLM o SGLang y 3B parametros activos, permite servir conversaciones a bajo coste por token en GPUs de datacenter.
- Generacion de dialogos sinteticos para datasets: util para producir corpus conversacionales informales en ingles que luego se filtran y curan.
- Experimentos de cuantizacion: el repo hermano `-GGUF` permite probar el modelo en hardware mas modesto y comparar calidad frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: los pesos ocupan 105,8 GiB, por lo que se necesita al menos una GPU de 141 GB (H200) o varias GPUs en tensor parallel (por ejemplo, 2x H100 80 GB o 4x A100 80 GB).
- Cuantizaciones GGUF del repo hermano permiten bajar el requisito; los tipos concretos no estan disponibles en la informacion proporcionada.
- GPU recomendadas: H100/H200 para BF16; A100 80 GB en configuracion multi-GPU; RTX 4090 solo viable con cuantizacion agresiva y posible offload, no confirmado.
- Despliegue: vLLM (build con soporte Qwen4, `--trust-remote-code`), SGLang; llama.cpp/Ollama a traves de los GGUFs del repo hermano.
- Latencia y throughput: no disponibles. Con 3B parametros activos se espera un throughput por token superior al de un denso de 35B, pero no hay cifras publicadas.
- Recomendacion de muestreo del autor: temperature 1.0, top-p 0.95, top-k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Humanlike-Chat | 56,8B reales (3B activos) | no disponible | other, solo investigacion no comercial | Hugging Face, BF16 + GGUF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | misma base MoE | no disponible | no disponible | Hugging Face |
| LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0 | 27B (denso, segun nombre) | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B nominales (3B activos) | no disponible | Apache 2.0 (upstream) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: pese a que los componentes upstream son Apache 2.0, esta release es solo para investigacion no comercial; el uso comercial requiere contacto con el autor.
- Modelo sin censura: puede generar contenido ofensivo, explicito o danino; no es apto para exposicion directa a usuarios sin filtros adicionales.
- Solo ingles: el campo `language` declara unicamente `en`; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad; un finetune de estilo conversacional tiende a priorizar fluidez sobre precision.
- Contexto no declarado: los ejemplos usan 4096 tokens; no se debe asumir una ventana mayor sin verificar el configuracion del modelo base.
- Capacidad multimodal ambigua: el tag `image-text-to-text` no va acompanado de documentacion; no conviene asumir soporte de vision en produccion.
- Requiere builds especificos de vLLM con soporte Qwen4 y `--trust-remote-code`, lo que anade riesgo de seguridad y dependencia de versiones.
- Modelo de nicho: 176 descargas y 2 likes en el momento de la ficha, sin validacion independiente de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat
- Repo GGUF y ejemplos de chat: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo fuente de la destilacion: https://huggingface.co/LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0
- Arquitectura original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat/blob/main/NOTICE
- Manifiesto de artefactos: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat/blob/main/artifact-manifest.json
- Checksums SHA-256: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat/blob/main/SHA256SUMS
