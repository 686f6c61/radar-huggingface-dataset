# internlm/Sage-NCP-Preview-9B-Pretrain-step477000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step477000 es un checkpoint intermedio de preentrenamiento del modelo denso Sage-NCP-Preview-9B, desarrollado por InternLM (Shanghai AI Laboratory). Se trata de un modelo de lenguaje de 8,90 mil millones de parametros entrenado con una combinacion de prediccion del siguiente token (next-token prediction) clasica y una innovacion denominada Next Concept Prediction (NCP), que predice representaciones de bloques de cuatro tokens futuros antes de generarlos uno a uno.

El checkpoint corresponde al paso 477.000 de preentrenamiento, tras aproximadamente 16,005 billones de tokens procesados. La arquitectura es hibrida: combina capas Gated DeltaNet y Multi-head Latent Attention (MLA), con un diseno de tres modulos (codificador de tokens, predictor de conceptos y decodificador de tokens) conectados mediante conexiones residuales aprendidas. El contexto maximo es de 8.192 tokens.

Su relevancia radica en que explora una alternativa a la prediccion token a token pura en modelos densos de ~9B, publicando el recorrido completo de diez checkpoints a lo largo del entrenamiento con metricas de evaluacion, lo que permite estudiar la dinamica de escalado y el efecto de NCP. Es un modelo de investigacion en fase preliminar ("Preview"), sin ajuste de instrucciones en este checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida SageNCPForCausalLM: Gated DeltaNet + Multi-head Latent Attention (MLA), con modulos de encoder, predictor de conceptos y decoder |
| Parametros totales | 8.896.598.298 (~8,90B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, con `custom_code`) |

Dimensiones adicionales: hidden dim 4.096, feed-forward dim 12.288; Gated DeltaNet con 16 cabezas query/key, 32 cabezas value y 128 dimensiones por cabeza; MLA con 24 cabezas, rango de query 1.536 y rango key/value 512; encoding posicional RoPE con base 10.000.000; 248.320 filas de embedding de tokens.

## Arquitectura y entrenamiento

La arquitectura divide el modelo en tres modulos: un token encoder de 8 capas (un embedding por token), un concept predictor de 16 capas (un estado agrupado por cada cuatro tokens) y un token decoder de 8 capas (estados de token mas predicciones de concepto alineadas causalmente). Cada bloque de cuatro capas consta de tres capas Gated DeltaNet y una capa MLA. Un concepto representa un bloque de cuatro tokens: el encoder promedia los estados ocultos de los tokens 1-4 para formar el primer concepto, el predictor estima la representacion de los tokens 5-8 y el decoder usa esa prediccion para generar esos cuatro tokens secuencialmente. El predictor de conceptos emplea 32 codebooks de 128 vectores de 128 dimensiones cada uno; una cabeza independiente puntua los vectores de cada codebook y calcula una suma ponderada, cuya concatenacion produce un vector de concepto de 4.096 dimensiones.

El preentrenamiento se realizo sobre texto en ingles y chino, codigo fuente, documentos cientificos y patentes. Cada lote contuvo 4.096 secuencias de 8.192 tokens (33.554.432 tokens por actualizacion). El optimizador fue Muon para las matrices de proyeccion de atencion y feed-forward, y Adam para los embeddings y la cabeza de salida. La funcion de perdida combina entropia cruzada para next-token prediction, error cuadratico medio para next-concept prediction y una perdida de cuantizacion vectorial. Este checkpoint (paso 477.000) se encuentra en fase de preentrenamiento; los modelos Base y PretrainMerge provienen de etapas posteriores.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Modelado de lenguaje con prediccion de conceptos (NCP) como mecanismo adicional de representacion.
- Capacidad de continuacion de texto y few-shot prompting, propia de un modelo base en preentrenamiento.
- Procesamiento de codigo fuente y documentos cientificos y patentes (incluidos en el corpus de entrenamiento).
- No dispone de ajuste de instrucciones ni de modo conversacional en este checkpoint concreto.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en este checkpoint.
- No se documenta un modo de razonamiento explicito ("thinking mode") en este checkpoint.

## Casos de uso

- **Investigacion academica sobre NCP**: el checkpoint permite reproducir y analizar el comportamiento de la Next Concept Prediction en una fase temprana del entrenamiento (paso 477.000, ~16 billones de tokens), estudiando su contribucion frente a next-token prediction pura.
- **Continuacion de texto y evaluacion de modelos base**: mediante few-shot prompting en ingles o chino, sirve para tareas de completado de texto y evaluacion de perplexity o capacidad de modelado del lenguaje.
- **Analisis del escalado de checkpoints**: al disponer de diez checkpoints a intervalos de ~2 billones de tokens, permite trazar curvas de aprendizaje (C-Eval, NQ-Open) y estudiar la evolucion de capacidades durante el preentrenamiento.
- **Base para ajuste fino experimental**: al ser un checkpoint de preentrenamiento, puede emplearse como punto de partida para estudiar tecnicas de mid-training o fine-tuning sobre dominios concretos (codigo, texto cientifico).
- **Evaluacion de arquitecturas hibridas DeltaNet + MLA**: sirve para comparar el rendimiento de esta combinacion de capas lineales y atencion latente frente a transformers estandar de tamano similar.
- **Generacion de codigo en experimentos**: el corpus incluye codigo fuente, por lo que el modelo puede completar fragmentos de codigo en tareas de investigacion, aunque sin garantias de calidad de un modelo ajustado.

## Benchmarks y rendimiento

El autor publica resultados de C-Eval y NQ-Open a lo largo de los diez checkpoints de preentrenamiento (escala 0-100, pesos BF16, cinco ejemplos por prompt):

| Paso | Tokens (billones) | C-Eval accuracy | NQ-Open F1 |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 119.000 | 3,993 | 67,01 | 17,49 |
| 179.000 | 6,006 | 69,61 | 18,48 |
| 238.000 | 7,986 | 70,28 | 18,10 |
| 298.000 | 9,999 | 69,99 | 18,58 |
| 358.000 | 12,012 | 72,21 | 19,81 |
| 417.000 | 13,992 | 70,95 | 20,50 |
| **477.000 (este)** | **16,005** | **71,10** | **20,40** |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

Detalles de evaluacion: C-Eval cubre las 1.346 preguntas de validacion de 52 materias (letra de respuesta mas probable, empates resueltos en orden de opcion, accuracy promediada); NQ-Open cubre 3.610 preguntas sin pasajes recuperados (decodificacion greedy, limite de 256 tokens generados, F1 normalizado maximo sobre las respuestas de referencia). No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos en BF16 (8,90B parametros, tamano de repo 17,8 GB) la inferencia completa requiere del orden de 18 GB de VRAM mas overhead de activaciones y contexto; en cuantizaciones de 8 bits o 4 bits (no publicadas por el autor) las estimaciones teoricas rondarian ~9-10 GB y ~5-6 GB respectivamente.
- GPU recomendadas: una GPU con soporte BF16 de al menos 24 GB (p. ej. A100 40/80 GB, H100, RTX 4090) para ejecutar el modelo completo sin cuantizar; no se documentan GPUs recomendadas concretas.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en BF16 ajustando la longitud de contexto; en GPUs de 8-16 GB solo seria viable con cuantizacion, que el autor no publica.
- Opciones de despliegue: el autor documenta inferencia con Transformers (torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1, fla-core 0.5.1) y una seccion detallada de inferencia con LMDeploy; no se documenta soporte en llama.cpp, Ollama ni TGI. La implementacion en Transformers espera entradas sin padding y recalcula el prefijo completo en cada paso de decodificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-NCP-Preview-9B-Pretrain-step477000 | 8,90B | 8.192 | Hibrida Gated DeltaNet + MLA con NCP | Apache 2.0 | Hub (checkpoint en preentrenamiento) |
| Sage-NCP-Preview-9B-Instruct / Agent / Base | 8,90B | 8.192 | Hibrida Gated DeltaNet + MLA con NCP | Apache 2.0 | Hub (variantes del mismo proyecto) |
| Otras alternativas de ~9B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se proporcionan en la informacion disponible resultados comparativos con modelos de otras familias; la unica comparacion interna es entre los diez checkpoints del propio proyecto.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento en fase intermedia (paso 477.000 de un ciclo de 596.047): su rendimiento es inferior al de los checkpoints posteriores (p. ej. C-Eval 71,10 frente a 73,40 en el paso 536.000).
- No dispone de ajuste de instrucciones ni de alineacion (RLHF/DPO): no es adecuado para uso conversacional directo ni como asistente.
- Riesgo de alucinacion tipico de un modelo base sin ajuste ni refuerzo de veracidad.
- Cobertura idiomatica limitada a ingles y chino; no se documenta rendimiento en castellano ni en otros idiomas.
- Ventana de contexto de 8.192 tokens: prompt y completion comparten ese limite (con `max_new_tokens=24`, el prompt debe quedar en 8.168 tokens o menos).
- La implementacion en Transformers recalcula el prefijo completo en cada paso de decodificacion, lo que penaliza la latencia en contextos largos.
- Requiere codigo personalizado (`custom_code`) y paquetes especificos (flash-linear-attention, fla-core), lo que puede complicar la integracion en pipelines estandar.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion; se recomienda validacion previa en cualquier despliegue.
- Con solo 2 descargas y 0 likes en el Hub, no existe evidencia comunitaria de uso o evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step477000
- Modelo Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Modelo Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Modelo Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Modelo Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Coleccion completa de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Requisitos de instalacion: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step477000/blob/main/requirements.txt
- Checkpoint paso 060000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step060000
- Checkpoint paso 119000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step119000
- Checkpoint paso 179000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step179000
- Checkpoint paso 238000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step238000
- Checkpoint paso 298000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step298000
- Checkpoint paso 358000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step358000
- Checkpoint paso 417000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step417000
- Checkpoint paso 536000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step536000
- Checkpoint paso 596047: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047
- Paper (arXiv 2609.10715): https://arxiv.org/abs/2609.10715
