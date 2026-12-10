# ayaangazali/merc

## Resumen

Merc es un runtime de inferencia para Apple Silicon, no un modelo de pesos nuevos. Lo desarrolla ayaangazali bajo la firma Own Weights y su aportacion consiste en ejecutar el checkpoint stock de Qwen4-35B-A3B (en su conversion 4-bit de mlx-community) manteniendo la caché K/V en el SSD en lugar de en memoria unificada. El resultado es que un Mac de 32 GB puede sostener contextos de hasta 1 millón de tokens con decodificacion greedy token a token identica a `mlx_lm` sobre los mismos pesos.

El modelo subyacente, Qwen4-35B-A3B, es un transformer hibrido de 40 capas: 30 capas Gated DeltaNet con estado de tamano fijo y 10 capas de atencion completa con atencion dispersa propia de Qwen (un indexador puntua bloques de 4 tokens y conserva los 512 mejores, de modo que cada query lee unas 2.052 posiciones sea cual sea la longitud de contexto). Esa estructura es la que hace viable la idea: el historico K/V (unos 20 KB por token, 21,3 GB a 1M) solo necesita ser legible, no residente.

La relevancia es practica: demuestra que con atencion dispersa y paginacion desde disco se puede trabajar con contextos de un millon de tokens en hardware de consumo Apple, a costa de un 18-26% mas de tiempo en el prefill. La licencia Apache 2.0 corresponde a los pesos de Qwen; el codigo de Merc vive en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 30 capas Gated DeltaNet + 10 capas de atencion completa con atencion dispersa (indexador de bloques de 4 tokens, top-512) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 1M tokens (verificado con identidad de tokens hasta 400k; 1M solo con Merc) |
| Tipos de cuantizacion | 4-bit (checkpoint `mlx-community/Qwen4-35B-A3B-4bit-text`, snapshot `a273992c`); el K/V se almacena en bf16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos de Qwen); el runtime Merc es codigo propio en GitHub |
| Formato de pesos | MLX (safetensors convertidos por mlx-community); tablas n-gram (PLE) de 11,5 GB leidas bajo demanda |

## Arquitectura y entrenamiento

Merc no entrena ni convierte pesos: ejecuta el checkpoint publicado de Qwen4-35B-A3B tal cual. La innovacion esta en el motor de inferencia. Cada capa de atencion completa usa la atencion dispersa de Qwen, que limita la lectura a unos 2.052 posiciones por query independientemente del contexto. Merc escribe el historico K/V en un fichero del SSD en bf16 crudo y pagina los bloques seleccionados a un pool de bloques en GPU. Una tabla de slots en GPU mapea bloques a slots del pool, la CPU resuelve los fallos una capa de atencion completa por detras de la GPU y se prefetchean los siguientes candidatos del indexador. Las tablas n-gram (PLE) de 11,5 GB se leen de los ficheros de pesos bajo demanda.

El entrenamiento es el del modelo base Qwen4-35B-A3B (no detallado en la informacion disponible). La garantia de exactitud es empirica: mas de 100 ejecuciones comparadas con `mlx_lm` stock en 32k, 128k y 400k, dos corpus, 4-bit y 8-bit, cachés frias y reanudadas, sin un solo token divergente. Un pool de 0,27 GB que fuerza desalojo constante sigue coincidiendo 64 de 64 tokens en 8k y 32k. La afirmacion se limita a decodificacion greedy sobre los mismos pesos, maquina y version de MLX.

## Capacidades

- Generacion de texto con contexto ultra-largo (hasta 1M tokens) en Apple Silicon.
- Decodificacion greedy token a token identica a `mlx_lm` stock sobre los mismos pesos.
- Chat multi-turno sobre documentos largos (`merc chat document.txt`).
- Verificacion de identidad de tokens contra `mlx_lm` (`merc verify document.txt`).
- Persistencia de la cache K/V en disco, con reanudacion de caches entre sesiones.
- Lectura bajo demanda de tablas n-gram (PLE) desde los ficheros de pesos.
- Capacidades heredadas del modelo base Qwen4-35B-A3B: razonamiento, codigo, matematicas y multilingue (no detalladas en la informacion disponible).
- Sin soporte declarado de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Analisis de documentacion extensa en un portatil: cargar un corpus de cientos de miles de tokens y hacer preguntas multi-turno sin salir del Mac, gracias a la cache K/V en SSD y al contexto de 1M.
- Revision de codigo en repositorios grandes: pasar un arbol de fuentes completo y consultar relaciones entre ficheros, aprovechando que el coste de atencion por query no crece con el contexto.
- Investigacion sobre corpus literarios (Project Gutenberg): procesar obras completas o colecciones y comparar pasajes, con la ventaja de que el corpus es reconstruible byte a byte.
- Auditoria de contratos y expedientes: mantener un expediente largo residente en disco y consultarlo de forma iterativa, con la cache reanudable entre sesiones.
- Desarrollo de agentes locales con memoria larga: usar Merc como backend de un agente que acumula historial de cientos de miles de tokens sin agotar la memoria unificada.
- Verificacion de reproducibilidad en pipelines de evaluacion: `merc verify` permite comprobar que la salida coincide con `mlx_lm` stock, util para validar cambios en el runtime.
- Prototipado en hardware de consumo: un Mac de 32 GB puede ejecutar a 28,8 tok/s con 1M de contexto, lo que habilita demos y pruebas que antes requerian estaciones con GPU de datacenter.

## Benchmarks y rendimiento

Mac Studio (M3 Ultra, 103 GB / 96 GiB), modelo 4-bit, corpus Project Gutenberg, mediana de 3 ejecuciones, greedy, memoria como pico de por vida del proceso en GB decimales.

| Contexto | mlx_lm stock | Stock, PLE en disco | Merc V1 | Memoria stock / PLE / Merc | Mismos tokens |
|---|---|---|---|---|---|
| 32k | 54,7 tok/s | 51,9 tok/s | 49,6 tok/s | 37,0 / 25,5 / 25,1 GB | si, 9 de 9 |
| 128k | 51,9 tok/s | 49,9 tok/s | 50,7 tok/s | 40,6 / 29,2 / 25,4 GB | si, 9 de 9 |
| 400k | 44,6 tok/s | 43,3 tok/s | 49,4 tok/s | 49,8 / 38,3 / 30,5 GB | si, 9 de 9 |

Presupuesto de memoria de un Mac de 32 GB (limite MLX de 25,8 GB / 24 GiB, pool de 2,7 GB, n=1):

| Contexto | Stock, PLE en disco | Merc | Huella Merc | Mismos tokens |
|---|---|---|---|---|
| 128k | 49,6 tok/s | 53,1 tok/s | 25,6 GB | si |
| 400k | 10,1 tok/s | 34,7 tok/s (3,4x) | 26,2 GB | si |
| 1M | no ejecutado | 28,8 tok/s | 27,6 GB | solo Merc |

Coste del prefill: 18-26% mas lento que stock por la escritura del K/V en SSD; 1M tokens tardan unos 29 minutos hasta el primer token. Hasta 128k, la decodificacion va al 90-102% de stock.

## Requisitos de hardware

- Apple Silicon Mac, macOS 14 o superior, 32 GB de memoria o mas.
- Disco: unos 31 GB para el modelo mas unos 20 KB por token de contexto para el fichero K/V (21,3 GB a 1M).
- VRAM/memoria unificada: huella de 25,1 GB a 32k, 25,4 GB a 128k y 30,5 GB a 400k en M3 Ultra; 25,6-27,6 GB con el limite de 25,8 GB de un Mac de 32 GB.
- No cabe en GPUs consumer tipo RTX 4090: el runtime es exclusivo de MLX y Apple Silicon.
- Despliegue: instalador via `install.sh` y CLI `merc` (chat, verify); no hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 49,6 tok/s a 32k, 50,7 tok/s a 128k y 49,4 tok/s a 400k en M3 Ultra; 28,8 tok/s a 1M bajo presupuesto de 32 GB.
- Una sola peticion a la vez; medido en un unico Mac Studio, no probado en un Mac de 32 GB real (swap no testeado).

## Comparativa con modelos similares

| Modelo / runtime | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Merc (sobre Qwen4-35B-A3B 4-bit) | 35B totales, ~3B activos | hasta 1M | 49,4 tok/s a 400k; identico a stock en tokens | Apache 2.0 (pesos) | GitHub + Hugging Face, Apple Silicon |
| mlx_lm stock con Qwen4-35B-A3B 4-bit | 35B totales, ~3B activos | limitado por memoria | 44,6 tok/s a 400k, 49,8 GB de pico | Apache 2.0 | mlx-community |
| mlx_lm con PLE en disco | 35B totales, ~3B activos | limitado por memoria | 10,1 tok/s a 400k bajo 25,8 GB | Apache 2.0 | mlx-community |

No se dispone de datos de otros runtimes de contexto largo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo Apple Silicon y macOS 14+; no hay soporte para CUDA, ROCm ni CPU x86.
- Una unica peticion concurrente; no apto para servir a multiples usuarios.
- El prefill es un 18-26% mas lento que stock; 1M tokens requieren unos 29 minutos hasta el primer token.
- La identidad de tokens solo esta garantizada con decodificacion greedy, mismos pesos, maquina y version de MLX; no se ha verificado 1M contra stock.
- No probado en un Mac de 32 GB real: las cifras bajo limite de 25,8 GB usan el limite soft de MLX, no swap real.
- El disco es parte del camino critico: un SSD lento degrada el rendimiento y el desalojo constante del pool penaliza la latencia.
- Sesgos y riesgo de alucinacion heredados del modelo base Qwen4-35B-A3B; no documentados en la informacion disponible.
- Idiomas soportados no declarados; la model card no detalla capacidades multilingues.
- El repositorio de Hugging Face pesa 0,0 GB y no contiene pesos propios: Merc depende del checkpoint externo de mlx-community.
- La licencia Apache 2.0 cubre los pesos de Qwen; el codigo del runtime tiene su propia licencia en GitHub, no detallada.

## Enlaces

- Hugging Face: https://huggingface.co/ayaangazali/merc
- Codigo e instalacion: https://github.com/ayaangazali/merc
- Informe tecnico: https://github.com/ayaangazali/merc/blob/main/docs/TECHNICAL_REPORT.md
- Pesos base (mlx-community): https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Own Weights: https://ownweights.com
- Video de lanzamiento: https://huggingface.co/ayaangazali/merc/resolve/main/merc_launch.mp4
- Paper MSA2: arXiv 2612.07395
- Paper MFlashKV: arXiv 2612.09588
- Paper LLM in a Flash (Alizadeh et al., Apple): arXiv 2312.11514
