# internlm/Sage-NCP-Preview-9B-Pretrain-step477000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step477000 es un checkpoint intermedio de preentrenamiento del modelo Sage-NCP-Preview-9B, desarrollado por InternLM (organización del ecosistema OpenGVLab/Shanghai AI Laboratory). Se trata de un modelo de lenguaje denso de 8,90 mil millones de parámetros entrenado con el objetivo habitual de predicción del siguiente token combinado con Next Concept Prediction (NCP), una técnica que predice representaciones de bloques de cuatro tokens antes de decodificarlos uno a uno.

El checkpoint corresponde al paso 477.000, tras consumir aproximadamente 16,005 billones de tokens, y sirve como referencia pública del progreso de entrenamiento dentro de una serie de diez checkpoints espaciados cada dos billones de tokens aproximadamente. Su interés radica en documentar la evolución de las métricas (C-Eval y NQ-Open) durante el preentrenamiento y en exponer una arquitectura híbrida poco común que mezcla capas Gated DeltaNet con Multi-head Latent Attention (MLA) en bloques de cuatro capas.

Al ser un checkpoint de preentrenamiento puro (sin ajuste de instrucciones ni de agentes), su uso directo en producción es limitado; está pensado para investigación, evaluación de la arquitectura y como base para etapas posteriores de mid-training e instrucción, que el propio autor publica por separado (Base, Instruct, Agent y Blender).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Token encoder (8 capas), Concept predictor (16 capas) y Token decoder (8 capas); bloques de 4 capas con 3 Gated DeltaNet + 1 MLA; `SageNCPForCausalLM` |
| Parametros totales | 8,90 mil millones (8.896.598.298 según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (ventana compartida entre prompt y generación) |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés y chino (en, zh) según la model card; el tag del Hub incluye también ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 17,8 GB) |

Datos arquitectónicos adicionales recogidos en la model card: dimensiones hidden/feed-forward de 4.096/12.288; Gated DeltaNet con 16 cabezas de query/key, 32 de value y 128 dimensiones por cabeza; MLA con 24 cabezas, rango de query 1.536 y rango de key/value 512; 248.320 filas de embedding de tokens; RoPE con base 10.000.000; predictor de conceptos con 32 codebooks de 128 vectores de 128 dimensiones que producen un vector de concepto de 4.096 dimensiones.

## Arquitectura y entrenamiento

El modelo separa el procesamiento en tres módulos: un token encoder de 8 capas que produce un embedding por token, un concept predictor de 16 capas que opera sobre un estado pooled por cada cuatro tokens, y un token decoder de 8 capas que combina estados de token con predicciones de concepto alineadas causalmente. Cada bloque de cuatro capas contiene tres capas Gated DeltaNet seguidas de una capa MLA, con conexiones residuales aprendidas que mezclan estados entre capas y propagan información del encoder y el predictor hacia el decoder. El predictor de conceptos utiliza 32 codebooks independientes; una cabeza puntúa los vectores de cada codebook y calcula una suma ponderada por codebook, cuya concatenación forma una representación de concepto de 4.096 dimensiones.

El preentrenamiento se realizó sobre texto en inglés y chino, código fuente, documentos científicos y patentes, con lotes de 4.096 secuencias de 8.192 tokens. El optimizador fue Muon para las matrices de proyección de atención y feed-forward, y Adam para los embeddings de token y la cabeza de salida. La pérdida combina entropía cruzada para predicción del siguiente token, error cuadrático medio para la predicción de conceptos y una pérdida de cuantización vectorial. Este checkpoint se guardó en el paso 477.000 (≈16,005 billones de tokens); la model card indica que el punto de partida del mid-training (PretrainMerge) se obtuvo promediando los pasos 584.000, 588.000, 592.000 y 596.047.

## Capacidades

- Generación de texto autoregresiva en inglés y chino, como modelo base de preentrenamiento.
- Predicción de conceptos (NCP) a nivel de bloques de cuatro tokens, internamente en la arquitectura.
- Procesamiento de código fuente y documentos técnicos dentro del corpus de entrenamiento.
- Etiquetado en el Hub como `conversational`, aunque el checkpoint es de preentrenamiento y no está ajustado para instrucciones ni para diálogo alineado.
- Contexto de 8.192 tokens compartidos entre prompt y completado; no admite padding en la implementación de Transformers proporcionada (recalcula el prefijo completo en cada paso de decodificación).
- No se documentan capacidades de tool calling, uso de agentes, visión ni audio en esta variante; el autor publica variantes específicas (Instruct, Agent, Blender) para esos usos.

## Casos de uso

- Evaluación de la arquitectura NCP: investigadores pueden reproducir y comparar la curva de precisión en C-Eval y NQ-Open frente a los otros nueve checkpoints de la serie para analizar el efecto de la predicción de conceptos durante el preentrenamiento.
- Mid-training y ajuste fino posterior: el checkpoint sirve como base para continuar el entrenamiento (o partir del PretrainMerge/Base oficiales) en dominios específicos en inglés o chino antes de aplicar instrucción o RLHF.
- Investigación de eficiencia en inferencia de arquitecturas híbridas: la combinación de Gated DeltaNet y MLA permite analizar el equilibrio entre coste de atención lineal y calidad frente a transformers puros en un modelo de 8,9B.
- Generación de texto en tareas de completado de documentos técnicos y código en inglés o chino, aprovechando el corpus de entrenamiento (científico, patentes, código), siempre y cuando no se requiera formato de diálogo ni cumplimiento estricto de instrucciones.
- Experimentación con decodificación y prompts: permite estudiar el comportamiento de la ventana de 8.192 tokens y la recomputación del prefijo en transformers para planificar integraciones más eficientes en vLLM o LMDeploy.
- Referencia para destilación o comparación de checkpoints: al existir diez instantáneas de la misma trayectoria de entrenamiento, resulta útil como conjunto de control para estudiar cómo varían emerging abilities con el número de tokens procesados.

## Benchmarks y rendimiento

| Checkpoint (step) | Tokens (billones) | C-Eval accuracy | NQ-Open F1 |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 119.000 | 3,993 | 67,01 | 17,49 |
| 179.000 | 6,006 | 69,61 | 18,48 |
| 238.000 | 7,986 | 70,28 | 18,10 |
| 298.000 | 9,999 | 69,99 | 18,58 |
| 358.000 | 12,012 | 72,21 | 19,81 |
| 417.000 | 13,992 | 70,95 | 20,50 |
| **477.000** | **16,005** | **71,10** | **20,40** |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

Método de evaluación según la model card: pesos en BF16 y cinco ejemplos por prompt en ambas tareas, escala 0–100. C-Eval cubre las 1.346 preguntas de validación en 52 asignaturas, eligiendo la letra de respuesta más probable y rompiendo empates en orden de opción. NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificación greedy limitada a 256 tokens generados, puntuando la primera línea no vacía y tomando el mejor F1 de tokens normalizado entre las respuestas de referencia. No se han publicado resultados de benchmarks de otros modelos comparables en la información disponible para construir una tabla comparativa.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 17,8 GB de pesos (el repositorio ocupa ese tamaño), por lo que la inferencia requiere cercanía o superación de 24 GB de VRAM contando activaciones y caché.
- GPU recomendadas por perfil: A100 40/80 GB, H100, L40S o GPUs consumer con 24 GB (RTX 3090/4090) para batches pequeños en BF16.
- Para ejecutar en GPUs consumer de 16 GB sería necesario cuantizar los pesos, aunque no se documentan checkpoints cuantizados oficiales ni recetas de cuantización.
- Opciones de despliegue documentadas: Transformers (con `torch`, `transformers==5.18.0`, `accelerate==1.12.0`, `flash-linear-attention==0.5.1` y `fla-core==0.5.1`, Python 3.12 y CUDA), LMDeploy y vLLM (la model card incluye secciones específicas para ambos), y llama.cpp/Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. La model card advierte de que la implementación en Transformers recalcula el prefijo completo en cada paso de decodificación y requiere entradas sin padding, lo que penaliza en latencia frente a motores optimizados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Sage-NCP-Preview-9B-Pretrain-step477000 | 8,90B (denso) | 8.192 | Apache 2.0 | en, zh | Hugging Face |
| Sage-NCP-Preview-9B-Base | No disponible | No disponible | Apache 2.0 | en, zh | Hugging Face |
| Sage-NCP-Preview-9B-Instruct | No disponible | No disponible | Apache 2.0 | en, zh | Hugging Face |
| Sage-NCP-Preview-9B-Agent | No disponible | No disponible | Apache 2.0 | en, zh | Hugging Face |

La información disponible no incluye tablas comparativas del modelo frente a other 8–9B genéricos (por ejemplo, familias Qwen o Llama), por lo que cualquier comparación exhaustiva fuera de la propia serie Sage-NCP queda como no disponible.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento en una etapa intermedia (paso 477.000 de una trayectoria documentada hasta 596.047): no ha recibido ajuste de instrucciones ni técnicas de alineación como RLHF o DPO, por lo que no cumple instrucciones ni mantiene formatos de chat de forma fiable.
- Riesgo de alucinación propio de un modelo base sin alineación; además, NQ-Open F1 ≈ 20,40 indica una precisión factual limitada.
- Cobertura lingüística limitada a inglés y chino en el corpus de entrenamiento; el tag del Hub declara también árabe, pero no hay evidencia de calidad en ese idioma en la información disponible.
- Ventana de 8.192 tokens compartida entre prompt y salida: con `max_new_tokens` alto hay que reservar esos tokens dentro del límite para evitar truncamientos.
- Implementación en Transformers no optimizada (recalcula el prefijo entero, sin padding permitido); para producción conviene usar LMDeploy o vLLM, y validar que las capas Gated DeltaNet se ejecutan correctamente en esos motores.
- Requiere código personalizado de confianza (`custom_code`) y dependencias específicas (flash-linear-attention 0.5.1), lo que aumenta el riesgo de incompatibilidades con versiones nuevas de Transformers/CUDA.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de preentrenamiento no alineado no hay garantía de seguridad ni fiabilidad en aplicaciones expuestas a usuarios finales.
- No se documentan sesgos concretos evaluados; al incluir textos científicos y patentes en el corpus, la distribución de dominio no equivale a un modelo conversacional.
- Datos de cuantización oficiales y de throughput/latencia no disponibles, lo que dificulta dimensionar despliegues sin acceso al checkpoint.

## Enlaces

- Modelo: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step477000
- Variante Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Variante Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Variante Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Variante Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Checkpoint PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Colección de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Checkpoints individuales citados: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step060000, ...-step119000, ...-step179000, ...-step238000, ...-step298000, ...-step358000, ...-step417000, ...-step536000, ...-step596047 (mismo patrón de URL)
- Paper: arXiv 2609.10715 (referenciado en los tags del Hub)
- Requisitos de instalación: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step477000/blob/main/requirements.txt
