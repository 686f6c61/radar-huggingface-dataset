# dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-oQ4e es una cuantizacion de 4 bits en formato oMLX `oQ4e` (precision mixta mejorada con calibracion por imatrix) del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicado por el usuario dsif2012. El modelo original es una arquitectura hibrida `nemotron_h` que combina Mamba-2, capas de atencion y mezcla de expertos (MoE), con 52 capas y una longitud de contexto de hasta 1.048.576 tokens. Esta orientado a tareas de programacion agentica, uso de terminal, razonamiento y ciberseguridad.

La relevancia de esta variante concreta reside en su reducido huella de memoria: ocupa 17,59 GiB en disco y unos 17,58 GB de RAM activa (pico de 17,77 GB), lo que permite ejecutar un modelo MoE de 30B parametros totales en equipos Apple Silicon de 24 o 32 GB. En un Mac Studio M5 Max (128 GB) se han medido 0,82 s de carga en frio y 140,1 tok/s de decodificacion con `mlx_lm.stream_generate`.

Se trata de una ficha centrada en la variante cuantizada para Apple Silicon; los datos de arquitectura, entrenamiento y capacidades provienen de la model card del repositorio y del modelo base referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MoE + atencion (`nemotron_h`), 52 capas, 6 capas de atencion con 2 cabezas KV |
| Parametros totales | 30B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | A3B, aproximadamente 3B activos (segun nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | oMLX `oQ4e` (4 bits, precision mixta con calibracion imatrix); la familia incluye tambien `oQ8e`, `oQ6e`, MLX-8bit y MLX-4bit |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement 1.1 (`openmdw-1.1`) |
| Formato de pesos | Safetensors en formato oMLX (`omlx`, `mlx`) |
| Tamano en disco | 17,59 GiB |
| RAM activa | 17,58 GB (pico 17,77 GB) |
| Hardware objetivo | Mac de 24 / 32 GB |
| Libreria | `omlx` / `mlx-lm` |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `nemotron_h`, una combinacion hibrida de capas Mamba-2 (modelo de espacio de estados), capas de mezcla de expertos (MoE) y solo 6 capas de atencion con 2 cabezas KV. Esta configuracion reduce drasticamente la huella de la cache KV, lo que explica que se pueda sostener una ventana de contexto de 1M tokens sin un consumo de memoria proporcional al de un transformer denso equivalente. El modelo tiene 52 capas en total y, segun el nombre, 30B parametros totales con aproximadamente 3B activos por token (A3B).

El modelo base ha sido post-entrenado por NVIDIA para flujos de programacion agentica, uso de terminal y ciberseguridad, con soporte de modo de razonamiento (etiquetas think) y tool calling compatible con `qwen3_coder`. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La variante documentada aqui es exclusivamente una cuantizacion: no modifica la arquitectura ni el entrenamiento, solo reduce la precision de los pesos a 4 bits con calibracion imatrix y precision mixta.

## Capacidades

- Generacion de texto conversacional y de proposito general (`text-generation`, `conversational`).
- Razonamiento explicito mediante modo de pensamiento (etiquetas think, activable con `enable_thinking=True`).
- Programacion agentica y generacion de codigo, orientada a tareas de desarrollo.
- Uso de terminal y automatizacion de comandos (terminal use).
- Flujos de ciberseguridad, segun el post-entrenamiento del modelo base.
- Tool calling / function calling compatible con el formato `qwen3_coder`.
- Razonamiento multi-paso y soporte de agentes.
- Contexto largo de hasta 1M tokens, util para repositorios y documentos extensos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un portatil Apple Silicon de 24 o 32 GB gracias a su huella de 17,58 GB de RAM activa, sin depender de la nube.
- Agente de terminal: con tool calling y contexto de 1M tokens, puede encadenar comandos, interpretar salidas y corregir errores en tareas de administracion de sistemas o scripting.
- Analisis de repositorios completos: la ventana de 1.048.576 tokens permite cargar arboles de codigo extensos para tareas de refactorizacion, busqueda de vulnerabilidades o generacion de documentacion.
- Revision de seguridad y ciberseguridad: el post-entrenamiento del modelo base en flujos de ciberseguridad lo hace adecuado para analisis estatico asistido, triaje de alertas y explicacion de hallazgos.
- Razonamiento matematico y aritmetico: el modo think y la verificacion aritmetica reportada (`37 * 43 + 19 = 1610`, PASS) lo hacen util para problemas de logica y calculo paso a paso.
- Automatizacion de pipelines de CI/CD: mediante function calling puede invocarse desde scripts para generar parches, resumir diffs o proponer tests.
- Prototipado offline y entornos con requisitos de privacidad: al ejecutarse en local con `mlx-lm` u oMLX, los datos no salen del equipo, lo que encaja en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento reportados son de inferencia en Mac Studio M5 Max (128 GB):

| Metrica | Valor |
|---|---|
| Carga en frio | 0,82 s |
| Decodificacion (`mlx_lm.stream_generate`) | 140,1 tok/s |
| Prueba aritmetica (`37 * 43 + 19 = 1610`) | PASS |
| Tamano en disco | 17,59 GiB |
| RAM activa | 17,58 GB (pico 17,77 GB) |

Comparativa de rendimiento dentro de la familia (M5 Max, 128 GB):

| Variante | Tamano en disco | RAM activa | Decodificacion | Mac objetivo |
|---|---:|---:|---:|---|
| oQ8e | 31,27 GiB | 31,26 GB | 120,0 tok/s | 48 / 64 / 128 GB |
| oQ6e | 24,43 GiB | 24,42 GB | 128,1 tok/s | 36 / 48 / 64 GB |
| oQ4e (este repo) | 17,59 GiB | 17,58 GB | 140,1 tok/s | 24 / 32 GB |
| MLX-8bit | 31,27 GiB | 31,26 GB | 119,6 tok/s | 48 / 64 / 128 GB |
| MLX-4bit | 16,57 GiB | 16,56 GB | 183,6 tok/s | 24 / 32 GB |

## Requisitos de hardware

- VRAM/RAM estimada: 17,58 GB de RAM activa y pico de 17,77 GB para la variante oQ4e; 16,56 GB para MLX-4bit; 24,42 GB para oQ6e; 31,26 GB para oQ8e y MLX-8bit.
- GPU recomendadas: Apple Silicon (M5 Max verificado); objetivo declarado de 24 / 32 GB de memoria unificada para oQ4e. No se reportan datos para GPU NVIDIA (A100, H100, RTX 4090) porque el formato oMLX/MLX es especifico de Apple Silicon.
- Cabe en GPU de consumo: si, en Mac con 24 o 32 GB de memoria unificada; no se dispone de datos para GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: oMLX (`omlx serve --model-dir ...`) o `mlx-lm` (`mlx_lm.generate --model ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: 0,82 s de carga en frio y 140,1 tok/s de decodificacion en Mac Studio M5 Max; MLX-4bit alcanza 183,6 tok/s en el mismo hardware.
- Muestreo recomendado por el modelo base: `temperature = 1.0`, `top_p = 0.95`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-oQ4e (este) | 30B totales / ~3B activos | 1.048.576 | oMLX oQ4e (4 bits) | OpenMDW 1.1 | Hugging Face (dsif2012) |
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales / ~3B activos | 1.048.576 | Safetensors (upstream) | OpenMDW 1.1 | Hugging Face (nvidia) |
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit | 30B totales / ~3B activos | 1.048.576 | MLX 4 bits estandar (g64) | OpenMDW 1.1 | Hugging Face (dsif2012) |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ8e | 30B totales / ~3B activos | 1.048.576 | oMLX oQ8e (8 bits mixto) | OpenMDW 1.1 | Hugging Face (dsif2012) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de calidad frente a modelos de otras familias del mismo tamano.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo generativo, puede producir contenido plausible pero incorrecto; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Licencia: OpenMDW 1.1; es necesario revisar los terminos completos en https://openmdw.ai/license/1-1/ para uso comercial y redistribucion. Los creditos del modelo base corresponden a NVIDIA.
- Formato especifico: esta variante solo es ejecutable con oMLX o `mlx-lm` en Apple Silicon; no es directamente compatible con ecosistemas CUDA (vLLM, TGI, llama.cpp).
- Cuantizacion: el formato oQ4e introduce perdida de precision respecto al modelo base; no se han publicado evaluaciones de degradacion de calidad.
- Recuento de parametros no verificado: el tamano de 30B y los 3B activos provienen del nombre del modelo, no de un recuento verificado; no deben inferirse pesos o VRAM a partir de ese dato.
- Contexto de 1M tokens: aunque la cache KV es reducida por las 6 capas de atencion y 2 cabezas KV, el uso real de memoria en contextos muy largos no esta cuantificado en la informacion disponible.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; se recomienda validar la reproducibilidad de las mediciones reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion de la familia MLX y oMLX: https://huggingface.co/collections/dsif2012/nemotron-labs-cascade-3-30b-a3b-omlx-oq-and-mlx-6b2612be9e589e882f435354
- Variante oQ8e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Variante oQ6e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Variante MLX-8bit: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
