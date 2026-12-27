# internlm/Sage-NCP-Preview-9B-Pretrain-step298000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step298000 es un checkpoint de preentrenamiento del modelo denso Sage-NCP-Preview-9B, desarrollado por InternLM (organización open source asociada a Shanghai AI Laboratory). El modelo tiene 8.896.598.298 parámetros y se entrena con un objetivo combinado de predicción del siguiente token y Next Concept Prediction (NCP), una variante que predice representaciones de bloques de cuatro tokens antes de generarlos. Este checkpoint concreto se guardó en el paso 298.000, tras aproximadamente 9,999 billones de tokens de entrenamiento.

La relevancia técnica está en su arquitectura híbrida: mezcla capas Gated DeltaNet (state space lineal) con capas Multi-head Latent Attention (MLA) en bloques de cuatro, e incorpora un módulo codificador, un predictor de conceptos y un decodificador conectados mediante conexiones residuales aprendidas. La ventana de contexto es de 8.192 tokens y el entrenamiento cubre inglés, chino, código fuente, documentos científicos y patentes.

Al ser un checkpoint intermedio de preentrenamiento (no la versión Instruct ni Agent), su utilidad principal es la investigación sobre objetivos de entrenamiento alternativos y la evaluación del escalado durante el preentrenamiento, más que el uso directo en aplicaciones conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Transformer híbrida con Gated DeltaNet + MLA, con encoder de tokens, predictor de conceptos y decoder (`SageNCPForCausalLM`) |
| Parametros totales | 8.896.598.298 (8,90B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (metadatos solo indican pesos BF16; inferencia de referencia en BF16) |
| Idiomas soportados | Inglés (en) y chino (zh) según la model card; la etiqueta del Hub incluye también árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (library: transformers, custom_code) |

Datos adicionales de arquitectura disponibles en la model card:

| Propiedad | Valor |
|---|---|
| Dimensiones ocultas / feed-forward | 4.096 / 12.288 |
| Capas del encoder de tokens | 8 |
| Capas del predictor de conceptos | 16 |
| Capas del decoder de tokens | 8 |
| Gated DeltaNet | 16 cabezas query/key, 32 cabezas value, 128 dimensiones por cabeza |
| MLA | 24 cabezas, rango query 1.536, rango key/value 512 |
| Filas de embedding de tokens | 248.320 |
| Codificación posicional | RoPE, base 10.000.000 |
| Codebooks del predictor de conceptos | 32 codebooks × 128 vectores × 128 dimensiones (vector de concepto de 4.096 dimensiones) |

## Arquitectura y entrenamiento

El modelo usa un esquema de Next Concept Prediction (NCP): cada concepto representa un bloque de cuatro tokens. El encoder promedia los estados ocultos de los tokens 1–4 para formar el primer concepto; el predictor estima la representación de concepto de los tokens 5–8; y el decoder utiliza esa predicción para generar esos cuatro tokens uno a uno. Estructuralmente, cada bloque de cuatro capas contiene tres capas Gated DeltaNet seguidas de una capa MLA, con conexiones residuales aprendidas que mezclan estados entre capas y transportan información del encoder y del predictor al decoder. El predictor de conceptos utiliza 32 codebooks de 128 vectores de 128 dimensiones; una cabeza independiente puntúa los vectores de cada codebook y calcula una suma ponderada, cuya concatenación forma un vector de concepto de 4.096 dimensiones.

El preentrenamiento se realizó sobre texto en inglés y chino, código fuente, documentos científicos y patentes. Cada lote contenía 4.096 secuencias de 8.192 tokens, con un total de aproximadamente 9,999 billones de tokens en este checkpoint (paso 298.000). Se usó Muon para las proyecciones de atención y feed-forward, y Adam para los embeddings de tokens y la cabeza de salida. La pérdida combina entropía cruzada para la predicción de siguiente token, error cuadrático medio para la predicción de concepto y una pérdida de cuantización vectorial. No se documenta en la información disponible si hubo fases posteriores de RLHF o DPO para este checkpoint concreto (es un checkpoint de preentrenamiento; las variantes Instruct, Agent y Blender son modelos derivados separados).

## Capacidades

- Generación de texto autoregresiva en inglés y chino (etiqueta del Hub añade árabe, aunque la model card solo especifica en y zh).
- Modelado de lenguaje sobre código fuente, documentos científicos y patentes, dado el corpus de entrenamiento declarado.
- Capacidad base de responder preguntas de conocimiento (NQ-Open) y evaluación académica en chino (C-Eval), según los benchmarks reportados.
- No hay indicación en la información disponible de soporte de tool calling, function calling, capacidades de agente o modo de razonamiento extendido (etiquetas think) en este checkpoint.
- Sin soporte de visión ni audio según los metadatos disponibles.
- Al ser un checkpoint de preentrenamiento intermedio, no cuenta con ajuste de instrucciones; las capacidades conversacionales formales corresponden a las variantes Instruct/Agent/Blender del mismo proyecto.

## Casos de uso

- Investigación sobre objetivos de entrenamiento alternativos: el checkpoint permite estudiar empíricamente la contribución del objetivo NCP frente a la predicción clásica de siguiente token, comparando su curva de pérdida y métricas a 9,999 billones de tokens con los demás checkpoints de la serie (60.000 a 596.047).
- Evaluación de arquitecturas híbridas SSM + atención: sirve para medir el comportamiento de Gated DeltaNet combinado con MLA en tareas de modelado de lenguaje, útil para grupos que diseñan modelos híbridos eficientes en memoria.
- Punto de partida para fine-tuning experimental: al ser un modelo de 8,9B con licencia Apache 2.0, se puede adaptar mediante SFT o LoRA a dominios específicos (código, patentes, documentación científica en inglés o chino) sin restricciones comerciales.
- Estudio de escalado durante el preentrenamiento: comparar la precisión en C-Eval y NQ-Open entre los diez checkpoints publicados permite analizar saturación y dinámica de aprendizaje a lo largo de 20 billones de tokens.
- Base para destilación o generación de datos sintéticos: el modelo puede generar texto en inglés y chino para construir datasets de entrenamiento de modelos más pequeños, aunque su calidad conversacional será inferior a la de las variantes ajustadas.
- Reproducción de pipelines de preentrenamiento: la combinación de Muon + Adam y la pérdida compuesta (CE + MSE + VQ) documentadas permiten replicar el esquema en otros dominios o tamaños.

## Benchmarks y rendimiento

La model card reporta resultados en C-Eval y NQ-Open para los diez checkpoints de preentrenamiento. El checkpoint de este artículo (paso 298.000) obtiene:

| Step | Tokens (billones) | C-Eval (accuracy, 0–100) | NQ-Open (F1, 0–100) |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 119.000 | 3,993 | 67,01 | 17,49 |
| 179.000 | 6,006 | 69,61 | 18,48 |
| 238.000 | 7,986 | 70,28 | 18,10 |
| **298.000** | **9,999** | **69,99** | **18,58** |
| 358.000 | 12,012 | 72,21 | 19,81 |
| 417.000 | 13,992 | 70,95 | 20,50 |
| 477.000 | 16,005 | 71,10 | 20,40 |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

Detalles de evaluación según la model card: pesos BF16, cinco ejemplos por prompt, escala 0–100. C-Eval cubre 1.346 preguntas de validación en 52 materias, eligiendo la letra de respuesta más probable y promediando accuracy. NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificación greedy y límite de 256 tokens generados, puntuando la primera línea no vacía y tomando el F1 normalizado máximo por pregunta.

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 18 GB solo de pesos (8,9B × 2 bytes), más overhead de caché KV y activaciones; en la práctica se requiere una GPU con 24 GB o más para contexto largo.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9–10 GB de pesos; en 4 bits, aproximadamente 5–6 GB (no se ofrecen cuantizaciones oficiales en la información disponible; requeriría convertir desde safetensors).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs consumer de 12–16 GB solo con cuantización.
- Cabe en GPU consumer: sí, en RTX 4090/3090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB solo con cuantización.
- Opciones de despliegue: LMDeploy y vLLM están documentados en la model card; también es compatible con Transformers 5.18.0 (implementación de referencia en Python, no optimizada, que recalcula el prefijo completo en cada paso de decodificación). La compatibility con llama.cpp u Ollama no está confirmada en la información disponible, dado el código personalizado (`custom_code`).
- Latencia y throughput: no disponibles en la información proporcionada. La inferencia de referencia con Transformers se describe como costosa porque recalcula el prefijo completo en cada paso.

## Comparativa con modelos similares

No se proporcionan datos comparativos con modelos de la misma categoría en la información disponible. La model card solo enlaza a las variantes del mismo proyecto (Base, Instruct, Agent, Blender y PretrainMerge). Se puede indicar como referencia estructural que el modelo tiene 8,9B parámetros, contexto de 8.192 tokens y licencia Apache 2.0, pero no hay cifras de rendimiento de terceros en los materiales facilitados.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sage-NCP-Preview-9B-Pretrain-step298000 | 8,90B | 8.192 | Apache 2.0 | Checkpoint intermedio de preentrenamiento |
| Sage-NCP-Preview-9B-Base | No disponible | No disponible | Apache 2.0 | Modelo base combinado de tres checkpoints de mid-training |
| Sage-NCP-Preview-9B-Instruct | No disponible | No disponible | Apache 2.0 | Variante ajustada a instrucciones |
| Sage-NCP-Preview-9B-Agent | No disponible | No disponible | Apache 2.0 | Variante orientada a agentes |
| Sage-NCP-Preview-9B-Blender | No disponible | No disponible | Apache 2.0 | Variante adicional del proyecto |

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento intermedio (paso 298.000 de 596.047): su rendimiento en tareas de instrucción o conversación es inferior al de las variantes Base, Instruct, Agent y Blender, y no debe usarse directamente en producción para asistencia conversacional.
- Riesgo de alucinación propio de un modelo base: no ha pasado por RLHF ni ajuste de instrucciones en este checkpoint, por lo que puede generar contenido plausible pero incorrecto.
- Contexto limitado a 8.192 tokens, inferior a modelos contemporáneos con ventanas de 32K–128K; la model card advierte que prompt y completación comparten esa ventana (con `max_new_tokens=24`, el prompt debe quedar en 8.168 tokens o menos).
- Idiomas principales solo inglés y chino según la model card; la etiqueta del Hub incluye árabe, lo que puede indicar exposición parcial pero no rendimiento garantizado.
- La implementación de referencia en Transformers exige entradas sin padding y recalcula el prefijo completo en cada paso de decodificación, lo que genera alta latencia; para producción hay que usar LMDeploy o vLLM.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero al emplear `custom_code` conviene auditar el código personalizado antes de desplegarlo.
- Sesgos conocidos: no documentados en la información disponible; al haberse entrenado sobre texto web, código y patentes, es esperable que reproduzca sesgos presentes en esas fuentes, pero no hay análisis publicado en los materiales facilitados.
- La cuantización no está oficialmente soportada; cualquier conversión a GGUF o formatos de 4/8 bits requeriría trabajo adicional y puede degradar el comportamiento del predictor de conceptos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step298000
- Variante Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Variante Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Variante Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Variante Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Colección de checkpoints Sage-NCP-Preview-9B: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Archivo de requisitos: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step298000/blob/main/requirements.txt
- Referencia arXiv citada en metadatos: arxiv:2609.10715 (no se incluye URL directa en la información proporcionada)
