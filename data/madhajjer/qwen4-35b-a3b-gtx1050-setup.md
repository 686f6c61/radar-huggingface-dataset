# madhajjer/Qwen4-35B-A3B-GTX1050-setup

## Resumen

Qwen4-35B-A3B-GTX1050-setup es un repositorio de receta tecnica, no un modelo con pesos alojados, publicado por el usuario madhajjer. Su objetivo es documentar y automatizar la ejecucion del modelo Qwen4-35B-A3B (una arquitectura Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos) en hardware muy limitado: una GPU GTX 1050 Mobile con 4 GiB de VRAM y 14 GiB de RAM de sistema. El repositorio parte del modelo base ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, una cuantizacion IQ3_XXS calibrada con GSQ-RCO que, segun el autor, recupera aproximadamente el 100,2 % de la calidad del modelo en BF16.

La contribucion principal es una requantizacion de un unico tensor: `token_embd.weight` pasa de BF16 a Q4_1, reduciendo su tamano de 970 MiB a 303 MiB y ahorrando unos 700 MB de RAM. El resto de los 910 tensores calibrados se copian byte a byte sin alteracion. Este ahorro permite mantener mas expertos enrutados en la cache de paginas del sistema operativo, lo que se traduce en un rendimiento util en una maquina con solo 14 GiB de RAM.

El repositorio incluye scripts de compilacion de llama.cpp para arquitectura Pascal (sm_61), un parche de decodificacion, instrucciones de descarga de los dos shards del modelo base y comandos de ejecucion con llama-server. Es relevante para desarrolladores que quieran evaluar modelos MoE de gran tamano en hardware consumer antiguo o en entornos con VRAM muy restringida, aunque requiere compilar llama.cpp desde el codigo fuente con soporte para Qwen4 y cache MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejecucion documentada; el modelo base soporta mas (perfil de 80K mencionado en resultados) |
| Tipos de cuantizacion | IQ3_XXS (base, calibrada GSQ-RCO) con `token_embd` requantizado a Q4_1; shard de tabla n-gram en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos shards |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: redistribuye una receta de cuantizacion y ejecucion sobre el modelo base ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF. La arquitectura subyacente es un transformer Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B del nombre. El modelo base emplea calibracion GSQ-RCO sobre una cuantizacion IQ3_XXS, que segun el autor del repositorio recupera aproximadamente el 100,2 % de la calidad del modelo en BF16.

La innovacion tecnica del repositorio es la requantizacion selectiva de un solo tensor: `token_embd.weight` se convierte de BF16 a Q4_1 mediante `llama-quantize` con un archivo `tensor_types.txt` que fija todos los demas tensores a su tipo existente. Se usa una imatrix dummy unicamente para satisfacer la comprobacion de llama-quantize para tipos IQ. Ademas, el repositorio incluye un parche de decodificacion para Pascal (sm_61) y depende de soporte upstream de llama.cpp para Qwen4 (`qwen4exp`) y cache MoE (PRs #33626, #33698, #33966). El shard 2 es una tabla n-gram por capa en Q8_0 de 21,8 GB, que debe nombrarse de forma coherente con el shard 1 para que llama.cpp la cargue correctamente.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B es un modelo de lenguaje de gran escala con modo de pensamiento (thinking) segun los resultados de AIME25 reportados (28/30 con thinking sin limite de tokens).
- Codigo: el repositorio reporta 37/43 en un conjunto de evaluacion privado de programacion en Go (Holdout-43), lo que indica capacidad de generacion de codigo.
- Matematicas: resultados de AIME25 (28/30) sugieren capacidad de razonamiento matematico competitivo.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentado en la informacion disponible.
- Capacidades especiales: modo de pensamiento (thinking) con etiquetas think, segun la referencia a "uncapped thinking" en los resultados; soporte de tabla n-gram por capa para decodificacion especulativa (aunque el autor indica que la decodificacion especulativa fue mas lenta en este hardware).

## Casos de uso

- Evaluacion de modelos MoE de gran tamano en hardware consumer antiguo: la receta permite ejecutar un modelo de 35B totales y 3B activos en una GTX 1050 Mobile de 4 GiB, lo que sirve para pruebas de concepto y validacion de calidad sin acceso a GPUs de datacenter.
- Desarrollo y depuracion de pipelines llama.cpp en arquitecturas Pascal: el repositorio incluye un parche de decodificacion y scripts de compilacion para sm_61, util para equipos que mantienen hardware antiguo en produccion o laboratorio.
- Generacion de codigo asistida en entornos con recursos limitados: con 37/43 en un conjunto de codigo Go, el modelo puede usarse para autocompletado y generacion de funciones en estaciones de trabajo con poca VRAM.
- Razonamiento matematico y resolucion de problemas: los resultados de AIME25 (28/30) permiten usar el modelo para tareas de razonamiento paso a paso con modo thinking, aunque con latencia de generacion de 7-14 t/s.
- Experimentacion con cuantizacion selectiva: la tecnica de requantizar solo `token_embd` a Q4_1 es replicable en otros modelos GGUF para reducir el uso de RAM en sistemas con memoria limitada.
- Servicio local de chat con contexto largo: la configuracion documentada usa 32K tokens de contexto con KV cache en q8_0, adecuada para conversaciones multi-turno o analisis de documentos extensos en una maquina de 14 GiB de RAM.
- Benchmarking de cache MoE en llama.cpp: los parametros `--moe-cache-mib` y `--moe-cache-cpu-share` permiten estudiar el equilibrio entre VRAM y RAM en modelos MoE, util para investigadores que optimizan despliegues.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Procesamiento de prompt (2,1K tokens) | 127,5 t/s |
| Generacion (tg128), contexto 32K | 11,5-12,9 t/s |
| Generacion a profundidad 4K / 12K / 20K / 36K | 14,1 / 11,7 / 9,9 / 7,3 t/s |
| VRAM maxima | 3.779 MiB |
| AIME25 | 28/30 (thinking sin limite; una truncacion a 32K recuperada a 80K) |
| Holdout-43 (codigo Go privado) | 37/43 |
| Recuperacion de calidad IQ3_XXS vs BF16 (segun repo base) | ~100,2 % |

Hardware de referencia: GTX 1050 Mobile 4 GiB, i7-7700HQ, 14 GiB de RAM, llama.cpp CUDA sm_61 upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: 3.779 MiB maximos en la configuracion documentada (GTX 1050 Mobile 4 GiB), con `--moe-cache-mib 1088` y `--moe-cache-cpu-share 0.0`.
- RAM de sistema: 14 GiB en la maquina de referencia; el autor indica que la requantizacion ahorra unos 700 MB y mantiene mas expertos en la cache de paginas.
- GPU recomendadas: GTX 1050 Mobile 4 GiB como minimo documentado; cualquier GPU con al menos 4 GiB de VRAM y soporte CUDA sm_61 o superior. No se documentan resultados en A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en GTX 1050 Mobile 4 GiB con los ajustes descritos; requiere compilar llama.cpp con soporte Qwen4 y cache MoE.
- Opciones de despliegue: llama.cpp (llama-server) con CUDA sm_61; se requieren los PRs #33626, #33698 y #33966 para soporte Qwen4 y cache MoE. No se documenta vLLM, Ollama ni TGI.
- Latencia y throughput: 127,5 t/s en procesamiento de prompt de 2,1K tokens; 11,5-12,9 t/s en generacion a 32K de contexto; degradacion a 7,3 t/s a 36K de profundidad. La decodificacion especulativa (MTP o drafters) resulto mas lenta en este hardware.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (via esta receta) | 35B / 3B | 32K documentado, 80K perfil | Apache-2.0 | GGUF en repo base ISTA-DASLab | Requiere compilar llama.cpp con soporte Qwen4 y cache MoE |
| Modelos MoE de ~30-40B en GGUF (generico) | ~30-40B / variable | variable | variable | llama.cpp | No disponible comparativa directa en la informacion proporcionada |
| Modelos densos de ~7-13B en GGUF | 7-13B | variable | variable | llama.cpp, Ollama | Menor calidad esperada en razonamiento, pero menor complejidad de despliegue |

No se dispone de datos de benchmarks comparativos directos con otros modelos en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El repositorio no aloja pesos: solo contiene scripts, parches e instrucciones. Es necesario descargar los dos shards del modelo base (15,5 GB + 21,8 GB) y ejecutar la requantizacion localmente.
- Requiere compilar llama.cpp desde el codigo fuente con soporte para Qwen4 (`qwen4exp`) y cache MoE (PRs #33626, #33698, #33966), lo que anade complejidad y riesgo de incompatibilidad con versiones futuras.
- El shard 2 debe nombrarse exactamente `<stem-shard-1>-00002-of-00002.gguf`; cualquier otro nombre provoca el error `failed to load GGUF split`.
- La decodificacion especulativa (MTP o drafters) resulto mas lenta en la GTX 1050, por lo que no se recomienda en este hardware.
- El rendimiento es bajo en terminos absolutos: 7,3-14,1 t/s en generacion segun profundidad de contexto, lo que limita su uso interactivo en produccion.
- La calidad en BF16 no se recupera al 100 %: la cuantizacion IQ3_XXS reporta ~100,2 % de recuperacion segun el repo base, pero la requantizacion adicional de `token_embd` a Q4_1 puede introducir degradacion no medida en la informacion disponible.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos descargados pueden tener terminos adicionales no detallados en la informacion disponible.
- Los resultados de AIME25 y Holdout-43 son mediciones del autor en hardware concreto y no deben generalizarse sin replicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/madhajjer/Qwen4-35B-A3B-GTX1050-setup
- Modelo base en Hugging Face: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio GitHub con receta, scripts y parche Pascal: https://github.com/madhajjer/qwen4-gtx1050-setup
- PR de llama.cpp #33626: no disponible como enlace directo en la informacion proporcionada
- PR de llama.cpp #33698: no disponible como enlace directo en la informacion proporcionada
- PR de llama.cpp #33966: no disponible como enlace directo en la informacion proporcionada
