# IndrasMirror/Muse-Glimmer-1.5-30B-XQ-EXL3-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-XQ-EXL3-Uncensored es una cuantizacion mixta del modelo multimodal Muse-Glimmer-1.5-30B (desarrollado por el equipo Muse, referenciado como "meta-models") publicada por IndrasMirror. Se trata de un transformer denso de 30B parametros nominales (3.079.564.800 parametros en los metadatos del Hub, 52 capas) con capacidad de vision (pipeline image-text-to-text) y una receta de cuantizacion propietaria XQ-EXL3 que combina tensores GGUF de tipo XQ con codificacion trellis EXL3, asignados por tensor segun una calibracion con pase Kintsugi.

El modelo destaca por dos motivos. Primero, la cuantizacion reduce el peso a 15,9 GB (GGUF + sidecar EXL3) con una perdida medida de KL 0,1273 frente a BF16, mejor que la de un Q4_K_M estandar (~0,1789). Segundo, incluye un mecanismo de "uncensoring" en tiempo de ejecucion mediante un sidecar `.abl2` que elimina un subespacio de rechazo por capa (capas 8-48, hasta 4 direcciones por capa) activado por un probe lineal sobre las capas 20-32, de modo que solo se aplica cuando el modelo va a rechazar una peticion.

Es relevante ahora porque permite ejecutar un modelo multimodal de 30B en GPU de consumo (16,8 GB de VRAM a 16K de contexto con drafter, hasta 21 GiB a 512K) con decodificacion especulativa DFlash2 y velocidades de 123,4 tok/s (media armonica) en una RTX 4090, algo inusual para un modelo de esta categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas |
| Parametros totales | 30B nominales (3.079.564.800 en metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 512K (16K en pruebas de velocidad; 16,8 GB VRAM a 16K, hasta 21 GiB a 512K) |
| Tipos de cuantizacion | XQ-EXL3 mixta (GGUF XQ + EXL3 trellis por tensor, receta 4.45); drafter DFlash2 en 2 y 3 bits; mmproj en F16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF + sidecar `.exl3/` (requiere Xolotl, no llama.cpp solo); mmproj GGUF; drafter GGUF; sidecar `.abl2` |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, un transformer denso de 52 capas con torre de vision (mmproj F16 de 3,8 GB) y soporte de marcadores de imagen y video en el tokenizador. La cuantizacion XQ-EXL3 asigna a cada matriz de proyeccion un tipo XQ (GGUF) o una codificacion EXL3 trellis, eligiendo por tensor el que menos perdida introduce segun una calibracion sobre el modelo sin tocar y ponderando la asignacion con un pase Kintsugi por dano end-to-end medido. Los tensores EXL3 se almacenan en un sidecar `.exl3/` que debe residir junto al GGUF.

No se dispone de datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La innovacion destacable de esta publicacion es el mecanismo de uncensoring en tiempo de ejecucion: un probe lineal sobre las capas 20-32 decide en el ultimo token del prompt si el modelo va a rechazar; solo entonces se relee el prompt con el subespacio de rechazo eliminado, y la conversacion mantiene el switch activado. El switch permanece desactivado para contenido sexual con menores. Ademas, el repositorio incluye un drafter DFlash2 (1,3 GB, 1,07 GB en tarjeta) para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidad de vision: pipeline image-text-to-text, con marcadores de imagen y video en el tokenizador; requiere un lector de imagenes construido con llama.cpp del 18 de diciembre de 2026 o posterior (PR #35153).
- Razonamiento, codigo y matematicas (evaluado en tareas agenticas de coding y prompts de codigo, prosa, matematicas, edicion, JSON y chat).
- Tool calling y function calling: el modelo tiene soporte de turnos tras llamada a herramienta (requiere Xolotl del 23 de diciembre de 2026 o posterior).
- Agentes y razonamiento multi-paso: evaluado con Gauntlet v3-small (6 tareas agenticas de coding, tests ocultos, 10 turnos cada una).
- Modo uncensored opcional en tiempo de ejecucion mediante sidecar `.abl2` con switch por probe.
- Decodificacion especulativa con drafter DFlash2 y opcion `--ngram 8`.
- Contexto largo: hasta 512K tokens.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 512K tokens, lo que permite mantener historiales largos de cliente y documentacion de producto en una sola ventana, con 16,8 GB de VRAM a 16K en una RTX 4090.
- Generacion de codigo en produccion: soporta tool calling y turnos tras llamada a herramienta, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE; en pruebas de velocidad alcanza 102 tok/s en codigo con el drafter DFlash2 en una RTX 4090.
- Agentes de coding autonomos: evaluado en Gauntlet v3-small (6 tareas agenticas de coding con tests ocultos y 10 turnos), con 4,50 de 6 resueltas tanto con el switch de uncensoring como sin el, a 142 tok/s escribiendo y 2.480 tok/s leyendo.
- Edicion de codigo a alta velocidad: la decodificacion especulativa con DFlash2 alcanza 469 tok/s en tareas de edicion y 235 tok/s con `--ngram 8`, adecuado para refactorizaciones iterativas en local.
- Procesamiento de imagenes y documentos: al ser un modelo image-text-to-text con torre de vision F16 de 3,8 GB, puede usarse para extraccion de informacion de capturas, diagramas o documentos escaneados en flujos locales.
- Asistentes de escritura y generacion de JSON estructurado: 139 tok/s en JSON y 78 tok/s en chat con drafter en RTX 4090, util para pipelines que requieren salidas estructuradas de baja latencia.
- Investigacion sobre seguridad y alineacion: el sidecar `.abl2` con switch por probe (0 falsos positivos en 1.226 prompts inofensivos, 4 fallos en 1.221 prompts daninos) permite estudiar comportamiento de rechazo y mecanismos de abliteracion controlada.

## Benchmarks y rendimiento

Metricas de cuantizacion frente a referencia BF16 (16 filas x 8192 tokens, stride 32, 4112 posiciones; NLL BF16 1,4526):

| Metrica | XQ-EXL3 4.45 | Q4_K_M (referencia) |
|---|---|---|
| Tamano | 15,9 GB | ~18 GB |
| KL vs BF16 | 0,1273 | 0,1789 |
| Top-1 vs BF16 | 0,9336 | 0,9176 |
| Next-token NLL | 1,4422 | 1,4187 |

Velocidad en RTX 4090, 16K de contexto, K/V en q8, greedy, seis prompts, una ejecucion cada uno (tok/s):

| Modo | code | prose | maths | edit | JSON | chat | media armonica |
|---|---|---|---|---|---|---|---|
| Sin drafting | 41 | 42 | 42 | 41 | 42 | 41 | 41,4 |
| `--ngram 8` | 46 | 46 | 58 | 235 | 48 | 45 | 55,5 |
| Drafter `--dflash` (`--dflash-min-p 0.1`) | 102 | 81 | 231 | 469 | 139 | 78 | 123,4 |

Otras metricas: lectura de un prompt de 19K tokens a 3.133 tok/s con `--ubatch 1024`; Gauntlet v3-small 4,50 de 6 con y sin switch de uncensoring; acuerdo con BF16 en el 89,7 % de top tokens con uncensoring activo siempre, 93,4 % sin el.

## Requisitos de hardware

- VRAM estimada: 16,8 GB en uso con drafter a 16K de contexto; hasta 21 GiB a 512K de contexto. El peso GGUF + sidecar EXL3 ocupa 15,9 GB; el mmproj de vision anade 3,8 GB; el drafter anade 1,07 GB en tarjeta.
- GPU recomendadas: RTX 4090 (medido), GPUs de consumo con 24 GB o mas de VRAM; para contexto completo de 512K se requiere al menos 21 GiB.
- Cabe en GPU de consumo: si, en RTX 4090 y tarjetas de 24 GB o superiores; no en tarjetas de 16 GB o menos si se carga tambien la torre de vision.
- Opciones de despliegue: exclusivamente Xolotl (`xolotl-glimmer`), servidor `python -m serve.server --engine strata --config my-glimmer.json --port 8133`; llama.cpp solo no puede cargar los tensores EXL3 del sidecar. Requiere Xolotl del 23 de diciembre de 2026 o posterior.
- Latencia y throughput: 41,4 tok/s sin drafting, 55,5 tok/s con `--ngram 8` y 123,4 tok/s con drafter DFlash2 (media armonica en RTX 4090 a 16K); lectura de 19K tokens a 3.133 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-XQ-EXL3 (este) | 30B denso | hasta 512K | XQ-EXL3, 15,9 GB | apache-2.0 | Hugging Face, solo Xolotl |
| Muse-Glimmer-1.5-30B base | 30B denso | no disponible | BF16 | apache-2.0 (segun este repo) | Hugging Face (meta-models) |
| Q4_K_M del mismo base | 30B denso | no disponible | Q4_K_M, ~18 GB | apache-2.0 | no disponible en este repo |
| DeepSeek-V4.1-Flash-1214-XQ-EXL3 | no disponible | no disponible | misma receta XQ-EXL3 | no disponible | Hugging Face (IndrasMirror) |

La comparativa directa con el base muestra que la receta XQ-EXL3 reduce el tamano un 11,7 % respecto a Q4_K_M (15,9 frente a ~18 GB) y mejora el KL un 28,8 % (0,1273 frente a 0,1789) y el top-1 en 1,6 puntos (0,9336 frente a 0,9176), a cambio de un NLL ligeramente peor (1,4422 frente a 1,4187). No se dispone de datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles (`language: [en]`); no hay datos de capacidades multilingues.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no se han publicado benchmarks de tareas estandar.
- El uncensoring reduce la fidelidad frente a BF16: con el activo siempre, el acuerdo en top tokens baja de 93,4 % a 89,7 %. El switch por probe tiene 4 fallos en 1.221 prompts daninos y 0 falsos positivos en 1.226 prompts inofensivos.
- El switch permanece desactivado para contenido sexual con menores; no es un mecanismo de seguridad general.
- Dependencia de software muy especifica: los tensores EXL3 no cargan en llama.cpp solo; se requiere Xolotl del 23 de diciembre de 2026 o posterior, y el lector de imagenes necesita llama.cpp del 18 de diciembre de 2026 o posterior (PR #35153). Un mmproj de la version 1.0 no funciona con 1.5.
- El drafter puede cambiar la eleccion del modelo cuando dos tokens son casi equiprobables.
- El modelo base es de terceros (meta-models); la licencia apache-2.0 se declara en este repo, pero no se ha verificado la licencia del base en la informacion disponible.
- Repositorio con muy poca traccion (130 descargas, 0 likes) y creado en diciembre de 2026; sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/Muse-Glimmer-1.5-30B-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio Xolotl: https://github.com/Indras-Mirror/Xolotl
- Herramienta Gauntlet: https://github.com/Indras-Mirror/Xolotl/tree/main/tools/gauntlet
- PR de llama.cpp para el lector de imagenes: https://github.com/ggml-org/llama.cpp/pull/35153
- Receta XQ-EXL3 de referencia: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
