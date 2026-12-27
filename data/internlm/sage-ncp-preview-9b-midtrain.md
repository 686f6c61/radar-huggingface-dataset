# internlm/Sage-NCP-Preview-9B-Midtrain

## Resumen

Sage-NCP-Preview-9B-Midtrain es un checkpoint intermedio de la familia Sage-NCP-Preview-9B, desarrollada por InternLM (organización `internlm` en Hugging Face). Se trata de un modelo de lenguaje de 8.896.598.298 parámetros (aproximadamente 8,90B) orientado a generación de texto, cuyo rasgo diferencial es combinar la predicción del siguiente token con Next Concept Prediction (NCP), un mecanismo que predice representaciones de bloques de cuatro tokens antes de decodificarlos.

El modelo se publica como checkpoint del paso 96.000 de la fase de mid-training, inicializada a partir de PretrainMerge (media de pesos de los pasos 584.000, 588.000, 592.000 y 596.047 del pretraining). El contexto nativo es de 8.192 tokens, con una única ventana compartida entre prompt y completion. Los idiomas declarados son inglés y chino.

Su relevancia actual reside en que es una arquitectura híbrida de pilas recurrentes (Gated DeltaNet) y atención (Multi-head Latent Attention), con una ventana de contexto de 8K y requisitos de entrenamiento por actualización muy concretos (4.096 secuencias de 8.192 tokens, aproximadamente 3,22 trillones de posiciones de token en 96.000 actualizaciones). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM: encoder de tokens (8 capas) + predictor de conceptos (16 capas) + decoder de tokens (8 capas); bloques de 4 capas con 3 Gated DeltaNet y 1 MLA |
| Parámetros totales | 8.896.598.298 (8,90B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (ventana compartida entre prompt y completion) |
| Tipos de cuantización | no disponible (los pesos publicados están en BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,8 GB) |

Especificaciones del modelo detalladas en la model card:

| Propiedad | Valor |
|---|---|
| Dimensiones hidden / feed-forward | 4.096 / 12.288 |
| Gated DeltaNet | 16 cabezas query/key, 32 cabezas value, 128 dimensiones por cabeza |
| MLA | 24 cabezas, query rank 1.536, key/value rank 512 |
| Filas de embedding de tokens | 248.320 |
| Codificación posicional | RoPE, base 10.000.000 |
| Codebooks de conceptos | 32 codebooks × 128 vectores × 128 dimensiones |
| Vector de concepto | 4.096 dimensiones (concatenación de 32 sumas ponderadas) |

## Arquitectura y entrenamiento

Sage combina la predicción del siguiente token con Next Concept Prediction (NCP). Cada concepto representa un bloque de cuatro tokens: el encoder promedia los estados ocultos de los tokens 1–4 para formar el primer concepto, el predictor de conceptos estima la representación del concepto de los tokens 5–8, y el decoder utiliza esa predicción para generar esos cuatro tokens uno a uno. La pila se organiza en tres módulos: token encoder (8 capas, una embedding por token), concept predictor (16 capas, un estado agrupado por cada cuatro tokens) y token decoder (8 capas, que recibe estados de token y predicciones de concepto alineadas de forma causal). Cada bloque de cuatro capas está formado por tres capas Gated DeltaNet seguidas de una capa Multi-head Latent Attention (MLA), con conexiones residuales aprendidas que mezclan estados entre capas y trasladan información del encoder y del predictor al decoder.

En cuanto al entrenamiento, el mid-training se inicializó desde PretrainMerge (media de los pesos de los pasos de pretraining 584.000, 588.000, 592.000 y 596.047, en proporciones iguales) y se conservó el estado del optimizador del paso 596.047 del pretraining. El contador de pasos se reinició a cero para el mid-training. Cada actualización procesó 4.096 secuencias de 8.192 tokens, lo que equivale a aproximadamente 3,22 trillones de posiciones de token a lo largo de 96.000 actualizaciones, incluyendo padding. La longitud de secuencia se mantuvo en 8.192 tokens y se incrementó la proporción de datos de código, matemáticas y preguntas de STEM. No se menciona en la información disponible el uso de RLHF o DPO para este checkpoint.

## Capacidades

- Generación de texto en inglés y chino, con pipeline `text-generation`.
- Razonamiento y conocimiento de dominio evaluado mediante C-Eval (52 asignaturas) y NQ-Open.
- Capacidades de código, matemáticas y STEM reforzadas durante el mid-training por la mayor proporción de esos datos.
- Predicción conceptual (NCP) como mecanismo propio de generación: predice bloques de cuatro tokens antes de decodificarlos.
- Instrucciones y conversación: el modelo se etiqueta como `conversational`, con variantes Instruct, Agent y Blender en la misma colección.
- Soporte de tool calling / function calling: no está documentado de forma explícita para este checkpoint; las variantes Agent sugieren que sí existe en la familia, pero el detalle no está disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint concreto; existe una variante Agent en la colección.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Generación de texto en inglés y chino en pipelines de publicación de contenidos, aprovechando el soporte bilingüe declarado y el formato safetensors estándar de Transformers.
- Evaluación y experimentación académica sobre Next Concept Prediction: el modelo permite reproducir la comparación entre PretrainMerge y Midtrain con los protocolos publicados (C-Eval y NQ-Open).
- Clasificación y respuesta a preguntas en chino: el C-Eval de 70,95 en la variante Midtrain lo hace utilizable en tareas de selección de opción múltiple sobre conocimiento general y disciplinar.
- Investigación sobre arquitecturas híbridas (Gated DeltaNet + MLA) con 8.192 tokens de contexto, útil para comparar el coste y el rendimiento de recurrencia frente a atención pura.
- Fine-tuning posterior sobre dominio vertical en inglés o chino partiendo de un checkpoint de mid-training con contexto de 8K, dejando el ajuste fino específico para la tarea de destino.
- Generación asistida con longitudes cortas: la recomendación del autor de `max_new_tokens=24` con prompt inferior a 8.168 tokens encaja en tareas de completado breve (por ejemplo, finalizar frases técnicas o enlaces cortos).
- Base para desarrollo de variantes conversacionales o de agente, dado que la colección incluye checkpoints Instruct, Agent y Blender de la misma familia.

## Benchmarks y rendimiento

La model card publica una comparación entre PretrainMerge y el checkpoint Midtrain, usando pesos BF16 y cinco ejemplos por prompt, con métricas en escala 0–100.

| Checkpoint | C-Eval accuracy | NQ-Open F1 |
|---|---:|---:|
| PretrainMerge | 73,63 | 22,62 |
| Midtrain | 70,95 | 24,84 |

Detalles del protocolo: C-Eval cubre las 1.346 preguntas de validación en 52 asignaturas; se eligió la letra de respuesta más probable, desempatando por orden de opción y promediando la accuracy. NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificación greedy y límite de 256 tokens generados; se puntuó la primera línea no vacía y se tomó el F1 de tokens normalizado más alto entre las respuestas de referencia.

No se han publicado otros resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni comparativas con otros modelos).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 de 8,90B parámetros, el peso en memoria ronda los 17,8 GB (tamaño del repo 17,8 GB); se necesita margen adicional para activaciones, caché y estados recurrentes. No se publican cifras de VRAM por cuantización.
- GPU recomendadas: el autor indica una GPU CUDA con soporte BF16; el modelo se carga con `device_map={"": "cuda:0"}` y `dtype=torch.bfloat16`. GPU de referencia para cargar pesos BF16 + estado: A100 80 GB, H100 80 GB, RTX 4090 24 GB (ajustado, con tensores en BF16 y activaciones reducidas).
- ¿Cabe en GPU consumer?: el tamaño de pesos BF16 (~17,8 GB) deja margen limitado en GPUs de 24 GB como la RTX 4090; en GPUs de 16 GB no cabe en BF16 sin cuantizar.
- Requisitos de software concreto: Python 3.12, `torch==2.9.1`, `transformers==5.18.0`, `accelerate==1.12.0`, `flash-linear-attention==0.5.1`, `fla-core==0.5.1`; también se indican opciones de entorno `SAGE_NCP_*` para desactivar kernels (TE_RMS, TE_MLA_PROJ, GDN_TE_OUT_NORM, TE_MLP_FC1, MLA_TE_INPUT_NORM, TE_FINAL_NORM, FA3, COMPILE_CROSS_ROUTER) y usar las rutas PyTorch empaquetadas.
- Opciones de despliegue: Transformers (quick start con `trust_remote_code=True`), LMDeploy (sección de inferencia con LMDeploy) y vLLM (sección de inferencia con vLLM en la model card). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Observación importante de rendimiento: la implementación de Transformers espera entradas sin padding y recomputa el prefijo completo en cada paso de decodificación (recomendación de usar `use_cache=False`). Para `max_new_tokens=24`, el prompt debe mantenerse en 8.168 tokens o menos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información disponible. Los únicos datos de contraste son entre checkpoints de la misma familia:

| Modelo / checkpoint | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sage-NCP-Preview-9B-Midtrain | 8,90B | 8.192 | Apache 2.0 | Hugging Face |
| Sage-NCP-Preview-9B-PretrainMerge | no disponible | 8.192 | Apache 2.0 | Hugging Face |
| Sage-NCP-Preview-9B-Base | no disponible | 8.192 | Apache 2.0 | Hugging Face |
| Sage-NCP-Preview-9B-Instruct / Agent / Blender | no disponible | 8.192 | Apache 2.0 | Hugging Face (colección) |

No se documentan terceros modelos comparables en la información proporcionada, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan explícitamente, pero el modelo solo soporta inglés y chino, de modo que su comportamiento en otros idiomas está sin evaluar.
- Riesgo de alucinación: en NQ-Open el F1 de la variante Midtrain es 24,84 sobre preguntas sin pasajes recuperados, un valor bajo que indica capacidad limitada de respuesta cerrada y riesgo alto de fabricación cuando no hay contexto.
- Contexto limitado: la ventana de 8.192 tokens se comparte entre prompt y completion; el propio autor recomienda prompts de hasta 8.168 tokens con `max_new_tokens=24`.
- Recomputo del prefijo en cada paso en la implementación de Transformers: implica coste cuadrático durante la generación y desaconseja este path para producción de alto throughput.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con cumplimiento de condiciones de atribución y aviso; se debe incluir la licencia en redistribuciones.
- Requiere `trust_remote_code=True` y código propio (`custom_code`), lo que implica revisar y auditar el código remoto antes de despliegue en producción.
- Es un checkpoint intermedio (Midtrain, paso 96.000) de una colección "Preview": no existe evidencia publicada de estabilidad para producción ni de resultados de benchmarks generales.
- Dependencias de software muy concretas y recientes (`transformers==5.18.0`, `torch==2.9.1`, Flash Linear Attention 0.5.1); la incompatibilidad de versiones puede romper la carga o los kernels opcionales.
- El modelo no declara cuantizaciones probadas ni tarifas de rendimiento publicadas, por lo que las estimaciones de despliegue en GPUs consumer deben verificarse experimentalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Midtrain
- Checkpoint Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Checkpoint Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Checkpoint Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Checkpoint Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Checkpoint PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Colección de la familia Sage-NCP-Preview-9B: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Requisitos (`requirements.txt`): https://huggingface.co/internlm/Sage-NCP-Preview-9B-Midtrain/blob/main/requirements.txt
- Artículo arXiv (referencia 2609.10715 citada en los tags del Hub; enlace construido a partir del identificador: https://arxiv.org/abs/2609.10715)
- Repositorio flash-linear-attention (dependencia citada): https://huggingface.co/internlm/Sage-NCP-Preview-9B-Midtrain (no se incluye enlace externo confirmado en la información disponible)
