# internlm/Sage-NCP-Preview-9B-Pretrain-step298000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step298000 es un checkpoint de preentrenamiento del modelo denso Sage-NCP-Preview-9B, desarrollado por InternLM (organización `internlm`). Se trata de un modelo de lenguaje de 8,90 mil millones de parámetros entrenado con predicción de siguiente token combinada con Next Concept Prediction (NCP), una innovación que predice representaciones vectoriales de bloques de cuatro tokens antes de generarlos. Este checkpoint concreto se guardó en el paso 298.000 de preentrenamiento, tras aproximadamente 9,999 billones de tokens.

El modelo emplea una arquitectura híbrida de 32 capas que combina Gated DeltaNet y Multi-head Latent Attention (MLA), con un codificador de tokens, un predictor de conceptos y un decodificador de tokens separados. Su ventana de contexto es de 8.192 tokens. Es relevante ahora porque forma parte de una familia de diez checkpoints intermedios publicados con licencia Apache 2.0 que documentan la evolución del entrenamiento, lo que permite a investigadores estudiar la dinámica de escalado y usar variantes específicas (Base, Instruct, Agent, Blender) según necesidad.

Este checkpoint concreto es un modelo de preentrenamiento puro, no ajustado para instrucciones, por lo que su uso principal es como punto de partida para fine-tuning o investigación, no como asistente conversacional listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet + Multi-head Latent Attention (MLA), con módulos separados de codificador de tokens, predictor de conceptos y decodificador de tokens (`SageNCPForCausalLM`) |
| Parametros totales | 8,90B (8.896.598.298 según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, requiere `trust_remote_code`) |
| Dimensiones ocultas / feed-forward | 4.096 / 12.288 |
| Filas de embedding de token | 248.320 |
| Codificación posicional | RoPE, base 10.000.000 |
| Tamaño del repositorio | 17,8 GB |
| Paso de preentrenamiento | 298.000 (~9,999 billones de tokens) |

## Arquitectura y entrenamiento

La arquitectura divide el proceso en tres módulos: un codificador de tokens de 8 capas, un predictor de conceptos de 16 capas y un decodificador de tokens de 8 capas. Cada concepto representa un bloque de cuatro tokens: el codificador promedia los estados ocultos de los tokens 1–4 para formar el primer concepto, el predictor estima la representación del concepto de los tokens 5–8 y el decodificador usa esa predicción para generar esos cuatro tokens uno a uno. Cada bloque de cuatro capas consta de tres capas Gated DeltaNet seguidas de una capa MLA, con conexiones residuales aprendidas que mezclan estados entre capas y transportan información del codificador y el predictor al decodificador.

El predictor de conceptos utiliza 32 codebooks, cada uno con 128 vectores de 128 dimensiones; una cabeza independiente puntúa los vectores de cada codebook y calcula una suma ponderada cuyas 32 concatenaciones producen un vector de concepto de 4.096 dimensiones. La configuración de Gated DeltaNet es de 16 cabezas de query/key, 32 cabezas de valor y 128 dimensiones por cabeza; MLA usa 24 cabezas con rango de query 1.536 y rango de key/value 512. El preentrenamiento se realizó sobre texto en inglés y chino, código fuente, documentos científicos y patentes, con lotes de 4.096 secuencias de 8.192 tokens. Se usó Muon para las matrices de proyección de atención y feed-forward y Adam para los embeddings de token y la cabeza de salida. La función de pérdida combina entropía cruzada para la predicción de siguiente token, error cuadrático medio para la predicción de siguiente concepto y una pérdida de cuantización vectorial. No se documenta RLHF ni DPO en este checkpoint.

## Capacidades

- Generación de texto autorregresiva con predicción de siguiente token y de siguiente concepto (NCP).
- Modelo de preentrenamiento puro: no está ajustado para seguir instrucciones ni para formato conversacional.
- Razonamiento y conocimiento en inglés y chino (evaluado en C-Eval y NQ-Open).
- Procesamiento de código fuente y documentos científicos como parte de los datos de entrenamiento.
- Ventana de contexto de 8.192 tokens compartida entre prompt y completion.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en este checkpoint.
- No se documentan capacidades de visión ni audio.
- Requiere `custom_code` (`trust_remote_code`) para cargarse con Transformers.

## Casos de uso

- Investigación sobre dinámica de preentrenamiento: este checkpoint intermedio (paso 298.000, ~9,999 billones de tokens) permite estudiar la evolución de métricas como C-Eval (69,99) y NQ-Open (18,58) a lo largo del entrenamiento y comparar con checkpoints posteriores.
- Punto de partida para fine-tuning supervisado: al ser un modelo base de 8,90B con licencia Apache 2.0, puede adaptarse a tareas específicas de dominio (clasificación, extracción, generación) sin restricciones comerciales.
- Experimentación con arquitecturas híbridas SSM/atención: investigadores que evalúen Gated DeltaNet combinado con MLA pueden usar este checkpoint como referencia reproducible.
- Generación de texto en inglés y chino: útil para prototipos de completado de texto o continuación de documentos en ambos idiomas dentro de la ventana de 8.192 tokens.
- Estudio de la predicción de conceptos (NCP): el modelo expone internamente representaciones de concepto de 4.096 dimensiones que pueden analizarse para investigar representaciones latentes.
- Benchmarking comparativo de modelos densos de ~9B: sirve como línea base frente a otros modelos de tamaño similar en tareas de conocimiento (C-Eval) y QA abierto (NQ-Open).

## Benchmarks y rendimiento

El autor publica resultados de C-Eval (precisión, 1.346 preguntas de validación en 52 materias, cinco ejemplos por prompt, BF16) y NQ-Open (F1 normalizado, 3.610 preguntas sin pasajes recuperados, decodificación greedy con límite de 256 tokens) para los diez checkpoints de la familia. Para este checkpoint concreto (paso 298.000):

| Metrica | Valor |
|---|---|
| C-Eval accuracy | 69,99 |
| NQ-Open F1 | 18,58 |

Evolución de referencia en la familia (mismos benchmarks):

| Paso | Tokens (billones) | C-Eval | NQ-Open F1 |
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

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,8 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB de VRAM para inferencia cómoda en BF16.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de gama alta como RTX 4090 (24 GB) para BF16 con margen limitado.
- En consumer GPU: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB requeriría cuantización (no documentada oficialmente para este checkpoint).
- Opciones de despliegue: Transformers (requiere `trust_remote_code`, Python 3.12, torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1, fla-core 0.5.1) y LMDeploy (documentado en la model card original).
- Nota de rendimiento: la implementación de Transformers espera entradas sin padding y recalcula el prefijo completo en cada paso de decodificación, lo que penaliza el throughput en generación larga.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas oficiales con modelos de la misma categoría en la información disponible. Los modelos directamente comparables son las otras variantes de la propia familia Sage-NCP-Preview-9B (Base, Instruct, Agent, Blender y PretrainMerge), todas de 8,90B parámetros, contexto 8.192 y licencia Apache 2.0, diferenciándose en la etapa de entrenamiento y el ajuste aplicado. Frente a modelos densos de ~9B de otros autores, no hay datos de benchmarks en la información proporcionada para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento: no sigue instrucciones ni mantiene formato conversacional de forma fiable; no debe usarse directamente como asistente.
- Riesgo de alucinación inherente a modelos de lenguaje de esta escala; NQ-Open F1 de 18,58 indica un rendimiento moderado en QA de conocimiento abierto.
- Ventana de contexto limitada a 8.192 tokens compartida entre prompt y completion; con `max_new_tokens=24`, el prompt debe mantenerse en 8.168 tokens o menos.
- Solo se entrenó en inglés y chino (más código y documentos técnicos); el rendimiento en otros idiomas no está garantizado.
- Requiere ejecución de código personalizado (`trust_remote_code`), lo que implica revisar el código del repositorio antes de cargarlo en entornos de producción.
- La implementación de Transformers recalcula el prefijo completo en cada paso, con impacto en latencia para generaciones largas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el modelo no incluye garantías de idoneidad para producción.
- No se documentan sesgos específicos ni medidas de mitigación en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step298000
- Variante Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Variante Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Variante Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Variante Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Colección de todos los checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Paper de referencia (arXiv 2609.10715): https://arxiv.org/abs/2609.10715
