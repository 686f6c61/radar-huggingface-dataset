# internlm/Sage-NCP-Preview-9B-Pretrain-step119000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step119000 es un checkpoint de preentrenamiento de un modelo de lenguaje denso de 8,90B parámetros desarrollado por InternLM (Shanghai AI Laboratory). El modelo emplea un esquema de entrenamiento combinado de predicción del siguiente token (next-token prediction) y Next Concept Prediction (NCP), una innovación que añade un predictor de conceptos a nivel de bloques de cuatro tokens. Este checkpoint concreto corresponde al paso 119.000 de preentrenamiento, tras aproximadamente 3,993 billones de tokens procesados.

La arquitectura es híbrida y notablemente distinta de un transformer estándar: un codificador de tokens (8 capas), un predictor de conceptos (16 capas) y un decodificador de tokens (8 capas), con bloques de tres capas Gated DeltaNet seguidas de una capa de Multi-head Latent Attention (MLA) y conexiones residuales aprendidas. La ventana de contexto es de 8.192 tokens, con codificación posicional RoPE (base 10.000.000).

Es relevante ahora porque forma parte de la colección Sage-NCP-Preview-9B, que incluye variantes Base, Instruct, Agent y Blender, y porque el checkpoint publica resultados de C-Eval (67,01) y NQ-Open (17,49) que permiten seguir la curva de aprendizaje a lo largo de la ejecución completa de preentrenamiento (20 billones de tokens). La licencia es Apache 2.0, lo que facilita su uso comercial y experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM (híbrida: Gated DeltaNet + MLA, con encoder/predictor/decoder) |
| Parámetros totales | 8,90B (8.896.598.298 según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | no disponible (el checkpoint se distribuye en BF16/safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

Otras especificaciones de arquitectura proporcionadas por el autor:

| Propiedad | Valor |
|---|---|
| Dimensiones hidden / feed-forward | 4.096 / 12.288 |
| Gated DeltaNet | 16 cabezas query/key, 32 cabezas value, 128 dimensiones por cabeza |
| MLA | 24 cabezas, query rank 1.536, key/value rank 512 |
| Filas de embedding de tokens | 248.320 |
| Codificación posicional | RoPE, base 10.000.000 |
| Módulos | Token encoder (8 capas), Concept predictor (16 capas), Token decoder (8 capas) |
| Codebooks del predictor | 32 codebooks, 128 vectores de 128 dimensiones cada uno (concept vector de 4.096 dimensiones) |

## Arquitectura y entrenamiento

Sage-NCP-Preview-9B combina next-token prediction con Next Concept Prediction (NCP). Cada concepto representa un bloque de cuatro tokens: el codificador promedia los hidden states de los tokens 1-4 para formar el primer concepto, el predictor estima la representación del concepto de los tokens 5-8, y el decodificador usa esa predicción para generar esos cuatro tokens uno a uno. Cada bloque de cuatro capas consta de tres capas Gated DeltaNet seguidas de una capa MLA, y hay conexiones residuales aprendidas que mezclan estados entre capas y transportan información del codificador y del predictor al decodificador. El predictor de conceptos utiliza 32 codebooks, cada uno con 128 vectores de 128 dimensiones; una cabeza separada puntúa los vectores de cada codebook y calcula una suma ponderada, cuya concatenación produce un vector de concepto de 4.096 dimensiones.

El preentrenamiento se realizó sobre texto en inglés y chino, código fuente, documentos científicos y patentes. Cada batch contenía 4.096 secuencias de 8.192 tokens (33.554.432 tokens por actualización). Se usó el optimizador Muon para las matrices de proyección de atención y feed-forward, y Adam para los embeddings de tokens y la cabeza de salida. La función de pérdida combina cross-entropy para next-token prediction, mean squared error para next-concept prediction y una pérdida de cuantización vectorial. Este checkpoint corresponde al paso 119.000, tras unos 3,993 billones de tokens. Los pesos de los pasos 584.000, 588.000, 592.000 y 596.047 se promediaron para producir PretrainMerge, punto de partida del mid-training; el modelo Base combina tres checkpoints de esa fase posterior.

## Capacidades

- Generación de texto en inglés y chino como modelo base de preentrenamiento.
- Razonamiento y conocimiento general evaluados mediante C-Eval (52 asignaturas, 1.346 preguntas de validación) y NQ-Open (3.610 preguntas sin pasajes recuperados).
- Modelado de código fuente, documentos científicos y patentes incluidos en el corpus de entrenamiento, aunque es un checkpoint de preentrenamiento sin ajuste específico documentado para generación de código.
- Capacidad de predicción a nivel de concepto (NCP) con bloques de cuatro tokens como unidad de representación.
- No es un modelo instruct: no se documentan capacidades de tool calling, function calling, agentes o multi-step reasoning en este checkpoint.
- No se documentan capacidades de visión, audio ni modo thinking.
- Ventana de contexto de 8.192 tokens compartida entre prompt y completion.

## Casos de uso

- Investigación en arquitecturas híbridas: el checkpoint permite reproducir y analizar el esquema NCP (encoder 8 capas + predictor 16 capas + decoder 8 capas) en comparación con transformers densos estándar de tamaño similar, usando el código de Transformers con custom_code.
- Estudio de curvas de escalado: al existir diez checkpoints a intervalos de aproximadamente dos billones de tokens, se puede trazar la evolución de C-Eval y NQ-Open y analizar el efecto del número de tokens en tareas de conocimiento y QA.
- Fine-tuning posterior: servir como base para mid-training o SFT en inglés y chino, dado que la licencia Apache 2.0 lo permite y que el autor publica variantes Base, Instruct, Agent y Blender derivadas de esta familia.
- Evaluación de decodificación especulativa o de módulos predictivos: el predictor de conceptos puede estudiarse como mecanismo de anticipación de tokens y compararse con técnicas de draft model en pipelines de generación.
- Generación de texto libre en entornos académicos con requisitos de contexto moderados (hasta 8.168 tokens de prompt si se generan 24 tokens nuevos), por ejemplo resúmenes o continuaciones de documentos técnicos.
- Procesado de documentación científica y patentes en inglés o chino: el corpus de entrenamiento incluye explícitamente estos dominios, lo que lo hace adecuado para experimentos de modelado de lenguaje de dominio en esos idiomas.
- Referencia para ingeniería de librerías: el modelo depende de flash-linear-attention y fla-core, por lo que sirve para validar implementaciones de Gated DeltaNet y MLA en versiones concretas de Transformers y PyTorch.

## Benchmarks y rendimiento

Resultados publicados por el autor para este checkpoint (paso 119.000, 3,993 billones de tokens). BF16, cinco ejemplos por prompt, escala 0-100.

| Benchmark | Métrica | Valor |
|---|---|---|
| C-Eval | Accuracy (1.346 preguntas, 52 asignaturas) | 67,01 |
| NQ-Open | F1 (3.610 preguntas, greedy, máx. 256 tokens) | 17,49 |

Detalles de evaluación indicados: en C-Eval se elige la letra de respuesta más probable, se desempatan en orden de opción y se promedia la accuracy; en NQ-Open se puntúa la primera línea no vacía generada y se toma el mayor F1 normalizado entre respuestas de referencia.

Evolución a lo largo del preentrenamiento (extracto; diez checkpoints en total):

| Paso | Tokens (billones) | C-Eval accuracy | NQ-Open F1 |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 119.000 (este) | 3,993 | 67,01 | 17,49 |
| 179.000 | 6,006 | 69,61 | 18,48 |
| 238.000 | 7,986 | 70,28 | 18,10 |
| 298.000 | 9,999 | 69,99 | 18,58 |
| 358.000 | 12,012 | 72,21 | 19,81 |
| 417.000 | 13,992 | 70,95 | 20,50 |
| 477.000 | 16,005 | 71,10 | 20,40 |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. En BF16, un modelo de 8,9B parámetros requiere aproximadamente 18 GB solo para pesos, más memoria para activaciones y caché KV; en cuantizaciones de 8 bits o 4 bits se reduciría a rangos del orden de 9-10 GB y 5-6 GB respectivamente, pero el autor no documenta cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: se requiere una GPU CUDA con soporte BF16 (linguistically indicado por el autor). No se especifican modelos concretos.
- Encaje en GPU consumer: no disponible; no se documenta de forma explícita, aunque por tamaño cabría en GPUs con 24 GB o más en BF16 con cuidado en la gestión de activaciones.
- Opciones de despliegue: Transformers con custom_code (torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1, fla-core 0.5.1) y LMDeploy, mencionado en la model card. No se documentan llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se indica que la implementación de Transformers espera entradas sin padding y recalcula el prefijo completo en cada paso de decodificación, lo que implica un coste computacional elevado en generación larga.
- Restricción de contexto: prompt y completion comparten los 8.192 tokens; con max_new_tokens=24, el prompt debe mantenerse en 8.168 tokens o menos.

## Comparativa con modelos similares

No se dispone en la información proporcionada de benchmarks comparativos frente a otros modelos de la misma categoría. La familia Sage-NCP-Preview-9B del propio autor ofrece alternativas directas:

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sage-NCP-Preview-9B-Pretrain-step119000 | 8,90B | 8.192 | Apache 2.0 | Checkpoint de preentrenamiento (3,993B tokens) |
| Sage-NCP-Preview-9B-Base | no disponible | no disponible | Apache 2.0 | Variante base tras mid-training |
| Sage-NCP-Preview-9B-Instruct | no disponible | no disponible | Apache 2.0 | Variante ajustada para instrucciones |
| Sage-NCP-Preview-9B-Agent | no disponible | no disponible | Apache 2.0 | Variante orientada a agentes |
| Sage-NCP-Preview-9B-Blender | no disponible | no disponible | Apache 2.0 | Variante adicional de la colección |

Comparativa con modelos de otros desarrolladores: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento, no un modelo instruct: no se ha ajustado para seguir instrucciones, tool calling ni comportamiento de agente.
- Idiomas limitados a inglés y chino; no hay soporte documentado para otros idiomas.
- Ventana de contexto de 8.192 tokens, inferior a la de muchos modelos actuales de tamaño similar.
- La implementación de Transformers recalcula el prefijo completo en cada paso de decodificación y exige entradas sin padding, lo que degrada la latencia en producciones con prompts largos o batching.
- Riesgo de alucinación: como modelo base, no incorpora mecanismos documentados de mitigación (RLHF/DPO no se mencionan en la información disponible).
- Sesgos: no se documentan análisis de sesgos; el corpus (texto, código, ciencia, patentes en inglés y chino) puede introducir sesgos de dominio y culturales.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las dependencias (flash-linear-attention, fla-core) y el código custom_code, que pueden tener sus propias condiciones.
- Requiere versiones muy concretas de dependencias (torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1, fla-core 0.5.1), lo que puede complicar la integración en entornos con versiones fijadas.
- El autor advierte explícitamente de que el prompt y la completion comparten ventana: con max_new_tokens=24 el prompt no debe superar 8.168 tokens.
- El checkpoint se corresponde con un paso concreto (119.000) y no representa el rendimiento final de la familia; los resultados de C-Eval (67,01) y NQ-Open (17,49) son inferiores a los de checkpoints posteriores del mismo entrenamiento (hasta 73,40 y 21,62).

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step119000
- Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Colección completa: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Checkpoint paso 60.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step060000
- Checkpoint paso 179.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step179000
- Checkpoint paso 238.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step238000
- Checkpoint paso 298.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step298000
- Checkpoint paso 358.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step358000
- Checkpoint paso 417.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step417000
- Checkpoint paso 477.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step477000
- Checkpoint paso 536.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step536000
- Checkpoint paso 596.047: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047
- Requisitos: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step119000/blob/main/requirements.txt
- Paper de referencia (arXiv:2609.10715): https://arxiv.org/abs/2609.10715
