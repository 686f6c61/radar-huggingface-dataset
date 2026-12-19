# dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-oQ8e es una cuantizacion de 8 bits en formato oMLX (oQ8e, precision mixta calibrada con imatrix) del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA. El modelo original es una arquitectura hibrida Mamba-2 + MoE + Attention (`nemotron_h`) de 30B parametros totales con 3B activos, 52 capas y una ventana de contexto de hasta 1.048.576 tokens, ajustado para tareas de programacion agentica, uso de terminal y ciberseguridad.

Esta variante concreta esta pensada para Apple Silicon: ocupa 31,27 GiB en disco y unos 31,26 GB de RAM activa (pico de 31,44 GB), y ha sido verificada en un Mac Studio M5 Max de 128 GB con una carga en frio de 2,36 s y una velocidad de decodificacion de 120,0 tok/s mediante `mlx_lm.stream_generate`. Su relevancia radica en que permite ejecutar localmente un modelo de 30B con contexto de 1M en equipos Mac de 48, 64 o 128 GB, algo inviable con pesos en precision completa.

La ficha describe tanto las caracteristicas del modelo base como las particularidades de esta cuantizacion oQ8e, que es la que se distribuye en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MoE + Attention (`nemotron_h`), 52 capas, 6 capas de atencion con 2 cabezas KV |
| Parametros totales | 30B (segun denominacion A3B del modelo base; recuento sin verificar en este repo) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | oMLX oQ8e (8 bits, precision mixta calibrada con imatrix); la familia incluye tambien MLX-8bit, oQ6e y oQ4e |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors (libreria omlx / mlx) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida `nemotron_h` que combina capas Mamba-2 (State Space Model) con capas de atencion y mezcla de expertos (MoE). De las 52 capas totales, solo 6 son capas de atencion, y estas usan 2 cabezas KV, lo que reduce drasticamente la huella de la cache KV y hace viable el contexto de 1.048.576 tokens. El modelo tiene 30B parametros totales con 3B activos por token, lo que permite un rendimiento de decodificacion propio de un modelo de 3B pese a la capacidad de un 30B.

Segun la model card, el modelo base ha recibido post-entrenamiento orientado a programacion agentica, uso de terminal y flujos de ciberseguridad. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. La cuantizacion oQ8e aplica precision mixta de 8 bits calibrada con imatrix sobre los pesos originales, manteniendo la estructura del modelo y reduciendo el tamano en disco a 31,27 GiB.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activable mediante etiquetas think (`enable_thinking=True`).
- Programacion agentica y generacion de codigo, con soporte de tool calling en formato `qwen3_coder`.
- Uso de terminal y flujos de trabajo de ciberseguridad, segun el post-entrenamiento declarado del modelo base.
- Razonamiento multi-paso y uso como agente, gracias a la combinacion de tool calling y contexto muy largo.
- Aritmetica y razonamiento numerico basico (la model card incluye una comprobacion de `37 * 43 + 19 = 1610` que supera).
- Contexto de hasta 1.048.576 tokens con huella de cache KV reducida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Mac: con 120 tok/s de decodificacion en un M5 Max y soporte de tool calling `qwen3_coder`, el modelo puede integrarse en editores y terminales para autocompletar, refactorizar y ejecutar tareas de codigo sin salir del equipo.
- Agente autonomo de terminal: el post-entrenamiento en uso de terminal y el contexto de 1M tokens permiten mantener sesiones largas de depuracion con historial completo de comandos y salidas.
- Analisis de ciberseguridad: el modelo base esta ajustado para flujos de ciberseguridad, por lo que puede apoyar tareas de triaje de alertas, revision de configuraciones y analisis de registros dentro de un entorno aislado.
- Procesamiento de documentos extensos: la ventana de 1.048.576 tokens permite resumir, extraer y razonar sobre repositorios completos, libros tecnicos o expedientes largos en una sola pasada.
- Razonamiento con modo think: activando `enable_thinking=True` el modelo genera cadenas de razonamiento antes de la respuesta, util para problemas matematicos, diseno de algoritmos y diagnostico de fallos.
- Despliegue en estaciones de trabajo Apple Silicon: con 31,3 GB de RAM activa cabe en Mac de 48, 64 y 128 GB, lo que permite ofrecer inferencia privada sin GPU dedicada ni conexion a la nube.
- Evaluacion e investigacion de arquitecturas hibridas SSM+MoE: el formato oQ8e y la familia de cuantizaciones oQ6e/oQ4e facilitan comparar precision y rendimiento en el mismo entorno MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de ejecucion en Mac Studio M5 Max (128 GB):

| Metrica | Valor |
|---|---|
| Carga en frio | 2,36 s |
| Velocidad de decodificacion (`mlx_lm.stream_generate`) | 120,0 tok/s |
| Comprobacion aritmetica (`37 * 43 + 19 = 1610`) | PASS |
| Tamano en disco | 31,27 GiB |
| RAM activa | 31,26 GB (pico 31,44 GB) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 31,26 GB de RAM activa (pico 31,44 GB) para la cuantizacion oQ8e; 31,27 GiB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada; verificado en Mac Studio M5 Max de 128 GB. No se proporcionan datos para GPU NVIDIA o AMD.
- Equipos objetivo: Mac de 48, 64 o 128 GB. La variante oQ6e apunta a Mac de 36, 48 y 64 GB, y la oQ4e a Mac de 24 y 32 GB.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 48 GB o superior; no hay datos para GPUs de consumo tipo RTX 4090.
- Opciones de despliegue: oMLX (`omlx serve --model-dir ...`) y `mlx-lm` (`mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 120,0 tok/s de decodificacion y 2,36 s de carga en frio en Mac Studio M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-oQ8e (este repo) | 30B totales / 3B activos | 1.048.576 | oMLX oQ8e (8 bits) | OpenMDW 1.1 | Hugging Face, dsif2012 |
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit | 30B totales / 3B activos | 1.048.576 | MLX 8 bits (affine, group_size=64) | OpenMDW 1.1 | Hugging Face, dsif2012 |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ6e | 30B totales / 3B activos | 1.048.576 | oMLX oQ6e (6 bits) | OpenMDW 1.1 | Hugging Face, dsif2012 |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ4e | 30B totales / 3B activos | 1.048.576 | oMLX oQ4e (4 bits) | OpenMDW 1.1 | Hugging Face, dsif2012 |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales / 3B activos | 1.048.576 | safetensors (precision original) | OpenMDW 1.1 | Hugging Face, NVIDIA |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de otras familias con el mismo tamano o la misma tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como en cualquier modelo generativo, debe validarse la salida en tareas criticas.
- Limitaciones de contexto o idioma: el contexto maximo es de 1.048.576 tokens, pero no se especifican idiomas soportados ni calidad por idioma.
- Restricciones de licencia: la licencia OpenMDW 1.1 debe revisarse antes de uso comercial; la model card no detalla condiciones adicionales.
- Caveat de cuantizacion: la cuantizacion oQ8e introduce perdida de precision frente a los pesos originales; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Compatibilidad: el formato oMLX y la libreria `omlx`/`mlx` estan orientados a Apple Silicon; no se garantiza su uso en otros entornos sin conversion.
- Recuento de parametros sin verificar: el tamano de 30B/3B proviene de la denominacion del modelo base y no ha sido verificado en este repositorio.
- Repositorio con muy poca traccion (0 descargas, 1 like en el momento de la consulta) y creado en diciembre de 2026; conviene contrastar su calidad frente al modelo base oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Variante MLX-8bit: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Variante oQ6e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Variante oQ4e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
