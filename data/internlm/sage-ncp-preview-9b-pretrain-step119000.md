# internlm/Sage-NCP-Preview-9B-Pretrain-step119000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step119000 es un checkpoint intermedio de preentrenamiento del modelo Sage-NCP-Preview-9B, desarrollado por InternLM (Shanghai AI Laboratory). Se trata de un modelo denso de 8,90B parámetros entrenado conjuntamente con predicción del siguiente token y Next Concept Prediction (NCP), una innovación que predice representaciones de bloques de cuatro tokens antes de decodificarlos individualmente.

Este checkpoint concreto corresponde al paso 119.000 del preentrenamiento, tras aproximadamente 3,993 billones de tokens procesados de texto en inglés y chino, código fuente, documentos científicos y patentes. No es un modelo final ni ajustado para instrucciones: es una instantánea de la evolución del entrenamiento, útil para investigadores que quieran analizar la dinámica de convergencia del paradigma NCP.

Su relevancia radica en dos factores: la arquitectura híbrida que combina capas Gated DeltaNet con Multi-head Latent Attention (MLA) y un predictor de conceptos con cuantización vectorial de 32 codebooks, y la ventana de contexto de 8.192 tokens con RoPE base 10.000.000. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM (híbrida: Gated DeltaNet + MLA, con encoder/predictor/decoder de conceptos) |
| Parámetros totales | 8,90B (8.896.598.298 según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | No disponible (el checkpoint se publica en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) y chino (zh); la model card menciona datos de entrenamiento en inglés y chino, código, ciencia y patentes |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,8 GB) |

Especificaciones adicionales de arquitectura:

| Propiedad | Valor |
|---|---|
| Dimensiones ocultas / feed-forward | 4.096 / 12.288 |
| Capas Gated DeltaNet | 16 cabezas query/key, 32 cabezas value, 128 dimensiones por cabeza |
| Capas MLA | 24 cabezas, rango query 1.536, rango key/value 512 |
| Filas de embedding de tokens | 248.320 |
| Codificación posicional | RoPE, base 10.000.000 |
| Composición por bloque de 4 capas | 3 capas Gated DeltaNet + 1 capa MLA |
| Módulos | Token encoder (8 capas), concept predictor (16 capas), token decoder (8 capas) |
| Codebooks NCP | 32 codebooks, 128 vectores de 128 dimensiones cada uno; vector de concepto de 4.096 dimensiones |

## Arquitectura y entrenamiento

Sage-NCP-Preview-9B es un transformer híbrido denso que combina dos mecanismos de atención/estado: Gated DeltaNet (un modelo de estado lineal con puertas) y Multi-head Latent Attention (MLA), organizados en bloques de cuatro capas con tres capas Gated DeltaNet seguidas de una capa MLA. Las conexiones residuales aprendidas mezclan estados entre capas y transportan información desde el encoder y el predictor hasta el decoder.

La innovación central es el paradigma Next Concept Prediction (NCP): cada concepto representa un bloque de cuatro tokens. El encoder promedia los estados ocultos de los tokens 1–4 para formar el primer concepto; el predictor estima la representación del concepto de los tokens 5–8; y el decoder utiliza esa predicción para generar esos cuatro tokens uno a uno. El predictor emplea 32 codebooks de 128 vectores de 128 dimensiones cada uno, con una cabeza separada que puntúa los vectores de cada codebook y calcula una suma ponderada; la concatenación de las 32 sumas produce un vector de concepto de 4.096 dimensiones. La función de pérdida combina entropía cruzada para next-token prediction, error cuadrático medio para next-concept prediction y una pérdida de cuantización vectorial.

El preentrenamiento se realizó con lotes de 4.096 secuencias de 8.192 tokens. Se empleó Muon como optimizador para las matrices de proyección de atención y feed-forward, y Adam para los embeddings de tokens y la cabeza de salida. Este checkpoint (paso 119.000) corresponde a unos 3,993 billones de tokens, calculados a razón de 33.554.432 tokens por actualización. Existen diez checkpoints en la colección que cubren el entrenamiento completo hasta 20 billones de tokens; el modelo final PretrainMerge se obtuvo promediando los pasos 584.000, 588.000, 592.000 y 596.047.

## Capacidades

- Generación de texto en inglés y chino, con soporte de relleno de texto libre en modo de continuación.
- Razonamiento de base enciclopédica (evaluado con C-Eval y NQ-Open en la model card).
- Capacidad incipiente de modelado de código y documentos científicos/patentes, por la composición del dataset de entrenamiento.
- No dispone de soporte documentado de tool calling / function calling (es un checkpoint de preentrenamiento sin ajuste para instrucciones).
- No documenta capacidades de agentes, multi-step reasoning, visión ni audio.
- No documenta thinking mode ni etiquetas think.
- El modelo base (también disponible en la colección) ha servido de punto de partida para versiones Instruct, Agent y Blender, pero este checkpoint concreto no está ajustado por instrucciones.

## Casos de uso

- Investigación sobre mecanismos de predicción de conceptos: este checkpoint permite estudiar la evolución de la pérdida de NCP y del rendimiento en tareas de comprensión respecto a checkpoints anteriores y posteriores (por ejemplo, el paso 179.000 o el 358.000), analizando la dinámica de convergencia del paradigma.
- Evaluación comparativa de arquitecturas híbridas lineal/atención: útil para medir cómo rinde una mezcla Gated DeltaNet + MLA frente a transformers densos estándar del mismo tamaño en tareas de modelado de lenguaje, sobre todo en ventanas de 8.192 tokens.
- Generación libre de texto en inglés y chino en aplicaciones donde no se requiere seguir instrucciones, como completado de documentos o generación de corpus sintéticos para pruebas.
- Base para ajuste fino posterior: al ser un checkpoint de preentrenamiento, puede servir de punto de partida para experimentos de SFT o DPO en dominios específicos, aunque el autor recomienda partir del modelo Base o del PretrainMerge.
- Análisis de sesgos y calidad en modelos en etapas tempranas: permite observar cómo las capacidades emergen a lo largo del entrenamiento (3,993 billones de tokens) y comparar con checkpoints más maduros.
- Generación de datos de entrenamiento para tareas de modelado de lenguajes de bajo recurso mediante completado controlado, aprovechando la ventana de 8.192 tokens y la tokenización de 248.320 filas.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados con pesos BF16, cinco ejemplos por prompt, escala 0–100). C-Eval cubre las 1.346 preguntas de validación de 52 materias; NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificación greedy y límite de 256 tokens generados.

| Paso | Tokens (billones) | C-Eval accuracy | NQ-Open F1 |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| **119.000 (este)** | **3,993** | **67,01** | **17,49** |
| 179.000 | 6,006 | 69,61 | 18,48 |
| 238.000 | 7,986 | 70,28 | 18,10 |
| 298.000 | 9,999 | 69,99 | 18,58 |
| 358.000 | 12,012 | 72,21 | 19,81 |
| 417.000 | 13,992 | 70,95 | 20,50 |
| 477.000 | 16,005 | 71,10 | 20,40 |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB para pesos (17,8 GB de repo) más overhead de activaciones y KV cache; en cuantización de 8 bits rondaría los 9–10 GB y en 4 bits los 5–6 GB (no se publican cuantizaciones oficiales).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 24 GB para BF16; GPU consumer superiores a 16 GB son suficientes en cuantización 8 bits o inferior.
- Cabe en GPU consumer como RTX 4090 (24 GB) en BF16 con margen ajustado, y cómodamente en cuantizaciones de 8 o 4 bits.
- Opciones de despliegue documentadas: Transformers (con `torch==2.9.1`, `transformers==5.18.0`, `accelerate==1.12.0`, `flash-linear-attention==0.5.1`, `fla-core==0.5.1`), LMDeploy y vLLM (la model card incluye secciones específicas para ambos).
- Latencia y throughput estimados: no disponible; la model card no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos de la misma categoría en la información disponible. Como referencia interna del propio autor, el modelo dispone de la colección Sage-NCP-Preview-9B con las variantes Base, Instruct, Agent, Blender y PretrainMerge, todas con 8,90B parámetros y licencia Apache 2.0, que representan fases posteriores de entrenamiento y ajuste.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Sage-NCP-Preview-9B-Pretrain-step119000 | 8,90B | 8.192 | Apache 2.0 | HF InternLM |
| Sage-NCP-Preview-9B-Base | 8,90B | 8.192 | Apache 2.0 | HF InternLM |
| Sage-NCP-Preview-9B-Instruct | 8,90B | 8.192 | Apache 2.0 | HF InternLM |
| Sage-NCP-Preview-9B-Agent | 8,90B | 8.192 | Apache 2.0 | HF InternLM |
| Sage-NCP-Preview-9B-PretrainMerge | 8,90B | 8.192 | Apache 2.0 | HF InternLM |
| Otros modelos 8–9B (Llama 3 8B, Qwen 2.5 9B, etc.) | ~8–9B | 128K | propia | — |

Las filas de terceros no contienen datos comparados; se listan únicamente como categoría de referencia y requieren verificación con la documentación de cada modelo.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento en un paso intermedio (119.000 de 596.047), no un modelo final: su rendimiento en tareas de instrucción y diálogo es limitado comparado con los modelos Base o Instruct.
- No está ajustado con RLHF, DPO ni SFT; no debe usarse directamente en producción como asistente conversacional.
- Riesgo de alucinación elevado respecto a modelos post-pretraining: el modelo puede generar contenido plausible pero falso, como es esperable en un modelo de lenguaje sin ajuste posterior.
- Sesgos conocidos: los datos de entrenamiento son en inglés, chino, código, documentos científicos y patentes; esto puede introducir sesgos de dominio y limitar la cobertura cultural y lingüística.
- Limitación de contexto: 8.192 tokens, inferior a los 128K–1M habituales en modelos modernos de 8–9B; no apta para tareas que requieran ventanas más largas sin truncar o trocear.
- Limitación idiomática: solo inglés y chino; no se documenta rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales significativas.
- Requiere código personalizado (`custom_code`) y la librería `flash-linear-attention`, además de versiones muy específicas de torch y transformers; la implementación en Transformers es limitada (espera entradas sin padding y recomputa el prefijo completo en cada paso de decodificación), lo que penaliza el rendimiento en producción frente a LMDeploy o vLLM.
- Estado de disponibilidad: el modelo tiene 163 descargas y 0 likes en el momento del registro, lo que indica baja adopción —posiblemente al ser un checkpoint intermedio y un modelo muy reciente (creado el 22 de diciembre de 2026).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step119000
- Modelo Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Modelo Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Modelo Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Modelo Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Colección de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Arquitectura y paper (arXiv 2609.10715): https://arxiv.org/abs/2609.10715
- Requisitos: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step119000/blob/main/requirements.txt
