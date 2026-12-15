# kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-GGUF

## Resumen

Qwen3.8-27B-ROCmFPX-Q8_0-GGUF es una cuantización en 8 bits (formato `Q8_0_ROCMFPX`, ftype 111) del modelo Qwen/Qwen3.8-27B, publicada por el usuario kingjones777. Está construida específicamente para GPUs AMD gfx1151, es decir, el Ryzen AI MAX+ 395 (Strix Halo) con memoria unificada, y deriva del GGUF BF16 original de 51,3 GiB, no de una build de menor precisión. El resultado es un único archivo de 25,92 GiB con 8,28 bits por peso (bpw), pensado para aprovechar los 128 GB de memoria unificada de esa plataforma.

El modelo base es un Qwen3.8-27B de arquitectura MoE con 26.895.998.464 parámetros totales según los metadatos del Hub, licencia Apache-2.0 y soporte declarado de tool calling, modo thinking y visión (el repositorio incluye referencia a un `mmproj` BF16). La relevancia de esta ficha radica en que el formato `Q8_0_ROCMFPX` no existe en `llama.cpp` upstream: requiere un fork concreto (ROCmFPX), lo que condiciona por completo el despliegue.

La model card reporta 7,76 tok/s de generación en prompt de 1k sin decodificación especulativa, y 25,07 tok/s cuando se activa el draft head MTP incluido en el repositorio (aceptación de borradores de 0,911). Conviene señalar que el repositorio tiene 600 descargas y 1 like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, segun etiquetas del repositorio; detalles de capas no disponibles |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado en las mediciones del autor; el comando de ejemplo usa `--ctx-size 32768`) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (ftype 111), 8,28 bpw; el repositorio incluye ademas un draft head MTP en Q4_0 |
| Idiomas soportados | Ingles (`en` en metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo de 25,92 GiB; 27.834.808.672 bytes) |
| Tamano del repo | 33,6 GB |
| SHA-256 del archivo | `960978d5b230485c35c2456988082fa5d1e27a05ac74150604127b0e95b904bf` |
| Modelo base | Qwen/Qwen3.8-27B (relacion: quantized) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como MoE y con soporte de tool calling, pero no detalla el número de expertos, la dimensión del modelo, el número de capas ni los parámetros activos por token. Tampoco se documenta el proceso de entrenamiento del modelo base: número de tokens, composición del dataset, ni si hubo RLHF, DPO u otra etapa de alineamiento. Esa información corresponde a la model card de Qwen/Qwen3.8-27B, que no forma parte de la información disponible aquí.

Lo que sí está documentado es el proceso de cuantización: el archivo se generó desde el GGUF BF16 de 51,3 GiB, no por recuantización de una build de menor precisión, lo que evita la pérdida acumulada de calidad típica de las cadenas de recuantización. La auditoría de tensores cubre 851 tensores, con `output.weight` en Q8_0. El formato `Q8_0_ROCMFPX` es una extensión del ecosistema ROCmFPX orientada a kernels ROCm/HIP para gfx1151, y el repositorio acompaña un draft head MTP (`mtp-Qwen3.8-27B-Q4_0.gguf`) para decodificación especulativa, con `--spec-draft-n-max 4`.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat compatible con Jinja (`--jinja`).
- Modo thinking activable por petición mediante `chat_template_kwargs.enable_thinking`; el autor lo desactiva por defecto en el comando de ejemplo (`--think off`).
- Tool calling verificado por el autor: 7/7 en modo thinking y 7/7 en modo non-thinking, cubriendo multi-argumento, objetos anidados, enums, rechazos, multi-turno, streaming y llamadas en paralelo. En el conjunto de mediciones de Super Roc se reporta 7/8 en tool calls requeridas y 7/8 en automáticas.
- Razonamiento multi-paso y uso como agente, con decodificación especulativa MTP que acelera la generación de secuencias largas.
- Capacidad de visión: la medición "Vision: pass" y la referencia a `mmproj-Qwen3.8-27B-BF16.gguf` indican soporte multimodal con un proyector separado.
- Aritmética y conocimiento general básicos verificados: 17 × 23 = 391, capital de Japón = Tokio, días de 2024 = 366.
- Generación de código: se reportan 7,6 tok/s en una media de dos prompts de código, aunque no se documenta calidad de código con benchmarks.

## Casos de uso

- Asistente local de programación en un Ryzen AI MAX+ 395: el modelo cabe en memoria unificada junto con el draft head MTP y el proyector de visión, y con 131k de contexto puede cargar un repositorio mediano para consultas sobre el código, manteniendo los datos en local sin dependencia de la nube.
- Agentes con tool calling en flujos de automatización: el 7/7 verificado en llamadas con objetos anidados, enums y llamadas paralelas permite integrarlo como planificador que invoca APIs internas, con la advertencia de que hay que usar `--jinja` para que la plantilla de chat procese correctamente las herramientas.
- Atención al cliente multi-turno: la ventana de 131.072 tokens y la caché de prompt (6.962 de 6.986 tokens reutilizados en el segundo turno en las mediciones) hacen viable mantener historiales largos con coste de preprocesado bajo.
- Análisis de documentos e imágenes en local: con el `mmproj` BF16 cargado, el modelo puede procesar capturas, diagramas o páginas escaneadas y responder preguntas sobre ellas sin salir del equipo.
- Generación de código en pipelines de CI/CD: con 7,6 tok/s en prompts de código y soporte de tool calling, es utilizable para tareas de revisión o generación de parches en lote, aunque el throughput limita su uso interactivo intensivo.
- Evaluación y benchmarking de cuantizaciones: al estar construido desde BF16 y con SHA-256 publicado, sirve como referencia de fidelidad frente a builds de 4 bits (14 GiB, 38,32 tok/s) en estudios de compromiso calidad/velocidad.
- Servidor de inferencia personal compatible con OpenAI: la etiqueta `endpoints_compatible` y el ejemplo con `superroc serve` permiten exponerlo como endpoint local para clientes que hablan la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos son mediciones de rendimiento del autor en Ryzen AI MAX+ 395 (gfx1151, 128 GB unificados, ROCm 7.2.4), mediana de 3 ejecuciones, con calentamiento descartado y máquina en reposo:

| Build | Tamano | Decode con MTP (tok/s) | Rango | Aceptacion de borradores |
|---|---|---|---|---|
| Q8_0_ROCMFPX (esta) | 25,92 GiB | 25,07 | 25,07 – 25,51 | 0,911 |
| Q8_0_ROCMFPX_AGENT | 26,28 GiB | 26,62 | 26,61 – 27,15 | 0,953 |
| Q4_0_ROCMFP4_STRIX (4 bits) | 14 GiB | 38,32 | 37,91 – 38,61 | 1,000 |

Sin draft head, el modelo rinde aproximadamente 7,9 tok/s, de modo que el MTP aporta un factor de 3,2×. Mediciones de Super Roc 0.20.2 en la misma plataforma, una petición a la vez, 24-11-2026:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 6 s |
| Prompt tok/s (p1k) | 497,4 |
| Prompt tok/s (p8k) | 505,6 |
| Generacion tok/s (p1k) | 7,76 |
| Generacion tok/s (p8k) | 7,46 |
| Generacion de codigo tok/s | 7,6 |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt, turno 2 | 6.962 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |

## Requisitos de hardware

- VRAM o memoria unificada: 25,92 GiB solo para los pesos; con contexto de 131.072 tokens, caché KV y el draft head MTP en Q4_0, el consumo total supera holgadamente los 26 GiB. La plataforma objetivo (Ryzen AI MAX+ 395 con 128 GB) deja margen amplio.
- GPU objetivo: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). El formato `Q8_0_ROCMFPX` está orientado a kernels ROCm/HIP para esa arquitectura; no hay datos de funcionamiento en NVIDIA ni en otras GPU AMD.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) por el tamaño de los pesos y el contexto. Solo es viable en configuraciones con memoria unificada grande o en varias GPU, y aun así el formato no está soportado en el ecosistema CUDA estándar.
- Despliegue: no funciona con `llama.cpp` upstream. Requiere el fork ROCmFPX (`charlie12345/ROCmFPX`, o el repositorio oficial `ROCmFPX/ROCmFPX` para la ruta MTP), o el motor Super Roc (`superroc serve`). También se documenta integración con Lemonade (`lemonade pull Qwen3.8-27B-ROCmFPX-Q8_0`).
- Comando de referencia con MTP: `llama-server -m Qwen3.8-27B-Q8_0_ROCMFPX.gguf --spec-type draft-mtp --model-draft mtp-Qwen3.8-27B-Q4_0.gguf --spec-draft-ngl 99 --spec-draft-n-max 4 -ngl 999 -fa on -fit off --jinja --ctx-size 32768`.
- Latencia y throughput: 497,4 tok/s de procesado de prompt y 7,76 tok/s de generación sin MTP; 25,07 tok/s de generación con MTP y aceptación de 0,911. El tiempo de carga medido es de 6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en gfx1151 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-ROCmFPX-Q8_0 (esta) | ~26,9B, MoE | 131.072 | 25,07 tok/s con MTP; 7,76 sin MTP | Apache-2.0 | GGUF ROCmFPX, solo fork ROCmFPX / Super Roc |
| Qwen3.8-27B-ROCmFPX-Q8_0-AGENT | ~26,9B, MoE | no disponible | 26,62 tok/s con MTP; aceptación 0,953 | Apache-2.0 | GGUF ROCmFPX, mismo ecosistema |
| Qwen3.8-27B-ROCmFP4-STRIX-MTP (4 bits) | ~26,9B, MoE | no disponible | 38,32 tok/s con MTP; 14 GiB | Apache-2.0 | GGUF ROCmFP4, mismo ecosistema |
| Qwen/Qwen3.8-27B (BF16) | ~26,9B, MoE | no disponible | no disponible (51,3 GiB, requiere más memoria) | Apache-2.0 | GGUF BF16 en el Hub |

No hay datos disponibles de comparación con modelos de otros fabricantes en el mismo hardware.

## Limitaciones y advertencias

- El formato `Q8_0_ROCMFPX` (ftype 111) no existe en `llama.cpp` upstream: los comandos de uso autogenerados por el Hub no funcionan. Es imprescindible compilar el fork ROCmFPX o usar Super Roc.
- La ruta `draft-mtp` con modelo separado tiene errores conocidos en la línea legacy `charlie12345/ROCmFPX`, reportados en Windows 11 / gfx1151 / HIP SDK 7.2 (cinco errores encadenados, el último un desajuste de anchura de fila en el buffer de embeddings del draft). La solución recomendada es compilar el repositorio oficial `ROCmFPX/ROCmFPX`, donde la ruta MTP se rehízo. Las builds Linux de la línea legacy no se consideran afectadas.
- Sin el draft head MTP el rendimiento cae a unos 7,9 tok/s, un tercio de la velocidad con MTP. El repositorio incluye `mtp-Qwen3.8-27B-Q4_0.gguf`; hay que usarlo.
- El modelo está etiquetado únicamente en inglés (`en`). No hay evidencia de calidad multilingüe, y en particular no se documenta rendimiento en castellano.
- La licencia Apache-2.0 permite uso comercial, pero las restricciones del modelo base Qwen/Qwen3.8-27B deben verificarse en su propia model card, no incluida aquí.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K). Las verificaciones del autor son puntuales (tres preguntas de conocimiento y aritmética, y una batería de tool calling de 7 casos), insuficientes para estimar el rendimiento en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; es una cuantización de 8 bits de un modelo de 26,9B, con la pérdida esperable respecto a BF16, no medida.
- El repositorio tiene 600 descargas y 1 like, con soporte comunitario escaso; la mayoría de los datos proviene del propio autor de la cuantización.
- La cuantización está optimizada para una única arquitectura (gfx1151). No hay datos de portabilidad a otras GPU AMD ni a CUDA.
- El comando de ejemplo de Super Roc desactiva el modo thinking por defecto (`--think off`) y fija `--presence-penalty 0`; cambiar estos valores puede alterar el comportamiento de tool calling verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-GGUF
- Variante AGENT: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-AGENT-GGUF
- Variante 4 bits: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork ROCmFPX (linea legacy): https://github.com/charlie12345/ROCmFPX
- Repositorio oficial ROCmFPX: https://github.com/ROCmFPX/ROCmFPX
- PR #109 del fork legacy: https://github.com/charlie12345/ROCmFPX/pull/109
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade en Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Toolboxes de Strix Halo de kyuz0: https://github.com/kyuz0
