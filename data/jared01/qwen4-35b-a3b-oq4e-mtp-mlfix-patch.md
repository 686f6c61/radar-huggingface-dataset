# Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch

## Resumen

Este repositorio no contiene un modelo completo, sino un parche de un solo archivo (shard) para `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, una cuantizacion MLX del modelo Qwen4-35B-A3B de Alibaba Qwen. El parche fusiona el adaptador LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (v3.2, rank 37, alpha 37) exclusivamente en la capa `lm_head` del modelo base, con el objetivo de suprimir la fuga de caracteres chinos simplificados y otros scripts extranjeros cuando el modelo responde en otro idioma. No anade conocimiento ni mejora el razonamiento: solo remodela la distribucion de salida.

El modelo subyacente es un transformer MoE de 35 000 millones de parametros totales con 3 000 millones activos (denominacion A3B), multimodal (texto e imagen), con una longitud de contexto declarada de hasta 1 048 576 tokens segun la configuracion del modelo base. La cuantizacion es afín de MLX en formato `oQ4e` (mezcla de 4 bits), con `lm_head` en 6 bits y tamano de grupo 64. El repositorio ocupa 5,0 GB e incluye un unico safetensors de 5 014 005 751 bytes.

La relevancia de este paquete es practica: los runtimes MLX no pueden cargar este adaptador LoRA directamente (el cargador de adaptadores de oMLX no lo soporta), por lo que el autor pre-fusiona el delta en los pesos y lo distribuye como sustituto de un shard. Es un ejemplo de parcheo quirurgico de pesos cuantizados con verificacion criptografica (SHA-256) y control de regresion pareado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + imagen), base Qwen4-35B-A3B |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) |
| Longitud de contexto | Hasta 1 048 576 tokens (segun config del base; limitado por el motor) |
| Tipos de cuantizacion | MLX afín `oQ4e` (mezcla 4 bits); `lm_head` 6 bits, group size 64 |
| Idiomas soportados | El adaptador cubre 60+ idiomas; solo chino tradicional verificado en este repo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards; este repo sustituye `model-00003-of-00007.safetensors` |
| Modelo base | `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` @ `b2ba2a33a33b9885ec2795ad418bcf54735499d1` |
| Pesos upstream | `Qwen/Qwen4-35B-A3B` (Apache-2.0) |
| Adaptador fusionado | `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2, rank 37, alpha 37, solo `lm_head` |
| SHA-256 del shard | `d79d779149c19985f5cccc5ec88f781fbb0a8df55f53087a29b7ef2eb270d29a` |
| Libreria | mlx (mlx-lm / mlx-vlm) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, con capacidad multimodal texto-imagen heredada del VLM base. Incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa, que comparte `output.weight` con el `lm_head` principal; por ello, el parche en `lm_head` afecta tambien al borrador especulativo. La cuantizacion `oQ4e` es una mezcla afín de MLX que mantiene `lm_head` en 6 bits con group size 64 para preservar calidad en la proyeccion de salida.

El entrenamiento del modelo base no se detalla en la informacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso del parche: se de-cuantizan los pesos 6 bits afines de `lm_head`, se suma `alpha/r * B @ A` (rank 37, alpha 37, escala efectiva 1.0) en float32, y se re-cuantiza a 6 bits/grupo 64 guardando nuevas escalas y sesgos en bf16. Los otros 1117 tensores del shard son identicos bit a bit al base. La verificacion reporta coseno entre delta real y delta fusionado de 0.9942 en filas afectadas, coseno 1.0000 a lo largo de las 37 direcciones detectoras, y error RMS de 4.2e-4 (maximo 3.2e-3) frente al peso ideal.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen) heredados del base Qwen4-35B-A3B.
- Supresion de fuga de chino simplificado y otros scripts extranjeros al responder en otro idioma (objetivo principal del parche).
- Soporte de modo thinking (las pruebas de fuga usan thinking on; las de precision, thinking off).
- Decodificacion especulativa via cabeza MTP, que comparte `output.weight` y por tanto recibe el mismo fix.
- Capacidades multilingues teoricas sobre 60+ idiomas segun el adaptador; solo chino tradicional verificado en este repo.
- Tool calling y capacidades de agente: no documentadas en la informacion disponible para este parche.
- Capacidades de codigo y matematicas: verificadas en el run pareado (HumanEval, MBPP, GSM8K, MathQA) sin regresion significativa.

## Casos de uso

- Despliegue local en Apple Silicon de un VLM MoE de 35B: el formato MLX `oQ4e` y el shard unico permiten ejecutar el modelo en Macs con memoria unificada suficiente, usando mlx-lm o mlx-vlm.
- Asistentes en chino tradicional: el parche elimina la fuga de caracteres simplificados (0 frente a 14 en 10 prompts zh-TW x 2 muestras), lo que lo hace adecuado para atencion al usuario en Taiwan, Hong Kong o comunidades de diaspora.
- Traduccion y generacion multilingue: al suprimir tokens de scripts extranjeros, mejora la coherencia de salida en respuestas en ingles, espanol u otras lenguas, aunque solo zh-TW esta verificado.
- Pipelines de decodificacion especulativa: la cabeza MTP comparte `output.weight`, de modo que el fix se aplica tambien al borrador, manteniendo el throughput del motor Splash.
- Evaluacion de tecnicas de fusion LoRA en pesos cuantizados: el repo documenta el procedimiento (de-cuantizar, sumar delta en fp32, re-cuantizar) y las metricas de verificacion, util como referencia metodologica.
- Reproduccion de benchmarks pareados: el run de 1564 preguntas con McNemar exacto sirve como plantilla para validar parches de pesos sin regresion estadistica.
- Integracion en oMLX: al no poder cargar el adaptador LoRA directamente, el shard pre-fusionado se coloca en la carpeta de modelos y se recarga la lista.

## Benchmarks y rendimiento

Run pareado de 1564 preguntas (greedy, thinking off, batch size 1, motor Splash), base frente a parche, McNemar exacto bilateral:

| Suite | n | Base | Parche | Delta | b / c | p |
|---|---:|---:|---:|---:|---:|---:|
| arc_challenge | 300 | 278 (92.7%) | 282 (94.0%) | +4 | 2 / 6 | 0.289 |
| hellaswag | 300 | 282 (94.0%) | 282 (94.0%) | 0 | 3 / 3 | 1.000 |
| winogrande | 300 | 226 (75.3%) | 223 (74.3%) | -3 | 13 / 10 | 0.678 |
| gsm8k | 100 | 93 (93.0%) | 94 (94.0%) | +1 | 2 / 3 | 1.000 |
| mathqa | 300 | 132 (44.0%) | 131 (43.7%) | -1 | 28 / 27 | 1.000 |
| humaneval | 164 | 153 (93.3%) | 148 (90.2%) | -5 | 6 / 1 | 0.125 |
| mbpp | 100 | 80 (80.0%) | 81 (81.0%) | +1 | 2 / 3 | 1.000 |
| **total** | **1564** | **1244 (79.5%)** | **1241 (79.3%)** | **-3** | **56 / 53** | **0.848** |

Prueba de fuga de scripts (temperatura 1.0, top-p 0.95, top-k 20, thinking on): 14 caracteres simplificados en base (7 muestras, 6 prompts) frente a 0 en el parche. Controles de prompt simplificado, solo ingles y codigo: pasan en ambos. Spot checks de aritmetica (15), Python (6, ejecutado) y conocimiento zh-TW (6): 14/6/6 en ambos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 5,0 GB solo para el shard 3; el modelo completo en `oQ4e` requiere descargar los 7 shards del base, por lo que el total ronda varias decenas de GB (no disponible el dato exacto en la informacion proporcionada).
- GPU recomendadas: Apple Silicon con memoria unificada amplia (el formato es MLX, no CUDA); para CUDA habria que usar los pesos originales `Qwen/Qwen4-35B-A3B` en otro formato.
- Cabe en consumer GPU: no aplica directamente por ser MLX; en Apple Silicon depende de la memoria unificada del chip (M-series Pro/Max/Ultra).
- Opciones de despliegue: mlx-lm, mlx-vlm, oMLX (carpeta de modelos), motor Splash para decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada; el run pareado usa batch size 1.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este parche (Qwen4-35B-A3B oQ4e-mtp + mlfix) | 35B | 3B | 1 048 576 | Apache-2.0 | safetensors MLX | Fix de fuga zh-TW, no standalone |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` (base) | 35B | 3B | 1 048 576 | Apache-2.0 | safetensors MLX | Sin fix de fuga de scripts |
| `Qwen/Qwen4-35B-A3B` (upstream) | 35B | 3B | 1 048 576 | Apache-2.0 | safetensors | Pesos originales, sin cuantizar |
| `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` | adaptador | - | - | no disponible | LoRA | v3.2, rank 37, solo `lm_head` |

## Limitaciones y advertencias

- No es un modelo standalone: requiere descargar primero el base y sobrescribir un unico shard; conservar `config.json`, `model.safetensors.index.json` y los otros seis shards.
- Solo se midio fuga de zh-TW; japones, coreano, thai, vietnamita, scripts indicos y europeos no se probaron en este repo y su comportamiento se hereda de la evaluacion del adaptador, no verificado aqui.
- El run de 1564 preguntas es un subconjunto muestreado, no las particiones completas de los benchmarks.
- HumanEval muestra una caida de -5 (6 perdidos, 1 ganado, p=0.125), unica direccion unilateral; probablemente por el error residual de re-cuantizar `lm_head` a 6 bits (coseno 0.9942). Un merge a 8 bits lo eleva a 0.9997 con ~127 MB mas.
- No es una mejora de capacidad: solo remodela la distribucion de salida, no anade conocimiento ni mejora el razonamiento.
- La revision del base esta fijada; un base mas nuevo requerira un nuevo merge.
- No es oficial: es un parche de terceros (Jared01), con 0 descargas y 0 likes en el momento de la ficha.
- Licencia Apache-2.0 permite uso comercial, pero el autor no garantiza el comportamiento fuera de zh-TW.

## Enlaces

- Repositorio del parche: https://huggingface.co/Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Adaptador LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Pesos upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision fijada del base: `b2ba2a33a33b9885ec2795ad418bcf54735499d1`
