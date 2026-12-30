# Fazmaj/Run-3-Mellum2.1-REAP-38-PoSE-256K

## Resumen

Run-3-Mellum2.1-REAP-38-PoSE-256K es una variante experimental del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, publicada por el usuario Fazmaj en Hugging Face. Se trata de un modelo MoE (mixture of experts) podado mediante REAP, con 38 expertos enrutados por capa y 7.639.631.104 parámetros en total, que ha sido sometido a una extensión de contexto hasta 262.144 tokens.

La extensión se realiza mediante dos técnicas combinadas: YaRN con factor 32.0 aplicado únicamente a las capas de atención completa (capas 3, 7, 11, 15, 19, 23 y 27), y entrenamiento PoSE (Positional Skip-wise Training) con LoRA de rango 32 y alpha 64 limitado a atención completa. Los expertos enrutados y los pesos de los routers del checkpoint Run 2 (131K) permanecen intactos bit a bit.

Es relevante porque demuestra una receta quirúrgica para extender contexto a 256K en un MoE híbrido (7 capas globales y 21 capas con sliding window de 1024 tokens) sin degradar los pesos de los expertos, con una huella de KV cache de 3,54 GiB en BF16 a 256K. No obstante, la evaluación de recuperación de passkey a 256K cruzando huecos es 0/6, lo que indica que la extensión efectiva de contexto práctico no alcanza la ventana nominal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (7 capas full_attention + 21 capas sliding_attention con sliding_window=1024); base JetBrains/Mellum2.1-12B-A2.5B-Thinking con pruning REAP a 38 expertos enrutados por capa |
| Parametros totales | 7.639.631.104 |
| Parametros activos | no disponible (el nombre del modelo base indica A2.5B, no confirmado en los metadatos del checkpoint) |
| Longitud de contexto | 262.144 tokens (max_position_embeddings = 262,144); original_max_position_embeddings = 8192 |
| Tipos de cuantizacion | Pesos nativos en bfloat16; se menciona compatibilidad futura con GGUF IQ4_XS + imatrix (Run 4). No se publican pesos cuantizados |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers); repositorio de 15.3 GB |

## Arquitectura y entrenamiento

El modelo parte de JetBrains/Mellum2.1-12B-A2.5B-Thinking y de la iteración intermedia Run-2-Mellum2.1-REAP-38-Healing-LoRA. La arquitectura es un MoE híbrido con 28 capas, de las cuales 7 son full_attention y 21 usan sliding_attention con ventana de 1024 tokens. El pruning REAP reduce a 38 expertos enrutados por capa, llegando a 7.640B parámetros.

La extensión de contexto a 256K se logra con YaRN (factor = 32.0, rope_theta = 500000.0, attention_factor = 1.34657359) aplicado solo a las capas full_attention, mientras que las capas sliding_attention mantienen rope_type default. Después se aplica PoSE (Positional Skip-wise Training) mediante un LoRA de rango 32 y alpha 64 (full_attention_only), que deja intactos los 3.192 tensores de expertos enrutados y los 28 pesos de router del Run 2. El artefacto principal es un checkpoint fusionado sin pérdida en bfloat16; también se publica el adaptador LoRA sin fusionar en FP32 (run3_adapters/best_adapter.pt).

## Capacidades

- Generación de texto en pipeline text-generation con librería transformers.
- Razonamiento: el checkpoint base es un modelo Thinking, aunque la model card no documenta explícitamente el modo de razonamiento ni las etiquetas think en esta variante.
- Código: las etiquetas y los conjuntos de evaluación (open_code_reasoning, swe_rebench, gretel_sql) indican orientación a generación y razonamiento de código, SQL y tareas tipo SWE.
- Tool calling: la etiqueta tool-calling y el conjunto xlam sugieren soporte, pero no se detalla el formato ni la tasa de acierto.
- Contexto largo: ventana nominal de 262.144 tokens, con extensión selectiva por capas.
- Capacidades multilingües: no disponibles (no se indican idiomas).
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Análisis de repositorios de código extensos: el modelo puede procesar hasta 262.144 tokens nominales, lo que permite cargar varios miles de líneas de código y documentación en un único prompt para tareas de revisión o generación de parches. La evaluación en swe_rebench (PPL 3,153) es la mejor del 4-way eval, lo que respalda su uso en tareas de ingeniería de software.
- Generación y depuración de SQL: la evaluación con gretel_sql (PPL 3,422, con un ligero empeoramiento de +0,0303 respecto a Run 2) indica que es utilizable en pipelines de generación de consultas, aunque conviene validar la sintaxis contra un motor real.
- Asistentes conversacionales con tool calling: la etiqueta tool-calling y el conjunto xlam (PPL 2,654, la mayor mejora frente a Run 2 con -0,0476) apuntan a un buen comportamiento en diálogos con llamadas a herramientas. Se integraría mediante transformers o un endpoint compatible (tag endpoints_compatible).
- Razonamiento sobre código en entornos de evaluación tipo agentes: la combinación de contexto largo y orientación a código permite alimentar trazas de ejecución y ficheros de test para tareas multi-paso.
- Experimentación en investigación sobre extensión de contexto: el repositorio incluye el adaptador LoRA sin fusionar y los informes (eval_final_4way.json, train_history.json, pose256k_curves.png), lo que lo hace útil como referencia reproducible para estudiar YaRN + PoSE en MoE híbridos.
- Prototipado de inferencia con memoria limitada: gracias a la ventana de 1024 tokens en 21 de las 28 capas, el KV cache a 256K ocupa 3,54 GiB en BF16, ~1,88 GiB con Q8_0 y ~1,00 GiB con Q4_0, lo que facilita desplegarlo en GPUs de gama alta con cuantización.

## Benchmarks y rendimiento

Los resultados publicados corresponden a perplejidad (PPL) en el conjunto eval_50 con contexto contiguo a 0K, en comparación con el modelo base de 12B, el REAP-38 sin ajustar y el Run 2 de 131K:

| Grupo | Base 12B PPL | Raw REAP-38 PPL | Run 2 (131K) PPL | Run 3 (256K PoSE) PPL | Delta NLL vs Run 2 |
|---|---:|---:|---:|---:|---:|
| all | 2,826 | 3,318 | 2,552 | 2,527 | -0,0100 |
| xlam | 2,847 | 3,982 | 2,783 | 2,654 | -0,0476 |
| open_code_reasoning | 2,393 | 2,519 | 2,178 | 2,164 | -0,0065 |
| swe_rebench | 3,539 | 4,821 | 3,185 | 3,153 | -0,0102 |
| gretel_sql | 5,601 | 5,559 | 3,320 | 3,422 | +0,0303 |

Sonda PoSE simulada de contexto largo (PPL del chunk 2 a través del hueco):

| Offset de contexto simulado | Step 0 (YaRN-32 zero-shot) PPL | Run 3 (tras PoSE) PPL |
|---|---:|---:|
| 0K | 1,785 | 1,764 |
| 64K | 2,394 | 1,907 |
| 128K | 2,462 | 1,943 |
| 192K | 2,471 | 1,984 |
| 256K | 2,480 | 2,064 |

Recuperación de passkey a 256K cruzando huecos (pos=0 -> pos=260.000, capas sliding estrictamente enmascaradas): 0/6 (0,0 %).

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para pesos: el checkpoint en bfloat16 ocupa aproximadamente 14,2 GiB (7.639.631.104 parámetros a 2 bytes), coherente con un repositorio de 15,3 GB.
- KV cache a 256K: 3,54 GiB en FP16/BF16, ~1,88 GiB con Q8_0 y ~1,00 GiB con Q4_0.
- Estimación total en BF16 con contexto largo: del orden de 18 GiB sumando pesos y KV cache a 256K, más activaciones y el runtime.
- GPU recomendadas: no disponibles en la información proporcionada. Por el volumen de memoria, una RTX 4090 (24 GB) situaría el modelo al borde en BF16 con contexto máximo; GPUs con 40-80 GB (A100 40/80 GB, H100) dejarían margen. Con cuantización a 8 o 4 bits, candidatos razonables serían RTX 4090 y GPUs de 24 GB o superiores, siempre que el runtime soporte el checkpoint.
- Capacidad en GPU de consumo: no confirmada por el autor; requiere cuantización para encajar con contexto largo.
- Opciones de despliegue: transformers y vLLM (la model card menciona ambos), endpoint compatible, y GGUF IQ4_XS + imatrix previsto para una futura iteración Run 4 con llama.cpp, no disponible en este repositorio. No se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pruning / extensión | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Run-3-Mellum2.1-REAP-38-PoSE-256K | 7,64B | 262.144 | REAP a 38 expertos + YaRN-32 + PoSE | no disponible | Hugging Face (0 descargas) | PPL all 2,527 |
| Run-2-Mellum2.1-REAP-38-Healing-LoRA | 7,64B | 131.072 | REAP a 38 expertos + LoRA de recuperación | no disponible | Hugging Face | PPL all 2,552 |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking | 12B (A2.5B nominales) | no disponible | modelo base sin podar | no disponible | Hugging Face | PPL all 2,826 en la misma evaluación |

No se dispone de otros modelos comparables de terceros con datos en la información proporcionada.

## Limitaciones y advertencias

- La ventana de contexto nominal es de 262.144 tokens, pero la prueba de passkey a 256K cruzando huecos da 0/6 (0,0 % de acierto). No conviene asumir recuperación fiable a distancias extremas en capas sliding enmascaradas.
- Las capas sliding_attention mantienen una ventana fija de 1024 tokens; la información fuera de esa ventana solo es accesible a través de las 7 capas full_attention.
- El grupo gretel_sql empeora ligeramente frente a Run 2 (+0,0303 NLL); no es una mejora uniforme en todas las tareas.
- Licencia e idiomas no disponibles: hay que consultar la licencia del modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking antes de cualquier uso comercial.
- Es un checkpoint experimental con 0 descargas y actualizado el mismo día de su creación; no hay validación comunitaria ni garantías de mantenimiento.
- Riesgo de alucinación no evaluado; no se han publicado benchmarks de exactitud ni de seguridad.
- La adaptación PoSE se realizó con un LoRA aislado sobre atención completa; el autor declara que los expertos y routers permanecen intactos, pero no se publican tests de regresión fuera de la evaluación de perplejidad.
- Latencia, throughput y estabilidad en vLLM no se han publicado; el despliegue en producción requeriría validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fazmaj/Run-3-Mellum2.1-REAP-38-PoSE-256K
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Checkpoint padre: hf:Fazmaj/Run-2-Mellum2.1-REAP-38-Healing-LoRA (referenciado en la model card, sin URL completa en la información disponible)
- Artefactos en el repositorio: run3_adapters/best_adapter.pt, run3_reports/eval_final_4way.json, run3_reports/train_history.json, run3_reports/pose256k_curves.png
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
