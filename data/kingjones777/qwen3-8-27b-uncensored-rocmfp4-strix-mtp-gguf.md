# kingjones777/Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF

## Resumen

Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF es una cuantizacion GGUF en formato ROCmFP4 del modelo Qwen/Qwen3.8-27B, publicada por el usuario kingjones777. Se trata de una variante "abliterated" (sin mecanismos de rechazo de contenido) optimizada para ejecucion local en hardware AMD Strix Halo (gfx1151), concretamente el Ryzen AI Max+ 395 con 128 GB de memoria unificada y ROCm 7.2.4. El modelo base tiene 26.895.998.464 parametros y la cuantizacion ocupa aproximadamente 13,6 GiB en su variante STRIX_LEAN.

La relevancia de esta ficha reside en que combina tres tecnicas poco habituales: cuantizacion FP4 especifica para ROCm (formatos ROCmFPX), decodificacion especulativa mediante Multi-Token Prediction (MTP) con un drafter separado, y abliteracion para eliminar rechazos. El autor la describe explicitamente como un artefacto de investigacion, no como un modelo para produccion. El repo incluye multiples variantes de cuantizacion (ftypes 103, 106, 114 y 116) con distintos compromisos de tamano y velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; detalles de atencion no disponibles) |
| Parametros totales | 26.895.998.464 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (cargados en la medicion); ejemplo de servidor con 65.536 |
| Tipos de cuantizacion | ROCmFP4 ftype 103 (FAST), 106 (STRIX_LEAN), Q6 ftype 114 (AGENT) y 116 (LEAN) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con drafter MTP separado en Q4_0 |
| Tamanos de archivo | 13,33 GiB (103), 13,59 GiB (106), 23,15 GiB (114), 20,37 GiB (116) |
| Tamano del repo | 77,9 GB |
| Hardware objetivo | AMD Ryzen AI Max+ 395 / Radeon 8060S / gfx1151 / 128 GB / ROCm 7.2.4 |
| Decodificacion especulativa | MTP con `mtp-Qwen3.8-27B-Q4_0.gguf`, `--spec-draft-n-max 4` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3.8-27B de Qwen, no un entrenamiento nuevo. La arquitectura subyacente es un transformer de 27.000 millones de parametros (26,9 mil millones exactos segun el Hub), del que no se dispone en la informacion proporcionada de detalles sobre capas, cabezas de atencion ni composicion del dataset de entrenamiento original. Lo que si documenta el autor es el proceso de cuantizacion: se parte de un GGUF BF16 del modelo base, se aplica abliteracion para eliminar los comportamientos de rechazo y se cuantiza con el pipeline ROCmFPX, que genera formatos FP4 especificos para GPU AMD (ftypes 103 y 106) y variantes Q6 (114 y 116).

La innovacion tecnica destacable es el uso de Multi-Token Prediction como mecanismo de decodificacion especulativa. El autor documenta que la profundidad del drafter es el factor determinante del rendimiento, no el tipo de cuantizacion: el valor por defecto de llama.cpp (`--spec-draft-n-max 16`) queda en la parte equivocada de la curva, y el punto optimo es n=4. Tambien advierte de que el drafter debe cargarse en GPU (`--spec-draft-ngl 99`), porque si cae en CPU la ganancia desaparece. El autor menciona que la ruta `draft-mtp` con modelo separado tiene errores conocidos en algunas builds, aunque el texto se corta antes de detallarlos.

## Capacidades

- Generacion de texto conversacional en modo chat (pipeline text-generation, tag conversational).
- Razonamiento con modo thinking configurable: desactivado por defecto en el comando de ejemplo, activable por peticion con `chat_template_kwargs.enable_thinking`. El autor advierte de que el valor por defecto es `xhigh` y que con presupuestos pequenos de `max_tokens` devuelve `content` vacio; `none` lanza una excepcion.
- Tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en automaticas en sus mediciones.
- Generacion de codigo: se reportan tasas de 42,70-42,80 tok/s en prompts de codigo con MTP n=4.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: el autor indica explicitamente que no esta soportada por esta build, aunque el comando de ejemplo de Super Roc incluye un `--mmproj` (contradiccion no resuelta en la documentacion).
- Sin filtros de rechazo de contenido (abliterated), lo que permite respuestas sobre temas que el modelo alineado rechazaria.

## Casos de uso

- Investigacion sobre abliteracion y seguridad: el propio autor lo etiqueta como artefacto de investigacion; sirve para estudiar como la eliminacion de rechazos afecta a la calidad (el autor reporta PPL 5,8871 en la variante alineada STRIX_LEAN 106 como referencia) y para comparar comportamiento entre versiones alineadas y no alineadas.
- Inferencia local en equipos Strix Halo: con 13,6 GiB de pesos cabe holgadamente en los 128 GB de memoria unificada del Ryzen AI Max+ 395, permitiendo ejecutar un modelo de 27B en un portatil o mini-PC sin GPU dedicada.
- Servidor de chat local con contexto largo: el comando de ejemplo carga 131.072 tokens de contexto, adecuado para analisis de documentos extensos o conversaciones multi-turno largas en local.
- Generacion de codigo asistida en local: las tasas de 42,7 tok/s en prompts de codigo con MTP n=4 lo hacen viable para autocompletado y generacion de funciones en entornos de desarrollo sin conexion.
- Pipelines de agentes con tool calling: el soporte de function calling (7/8 en las mediciones del autor) permite integrarlo en flujos de agentes que consultan APIs o ejecutan herramientas, siempre que se acepte el riesgo de contenido sin filtrar.
- Evaluacion de decodificacion especulativa MTP: el repo documenta configuraciones concretas (`--spec-draft-n-max 4`, `--spec-draft-ngl 99`, `--jinja`, `-fit off`) utiles para reproducir y comparar curvas de rendimiento entre ftypes.
- Despliegue via Lemonade: el autor documenta integracion con Lemonade (`lemonade pull` / `lemonade chat`) para usuarios que prefieran esa interfaz sobre llama-server.

## Benchmarks y rendimiento

Mediciones del autor en Ryzen AI Max+ 395, ROCm 7.2.4, contexto 8192, batch 1, temperatura 0, thinking desactivado, medianas en caliente de 3 ejecuciones:

| Build | ftype | Tamano | prose tok/s | code tok/s |
|---|---|---|---|---|
| Unc FAST | 103 | 13,33 GiB | 23,08 | 42,80 |
| Unc STRIX_LEAN | 106 | 13,59 GiB | 24,73 | 42,70 |
| Unc Q6 AGENT | 114 | 23,15 GiB | no disponible | ~23 (smoke sin spec) |
| Unc Q6 LEAN | 116 | 20,37 GiB | no disponible | ~10 sin spec / ~28 MTP n=4 |
| Aligned STRIX (publicado) | 105 | 13,75 GiB | no disponible | 30,30 MTP n=4 |
| Aligned STRIX_LEAN (publicado) | 106 | 13,59 GiB | no disponible | 13,46 sin spec |

Mediciones de Super Roc 0.20.0 (release candidate, 2026-11-23, una peticion a la vez, drafter desactivado):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 4 s |
| Prompt tok/s (p1k) | 610,8 |
| Prompt tok/s (p8k) | 626,0 |
| Generacion tok/s (p1k) | 14,73 |
| Generacion tok/s (p8k) | 14,06 |
| Generacion de codigo tok/s | 14,8 (media de 2 prompts) |
| Tool calls (requeridas / automaticas) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 13,33 GiB (ftype 103), 13,59 GiB (ftype 106), 20,37 GiB (ftype 116) y 23,15 GiB (ftype 114), mas el drafter MTP Q4_0 y la cache KV para el contexto elegido.
- GPU objetivo: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (gfx1151), con ROCm 7.2.4. No se documenta soporte para NVIDIA ni para otras GPU AMD.
- Cabe en consumer GPU: si, en equipos Strix Halo con memoria unificada de 128 GB; no se documenta comportamiento en GPUs consumer de 16-24 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con flags detallados en la model card), Super Roc 0.20.0 (motor propio del autor para Strix Halo) y Lemonade.
- Flags criticos documentados: `--spec-draft-n-max 4`, `--spec-draft-ngl 99`, `--spec-draft-device ROCm0`, `-ngl 999`, `-fa on`, `-dio`, `--jinja`, `-fit off`, `--parallel 1`.
- Throughput medido: 610,8-626,0 tok/s de prompt processing; 14,06-14,73 tok/s de generacion sin drafter; 23,08-24,73 tok/s en prosa y 42,7-42,8 tok/s en codigo con MTP n=4.
- Latencia: no disponible de forma explicita; el tiempo de carga medido es de 4 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF | 26,9 mil M | 131.072 | Apache 2.0 | Abliterated, FP4 ROCm, MTP |
| Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF (alineado, mismo autor) | 26,9 mil M | 131.072 | Apache 2.0 | Version alineada; 30,30 tok/s en codigo con MTP n=4 |
| Qwen/Qwen3.8-27B (base) | 26,9 mil M | no disponible | Apache 2.0 | BF16, sin cuantizar; referencia de calidad |

El autor senala que la variante FAST (103) esta dominada por la 106 en la familia alineada (misma velocidad, peor perplejidad) y recomienda usar 106 salvo que se necesite el archivo mas pequeno. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor la califica explicitamente como artefacto de investigacion: la abliteracion elimina rechazos pero no anade capacidad, y desaconseja usarlo como opcion por defecto en produccion.
- Riesgo de contenido inapropiado: al no tener mecanismos de rechazo, puede generar respuestas daninas, sesgadas o inexactas sin advertir.
- Vision no soportada por esta build, pese a que el comando de ejemplo de Super Roc incluye un `--mmproj`.
- El modo thinking por defecto es `xhigh`; con presupuestos pequenos de tokens devuelve `content` vacio, y el valor `none` lanza una excepcion.
- La ruta de decodificacion especulativa `draft-mtp` con modelo separado tiene errores conocidos en algunas builds (la model card se corta antes de detallarlos).
- Requiere `--jinja` para que `chat_template_kwargs` no se ignore silenciosamente, y `-fit off` porque el autofit en iGPU puede reducir el contexto tras una descarga.
- El drafter debe ser Q4_0, no Q8_0, y debe cargarse en GPU; si cae en CPU la ganancia de MTP desaparece.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja el despliegue en produccion por el riesgo de contenido sin filtrar.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- El repo ocupa 77,9 GB por incluir multiples variantes; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repo alineado del mismo autor: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
