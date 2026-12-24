# internlm/Sage-NCP-Preview-9B-Pretrain-step060000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step060000 es un punto de control intermedio de preentrenamiento de Sage-NCP-Preview-9B, un modelo de lenguaje denso de 8,9B de parámetros desarrollado por InternLM (Shanghai AI Laboratory). Se trata del checkpoint guardado en el paso 60.000 de preentrenamiento, tras aproximadamente 2,013 billones de tokens procesados, e incluye la renormarnalización de embeddings de tokens aplicada en ese paso.

El modelo combina la predicción de siguiente token clásica con Next Concept Prediction (NCP), un objetivo auxiliar que opera sobre bloques de cuatro tokens: el encoder promedia los estados ocultos de tokens 1–4 para formar un "concepto", el predictor estima la representación de tokens 5–8 y el decoder usa esa predicción para generar los cuatro tokens uno a uno. La arquitectura mezcla capas Gated DeltaNet y Multi-head Latent Attention (MLA) con conexiones residuales aprendidas.

Su relevancia es investigadora: forma parte de una colección de diez checkpoints que documentan la evolución del entrenamiento desde 2,013 hasta 20 billones de tokens, permitiendo estudiar cómo emergen las capacidades a lo largo del preentrenamiento. La ventana de contexto es de 8.192 tokens y está licenciado bajo Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Token encoder (8 capas), Concept predictor (16 capas) y Token decoder (8 capas); bloques de 3 capas Gated DeltaNet + 1 capa MLA; clase `SageNCPForCausalLM` |
| Parámetros totales | 8,90B (8.896.598.298 según metadatos del Hub) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (ventana compartida entre prompt y completion) |
| Tipos de cuantización | no disponible en la model card (pesos publicados en BF16) |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, código personalizado `custom_code`) |

Propiedades adicionales de arquitectura:

| Propiedad | Valor |
|---|---|
| Dimensión oculta / feed-forward | 4.096 / 12.288 |
| Gated DeltaNet | 16 cabezas de query/key, 32 cabezas de valor, 128 dimensiones por cabeza |
| MLA | 24 cabezas, rango de query 1.536, rango de key/value 512 |
| Filas de embedding de tokens | 248.320 |
| Codificación posicional | RoPE, base 10.000.000 |
| Codebooks del predictor de conceptos | 32 codebooks, 128 vectores de 128 dimensiones cada uno; vector de concepto de 4.096 dimensiones |

## Arquitectura y entrenamiento

Sage-NCP-Preview-9B separa el procesamiento en tres módulos: un token encoder de 8 capas que produce un embedding por token, un concept predictor de 16 capas que opera sobre un estado agrupado por cada cuatro tokens, y un token decoder de 8 capas que recibe estados de token y predicciones de concepto alineadas causalmente. Cada bloque de cuatro capas combina tres capas Gated DeltaNet (atención lineal con decaimiento) seguidas de una capa Multi-head Latent Attention, y conexiones residuales aprendidas transportan información del encoder y del predictor al decoder. El predictor de conceptos utiliza 32 codebooks de cuantización vectorial; una cabeza independiente puntúa los vectores de cada codebook y construye una suma ponderada que, concatenada, da un vector de concepto de 4.096 dimensiones.

El preentrenamiento se realizó sobre texto en inglés y chino, código fuente, documentos científicos y patentes. Cada batch contenía 4.096 secuencias de 8.192 tokens, y se empleó Muon para las matrices de proyección de atención y feed-forward y Adam para los embeddings de tokens y la cabeza de salida. La pérdida combina entropía cruzada para la predicción de siguiente token, error cuadrático medio para la predicción de siguiente concepto y una pérdida de cuantización vectorial. Este checkpoint (paso 60.000) corresponde a 2,013 billones de tokens; la colección incluye otros nueve checkpoints hasta el paso 596.047 (20 billones de tokens) y una fusión de los pasos 584.000, 588.000, 592.000 y 596.047 denominada PretrainMerge, usada como punto de partida para mid-training.

## Capacidades

- Generación de texto autorregresiva con decodificación token a token y predicción auxiliar de conceptos.
- Punto de control de preentrenamiento: sus capacidades emergentes son inferiores a las de los checkpoints posteriores (por ejemplo, C-Eval de 53,05 frente a 71,92–73,40 en etapas avanzadas).
- Procesamiento de inglés y chino; el modelo card no documenta otros idiomas.
- Contexto de 8.192 tokens compartido entre prompt y generación.
- No se documenta soporte de tool calling, function calling, modo razonamiento, visión, audio ni capacidades de agente en esta model card.

## Casos de uso

- Investigación sobre objetivos de entrenamiento alternativos: este checkpoint permite estudiar en un punto temprano (2,013B tokens) el efecto de la Next Concept Prediction frente a la predicción de siguiente token pura, comparando sus curvas de pérdida y su evolución con los checkpoints posteriores de la colección.
- Estudio de dinámicas de escalado a lo largo del preentrenamiento: al existir diez checkpoints desde 2,013B hasta 20B tokens con evaluación homogénea (C-Eval y NQ-Open), sirve para trazar cómo emergen las capacidades por etapa y calibrar leyes de escalado.
- Reproducción de duplicados con fines educativos: la licencia Apache 2.0 y los pesos en safetensors permiten reentrenar o continuar el preentrenamiento desde el paso 60.000 para experimentos académicos de bajo coste.
- Evaluación de la arquitectura híbrida DeltaNet + MLA: permite beneficios experimentales sobre la eficiencia de atención lineal en secuencias de hasta 8.192 tokens frente a transformers estándar de tamaño comparable.
- Generación de texto en inglés y chino, en escenarios no críticos donde se busca un checkpoint de investigación en lugar de un modelo alineado.
- Base para experimentos de cuantización y despliegue: al ser denso y de 8,9B, es un objetivo razonable para probar cuantizaciones y comparar la degradación en un modelo con objetivos de entrenamiento no estándar.

## Benchmarks y rendimiento

| Paso | Tokens (billones) | C-Eval accuracy | NQ-Open F1 |
|---:|---:|---:|---:|
| 60.000 (este checkpoint) | 2,013 | 53,05 | 13,28 |
| 119.000 | 3,993 | 67,01 | 17,49 |
| 179.000 | 6,006 | 69,61 | 18,48 |
| 238.000 | 7,986 | 70,28 | 18,10 |
| 298.000 | 9,999 | 69,99 | 18,58 |
| 358.000 | 12,012 | 72,21 | 19,81 |
| 417.000 | 13,992 | 70,95 | 20,50 |
| 477.000 | 16,005 | 71,10 | 20,40 |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

Condiciones de evaluación: pesos en BF16 y cinco ejemplos por prompt en ambas tareas, escala 0–100. C-Eval cubre las 1.346 preguntas de validación de 52 materias (se elige la letra de respuesta más probable, desempates por orden de opción y media de accuracy por pregunta). NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificación greedy y límite de 256 tokens generados, puntuando la primera línea no vacía y el máximo F1 normalizado por tokens sobre las respuestas de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,8 GB solo para los pesos (tamaño del repositorio), más el overhead de activaciones y caché KV, por lo que se recomienda una GPU con 24 GB o más para secuencias largas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para BF16 sin cuantizar; RTX 4090 (24 GB) puede resultar ajustada para la ventana completa de 8.192 tokens.
- Consumer GPU: cabe en RTX 4090 en BF16 con secuencias moderadas; en GPUs de 12–16 GB se requeriría cuantización, respecto a la cual la model card no ofrece datos.
- Opciones de despliegue: la model card documenta transformers (torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention) e inferencia con LMDeploy; al tratarse de una arquitectura con código personalizado (`custom_code`), el soporte en llama.cpp/Ollama/vLLM no está documentado en la información disponible.
- Nota de implementación: la implementación en Transformers espera entradas sin padding y recalcula todo el prefijo en cada paso de decodificación, lo que penaliza el throughput en generación larga.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la información disponible. El modelo card solo compara el propio modelo consigo mismo a lo largo de sus diez checkpoints de preentrenamiento.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento en fase temprana (paso 60.000 de 596.047): no ha pasado por mid-training, alineamiento ni instrucciones, por lo que no debe usarse como asistente conversacional. Sus puntuaciones (C-Eval 53,05, NQ-Open 13,28) son muy inferiores a las de los checkpoints finales del mismo modelo.
- Riesgo elevado de alucinación y de generación incoherente, esperable en un modelo de 2,013 billones de tokens de preentrenamiento.
- Idiomas limitados a inglés y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Ventana de contexto de 8.192 tokens compartida entre prompt y completion: con `max_new_tokens=24`, el prompt debe mantenerse en 8.168 tokens o menos. La implementación en Transformers recalcula el prefijo completo en cada paso, lo que limita el uso en producción.
- Requiere código personalizado (`custom_code`) y dependencias específicas (flash-linear-attention, torch 2.9.1, transformers 5.18.0); la compatibilidad con ecosistemas estándar de inferencia no está garantizada.
- Sesgos conocidos: no documentados en la información disponible; el corpus de entrenamiento (inglés/chino, código, ciencia, patentes) puede inducir sesgos de dominio y culturales.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero la calidad del checkpoint desaconseja su uso en producción directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step060000
- Colección de checkpoints Sage-NCP-Preview-9B: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Checkpoint paso 119.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step119000
- Checkpoint paso 179.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step179000
- Checkpoint paso 238.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step238000
- Checkpoint paso 298.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step298000
- Checkpoint paso 358.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step358000
- Checkpoint paso 417.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step417000
- Checkpoint paso 477.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step477000
- Checkpoint paso 536.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step536000
- Checkpoint paso 596.047: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047
- Paper (arXiv): 2609.10715
