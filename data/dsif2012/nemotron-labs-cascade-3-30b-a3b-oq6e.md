# dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-oQ6e es una cuantizacion de 6 bits en precision mixta (formato oMLX `oQ6e`, calibrada con imatrix) del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicado por el usuario dsif2012. El modelo original de NVIDIA es una arquitectura hibrida Mamba-2 + MoE + Attention (`nemotron_h`) de 30.000 millones de parametros totales con 3.000 millones activos, disenada para tareas de programacion agentica, uso de terminal y flujos de ciberseguridad, con un contexto de hasta 1.048.576 tokens.

La relevancia de esta variante concreta es practica: reduce el peso en disco a 24,43 GiB y el uso activo de RAM a 24,42 GB, lo que permite ejecutar un modelo de 30B-A3B en Macs de 36, 48 o 64 GB de memoria unificada con velocidades de decodificacion de 128,1 tok/s medidas en un Mac Studio M5 Max de 128 GB. La arquitectura hibrida con solo 6 capas de atencion y 2 cabezas KV mantiene una huella de cache KV muy reducida, lo que hace viable el contexto de 1M tokens en hardware de consumo.

Esta ficha cubre la variante cuantizada `oQ6e`; los datos de arquitectura y entrenamiento provienen del modelo base de NVIDIA referenciado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MoE + Attention (`nemotron_h`), 52 capas, 6 capas de atencion con 2 cabezas KV |
| Parametros totales | 30B (denominacion 30B-A3B del modelo base) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | oMLX `oQ6e` (6 bits, precision mixta calibrada con imatrix); la familia incluye tambien oQ8e, oQ4e, MLX-8bit y MLX-4bit |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors (libreria `omlx` / `mlx`) |
| Tamano en disco | 24,43 GiB |
| RAM activa | 24,42 GB (pico 24,60 GB) |
| Hardware objetivo | Mac de 36 / 48 / 64 GB (Apple Silicon) |
| Libreria de inferencia | `omlx` / `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base emplea `nemotron_h`, una arquitectura hibrida que combina capas Mamba-2 (state space model) con capas de mezcla de expertos (MoE) y un numero reducido de capas de atencion: 52 capas en total, de las cuales solo 6 son de atencion con 2 cabezas KV. De los 30.000 millones de parametros totales, solo 3.000 millones se activan por token gracias al enrutamiento MoE, lo que reduce el coste computacional de la inferencia. La combinacion de Mamba-2 con atencion escasa permite manejar un contexto de 1.048.576 tokens con una cache KV muy pequena, algo especialmente relevante en memoria unificada de Apple Silicon.

Segun la model card, el modelo base fue post-entrenado para programacion agentica, uso de terminal y flujos de ciberseguridad. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta variante `oQ6e` es una cuantizacion post-entrenamiento con calibracion imatrix en precision mixta de 6 bits, sin cambios en la arquitectura.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activable mediante etiquetas think (`enable_thinking=True`).
- Programacion agentica y uso de terminal, segun el post-entrenamiento del modelo base.
- Soporte de tool calling con el formato `qwen3_coder`.
- Razonamiento multi-paso y flujos de agente.
- Contexto muy largo de hasta 1.048.576 tokens, viable por la baja huella de cache KV (6 capas de atencion, 2 cabezas KV).
- Flujos de ciberseguridad (capacidad declarada en el post-entrenamiento del modelo base).
- Capacidades multilingues: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Programacion agentica en local sobre Mac: el modelo puede ejecutar tareas de edicion de codigo y uso de terminal en un Mac de 48 o 64 GB gracias a su huella de 24,42 GB de RAM activa y al soporte de tool calling `qwen3_coder`.
- Analisis de repositorios completos: con 1.048.576 tokens de contexto y una cache KV reducida, es adecuado para revisar codebases extensos o documentacion tecnica larga en una sola pasada.
- Asistente de terminal y automatizacion de shell: el post-entrenamiento en uso de terminal permite generar y depurar comandos, scripts y pipelines de CI/CD.
- Revision de seguridad y triaje de vulnerabilidades: el modelo base fue post-entrenado para flujos de ciberseguridad, por lo que puede apoyar analisis de codigo y clasificacion de hallazgos.
- Razonamiento con modo think en tareas de matematicas y logica: la model card verifica una comprobacion aritmetica (`37 * 43 + 19 = 1610`) con resultado PASS.
- Despliegue en portatiles Apple Silicon sin GPU dedicada: con 128,1 tok/s de decodificacion en M5 Max y carga en frio de 1,36 s, es viable como asistente interactivo local en Macs de 36 GB o superiores.
- Prototipado de agentes multi-paso: el soporte de tool calling y razonamiento permite construir agentes que encadenan llamadas a herramientas con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de inferencia en un Mac Studio M5 Max de 128 GB:

| Metrica | Valor |
|---|---|
| Carga en frio | 1,36 s |
| Velocidad de decodificacion (`mlx_lm.stream_generate`) | 128,1 tok/s |
| Comprobacion aritmetica (`37 * 43 + 19 = 1610`) | PASS |
| Tamano en disco | 24,43 GiB |
| RAM activa / pico | 24,42 GB / 24,60 GB |

Comparativa interna de la familia de cuantizaciones (medida en M5 Max):

| Variante | Tamano en disco | RAM activa | Decodificacion | Mac objetivo |
|---|---:|---:|---:|---|
| oQ8e | 31,27 GiB | 31,26 GB | 120,0 tok/s | 48 / 64 / 128 GB |
| oQ6e | 24,43 GiB | 24,42 GB | 128,1 tok/s | 36 / 48 / 64 GB |
| oQ4e | 17,59 GiB | 17,58 GB | 140,1 tok/s | 24 / 32 GB |
| MLX-8bit | 31,27 GiB | 31,26 GB | 119,6 tok/s | 48 / 64 / 128 GB |
| MLX-4bit | 16,57 GiB | 16,56 GB | 183,6 tok/s | 24 / 32 GB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 24,42 GB de RAM activa (pico 24,60 GB) para la variante `oQ6e`.
- GPU recomendadas: Apple Silicon con memoria unificada; verificado en Mac Studio M5 Max de 128 GB. Hardware objetivo declarado: Mac de 36, 48 o 64 GB.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 36 GB o superiores. No se proporcionan datos para GPUs NVIDIA o AMD.
- Opciones de despliegue: `omlx serve` (recomendado) o `mlx-lm` (`mlx_lm.generate`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 128,1 tok/s de decodificacion y 1,36 s de carga en frio en Mac Studio M5 Max de 128 GB.
- Parametros de muestreo recomendados: `temperature = 1.0`, `top_p = 0.95`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La unica comparativa disponible es interna a la familia de cuantizaciones del mismo modelo base:

| Variante | Formato | Tamano en disco | RAM activa | Decodificacion (M5 Max) | Licencia |
|---|---|---:|---:|---:|---|
| oQ8e | oMLX oQ8e (imatrix) | 31,27 GiB | 31,26 GB | 120,0 tok/s | openmdw-1.1 |
| oQ6e | oMLX oQ6e (imatrix) | 24,43 GiB | 24,42 GB | 128,1 tok/s | openmdw-1.1 |
| oQ4e | oMLX oQ4e (imatrix) | 17,59 GiB | 17,58 GB | 140,1 tok/s | openmdw-1.1 |
| MLX-8bit | MLX 8-bit (g64) | 31,27 GiB | 31,26 GB | 119,6 tok/s | openmdw-1.1 |
| MLX-4bit | MLX 4-bit (g64) | 16,57 GiB | 16,56 GB | 183,6 tok/s | openmdw-1.1 |

## Limitaciones y advertencias

- Es una cuantizacion de 6 bits: puede haber perdida de precision frente al modelo base en tareas sensibles, aunque la model card reporta una comprobacion aritmetica superada.
- No se proporcionan datos de benchmarks estandar, por lo que el rendimiento en tareas reales frente al modelo base o a alternativas no esta verificado en la informacion disponible.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue.
- Riesgo de aluhacinacion no evaluado en la informacion proporcionada.
- Sesgos conocidos no documentados en la informacion proporcionada.
- Licencia OpenMDW 1.1: es necesario revisar sus terminos para uso comercial y redistribucion antes de desplegar en produccion.
- El formato `oQ6e` y la libreria `omlx` estan orientados a Apple Silicon (MLX); no se indica compatibilidad con ecosistemas CUDA ni con servidores de inferencia habituales como vLLM o TGI.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- El recuento de parametros no esta verificado por la plataforma; los datos de tamano y arquitectura provienen de la model card y del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion de la familia oMLX/oQ y MLX: https://huggingface.co/collections/dsif2012/nemotron-labs-cascade-3-30b-a3b-omlx-oq-and-mlx-6b2612be9e589e882f435354
- Variante oQ8e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Variante oQ4e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Variante MLX-8bit: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
