# internlm/Sage-NCP-Preview-9B-Pretrain-step596047

## Resumen

Sage-NCP-Preview-9B-Pretrain-step596047 es el punto de control final de la fase de preentrenamiento del modelo Sage-NCP-Preview-9B, un modelo de lenguaje denso de 8,90 mil millones de parámetros desarrollado por InternLM. Su peculiaridad es que combina la predicción clásica del siguiente token (next-token prediction) con una técnica propia denominada Next Concept Prediction (NCP), que trabaja a nivel de bloques de cuatro tokens: un codificador promedia los estados ocultos de cada bloque para formar un "concepto" y un predictor estima la representación del bloque siguiente antes de que el decodificador genere sus tokens uno a uno.

El modelo se entrenó durante 596.047 pasos sobre 20 billones de tokens de texto en inglés y chino, código fuente, documentos científicos y patentes, con una ventana de contexto de 8.192 tokens. La arquitectura es un híbrido de capas Gated DeltaNet (estado lineal recurrente) y Multi-head Latent Attention (MLA), lo que reduce el coste de atención frente a un transformer denso clásico.

Es relevante porque publica todo el recorrido de preentrenamiento (diez checkpoints a intervalos de aproximadamente dos billones de tokens) con métricas de C-Eval y NQ-Open, lo que permite estudiar la evolución de las capacidades durante el entrenamiento y sirve como base para las variantes Posteriores Base, Instruct, Agent y Blender del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM: híbrido con encoder de tokens (8 capas), predictor de conceptos (16 capas) y decoder de tokens (8 capas); bloques de 3 capas Gated DeltaNet + 1 capa MLA |
| Parametros totales | 8.896.598.298 (8,90B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (se publican pesos BF16) |
| Idiomas soportados | Ingles y chino (segun la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 17,8 GB) |

Dimensiones adicionales: hidden size 4.096, feed-forward 12.288, 16 cabezas query/key y 32 value heads de 128 dimensiones en Gated DeltaNet, 24 cabezas en MLA con rango query 1.536 y rango key/value 512, 248.320 filas de embedding de tokens, RoPE con base 10.000.000.

## Arquitectura y entrenamiento

La arquitectura organiza cada bloque de cuatro capas en tres capas de Gated DeltaNet (atención lineal recursiva con estado) seguidas de una capa de Multi-head Latent Attention. El flujo de información se divide en tres módulos: un token encoder de 8 capas que procesa cada embedding de token, un concept predictor de 16 capas que opera sobre un estado agregado cada cuatro tokens y un token decoder de 8 capas que genera cada token a partir de los estados de token y las predicciones de concepto alineadas causalmente. Conexiones residuales aprendidas mezclan estados entre capas y transportan información del encoder y del predictor al decoder. El predictor de conceptos emplea 32 codebooks, cada uno con 128 vectores de 128 dimensiones; una cabeza independiente puntúa cada vector y calcula una suma ponderada que, concatenada, produce un vector de concepto de 4.096 dimensiones.

El preentrenamiento cubrió 20 billones de tokens en lotes de 4.096 secuencias de 8.192 tokens, con Muon para las matrices de proyección de atención y feed-forward y Adam para el embedding de tokens y la cabeza de salida. La pérdida combina entropía cruzada para next-token prediction, error cuadrático medio para la predicción de conceptos y una pérdida de cuantización vectorial. No se menciona RLHF ni DPO en esta fase; los checkpoints Base, Instruct, Agent y Blender son posteriores. Las variantes PretrainMerge y Base se obtuvieron promediando pesos de checkpoints concretos (589.000, 588.000, 592.000 y 596.047 para PretrainMerge).

## Capacidades

- Generación de texto en inglés y chino mediante next-token prediction con supervisión adicional de conceptos a nivel de bloque de cuatro tokens.
- Modelado de contexto de 8.192 tokens compartido entre prompt y completación.
- Comprensión de conocimiento factual y evaluación tipo examen (C-Eval, NQ-Open) como se muestra en los benchmarks del autor.
- Entrenado sobre código fuente, documentos científicos y patentes, por lo que tiene exposicion a dominios técnicos.
- Punto de partida para fine-tuning posterior (las variantes Instruct y Agent del mismo autor no están incluidas en este checkpoint).
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento explícito para este checkpoint de preentrenamiento.

## Casos de uso

- Fine-tuning de dominio: al ser un checkpoint final de preentrenamiento con licencia Apache 2.0, se puede usar como base para ajuste supervisado en tareas específicas (clasificación interna, extracción de entidades, resumen) con datasets propios en inglés o chino.
- Estudio de la dinámica de entrenamiento: los diez checkpoints publicados cada ~2 billones de tokens permiten analizar el surgimiento de capacidades medido en C-Eval y NQ-Open, útil en investigación académica sobre leyes de escala.
- Investigación sobre predicción de conceptos: la variante NCP sirve para experimentar en representaciones de conceptos (codebooks de 32×128 vectores de 128 dimensiones) y comparar con modelos estándar de next-token.
- Generación de texto de dominio técnico: dado el corpus mixto (código, ciencia, patentes), es adecuado para prototipos de auto-completado o redacción asistida en textos técnicos bilingües inglés/chino.
- Experimentos con arquitecturas híbridas: los bloques 3×Gated DeltaNet + 1×MLA permiten evaluar el rendimiento de atención lineal frente a transformers densos en tareas de contexto medio (8K).
- Destilación como profesor: sirve como modelo fuente para destilar en modelos más pequeños en idioma inglés o chino, siempre que se respete la licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en este checkpoint (step 596.047, 20 billones de tokens, BF16, cinco ejemplos por prompt, escala 0-100):

| Benchmark | Metrica | Resultado |
|---|---|---:|
| C-Eval | accuracy (1.346 preguntas, 52 materias) | 71,92 |
| NQ-Open | F1 normalizado (3.610 preguntas, greedy, 256 tokens) | 21,62 |

Evolución observable en checkpoints previos (selección):

| Step | Tokens (billones) | C-Eval accuracy | NQ-Open F1 |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 358.000 | 12,012 | 72,21 | 19,81 |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de C-Eval y NQ-Open para este checkpoint; no hay comparativas oficiales con modelos similares en la documentacion proporcionada.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 18 GB para pesos (8,9B × 2 bytes) más activaciones y KV cache; se recomienda 24 GB o más para inferencia cómoda en 8K de contexto. La model card no publica cifras concretas de memoria.
- Pulso de referencia del autor: Python 3.12, GPU CUDA con soporte BF16, torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1 y fla-core 0.5.1.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para producción; en consumer cabe en RTX 4090 (24 GB) en BF16 con contexto moderado. Con cuantización de 8 o 4 bits (no documentada oficialmente) podría caber en GPUs de 12-16 GB, aunque la cuantización no está validada por el autor.
- Despliegue: transformers (implementación de referencia) y LMDeploy segun menciona la model card; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles. La implementación de referencia de Transformers recomputa el prefijo completo en cada paso de decodificación y espera entradas sin padding, lo que penaliza la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Sage-NCP-Preview-9B (este) | 8,90B | 8.192 | Apache 2.0 | Hugging Face, repo de 17,8 GB | Híbrido Gated DeltaNet + MLA, NCP, idiomas EN/ZH |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se listan modelos similares en la documentacion aportada |

No se han proporcionado datos oficiales de modelos comparables de la misma categoría (tamaño ~9B o misma técnica de predicción de conceptos); no es posible construir una comparativa cuantitativa fiable sin ellos.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento, no ajustado para instrucciones; no se garantiza comportamiento de chat, tool calling ni seguimiento de instrucciones.
- Sesgos: entrenado principalmente sobre inglés y chino, código, ciencia y patentes; se esperan sesgos habituales de corpus web y una cobertura limitada de idiomas distintos del inglés/chino.
- Riesgo de alucinación presente en el resto de tareas de generación; sin RLHF en esta fase no hay optimización explícita para reducirla.
- Ventana de contexto limitada a 8.192 tokens y compartida entre prompt y salida (con `max_new_tokens=24`, el prompt debe quedar en ≤8.168 tokens).
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución; conviene revisar el cumplimiento al derivar modelos o redistribuir pesos.
- La implementación de referencia de Transformers espera entradas sin padding y recomputa el prefijo, lo que impacta en rendimiento; no se documenta cuantización oficial.
- No se documentan capacidades de visión, audio, uso de herramientas ni modo de razonamiento para este checkpoint.
- Datos del repositorio con solo 2 descargas y 0 likes a fecha de 24-12-2026: escasa validación por la comunidad.
- La técnica NCP añade conceptos a nivel de bloque de cuatro tokens; no se publican evaluaciones de su señal frente a next-token prediction puro en otros benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047
- Variante Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Variante Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Variante Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Variante Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Colección de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Checkpoint anterior (step 536.000): https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step536000
- Articulo referenciado en tags: arxiv:2609.10715 (no se incluye URL completa en la informacion proporcionada)
- Requirements del modelo: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047/blob/main/requirements.txt
