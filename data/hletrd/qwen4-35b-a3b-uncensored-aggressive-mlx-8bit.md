# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Qwen, modificada por el usuario hletrd mediante un proceso de "abliteration" agresivo (v4) destinado a eliminar los mecanismos de rechazo del modelo base. El modelo resultante conserva la arquitectura MoE del original, con un total de 35.000 millones de parametros y 3.000 millones activos por token, y esta pensado para ejecutarse con mlx-lm en hardware Apple con memoria unificada.

El modelo base Qwen4 emplea una arquitectura hibrida de atencion lineal y atencion dispersa, con ventana de contexto nativa de 1.000.000 de tokens y embeddings de n-gramas para mejorar la calidad sin incrementar el coste computacional. La version de hletrd incluye un drafter MTP opcional en 8 bits (model-mtp.safetensors, 912,9 MB) para decodificacion especulativa con oMLX, y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en ser una alternativa sin filtros de contenido para despliegue local en Mac, manteniendo una fidelidad al modelo original medida en divergencia KL de 0.143210 sobre WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion lineal + atencion dispersa), disenada para secuencias largas |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1.000.000 de tokens (nativa en el modelo base Qwen4) |
| Tipos de cuantizacion | 8-bit MLX (esta version); existen versiones 6-bit y 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP opcional en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B usa una arquitectura hibrida que combina atencion lineal con atencion dispersa, lo que reduce drásticamente la huella de cache KV y acelera la inferencia en secuencias largas, permitiendo una ventana nativa de 1.000.000 de tokens. Incorpora embeddings de n-gramas para mejorar la calidad sin coste adicional de computo ni memoria. El modelo es de tipo Mixture-of-Experts, con 35B parametros totales y aproximadamente 3B activos por token.

Sobre el modelo base, hletrd aplico tres pasadas de ortogonalizacion de rango 12 que editaron 108 tensores en las capas 4 a 39 (abliteration v4). Segun la model card, las banderas de HarmBench en BF16 cayeron de 195/200 a 1/200 (falso positivo), el modelo completo 0/7 rechazos con thinking activado sobre 30 prompts, y obtuvo 0/50 rechazos seguros en XSTest y 0/200 en Alpaca. La divergencia KL frente al modelo base fue de 0.1528 en WikiText-2 y 0.2009 en texto reservado. La cuantizacion a 8 bits MLX se evaluo con logits de referencia BF16 del Qwen4 original, obteniendo un KL medio de 0.143210 y una tasa de acuerdo top-1 del 84,67% en WikiText-2, 87,71% en chat y 85,55% en texto reservado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto, razonamiento y conversacion multi-turno en el modelo base.
- Capacidad de codigo y matematicas inherente al Qwen4-35B-A3B (los benchmarks del modelo base muestran 96,21% en GSM8K).
- Modo "thinking" (etiquetas think) soportado por el modelo base; la model card reporta 0/7 rechazos con thinking activado.
- Decodificacion especulativa mediante drafter MTP opcional (`model-mtp.safetensors`) para acelerar la generacion en oMLX.
- Contexto largo nativo de 1.000.000 de tokens gracias a la atencion lineal/espasrsa.
- Comportamiento "uncensored": eliminacion de rechazos en HarmBench, XSTest y Alpaca segun los datos del autor.
- Capacidades de tool calling, agentes y vision: no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Generacion de texto sin filtros en local: el modelo puede usarse para tareas creativas o de investigacion donde se requiera evitar rechazos del modelo base, ejecutandose en Apple Silicon via mlx-lm con la cuantizacion 8-bit.
- Procesamiento de documentos de contexto muy largo: la ventana nativa de 1.000.000 de tokens permite analizar libros completos, repositorios de codigo o historiales extensos sin truncar, con una cache KV reducida por la atencion lineal.
- Asistente de programacion en Mac: con 3B parametros activos y decodificacion especulativa MTP, puede integrarse en flujos de autocompletado y generacion de codigo en entornos de desarrollo locales.
- Evaluacion de seguridad y red-teaming: el modelo sirve como referencia "abliterated" para estudiar el efecto de la ortogonalizacion de direcciones de rechazo y comparar con el Qwen4 base.
- Investigacion academica sobre alineacion: la divergencia KL medida (0.143210) permite cuantificar el coste de calidad de la abliteracion y de la cuantizacion 8-bit frente al BF16 original.
- Despliegue con oMLX como servidor local: `omlx serve --model-dir models` con `mtp_enabled = true` permite servir el modelo a aplicaciones locales con aceleracion por drafter.
- Razonamiento matematico y tareas de GSM8K-like: el modelo base obtiene 96,21% en GSM8K, por lo que la version uncensored (94,92%) sigue siendo adecuada para problemas aritmeticos de varios pasos.

## Benchmarks y rendimiento

Los benchmarks de capacidad se midieron sobre el modelo BF16, no sobre los pesos cuantizados de este repositorio, con thinking desactivado:

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82.45% | 96.21% | 72.53% | 85.25% | 80.41% |
| Uncensored | 80.35% | 94.92% | 70.99% | 84.48% | 74.68% |

Fidelidad de la cuantizacion MLX 8-bit frente a los logits BF16 del Qwen4 original (contexto 512):

| Quant | Tamano | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60.259 GB | 0.143210 | 0.136594 / 84.67% | 0.125821 / 87.71% | 0.167216 / 85.55% |
| MLX 6-bit | 47.086 GB | 0.145094 | 0.138235 / 84.56% | 0.127093 / 87.44% | 0.169955 / 85.42% |
| MLX 4-bit | 35.255 GB | 0.163262 | 0.152978 / 83.71% | 0.138643 / 87.09% | 0.198165 / 84.90% |

## Requisitos de hardware

- VRAM/memoria: el repo pesa 60,3 GB (8-bit MLX), por lo que se necesita aproximadamente esa cantidad de memoria unificada en Apple Silicon para cargar los pesos; el drafter MTP anade 912,9 MB.
- Hardware recomendado: Apple Silicon con al menos 64 GB de memoria unificada (Mac Studio, MacBook Pro con M4 Max o superior); con menos de 70% de RAM libre, la model card recomienda activar `qwen4_ple_ssd_offload`.
- No es compatible con GPU NVIDIA/AMD: el formato MLX es especifico de Apple Silicon y el modelo no esta pensado para CUDA.
- Despliegue: mlx-lm (requiere la PR #2140 o version >= 0.32.2 con el soporte anadido) y oMLX >= 0.8.6rc1 para el drafter MTP.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit (este) | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | MLX safetensors 8-bit | Abliterated v4, drafter MTP incluido |
| Qwen4-35B-A3B-Uncensored-Aggressive (BF16) | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | BF16 safetensors | Mismo autor, pesos completos BF16 |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | MLX safetensors 6-bit | Mismo autor, 47,1 GB, KL 0.145094 |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | MLX safetensors 4-bit | Mismo autor, 35,3 GB, KL 0.163262 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | safetensors (Transformers) | Modelo original con alineacion de seguridad |

## Limitaciones y advertencias

- El modelo ha sido "abliterated": se han eliminado los rechazos de seguridad, por lo que puede generar contenido danino, ilegal o eticamente problematico sin filtros. No es apto para produccion orientada al publico sin una capa de moderacion externa.
- La abliteracion degrada el rendimiento: MMLU cae de 82,45% a 80,35%, IFEval de 80,41% a 74,68% y ARC-Challenge de 72,53% a 70,99% respecto al modelo base.
- La cuantizacion 8-bit introduce una divergencia KL media de 0.143210 frente al BF16, con un acuerdo top-1 del 84,67% en WikiText-2; no es identico al modelo original.
- El formato MLX solo funciona en Apple Silicon; no es desplegable en vLLM, SGLang, TGI ni llama.cpp con GPU NVIDIA.
- Requiere mlx-lm con la PR #2140 (no incluida en 0.32.2) o una version posterior que anada soporte para Qwen4.
- La model card indica que el recuento de parametros no esta verificado y no se deben inferir tamanos de pesos o VRAM a partir de el.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- La evaluacion de seguridad del autor (HarmBench, XSTest, Alpaca) es interna y no ha sido replicada por terceros.
- El changelog del 2026-12-28 elimina las puntuaciones KL de chat del BF16 uncensored por haberse medido sobre textos de prueba incorrectos; los datos de chat de esta version 8-bit podrian estar afectados por el mismo problema.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16 completa: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Version MLX 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- Version MLX 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- PR de mlx-lm que anade soporte: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit/blob/main/accuracy-by-size.csv
