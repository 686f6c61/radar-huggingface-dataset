# IndrasMirror/Muse-Glimmer-1.5-30B-XQ-EXL3-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-XQ-EXL3-Uncensored es una cuantizacion mixta de precision del modelo denso meta-models/Muse-Glimmer-1.5-30B, publicada por IndrasMirror. Combina tensores en formato GGUF (tipos XQ) y tensores codificados con trellis EXL3 en un sidecar `.exl3/` que acompana al archivo GGUF principal. La receta, denominada XQ-EXL3, decide tensor a tensor que codificacion pierde menos respecto a BF16, con una pasada de calibracion y una pasada Kintsugi que pondera la asignacion segun el dano medido de extremo a extremo.

El modelo base es denso, de 52 capas, con vision integrada y una ventana de contexto de hasta 512K tokens segun las notas de rendimiento del autor. El repo ocupa 21,1 GB e incluye el GGUF principal (15,9 GB), la torre de vision (3,8 GB), un drafter DFlash 2 opcional (1,3 GB) y sidecars de "uncensoring" aplicables en tiempo de ejecucion. Declara 5.734 descargas y una licencia Apache 2.0.

Es relevante ahora porque muestra una estrategia de cuantizacion agresiva orientada a GPU de consumo (RTX 4090) con decodificacion especulativa y un mecanismo de desactivacion de rechazos activado por sonda, que intenta preservar el comportamiento del modelo en peticiones benignas mientras elimina rechazos en peticiones marcadas como daninas. No obstante, requiere un motor especifico (Xolotl) y no funciona con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, con torre de vision (pipeline image-text-to-text) |
| Parametros totales | No disponible como cifra de parametros del modelo; metadatos del Hub: 3.079.564.800 elementos de peso. El nombre comercial indica 30B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 512K tokens segun notas del autor (16K en las mediciones de velocidad) |
| Tipos de cuantizacion | Mixta XQ (GGUF) + EXL3 trellis; se menciona comparativa con Q4_K_M; drafter en 2 y 3 bits; torre de vision en f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF + sidecar `.exl3/`; torre de vision en GGUF (`mmproj-...f16.gguf`); tokenizer en carpeta `tokenizer/` |

Otros datos del repo: tamano 21,1 GB; creado el 19 de diciembre de 2026 y actualizado el 31 de diciembre de 2026; libreria `xolotl`.

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con capacidades de vision (etiqueta `image-text-to-text`, pipeline multimodal). La cuantizacion XQ-EXL3 asignada por el autor elige por tensor entre un tipo GGUF (XQ) o una codificacion trellis EXL3, seleccionando la opcion con menor perdida para el tamano de ese tensor, con una pasada de calibracion sobre el modelo sin cuantizar y una pasada Kintsugi que ajusta la asignacion segun el dano medido de extremo a extremo.

Los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no se detallan en la informacion disponible. Como innovaciones tecnicas en este artefacto destacan: la decodificacion especulativa con drafter DFlash 2 en 2 y 3 bits, el uso de decodificacion por n-gramas (`--ngram 8`), la torre de vision en f16 como archivo `mmproj` separado, y un sidecar opcional de "uncensoring" (`.abl2`) que elimina un subespacio de rechazo en capas 8 a 48 (hasta 4 direcciones por capa) con una sonda lineal en capas 20 a 32 que decide si activarlo en el ultimo token del prompt.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagen y texto (image-text-to-text), con marcadores de imagen y video en el tokenizer.
- Razonamiento, codigo y matematicas segun las mediciones de velocidad por categoria (codigo, prosa, matematicas, edicion, JSON, chat).
- Tool calling, inferido de la mencion al comportamiento "el turno siguiente a una llamada a herramienta" en las notas de versiones del motor.
- Uso en tareas agenticas de programacion multi-turno (Gauntlet v3-small: 6 tareas, hasta 10 turnos).
- Desactivacion opcional de rechazos en tiempo de ejecucion mediante sidecar `.abl2` con interruptor controlado por sonda.
- Contexto largo: hasta 512K tokens segun el autor.
- No se reportan capacidades de audio ni de video generativo; el tokenizer incluye marcadores de video, pero no hay detalle adicional.

## Casos de uso

- Atencion al cliente automatizada: requiere ventanas largas y capacidad multimodal para atender capturas de pantalla de clientes; el modelo admite contexto de hasta 512K tokens y entrada de imagen.
- Generacion de codigo en pipelines de CI/CD: el modelo rinde cerca de 41 tok/s en codigo sin drafter y 102 tok/s con el drafter DFlash 2 en RTX 4090 con 16K de contexto; la integracion en un servidor con API de endpoints es posible según la etiqueta `endpoints_compatible`.
- Agente de edicion de codigo multi-turno: en Gauntlet v3-small resuelve 4,50 de 6 tareas con y sin el interruptor de "uncensoring", a 142 tok/s de escritura y 2.480 tok/s de lectura.
- Analisis de documentos con imagenes: al estar la torre de vision separada (3,8 GB en f16), se puede ejecutar en escenarios de 16K-32K de contexto con una sola GPU consumer, siempre que el motor sea Xolotl.
- Chat de proposito general con latencia baja: con `--ngram 12` no aplica; con `--ngram 8` el promedio armonico es 55,5 tok/s frente a 41,4 sin decodificacion especulativa.
- Razonamiento matematico y generacion JSON: con drafter DFlash 2 se alcanzan 231 tok/s en matematicas y 139 tok/s en JSON en las pruebas del autor, lo que favorece tareas de extraccion estructurada.
- Investigacion sobre cuantizacion y alineacion: el artefacto documenta mediciones de KL frente a BF16 (0,1273), top-1 (0,9336) y NLL (1,4422), utiles como referencia para estudiar perdida por cuantizacion y mecanismos de "abliteration".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se ofrecen mediciones de calidad de cuantizacion y de velocidad:

| Metrica | Valor |
|---|---|
| KL frente a BF16 (16 filas x 8192 tokens, stride 32) | 0,1273 |
| Top-1 frente a BF16 | 93,36 % |
| NLL de next-token | 1,4422 (BF16: 1,4526) |
| KL de Q4_K_M (referencia) | 0,1789 |
| Top-1 de Q4_K_M (referencia) | 91,76 % |
| Gauntlet v3-small | 4,50 de 6 tareas (con y sin sidecar) |
| Top-1 con sidecar de "uncensoring" activo siempre | 89,7 % (93,4 % sin sidecar) |

Rendimiento en RTX 4090, contexto de 16K, K/V en q8, decodificacion greedy (tok/s, una ejecucion por prompt):

| Configuracion | Codigo | Prosa | Matematicas | Edicion | JSON | Chat | Media armonica |
|---|---|---|---|---|---|---|---|
| Sin drafting | 41 | 42 | 42 | 41 | 42 | 41 | 41,4 |
| `--ngram 8` | 46 | 46 | 58 | 235 | 48 | 45 | 55,5 |
| Drafter DFlash 2 (`--dflash-min-p 0.1`) | 102 | 81 | 231 | 469 | 139 | 78 | 123,4 |

Lectura de un prompt de 19K tokens: 3.133 tok/s con `--ubatch 1024`.

## Requisitos de hardware

- VRAM estimada: 16,8 GB en uso con el drafter a 16K de contexto; hasta 21 GiB a 512K de contexto (RTX 4090, 24 GB).
- Componentes: GGUF principal de 15,9 GB, torre de vision de 3,8 GB, drafter de 1,3 GB (1,07 GB en tarjeta).
- GPU recomendadas: RTX 4090 para el escenario total (16K-512K de contexto con drafter); no se detallan otras GPUs en la informacion disponible.
- Cabida en GPU consumer: si, en RTX 4090 a 16K de contexto y con margen; a 512K el uso alcanza 21 GiB, cerca del limite.
- Opciones de despliegue: Xolotl (`xolotl-glimmer`, `python -m serve.server --engine strata`) con version del 23 de diciembre de 2026 o posterior. **No es compatible con llama.cpp estandar**, ya que las matrices EXL3 residen en un sidecar `.exl3/`. La torre de vision requiere un lector de imagen de llama.cpp compilado con la version del 18 de diciembre de 2026 o posterior (PR #35153).
- Latencia y throughput: 41,4 tok/s sin drafting, 55,5 tok/s con n-gramas y 123,4 tok/s con drafter DFlash 2 (media armonica en 6 prompts); lectura de prompt de 19K a 3.133 tok/s.

## Comparativa con modelos similares

No hay datos de modelos comparables en la informacion proporcionada. La unica referencia explicita es la receta XQ-EXL3 aplicada previamente a DeepSeek-V4.1-Flash-1214-XQ-EXL3 (otro modelo del mismo autor), y el modelo base meta-models/Muse-Glimmer-1.5-30B en BF16. No se dispone de cifras de modelos alternativos de 30B de la misma categoria para comparar.

## Limitaciones y advertencias

- El modelo esta declarado solo en ingles; el rendimiento en castellano no esta documentado.
- La cuantizacion introduce perdida medible: KL de 0,1273 y top-1 del 93,36 % frente a BF16. Tareas sensibles a log-probabilidades o de razonamiento largo pueden degradarse.
- El sidecar de "uncensoring" tiene activacion heuristica: la sonda lineal reporta 4 rechazos no detectados sobre 1.221 prompts daninos y 0 falsos positivos sobre 1.226 prompts benignos, pero las comprobaciones se hicieron en el servidor del autor, no en produccion de terceros.
- El interruptor permanece apagado para contenido sexual con menores, segun la documentacion.
- La licencia Apache 2.0 del artefacto no exime de responsabilidad sobre el uso del modelo "uncensored"; en entornos regulados puede requerir revision legal.
- Dependencia de un motor concreto: sin Xolotl (version del 23 de diciembre de 2026 o posterior) no se puede cargar; llama.cpp y otros motores GGUF no lean el sidecar `.exl3/`.
- La torre de vision necesita un lector de imagen actualizado de llama.cpp; los lectores anteriores fallan con las posiciones de imagen de la version 1.5.
- El contexto de 512K consume hasta 21 GiB de VRAM segun el autor; no se detalla que pasa con secuencias muy largas con calidad degradada.
- El drafter puede cambiar decisiones en tokens con probabilidades casi iguales, ya que la verificacion de tokens especulativos se hace frente al modelo.
- El autor advierte que su servidor falla tras una llamada a herramienta con versiones anteriores al 23 de diciembre de 2026; en produccion conviene fijar versiones de motor y documentar el entorno.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/IndrasMirror/Muse-Glimmer-1.5-30B-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio Xolotl: https://github.com/Indras-Mirror/Xolotl
- Herramienta Gauntlet: https://github.com/Indras-Mirror/Xolotl/tree/main/tools/gauntlet
- Pull request de llama.cpp para el lector de imagen 1.5: https://github.com/ggml-org/llama.cpp/pull/35153
- Receta XQ-EXL3 en otro modelo del autor: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored
- Contacto del autor: https://indrasmirror.au/quantisation-abliteration
