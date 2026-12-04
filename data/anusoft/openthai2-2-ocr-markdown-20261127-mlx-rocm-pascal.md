# anusoft/OpenThai2.2-OCR-Markdown-20261127-mlx-rocm-pascal

## Resumen

OpenThai2.2-OCR-Markdown-20261127-mlx-rocm-pascal es un port comunitario del modelo de OCR y parseo de documentos OpenThai 2.2.2, desarrollado originalmente por iApp, adaptado por el usuario anusoft para ejecutarse en hardware de gama no empresarial: Apple Silicon (M2), GPU integradas AMD Radeon 890M y la veterana GTX 1080 Ti (arquitectura Pascal). El modelo toma imágenes de documentos en tailandés e inglés y produce Markdown estructurado con tablas HTML y fórmulas LaTeX, lo que lo hace util para digitalizacion de documentos y pipelines de extraccion de contenido.

La relevancia de este port reside en que hace accesible un modelo de vision-lenguaje para OCR en hardware de consumo y en GPUs integradas, mediante conversiones cuantizadas (6 bits en MLX, BF16 en ROCm, int8 en el decode de Pascal) y optimizaciones especificas por backend. El repositorio incluye checkpoints separados para cada perfil de hardware, con mediciones de latencia y memoria pico por pagina.

El modelo base es un modelo de imagen-a-texto con licencia openmdw-1.1, orientado a idiomas thai e ingles. El tamaño del repositorio es de 3,6 GB y la libreria declarada es MLX, aunque el port incluye rutas de ejecucion para ROCm y CUDA ademas de MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo imagen-a-texto (vision-lenguaje) para OCR y parseo de documentos; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX, decoder), BF16 (ROCm), int8 decode con FP16 KV y FP32 prefill (Pascal) |
| Idiomas soportados | thai (th), ingles (en) |
| Licencia | openmdw-1.1 (declarada como "other" en los tags) |
| Formato de pesos | safetensors (checkpoint original) y MLX safetensors (conversion 6 bits) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de parametros, tipo de vision encoder, mecanismo de atencion ni composicion del dataset de entrenamiento). Lo que si se documenta es el proceso de port: el checkpoint original se ejecuta en Radeon y GTX 1080 Ti, mientras que para Apple M2 se ofrece una conversion MLX de 6 bits con decoder cuantizado y vision en FP16, usando prefill de pagina completa.

Las optimizaciones tecnicas del port incluyen flash attention agrupada en BF16 con AOTriton para Radeon (gfx1150), KV cache con buffer, y para Pascal un perfil "balanced" con prefill en FP32, decode en int8 y KV en FP16. El launcher de GTX compila extensiones CUDA en la primera ejecucion. Se ofrecen modos alternativos: `--engine mixed` para acercarse al comportamiento del modelo original y `--engine accurate` para decode en FP32. No se dispone de informacion sobre RLHF, DPO ni el volumen de tokens de entrenamiento.

## Capacidades

- OCR de imagenes de documentos en tailandes e ingles.
- Salida en Markdown estructurado, incluyendo tablas en HTML y formulas en LaTeX.
- Parseo de estructura de documento: el perfil MLX devuelve JSONL con bloques de Markdown y bloques de layout.
- Procesamiento de recortes (crops), paginas completas y tablas, segun el conjunto de evaluacion descrito (48 crops, 20 paginas completas y 20 tablas).
- Ejecucion en hardware de consumo: Apple M2, Radeon 890M integrada y GTX 1080 Ti.
- Soporte de tres backends de ejecucion: MLX, ROCm y CUDA (Pascal).
- No se documenta soporte de tool calling, agentes, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos administrativos tailandeses: el modelo convierte imagenes de formularios y documentos escaneados en Markdown con tablas HTML, adecuado para organismos que trabajan con documentacion en thai e ingles.
- Extraccion de tablas financieras: la evaluacion incluye 20 tablas y reporta similitud local de tabla, lo que indica uso previsto en conversion de tablas a HTML preservando estructura.
- Conversion de articulos cientificos con formulas: la salida en LaTeX permite recuperar ecuaciones de documentos tecnicos escaneados para su reutilizacion en publicaciones o bases de conocimiento.
- Procesamiento en portatiles Apple Silicon: el perfil MLX 6 bits procesa una pagina completa en 6,930 s con 1,780 GiB de asignacion MLX, viable para digitalizacion local sin GPU dedicada.
- Despliegue en equipos con GPU integrada AMD: el perfil ROCm para Radeon 890M procesa una pagina en 16,422 s con 1,606 GiB asignados por PyTorch, util en estaciones de trabajo sin GPU discreta.
- Reciclaje de hardware antiguo: el perfil Pascal para GTX 1080 Ti procesa una pagina en 3,392 s con un pico de 4.982 MiB, lo que permite montar un servidor de OCR economico con GPUs de segunda mano.
- Pipelines de ingesta documental: la salida JSONL con bloques de layout en el perfil MLX facilita la integracion en sistemas de gestion documental que necesiten separar contenido de estructura.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y memoria del port, no benchmarks academicos (MMLU, HumanEval, GSM8K, etc.).

| Hardware | Perfil | Mediana por pagina completa | Memoria pico | Muestra |
|---|---|---:|---:|---|
| Apple M2 | mlx, decoder 6 bits, vision FP16, prefill completo | 6,930 s | 1,780 GiB (asignacion MLX) | 88 items (48 crops, 20 paginas, 20 tablas) |
| Radeon 890M (gfx1150) | rocm, BF16 flash agrupado, KV con buffer | 16,422 s | 1,606 GiB (asignado por PyTorch) | 88 items (misma holdout que M2) |
| GTX 1080 Ti | pascal, balanced, prefill FP32, decode int8, KV FP16 | 3,392 s | 4.982 MiB (pico del proceso via NVML) | 30 paginas (muestra distinta) |

La model card indica que la comparacion de calidad se hace contra la linea base de cada perfil y que se miden CER (tasa de error de caracteres) y similitud local de tabla (0-100), pero los valores numericos de calidad no estan incluidos en la informacion proporcionada. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Apple M2: macOS 14 o superior, Python arm64 nativo, MLX; memoria unificada con asignacion MLX pico de 1,780 GiB. El port fue probado en macOS 27.2.1.
- Radeon 890M: Linux x86-64 con ROCm y GPU gfx1150 visible; PyTorch 2.11.0+rocm7.13.0 y torchvision 0.26.0+rocm7.13.0 desde el indice de AMD; asignacion pico de 1,606 GiB.
- GTX 1080 Ti: Linux x86-64, driver NVIDIA compatible (probado con 580.173.02), CUDA 12.6 con nvcc y compilador C++; PyTorch 2.13.0+cu126 y torchvision 0.28.0+cu126; pico de 4.982 MiB del proceso OCR.
- VRAM estimada: los picos medidos (1,6-1,8 GiB en M2 y Radeon; ~4,9 GiB en GTX 1080 Ti) indican que el modelo cabe holgadamente en GPUs de consumo con 8 GB o mas.
- Opciones de despliegue: scripts `run.sh` con perfiles `mlx`, `rocm`, `pascal`, `rocm-math`, y modificadores `--engine mixed` y `--engine accurate`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Descarga selectiva: es posible clonar con `GIT_LFS_SKIP_SMUDGE=1` y descargar solo `models/original/model.safetensors` (GTX/Radeon) o `models/mlx/openthai22-q6/model.safetensors` (M2) mediante `git lfs pull --include`.
- Throughput estimado: aproximadamente 0,29 paginas/s en GTX 1080 Ti, 0,14 paginas/s en M2 y 0,06 paginas/s en Radeon 890M, calculado a partir de las medianas publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparacion cuantitativa rigurosa con alternativas de OCR (por ejemplo, modelos especializados en parseo de documentos). La informacion proporcionada no incluye resultados de modelos comparables.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| OpenThai2.2-OCR-Markdown (este port) | no disponible | no disponible | th, en | openmdw-1.1 | Port multi-backend con mediciones de latencia y memoria |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Cobertura linguistica limitada a tailandes e ingles; no se garantiza calidad en otros idiomas.
- El modelo es un port comunitario: el autor del port no es el desarrollador original, y las conversiones cuantizadas pueden degradar la calidad respecto al checkpoint original. El modo `--engine mixed` se ofrece precisamente para acercarse al comportamiento original.
- Las mediciones de M2 y Radeon usan la misma holdout de 88 items, pero GTX usa una muestra distinta de 30 paginas; las cifras de latencia y memoria no son directamente comparables entre los tres perfiles.
- Riesgo de alucinacion inherente a los modelos de imagen-a-texto: pueden generarse celdas de tabla o formulas plausibles pero incorrectas en documentos de baja calidad o con tipografias complejas.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; los tags de Hugging Face la marcan como "other", por lo que conviene consultar el texto completo en el enlace oficial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Los requisitos de software son estrictos: versiones concretas de PyTorch, ROCm y CUDA, y compilacion de extensiones en el primer arranque para Pascal.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla de las metricas CER y similitud de tabla mencionadas sin valores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anusoft/OpenThai2.2-OCR-Markdown-20261127-mlx-rocm-pascal
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Guia de instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
- Indice de paquetes ROCm de AMD: https://repo.amd.com/rocm/whl/gfx1150/
- Indice de PyTorch CUDA 12.6: https://download.pytorch.org/whl/cu126
