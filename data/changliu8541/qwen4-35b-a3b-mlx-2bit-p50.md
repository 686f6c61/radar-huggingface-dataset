# changliu8541/Qwen4-35B-A3B-MLX-2bit-P50

## Resumen

Qwen4-35B-A3B-MLX-2bit-P50 es una variante comprimida del modelo Qwen4-35B-A3B, un transformer MoE de 35 mil millones de parametros totales con 3 mil millones activos por token. El autor, changliu8541, aplica dos tecnicas de compresion en cascada sobre los pesos MLX de `mlx-community/Qwen4-35B-A3B-4bit`: poda de expertos enrutados (se conservan 128 de 256 por capa) y cuantizacion mayoritaria a 2 bits con GPTQ. El resultado es un modelo especializado en programacion y razonamiento logico-matematico que ocupa 13.9 GB en disco y alcanza unos 14.2 GB de memoria pico en conversacion corta, con aproximadamente 71 tok/s de decodificacion en un Apple M3 Max.

La relevancia de esta ficha radica en que demuestra un flujo de compresion one-shot y sin fine-tuning posterior que reduce drasticamente el coste de despliegue en hardware Apple Silicon, a cambio de una perdida medible en conocimiento general y en razonamiento logico. No es un modelo de proposito general: es un especialista con compresion con perdida, pensado para tareas de codigo y matematicas donde el usuario acepta el deterioro en otras areas.

El modelo conserva la torre de vision del original, aunque no se han publicado evaluaciones de entrada de imagen, modo thinking, contexto largo ni uso agentico. La licencia es Apache 2.0 y requiere una version concreta de mlx-lm (PR #2141) para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutamiento top-8, experto compartido, torre de vision y hyper-connections |
| Parametros totales | 35 B (aproximado, segun el nombre del modelo; el recuento no esta verificado) |
| Parametros activos | 3 B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits GPTQ grupo 64 (expertos enrutados), 2 bits round-to-nearest grupo 64 (tablas n-gram PLE), 4 bits grupo 64 (atencion, experto compartido, embeddings, lm_head, hyper-connections), bf16 (router MoE, torre de vision, norms); media de 2.8 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `config.json` en formato de precision mixta de mlx-lm y `quantization.json` |
| Tamano en disco | 13.9 GB |
| Memoria pico (chat corto) | 14.2 GB |
| Velocidad de decodificacion | ~71 tok/s en Apple M3 Max |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de mezcla de expertos, 256 expertos enrutados por capa con enrutamiento top-8, un experto compartido, torre de vision y modulos de hyper-connections. Sobre esa base se aplican dos compresiones. Primero, la poda EASY-EP (Dong et al., NeurIPS 2025, arXiv 2504.06792) elimina 128 de los 256 expertos enrutados en cada capa, conservando los 128 mejores segun la puntuacion `I_j = Σ_t g_{j,t} · ‖e_{j,t}‖₂ · s_t`, donde `s_t = max(0, 1 − cos(h_t, h_t + moe(h_t)))` pondera cada token por cuanto cambia la capa MoE su estado oculto. Se mantienen intactos el enrutamiento top-8, el experto compartido, la atencion, los embeddings y la torre de vision. El conjunto de calibracion para la poda suma 1.49 M tokens: 332 k de instrucciones de codigo (evol-codealpaca-v1), 335 k de razonamiento de codigo con trazas de pensamiento (Mixture-of-Thoughts, codeforces), 221 k de trayectorias resueltas de codigo agentico (SWE-smith), 267 k de razonamiento matematico con trazas (Mixture-of-Thoughts, OpenR1-Math), 181 k de logica (Knights & Knaves, split de entrenamiento) y 153 k de chat general como lastre (UltraChat).

La segunda compresion es la cuantizacion. Los expertos enrutados (16.1 B parametros) se cuantizan a 2 bits con GPTQ (Frantar et al., ICLR 2023, arXiv 2210.17323): cada experto tiene su propia matriz de Hessian construida con los tokens de calibracion que el router le envia realmente; para gate/up son estados ocultos y para down las activaciones SwiGLU del experto. Los expertos poco usados se contraen hacia la media de la capa. El proceso es por bloques de 10 capas, con los bloques anteriores ya cuantizados para que las capas posteriores absorban el error acumulado. Los escalas y sesgos de grupo salen de una busqueda de clipping ponderada por el Hessian, con 262 k tokens de calibracion. El proxy de error de salida cae entre 3 y 10 veces frente a round-to-nearest. Las tablas n-gram PLE (20.5 B parametros) se cuantizan a 2 bits con round-to-nearest simple, sin diferencia medible en un subconjunto de HumanEval+. El resto de componentes (unos 1.3 B parametros) se mantiene a 4 bits, y router, torre de vision y norms en bf16. No se usaron pesos bf16: todo deriva de los pesos MLX del modelo base de 4 bits. No hubo fine-tuning de recuperacion tras la compresion.

## Capacidades

- Generacion de codigo: el modelo conserva la mayor parte de su capacidad de programacion tras la compresion, con 78.0 en HumanEval+.
- Razonamiento matematico: mantiene gran parte de la capacidad aritmetica del original, con 91.0 en GSM8K.
- Razonamiento logico: capacidad reducida tras la poda, con 56.7 en Knights & Knaves.
- Entrada de imagen: la torre de vision se conserva intacta en bf16 y el pipeline declarado es image-text-to-text, aunque no se ha evaluado la entrada de imagen.
- Modo thinking: la model card menciona etiquetas think y un parametro `enable_thinking` en la plantilla de chat, pero no se ha evaluado el modo thinking.
- Tool calling / function calling: no disponible (no evaluado).
- Uso agentico y razonamiento multi-paso: no disponible (no evaluado), aunque el conjunto de calibracion incluyo trayectorias agenticas de SWE-smith.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Contexto largo: no disponible (no evaluado).

## Casos de uso

- Generacion de codigo en local sobre Apple Silicon: el modelo ocupa 13.9 GB en disco y 14.2 GB de memoria pico, por lo que cabe en un Mac con 16 GB o mas y permite autocompletar funciones, escribir tests y refactorizar sin conexion a la nube. Es adecuado porque mantiene 78.0 en HumanEval+ con un coste de memoria muy bajo.
- Asistente de programacion en el editor: con ~71 tok/s en M3 Max, la latencia es suficiente para completado interactivo y generacion de bloques de codigo en un IDE, integrado via mlx-lm.
- Resolucion de problemas matematicos paso a paso: con 91.0 en GSM8K, sirve para tutoria o verificacion de calculos en entornos educativos o de analisis, donde el conocimiento general no es critico.
- Prototipado de pipelines de codigo en CI: el modelo puede generar y revisar parches en un runner con Apple Silicon, aunque su capacidad agentica no esta evaluada y conviene validar la salida.
- Experimentacion en investigacion sobre compresion de MoE: el repositorio incluye `pruning.json` con los ids de expertos conservados por capa y `quantization.json` con los ajustes, lo que lo convierte en una referencia reproducible para estudiar poda EASY-EP y GPTQ a 2 bits.
- Despliegue de bajo coste en estaciones de trabajo Mac: para equipos que ya tienen hardware Apple y quieren un modelo de codigo y matematicas sin GPU dedicada, el modelo evita el coste de una A100 o H100.
- Filtrado y clasificacion de codigo o expresiones matematicas: tareas de dominio acotado donde el deterioro del conocimiento general no afecta al resultado.

## Benchmarks y rendimiento

Decodificacion greedy con thinking desactivado, MLX sobre Apple M3 Max.

| Modelo | HumanEval+ (164) | GSM8K (200) | Knights & Knaves (150, held-out) | MMLU no-STEM (240) |
|---|---|---|---|---|
| Qwen4-35B-A3B original (256 expertos) | 88.4 | 98.5 | 84.0 | 80.0 |
| Qwen4-35B-A3B-MLX-2bit-P50 (este modelo) | 78.0 | 91.0 | 56.7 | 53.3 |

El error estandar es de aproximadamente 2.5 puntos en HumanEval+ y de 3.5 a 4 puntos en Knights & Knaves. No se evaluaron modo thinking, entrada de imagen, contexto largo ni uso agentico. Los puzzles de Knights & Knaves proceden del mismo generador que los datos de calibracion logica, aunque los puzzles concretos son distintos.

## Requisitos de hardware

- Memoria pico en conversacion corta: 14.2 GB (segun la model card).
- Tamano en disco: 13.9 GB.
- Cabe en Apple Silicon consumer: si, en equipos con al menos 16 GB de memoria unificada; el autor reporta ~71 tok/s en un M3 Max.
- GPU NVIDIA: no disponible; el modelo esta empaquetado para MLX y no se ha validado en CUDA.
- Opciones de despliegue: `mlx_lm.generate` con la version de mlx-lm del PR ml-explore/mlx-lm#2141 (imprescindible para soporte de Qwen4). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: ~71 tok/s de decodificacion en M3 Max; no se publican datos de prefill ni de latencia por token en otro hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-2bit-P50 | 35 B totales / 3 B activos (aprox.) | no disponible | 78.0 | 91.0 | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B original (256 expertos) | 35 B totales / 3 B activos (aprox.) | no disponible | 88.4 | 98.5 | no disponible | no disponible en la informacion |
| mlx-community/Qwen4-35B-A3B-4bit (modelo base de esta ficha) | 35 B totales / 3 B activos (aprox.) | no disponible | no disponible | no disponible | no disponible | Hugging Face, MLX |

No se dispone de datos de benchmarks del modelo base de 4 bits ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especialista con compresion con perdida: el conocimiento general cae de 80.0 a 53.3 en MMLU no-STEM y la logica de 84.0 a 56.7 en Knights & Knaves. No es apto para preguntas de cultura general.
- El codigo pierde unos 10 puntos en HumanEval+ (de 88.4 a 78.0); el deterioro es menor que en logica y conocimiento general, pero es real.
- No hubo fine-tuning de recuperacion tras la poda ni la cuantizacion, por lo que el deterioro es el resultado directo de la compresion.
- La cuantizacion a 2 bits con round-to-nearest rompio la generacion de codigo en los expertos; se uso GPTQ para evitarlo, pero el margen de error sigue siendo estrecho.
- Los expertos poco usados se contraen hacia la media de la capa, lo que puede afectar a dominios no representados en el conjunto de calibracion.
- No se evaluaron modo thinking, entrada de imagen, contexto largo ni uso agentico; no hay garantias de comportamiento en esos escenarios.
- Los puzzles de evaluacion de Knights & Knaves comparten generador con los datos de calibracion logica, lo que puede inflar ligeramente el resultado en ese benchmark.
- La licencia Apache 2.0 permite uso comercial, pero se heredan todas las limitaciones del modelo base Qwen4-35B-A3B, cuya licencia y condiciones no se detallan en la informacion disponible.
- Requiere una version especifica de mlx-lm (PR #2141); sin ella el modelo no carga.
- Riesgo de alucinacion no cuantificado en la model card; dado el deterioro del conocimiento general, es esperable un aumento de respuestas incorrectas fuera de los dominios de codigo y matematicas.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingue equivalente al del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changliu8541/Qwen4-35B-A3B-MLX-2bit-P50
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- PR de mlx-lm con soporte de Qwen4: https://github.com/ml-explore/mlx-lm/pull/2141
- EASY-EP (Dong et al., NeurIPS 2025): https://arxiv.org/abs/2504.06792
- GPTQ (Frantar et al., ICLR 2023): https://arxiv.org/abs/2210.17323
- REAP the Experts (Lasby et al., ICLR 2026): https://arxiv.org/abs/2510.13999
