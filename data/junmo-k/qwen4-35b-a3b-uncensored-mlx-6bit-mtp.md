# junmo-k/Qwen4-35B-A3B-UNCENSORED-MLX-6bit-MTP

## Resumen

Qwen4-35B-A3B-UNCENSORED-MLX-6bit-MTP es un repack en formato MLX de 6 bits del modelo dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M, que a su vez deriva del Qwen/Qwen4-35B-A3B del equipo Qwen de Alibaba Cloud. Lo publica el usuario junmo-k y su objetivo es ofrecer una version cargable de forma nativa en oMLX (v0.8.5 o v0.8.6rc1+) y en mlx-vlm estandar, sin necesidad de un cargador JANG personalizado. El modelo base es un MoE multimodal (vision-lenguaje) con capacidades de video, razonamiento, tool calling y contexto de hasta 1M de tokens, al que DealignAI ha aplicado un proceso de abliteration/uncensoring.

La relevancia de este checkpoint es doble. Por un lado, permite ejecutar en Apple Silicon un modelo de gran tamano con pesos ya cuantizados a 6 bits (aunque el repo almacena 56.823 millones de parametros reales y ocupa 45,9 GB). Por otro, la version v2 incorpora la cabeza MTP (multi-token prediction) actualizada de Qwen del 7 de diciembre de 2026, lo que segun el autor eleva la tasa de aceptacion especulativa del 70,9% al 82,6% y acelera la decodificacion de codigo un 14,3% en un M5 Ultra.

El resultado es un modelo pensado para desarrolladores que quieran desplegar localmente en Mac un MoE multimodal sin restricciones de contenido, con decodificacion especulativa acelerada por MTP y soporte de contexto muy largo. La licencia es propia (dealignai-community-v0.3), no Apache, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con capa de vision (Conv3d patch embed) y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | hasta 1M de tokens (tag 1m-context; no se detalla en la model card) |
| Tipos de cuantizacion | 6 bits MLX affine (pesos uint32 empaquetados con scales y biases); repo etiquetado tambien como 8-bit |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (upstream Qwen4 conserva Apache 2.0 en LICENSE.upstream) |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) multimodal. Segun los cambios documentados en el repack, la arquitectura incluye un vision tower con patch embedding Conv3d de kernel (2, 16, 16) y 1152 canales de salida, un modulo PLE (con ngram_embedding, layer_multipliers y ngram_heads), capas con atencion lineal (linear_attn.norm del tipo Qwen4ExpRMSNormGated), normalizaciones Qwen4ExpRMSNorm y una cabeza MTP de prediccion multi-token. No se detalla en la informacion el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica mas destacable es la cabeza MTP, que habilita decodificacion especulativa: en la v2 se sustituyen 76 tensores mtp.* por los de la actualizacion 1207 de Qwen, manteniendo backbone, vision y PLE identicos byte a byte. Segun el autor, esta cabeza eleva la aceptacion MTP del 70,9% al 82,6% y mejora la decodificacion de codigo un 14,3% y el contexto largo de codigo un 11,2% en un M5 Ultra, con salidas greedy identicas byte a byte a la v1. El repack no recuantiza: solo remapea claves, transpone el Conv3d de vision a orden MLX, ajusta la convencion de RMSNorm, convierte scales y biases a BF16 y normaliza el config.json.

## Capacidades

- Generacion de texto conversacional en siete idiomas (en, zh, ja, ko, de, fr, es).
- Razonamiento (tag reasoning) y resolucion de problemas multi-paso.
- Generacion y comprension de codigo, incluyendo contexto largo de codigo.
- Vision-lenguaje: pipeline image-text-to-text con torre de vision propia.
- Procesamiento de video (tag video).
- Tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Contexto de hasta 1M de tokens para documentos y codebases extensos.
- Decodificacion especulativa acelerada mediante cabeza MTP.
- Variante uncensored/abliterated: sin las restricciones de rechazo del modelo original.

## Casos de uso

- Asistente de codigo local en Mac: con contexto de hasta 1M de tokens y decodificacion MTP acelerada, permite indexar repositorios completos y responder sobre ellos sin salir del equipo.
- Analisis de documentos largos: contratos, informes o expedientes de cientos de miles de tokens se pueden procesar en una sola pasada gracias a la ventana extendida.
- Descripcion y analisis de imagenes: al ser image-text-to-text, sirve para extraer texto, describir capturas o clasificar contenido visual en pipelines locales.
- Procesamiento de video: el tag video y la torre de vision permiten resumir o etiquetar clips en flujos de archivado y moderacion.
- Agentes automatizados con tool calling: el soporte de function calling y razonamiento multi-paso lo hace apto para orquestar APIs, consultas a bases de datos y tareas encadenadas.
- Generacion de contenido sin filtros: al ser abliterated, encaja en entornos de escritura creativa o investigacion donde los rechazos del modelo base resultan un obstaculo, siempre que la licencia lo permita.
- Traduccion y atencion multilingue: cubre siete idiomas, util para soporte y localizacion en equipos pequenos que trabajan en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento aportados por el autor son comparativas A/B de la cabeza MTP en un Apple M5 Ultra:

| Metrica | v1 (MTP original) | v2 (MTP 1207) |
|---|---|---|
| Aceptacion MTP | 70,9% | 82,6% |
| Decodificacion de codigo | referencia | +14,3% |
| Contexto largo de codigo | referencia | +11,2% |
| Prosa en coreano | referencia | +0,4% |
| Salidas greedy | referencia | identicas byte a byte |

## Requisitos de hardware

- El repo ocupa 45,9 GB, por lo que se necesita al menos esa cantidad de memoria unificada libre para cargar los pesos completos.
- Orientado a Apple Silicon: requiere oMLX v0.8.5 o v0.8.6rc1+ o mlx-vlm estandar.
- Cabe en Mac con memoria unificada de 64 GB o superior; en equipos de 48 GB el margen es muy ajustado y puede requerir swap.
- No esta pensado para GPU NVIDIA: el formato es MLX y no se distribuye en GGUF ni en safetensors para PyTorch.
- El autor reporta mediciones en un M5 Ultra; no se detallan latencias ni throughput absolutos.
- Requiere trust_remote_code: true, ya que el tokenizer y el chat processor ejecutan ficheros Python incluidos en el repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| junmo-k/Qwen4-35B-A3B-UNCENSORED-MLX-6bit-MTP | 56,8B (MoE) | 1M | dealignai-community-v0.3 | MLX, Apple Silicon |
| dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M | no disponible | 1M (heredado) | dealignai-community-v0.3 | JANG, requiere cargador propio |
| Qwen/Qwen4-35B-A3B | no disponible | 1M | Apache 2.0 | safetensors, multiplataforma |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | no disponible | 1M | Apache 2.0 (upstream) | MLX 8-bit |

La diferencia clave frente al modelo original de Qwen es la eliminacion de los filtros de rechazo y la licencia mas restrictiva; frente al checkpoint de DealignAI, este repack anade compatibilidad nativa con oMLX y la cabeza MTP actualizada.

## Limitaciones y advertencias

- Al ser un modelo abliterated, puede generar contenido que el modelo original rechazaria; requiere moderacion propia en produccion.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en contextos muy largos donde la atencion se diluye.
- La licencia dealignai-community-v0.3 no es Apache 2.0: hay que revisar el fichero LICENSE antes de cualquier uso comercial.
- Requiere trust_remote_code, lo que implica ejecutar codigo Python del repositorio; conviene auditar los ficheros antes de desplegar.
- Solo funciona en el ecosistema MLX/Apple Silicon; no hay pesos GGUF ni compatibilidad con vLLM, TGI o llama.cpp.
- El tamano de 45,9 GB limita el despliegue a equipos con memoria unificada alta.
- No se han publicado benchmarks estandar, por lo que el rendimiento real en tareas concretas debe validarse de forma empirica.
- La cobertura de idiomas se limita a siete lenguas; el espanol esta incluido, pero no hay datos sobre su calidad relativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junmo-k/Qwen4-35B-A3B-UNCENSORED-MLX-6bit-MTP
- Modelo base (DealignAI): https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M
- Base de cuantizacion (OsaurusAI): https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANG_6M
- Modelo original (Qwen Team): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cabeza MTP 1207 en MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Perfil del autor: https://huggingface.co/junmo-k
