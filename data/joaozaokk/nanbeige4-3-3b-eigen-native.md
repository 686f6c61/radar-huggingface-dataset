# JoaoZaokk/Nanbeige4.3-3B-Eigen-Native

## Resumen

Nanbeige4.3-3B-Eigen-Native es un ajuste fino del modelo base Nanbeige/Nanbeige4.3-3B (4.169,8 millones de parámetros totales) publicado por el usuario JoaoZaokk. Aplica una técnica denominada Eigen Native Transfer, que consiste en destilar el comportamiento de un clasificador auxiliar llamado Cassandra directamente en los pesos del modelo mediante LoRA en FP32 y una fusión posterior en BF16. El objetivo es que el modelo cierre de forma natural sus bloques de razonamiento ("etiquetas think") sin necesidad de un módulo externo en inferencia.

El modelo resuelve un problema concreto: los modelos de razonamiento suelen divagar en la fase de pensamiento o no cerrar correctamente el bloque de razonamiento. Según la model card, el ajuste reduce el número medio de tokens de pensamiento un 73,4% (de 934,1 a 248,7) y eleva el cierre natural del bloque de razonamiento del 67,5% al 100%, manteniendo o mejorando el rendimiento en tareas de código y matemáticas.

Es relevante porque demuestra una metodología de transferencia de un "teacher" ligero (un MLP de 6,35 MB) a los pesos de un modelo de 3B sin dependencias en tiempo de inferencia, con licencia Apache 2.0 y pesos publicados en safetensors. El repositorio ocupa 8,5 GB e incluye dos shards de pesos BF16, la cabeza Cassandra y los informes de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 22 capas "looped" (según la model card), ajuste LoRA sobre el modelo base Nanbeige4.3-3B |
| Parametros totales | 4.169,8 M (según la model card del autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan GGUF ni otras) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (2 shards, 8,34 GB en BF16), más cassandra_head.pt y bundle_manifest.json |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B, un transformer de 22 capas descrito en la model card como "looped". Sobre él se aplica un ajuste con FP32 NativeLoRA (r=64, alpha=128) en 155 módulos lineales adaptados (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj y lm_head), con 106,7 M de parámetros entrenables en FP32. La fusión se realiza en una sola pasada FP32 y se exporta a BF16 (global_delta_l2 = 3,7483, max_delta_abs = 0,001439). El entrenamiento usó 369.552 tokens, 2 épocas, 62 pasos de optimizador, batch size 1 con acumulación de gradiente 8, lr = 4e-5, y un pico de VRAM de 13,85 GB en una NVIDIA L4. La función de pérdida combina focal_close_weight = 12,0, lambda_c2h = 0,60 (clamp [0,0; 0,995]), lambda_unlik = 0,15 y kl_beta = 0,06.

El "teacher" Cassandra es un MLP de 2 capas en FP32 (6,35 MB) que toma activaciones de las capas 10 y 16 (in_dim = 6144) y predice el punto de cierre del razonamiento (close_tok_id = 166104), con un AUROC de validación cruzada de 5 folds de 0,9983. La destilación on-policy recolectó 240 prompts de entrenamiento, de los que 199 fueron positivos limpios, 62 negativos de "babble" y 44 positivos de replay de GSM8K (243 positivos codificados en total). La innovación principal es que el cierre del razonamiento queda internalizado en los pesos, de modo que en inferencia no se necesita Cassandra.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de pensamiento interno (bloque delimitado por etiquetas think) y cierre natural del mismo en el 100% de los casos evaluados en greedy.
- Generación de código: HumanEval-60 con 53/60 (88,3%) en greedy tras el ajuste.
- Razonamiento matemático: MATH-500-60 con 34/60 (56,7%) y GSM8K-80 con 66/80 (82,5%) en greedy.
- Reducción del gasto de tokens de razonamiento: media de 248,7 tokens de pensamiento frente a 934,1 del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo de pensamiento interno lo hace apto para cadenas de razonamiento, pero no se documenta integración con frameworks de agentes.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de código en producción: el modelo obtiene 88,3% en HumanEval-60 en modo greedy, por lo que puede integrarse en pipelines de autocompletado o revisión de código en Python, con la ventaja de un razonamiento más conciso (248,7 tokens medios) que reduce coste y latencia.
- Resolución de problemas matemáticos en tutores o asistentes educativos: con 56,7% en MATH-500 y 82,5% en GSM8K, es adecuado para problemas de nivel escolar y preuniversitario en inglés y chino, con cierre fiable del bloque de razonamiento.
- Asistentes conversacionales en inglés y chino: el pipeline es text-generation y el modelo está ajustado para conversación; su ventana de contexto no está documentada, por lo que conviene validar el límite antes de desplegar conversaciones multi-turno largas.
- Sistemas de razonamiento con presupuesto de tokens ajustado: la reducción del 73,4% en tokens de pensamiento lo hace útil en entornos con límites de latencia o coste por petición, donde otros modelos de razonamiento gastan miles de tokens por consulta.
- Evaluación e investigación de técnicas de destilación: el repositorio publica la cabeza Cassandra, el manifiesto y los informes de evaluación, lo que permite reproducir o comparar la metodología Eigen Native Transfer sobre otros modelos base.
- Despliegue en hardware modesto: con 4.169,8 M de parámetros en BF16 (8,34 GB de pesos), cabe en GPUs de 16-24 GB en BF16 y en GPUs consumer de 8-12 GB si se cuantiza a 4-8 bits, aunque el autor no publica pesos cuantizados.
- Filtrado o moderación de cadenas de razonamiento: el clasificador Cassandra (AUROC 0,9983) puede reutilizarse para detectar cuándo un modelo externo debería cerrar su bloque de razonamiento.

## Benchmarks y rendimiento

Datos medidos por el autor en la model card (evaluación greedy, sin Cassandra en inferencia, splits disjuntos con 0,0% de solapamiento entre entrenamiento y evaluación):

| Benchmark | Base (greedy) | Eigen-Native (greedy) | Diferencia |
|---|---:|---:|---:|
| Blind Exam (HumanEval-60 + MATH-500-60, N=120) | 57/120 (47,5%) | 87/120 (72,5%) | +25,0 pp |
| HumanEval-60 | 32/60 | 53/60 (88,3%) | +21/60 |
| MATH-500-60 | 25/60 | 34/60 (56,7%) | +9/60 |
| GSM8K-80 | 48/80 (60,0%) | 66/80 (82,5%) | +22,5 pp |
| Tokens medios de pensamiento | 934,1 | 248,7 | -73,4% |
| Cierre natural del bloque de razonamiento | 67,5% | 100,0% | +32,5 pp |

Resultados adicionales con temperatura 0,6 y semilla 42 (N=120): 77/120 (64,2%), con HumanEval 50/60 y MATH 27/60.

En la matriz de referencia del 15 de diciembre en A100-40GB (N=360, 3 semillas), el modelo base obtuvo 182/360 (50,6%) y la versión NativeDistill Full-BF16 229/360 (63,6%); con Cassandra adaptativo activo, 260/360 (72,2%). No hay comparación con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan 8,34 GB; en la práctica se necesita algo más por el KV cache y activaciones, por lo que se recomienda al menos 12 GB en BF16.
- GPU recomendadas: el autor validó en NVIDIA L4 (24 GB) y entrenó en A100-40GB; también es viable en RTX 4090 (24 GB) y A10G.
- GPU consumer: cabe en BF16 en GPUs de 16-24 GB (RTX 4080/4090, RTX 3090). En GPUs de 8-12 GB sería necesario cuantizar, pero no se publican pesos cuantizados.
- Opciones de despliegue: transformers (librería declarada, con custom_code); vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles. El entrenamiento tardó 1267,5 s en L4 con 369.552 tokens, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Eigen-Native | 4.169,8 M | no disponible | Blind Exam 72,5%, GSM8K 82,5% (greedy) | Apache 2.0 | Hugging Face, safetensors BF16 |
| Nanbeige4.3-3B (base) | 4.169,8 M | no disponible | Blind Exam 47,5%, GSM8K 60,0% (greedy) | no disponible en la ficha | Hugging Face, como base_model |
| Qwen2.5-3B | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| Llama 3.2 3B | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos comparativos del propio modelo base. No hay benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse solo en inglés y chino, el comportamiento fuera de esos idiomas es incierto.
- Riesgo de alucinación: no se reportan tasas de alucinación; los benchmarks son de código y matemáticas con respuestas verificables, no de generación abierta.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y los idiomas soportados se limitan a en y zh.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Nanbeige4.3-3B debe verificarse por separado; la model card del autor no detalla condiciones adicionales.
- Caveats para producción: el modelo requiere custom_code en transformers, lo que puede complicar la integración con servidores de inferencia estándar; el repositorio es de un autor individual con 62 descargas y 1 like, sin validación independiente; los benchmarks son autoinformados por el autor y no hay resultados de terceros.
- El recuento de parámetros no está verificado por Hugging Face y no debe usarse para inferir el tamaño real de los pesos ni la VRAM.
- La cabeza Cassandra y los scripts de evaluación se publican, pero su uso en producción no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoaoZaokk/Nanbeige4.3-3B-Eigen-Native
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Gráfico de benchmarks (referenciado en la model card): assets/nanbeige43_3b_eigen_native_aa_chart.png
- Informes de evaluación (referenciados en la model card): reports/c3_nanbeige43_l4_rebuild.json y reports/native_distill_nanbeige43_3b_native.json
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
