# Mbelli1/DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw-3x80GB

## Resumen

DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw-3x80GB es un paquete de cuantizacion de pesos (delta pack) publicado por el usuario Mbelli1 para servir el modelo base DeepSeek-V4.1-Flash-1017 en configuraciones de tres GPU de 80 GB (concretamente NVIDIA CMP 170HX desbloqueadas) mediante tensor parallelism de grado 3 (TP3). No es un modelo entrenado desde cero, sino un conjunto de 33 shards de expertos enrutados (routed experts) cuantizados con el formato propietario FITQ 1.0 `SyAv`, que se combinan en tiempo de carga con los pesos originales FP8, MXFP4 y BF16 del modelo base para reconstruir un checkpoint hibrido.

El objetivo es reducir el peso de los expertos enrutados de un modelo MoE de gran tamano hasta unos 3,0 bits por peso (bpw) manteniendo la fidelidad respecto al modelo original. Segun la model card, el pack ocupa exactamente los mismos bytes que una version anterior (A4NX), pero reduce la divergencia KL frente a la API de texto en un 13,9 % y recorta el exceso de NLL respecto al MXFP4 original en un 18,2 %. Esto lo hace relevante para quienes necesitan desplegar un MoE grande con vision en hardware de gama profesional limitado a 240 GB de VRAM agregada.

El repositorio tiene 153,5 GB y solo contiene los shards cuantizados, no los pesos densos ni la torre de vision, que deben descargarse por separado desde el modelo base y ensamblarse con las herramientas del repositorio de GitHub del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion MLA, torre de vision y drafter MTP/DSpark (modelo base); shards de expertos enrutados cuantizados FITQ 1.0 `SyAv` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona 1.344.302 tokens KV preservados en el perfil de servicio, no la ventana de contexto del modelo) |
| Tipos de cuantizacion | FITQ 1.0 `SyAv` a 3,0 bpw uniforme (`t3`) y 2,5/3,0 bpw mixto (`t2p5dt3`); promedio ~2,99 bpw en los 40 expertos enrutados; pesos densos FP8 (UE8M0 32x32); 7 capas nativas MXFP4; torre de vision BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shards FITQ), mas pesos FP8, MXFP4 y BF16 del modelo base |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer de mezcla de expertos (MoE) con atencion MLA, un indice (indexer) para seleccion de expertos, capas compartidas (shared experts), torre de vision BF16 con aligner, un drafter MTP/DSpark para decodificacion especulativa y tablas Engram transmitidas desde NVMe. Este repositorio no entrena nada: solo re-cuantiza los pesos de los expertos enrutados a partir de los pesos MXFP4 originales (E2M1 + E8M0), sin pasar por una re-cuantizacion intermedia desde `mul1` ni desde A4NX.

El proceso de codificacion usa Morrowmake/fitq (commit `ab9047b`, FITQ 1.0 `SyAv`) como conversor base, con optimizaciones anadidas por el autor: calculo de Fisher `H_out` bidireccional sobre 128 filas de un corpus de calibracion de 6 dominios (codigo, prosa/libros, wiki/tecnica, matematicas/razonamiento, multilingue, web) y un `H_in` de mezcla enrutada de 524.288 tokens por capa. Se aplican rotaciones RHT, empaquetado de signos `svh = copysign(fp16(s_row), out_signs)` sin coste de VRAM y kernels INT8 de Tensor Core `sm_80` (Codebook 5, claves 262 y 357). Las optimizaciones de rendimiento incluyen dequantizacion LUT en GPU (13x menos RAM de host), eliminacion de spills de registros en `pmfast32.cu` y Cholesky exacto, con aceleraciones de 1,44x en CMP 170HX y 1,87x en Tesla V100, todas verificadas como bit-exactas.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno (heredadas del modelo base).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de vision BF16 del modelo base.
- Codigo y matematicas: el modelo base esta orientado a tareas de codigo y razonamiento, segun el corpus de calibracion y los suites de evaluacion usados.
- Capacidades multilingues: el corpus de calibracion incluye un dominio multilingue, aunque los idiomas concretos no estan detallados.
- Decodificacion especulativa mediante el drafter MTP/DSpark incluido en el modelo base.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible; depende del modelo base.
- Modo de razonamiento extendido (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Despliegue de un MoE grande con vision en tres GPU de 80 GB: el pack esta disenado especificamente para servir DeepSeek-V4.1-Flash-1017 en TP3 sobre CMP 170HX desbloqueadas, lo que permite ejecutar un modelo que de otro modo requeriria mas memoria.
- Investigacion sobre cuantizacion de MoE: los shards FITQ 1.0 `SyAv` con metadatos de calibracion (Fisher, RHT, signos) sirven como referencia para estudiar el impacto de la cuantizacion a ~3 bpw en la divergencia KL y la NLL.
- Evaluacion comparativa de formatos de cuantizacion: al mantener bytes identicos respecto al pack A4NX, permite comparar fidelidad (KL, NLL) entre dos esquemas sin cambiar el perfil de memoria.
- Procesamiento de documentos con imagen y texto: la torre de vision BF16 permite tareas de image-text-to-text en el mismo checkpoint cuantizado.
- Generacion de codigo y asistencia tecnica: el modelo base esta orientado a codigo y razonamiento, y el pack conserva los pesos densos FP8 originales para esas capas.
- Reproduccion de pipelines de servicio con vLLM: la libreria declarada es vLLM y el repositorio de GitHub del autor incluye el recetario de servicio (`ds41-flash-3x80gb`), lo que facilita replicar el despliegue.
- Experimentacion con decodificacion especulativa: el drafter MTP/DSpark nativo MXFP4 se conserva intacto, permitiendo medir el impacto del drafter en latencia con los expertos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas internas de fidelidad de cuantizacion:

| Metrica | A4NX (v1) | FITQ 1.0 SyAv (este pack) | Variacion |
|---|---|---|---|
| Divergencia KL (API de texto, 40 textos) | 0,0378 | 0,0325 | -13,9 % |
| Exceso de NLL frente a MXFP4 original | 0,0368 | 0,0301 | -18,2 % |
| VRAM ocupada | linea base | identica (+0,000 MiB) | 0 % |
| Tokens KV preservados | 1.344.302 | 1.344.302 | 0 % |
| bpw promedio (40 expertos enrutados) | no disponible | ~2,99 | — |

Tiempos de codificacion reportados: CMP 170HX 264,6 s → 183,5 s por capa (1,44x); Tesla V100 530,0 s → 283,6 s por capa (1,87x).

## Requisitos de hardware

- VRAM estimada: el pack esta pensado para 3 GPU de 80 GB (240 GB agregados) en TP3; los shards FITQ ocupan 142,92 GiB y el resto (pesos densos FP8, MXFP4, vision BF16, Engram) se suma en el checkpoint hibrido.
- GPU recomendadas: NVIDIA CMP 170HX de 80 GB desbloqueadas/flasheadas (objetivo principal); tambien se mencionan Tesla V100 para el proceso de codificacion.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090, 24 GB) por el tamano del checkpoint hibrido; requiere multiples GPU profesionales.
- Opciones de despliegue: vLLM (libreria declarada), con kernels INT8 Tensor Core `sm_80` y el recetario de servicio del repositorio `mattbelli/ds41-flash-3x80gb`.
- Almacenamiento: las tablas Engram (189 GiB) se transmiten desde NVMe, por lo que se requiere almacenamiento rapido adicional.
- Latencia y throughput: no disponibles; solo se reportan tiempos de codificacion, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | FP8 + MXFP4 nativo | MIT (segun este repo) | Hugging Face |
| DeepSeek-V4.1-Flash-1017-A4NX-3.0bpw-3x80GB | no disponible | no disponible | A4NX 3,0 bpw | MIT | Hugging Face (Mbelli1) |
| Este pack (FITQ SyAv 3,0 bpw) | no disponible | no disponible | FITQ 1.0 ~2,99 bpw | MIT | Hugging Face (Mbelli1) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y ensamblar los pesos del modelo base (FP8 densos, MXFP4, vision BF16, Engram) con las herramientas del repositorio de GitHub; el repo solo contiene 33 shards.
- Dependencia de hardware muy especifico: el recetario esta orientado a CMP 170HX desbloqueadas y kernels `sm_80`; no se garantiza funcionamiento en otras GPU sin adaptacion.
- La cuantizacion a ~3 bpw introduce perdida de fidelidad respecto al modelo original (KL 0,0325 y exceso de NLL 0,0301 frente a MXFP4), aunque sea menor que la version A4NX.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan del modelo base.
- Idiomas soportados: no disponibles; el corpus de calibracion incluye un dominio multilingue pero sin detalle de idiomas.
- Licencia MIT declarada en el repo, pero el uso comercial depende tambien de la licencia del modelo base DeepSeek-V4.1-Flash-1017, que no se detalla aqui.
- Requiere 189 GiB de almacenamiento NVMe para las tablas Engram, ademas de la VRAM.
- Repositorio con 0 descargas y 0 likes: sin validacion externa de la comunidad.
- El proceso de codificacion es costoso (horas por capa en V100/CMP 170HX) y no reproducible en hardware de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mbelli1/DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw-3x80GB
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pack anterior A4NX: https://huggingface.co/Mbelli1/DeepSeek-V4.1-Flash-1017-A4NX-3.0bpw-3x80GB
- Recetario de servicio: https://github.com/mattbelli/ds41-flash-3x80gb
- Codigo de codificacion FITQ: https://github.com/mattbelli/ds41-flash-3x80gb/tree/main/encode/fitq
- Conversor base Morrowmake/fitq: https://github.com/Morrowmake/fitq
