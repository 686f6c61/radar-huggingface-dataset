# modrun/modrun

## Resumen

`modrun/modrun` no es un modelo de lenguaje, sino el repositorio de distribucion del motor de inferencia **modrun v0.3.0**, un binario precompilado para macOS arm64 que implementa un motor de inferencia escrito en Swift 6 con Metal 4, sin dependencias externas, para Apple Silicon. Lo desarrolla TweakLabs y se publica bajo licencia Apache 2.0; el proyecto se llamaba `river` antes de la version v0.3.0.

El motor da soporte a dos familias de checkpoints: **Swift-Qwen4-35B-A3B** (variantes MLX de 8, 6 y 4 bits, con borradores especulativos Q8-MTP y DFlash-2) y **Muse Glimmer 1.5 30B** (pesos BF16 de Meta o cuantizaciones MLX y DWQ en 8, 6, 4 y 3 bits, tambien con DFlash-2). Los pesos no se incluyen en el repositorio (tamano de repo 0.0 GB): hay que descargarlos de forma separada desde Hugging Face.

Su relevancia ahora es que ofrece inferencia local rapida en Apple Silicon con decodificacion especulativa (DFlash-2) y cuantizacion de peso dependiente de datos (DWQ), con tasas medidas de hasta 193,2 tok/s en contextos cortos y 133,6 tok/s a 68.422 tokens sobre un M5 Max de 128 GB. La ficha describe, por tanto, el motor y los modelos que soporta, ya que el repositorio en si no contiene pesos ni arquitectura de red neuronal propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia en Swift 6 sobre Metal 4 para Apple Silicon arm64; soporta modelos de tipo MoE (Swift-Qwen4-35B-A3B) y densos (Muse Glimmer 1.5 30B) |
| Parametros totales | No disponible en el repositorio (el motor no incluye pesos); los checkpoints soportados son de 30B y de 35B-A3B |
| Parametros activos | 3B en Swift-Qwen4-35B-A3B (segun la nomenclatura A3B); no disponible para Muse Glimmer 1.5 30B |
| Longitud de contexto | No disponible de forma explicita; se reportan mediciones con contextos reales de hasta 134.025 tokens sobre Swift-Qwen4-35B-A3B |
| Tipos de cuantizacion | MLX 8, 6 y 4 bits; DWQ (8/6/4 bits y RCO-DWQ mixta 3/4/6/8 bits); BF16 sin cuantizar |
| Idiomas soportados | No disponibles (no se declara lista de idiomas en el repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (checkpoints separados); el motor consume pesos MLX y BF16; los borradores DFlash-2 se distribuyen tambien en MLX 8 y 4 bits |

## Arquitectura y entrenamiento

El repositorio distribuye un motor de inferencia, no una red neuronal: `modrun` esta escrito en Swift 6 y utiliza Metal 4 para ejecutar en GPU integrada de Apple Silicon. Incluye dos mecanismos tecnicos destacados: decodificacion especulativa mediante borradores **DFlash-2** (con `--draft-block-size`, p. ej. 16) y **Q8-MTP** para Swift-Qwen4, y una cuantizacion **DWQ** (Data-Weighted Quantization) destilada por el profesor, con variante **RCO-DWQ** de precision mixta y alineacion de 16 bytes. La RCO-DWQ de 3/4/6/8 bits en Muse Glimmer 1.5 ocupa 14,45 GB y reduce la KL frente a BF16 de 0,286 (RTN) a 0,084 (mejora del 70,6 %), con 2,45 GB menos que una cuantizacion uniforme de 4 bits.

No se proporcionan datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) porque el objeto publicado es el motor y no los modelos. La informacion de entrenamiento y conversion disponible se limita a las metricas de cuantizacion reportadas por el autor: KL valida frente a BF16, perplejidad en codigo Swift no visto y tasas de generacion con y sin borrador.

## Capacidades

- Inferencia local de LLM en Apple Silicon (macOS arm64) con aceleracion Metal 4.
- Decodificacion especulativa con borradores DFlash-2 y Q8-MTP, configurable por tamano de bloque de borrador (`--draft-block-size`).
- Carga de checkpoints cuantizados en MLX a 8, 6, 4 y 3 bits, incluida precision mixta RCO-DWQ.
- Ejecucion de modelos MoE (Swift-Qwen4-35B-A3B) y densos (Muse Glimmer 1.5 30B).
- Generacion de codigo y matematicas: se reportan pruebas con "Python LRU" y "Math (low)" en el checkpoint Swift-Qwen4-35B-A3B.
- Salida estructurada JSON: el autor mide throughput en modo JSON con borrador DFlash-2.
- Contextos largos de codigo: mediciones con un repositorio Swift real de 68.422 y 134.025 tokens.
- Modo de esfuerzo controlable mediante el flag `--effort` (valores `off` y `low` en los ejemplos).
- Verificacion de integridad y arranque: `shasum -a 256 -c` y `./modrun test`.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- **Autocompletado y generacion de codigo en local sobre Mac**: usar `modrun run` con Swift-Qwen4-35B-A3B en 8 bits MLX y borrador DFlash-2 permite generar codigo Python a 124,2 tok/s en contextos cortos, sin depender de la nube y con los pesos en disco local.
- **Asistencia sobre repositorios grandes**: el autor mide 133,6 tok/s a 68.422 tokens y 62,5 tok/s a 134.025 tokens sobre un codebase Swift real, lo que hace viable indexar y consultar repositorios extensos en un M5 Max de 128 GB.
- **Generacion de JSON estructurado en pipelines**: con DFlash-2 se alcanzan 193,2 tok/s en 8 bits MLX y 101,0 a 115,2 tok/s en Muse Glimmer 1.5, adecuado para tareas de extraccion y transformacion de datos en lote.
- **Prototipado de modelos cuantizados en precision mixta**: DWQ y RCO-DWQ permiten probar checkpoints de 14,45 GB con KL de 0,084 frente a BF16, util para evaluar compresion antes de fijar un despliegue.
- **Distribucion de un motor embebido en aplicaciones macOS**: al ser un binario unico sin dependencias con licencia Apache 2.0, se puede integrar en tooling interno de desarrollo en equipos Apple Silicon.
- **Evaluacion de decodificacion especulativa**: los flags de borrador permiten comparar rendimiento entre configuraciones (p. ej. 62,5 tok/s con DFlash-2 frente a Q8-MTP, un 32 % mas segun el autor) en condiciones controladas.
- **Pruebas de regresion de cuantizacion**: las metricas de KL y perplejidad en codigo Swift no visto sirven como referencia al comparar nuevas conversiones RTN frente a DWQ.

## Benchmarks y rendimiento

Muse Glimmer 1.5 30B en M5 Max (128 GB), tamano alineado a 16 bytes:

| Checkpoint | Tamano | KL valida vs BF16 (RTN → DWQ) | PPL en codigo Swift no visto | Generacion simple (M=1) | JSON con DFlash-2 |
|---|---:|---:|---:|---:|---:|
| `modrun/Muse-Glimmer-1.5-30B-MLX-8bit` | 31,71 GB | no disponible | 1,8010 | 15,9 tok/s | 101,0 tok/s |
| `modrun/Muse-Glimmer-1.5-30B-MLX-4bit-DWQ` | 15,67 GB | 0,100 → 0,055 (-45,0 %) | 1,8673 | 28,9 tok/s | 115,2 tok/s |
| `modrun/Muse-Glimmer-1.5-30B-MLX-3bit-RCO-DWQ` | 14,45 GB | 0,286 → 0,084 (-70,6 %) | 1,9771 | 32,2 tok/s | 113,7 tok/s |

Swift-Qwen4-35B-A3B en 8 bits MLX, greedy (`--temp 0`):

| Escenario | Configuracion | Rendimiento |
|---|---|---:|
| Contexto corto (512 tokens), JSON | 8 bits MLX + DFlash-2 | 193,2 tok/s |
| Contexto corto (512 tokens), JSON | 4 bits MLX + DFlash-2 | 194,6 tok/s |
| Contexto corto, Python LRU | 8 bits MLX | 124,2 tok/s |
| Contexto corto, matematicas (`low`) | 8 bits MLX | 151,5 tok/s |
| 68.422 tokens (codebase Swift real) | DFlash-2 | 133,6 tok/s (2,81x frente a generacion simple) |
| 134.025 tokens (codebase Swift real) | DFlash-2 | 62,5 tok/s (1,49x frente a generacion simple; +32 % frente a Q8-MTP) |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible; las cifras anteriores son de rendimiento de inferencia y de fidelidad de cuantizacion.

## Requisitos de hardware

- Plataforma: exclusivamente macOS arm64 sobre Apple Silicon (Metal 4). No hay soporte documentado para CUDA, ROCm ni x86.
- VRAM unificada: los checkpoints ocupan en disco 14,45 GB (Muse Glimmer 1.5 3 bits RCO-DWQ), 15,67 GB (4 bits DWQ), 31,71 GB (8 bits) y los borradores DFlash-2 de Qwen4 402 MiB (4 bits) y 524 MiB (8 bits); el consumo en memoria sera igual o superior a esos tamanos mas el overhead de contexto.
- Equipo de referencia del autor: M5 Max con 128 GB de memoria unificada.
- No se aportan datos para A100, H100 ni RTX 4090, que no son plataformas soportadas por el motor.
- Opciones de despliegue: binario `modrun` v0.3.0 desde este repositorio o desde GitHub Releases; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun las cifras de la seccion de benchmarks, entre 15,9 y 194,6 tok/s segun modelo, cuantizacion, contexto y uso de borrador.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de otros motores o modelos comparables. Como referencia interna, los dos modelos soportados difieren asi:

| Aspecto | Swift-Qwen4-35B-A3B | Muse Glimmer 1.5 30B |
|---|---|---|
| Parametros | 35B totales, 3B activos (MoE) | 30B (denso, segun nomenclatura) |
| Cuantizaciones | MLX 8, 6 y 4 bits | BF16, MLX 8/6/4/3 bits, DWQ y RCO-DWQ |
| Borrador | Q8-MTP y DFlash-2 (8 y 4 bits) | DFlash-2, asistente MLX 4 y 8 bits |
| Pico medido | 193,2 tok/s en JSON (512 tokens) | 115,2 tok/s en JSON (4 bits DWQ) |
| Licencia | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un binario que requiere descargar checkpoints de terceros (por ejemplo `ukisai/Swift-Qwen4-35B-A3B-MLX-8bit`), lo que anade un paso externo de verificacion y cumplimiento de licencias.
- Solo macOS arm64: no es desplegable en servidores Linux con GPU NVIDIA ni AMD, lo que excluye la mayoria de infraestructuras de produccion en la nube.
- Todas las mediciones proceden de un unico equipo (M5 Max de 128 GB) y de pruebas del propio autor; no hay evaluacion independiente.
- No se declaran idiomas soportados ni resultados de benchmarks academicos (MMLU, HumanEval, GSM8K), por lo que el rendimiento cualitativo del modelo no esta verificado.
- La cuantizacion a 3 bits RCO-DWQ empeora la perplejidad en codigo Swift no visto (1,9771 frente a 1,8010 en 8 bits), con el consiguiente riesgo de mayor error generativo.
- La licencia Apache 2.0 cubre `modrun` y, segun el autor, los checkpoints Swift-Qwen4 y Muse Glimmer; conviene verificar las condiciones de cada checkpoint descargado antes de uso comercial.
- Riesgo de alucinacion no evaluado en la informacion disponible; no hay datos de sesgos.
- El repositorio indica que el proyecto cambio de nombre de `river` a `modrun` en v0.3.0, por lo que documentacion antigua puede referirse al nombre previo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/modrun/modrun
- Codigo fuente y releases: https://github.com/tweak-labs/modrun
- TweakLabs: https://tweaklabs.org
- Perfil del autor: https://huggingface.co/modrun
- Checkpoint Muse Glimmer 1.5 30B MLX 8 bits: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-MLX-8bit
- Checkpoint Muse Glimmer 1.5 30B MLX 4 bits DWQ: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-MLX-4bit-DWQ
- Checkpoint Muse Glimmer 1.5 30B MLX 3 bits RCO-DWQ: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-MLX-3bit-RCO-DWQ
- Checkpoint Qwen4-35B-A3B DFlash-2 MLX 8 bits: https://huggingface.co/modrun/Qwen4-35B-A3B-Dflash2-MLX-8bit
