# internlm/Sage-NCP-Preview-9B-Pretrain-step358000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step358000 es un checkpoint de preentrenamiento de un modelo de lenguaje denso de 8,90 mil millones de parametros desarrollado por InternLM (InternLM/Sage). Se publica como parte de una coleccion de diez checkpoints que cubren el run completo de preentrenamiento, y esta instantanea concreta corresponde al paso 358.000, tras aproximadamente 12,012 billones de tokens procesados.

El modelo se entrena con next-token prediction combinado con Next Concept Prediction (NCP), una innovacion que agrupa los tokens en bloques de cuatro y predice la representacion latente del siguiente bloque antes de decodificarlo token a token. La arquitectura combina capas Gated DeltaNet (familias de modelos de estado lineal) con capas Multi-head Latent Attention (MLA), lo que da un total de 32 capas efectivas distribuidas en encoder de tokens, predictor de conceptos y decoder de tokens.

Es relevante ahora porque propone una alternativa hibrida a la atencion cuadratica clasica para contextos de 8.192 tokens con 8,9B de parametros y licencia Apache 2.0, publicando ademas su progresion de entrenamiento paso a paso (C-Eval y NQ-Open por checkpoint) para estudiar el escalado de la prediccion de conceptos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida con Gated DeltaNet y Multi-head Latent Attention (MLA); tres capas Gated DeltaNet seguidas de una MLA por bloque; encoder de tokens (8 capas), concept predictor (16 capas) y token decoder (8 capas); clase `SageNCPForCausalLM` |
| Parametros totales | 8,90B (8.896.598.298 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | Ingles y chino (`en`, `zh`) en la model card; los tags del Hub tambien listan arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (17,8 GB de repo) |

Especificaciones adicionales del modelo:

| Propiedad | Valor |
|---|---|
| Dimensiones hidden / feed-forward | 4.096 / 12.288 |
| Gated DeltaNet | 16 cabezas query/key, 32 cabezas value, 128 dimensiones por cabeza |
| MLA | 24 cabezas, rank de query 1.536, rank de key/value 512 |
| Filas de embedding | 248.320 |
| Codificacion posicional | RoPE con base 10.000.000 |
| Codebooks de conceptos | 32 codebooks, 128 vectores de 128 dimensiones cada uno; vector de concepto resultante de 4.096 dimensiones |
| Tokens de entrenamiento | Aproximadamente 12,012 billones en este checkpoint |
| Paso de entrenamiento | 358.000 |

## Arquitectura y entrenamiento

La arquitectura es hibrida: cada bloque de cuatro capas contiene tres capas Gated DeltaNet (atencion lineal con decaimiento) seguidas de una capa MLA. Existen conexiones residuales aprendidas que mezclan estados entre capas y transportan informacion desde el encoder y el predictor hasta el decoder. El mecanismo NCP funciona asi: el encoder promedia los hidden states de los tokens 1-4 para formar el primer concepto; el predictor estima la representacion del concepto de los tokens 5-8; el decoder usa esa prediccion para generar los cuatro tokens uno a uno. El predictor usa 32 codebooks de 128 vectores de 128 dimensiones, con una cabeza que puntua cada codebook y calcula una suma ponderada; la concatenacion de las 32 sumas produce un vector de concepto de 4.096 dimensiones.

El preentrenamiento emplea texto en ingles y chino, codigo fuente, documentos cientificos y patentes. Cada batch contiene 4.096 secuencias de 8.192 tokens, es decir, 33.554.432 tokens por actualizacion. Se usa Muon para las matrices de proyeccion de atencion y feed-forward, y Adam para los embeddings de tokens y la cabeza de salida. La funcion de perdida combina cross-entropy para next-token prediction, error cuadratico medio para next-concept prediction y una perdida de cuantizacion vectorial. Para la etapa de mid-training se promediaron los pesos de los pasos 584.000, 588.000, 592.000 y 596.047 (PretrainMerge), y el modelo Base combina tres checkpoints de esa etapa posterior.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino; los tags del Hub tambien indican arabe, aunque la model card declara solo `en` y `zh`.
- Prediccion de conceptos a nivel de bloque de cuatro tokens, una capa intermedia que no esta expuesta como capacidad de usuario pero que condiciona la generacion.
- Modelo de preentrenamiento (pretraining checkpoint): no incluye alineamiento instruccional, RLHF ni DPO en esta version.
- No se documenta soporte de tool calling, function calling, uso de agentes ni modo de razonamiento explicito en este checkpoint.
- No se documenta vision ni audio.
- Ventana de contexto de 8.192 tokens compartida entre prompt y completado.
- Segun la model card, la implementacion de Transformers espera entradas sin padding y recalcula el prefijo completo en cada paso de decodificacion.

## Casos de uso

- Investigacion sobre prediccion de conceptos y modelos hibriles: el checkpoint del paso 358.000 y sus nueve companeros permiten replicar la curva de aprendizaje (C-Eval y NQ-Open por paso) y analizar como evoluciona la representacion de conceptos a lo largo del preentrenamiento.
- Continuacion de preentrenamiento o fine-tuning en dominio: al ser un checkpoint de pretraining con clase propia (`SageNCPForCausalLM`) y codigo custom, es un punto de partida para adaptar el modelo a dominios tecnicos en ingles o chino, siempre que se instale `flash-linear-attention` y `fla-core` compatibles con las capas Gated DeltaNet.
- Clonacion de estilo o continuacion de texto en corpus de codigo y documentos cientificos: el conjunto de entrenamiento incluye codigo, articulos cientificos y patentes, por lo que resulta util para tareas de completado y analisis de esos dominios, aunque sin garantias de seguir instrucciones.
- Evaluacion comparativa de arquitecturas hibridas DeltaNet/MLA frente a transformers puros de tamano similar en tareas de perplejidad y QA abierto (NQ-Open, C-Eval, como en la model card).
- Extraccion de representaciones para experimentos de clustering conceptual: los codebooks y el vector de concepto de 4.096 dimensiones se pueden inspeccionar con el codigo del modelo para estudiar agrupaciones semanticas por bloques de cuatro tokens.
- Generacion en entornos con recursos moderados: con 8,9B de parametros y BF16, cabe en una GPU de 24 GB en configuraciones de cuantizacion no documentadas por el autor, aunque la model card no ofrece recetas de cuantizacion; cualquier despliegue deberia validarse contra la implementacion de referencia.

## Benchmarks y rendimiento

Resultados publicados en la model card para los diez checkpoints (BF16, cinco ejemplos por prompt, escala 0-100):

| Paso | Tokens (billones) | C-Eval accuracy | NQ-Open F1 |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 119.000 | 3,993 | 67,01 | 17,49 |
| 179.000 | 6,006 | 69,61 | 18,48 |
| 238.000 | 7,986 | 70,28 | 18,10 |
| 298.000 | 9,999 | 69,99 | 18,58 |
| **358.000** | **12,012** | **72,21** | **19,81** |
| 417.000 | 13,992 | 70,95 | 20,50 |
| 477.000 | 16,005 | 71,10 | 20,40 |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

Metodologia: C-Eval cubre las 1.346 preguntas de validacion de 52 asignaturas eligiendo la letra de respuesta mas probable (desempate por orden de opcion). NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificacion greedy y limite de 256 tokens generados, puntuando la primera linea no vacia con F1 normalizado por tokens tomando el maximo entre respuestas de referencia. No hay mas benchmarks publicados (ni MMLU, HumanEval ni GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 17,8 GB en BF16, de modo que la inferencia en precision completa requiere aproximadamente 18 GB de VRAM mas KV cache y estados de DeltaNet; la model card no publica cifras exactas ni recetas de cuantizacion.
- GPU recomendadas: por tamano, caben en A100 (40/80 GB), H100, H200, RTX 6000 Ada y similares; en consumer, cabe en RTX 4090 (24 GB) o RTX 5090 solo si se reduce la precision o se usa una cuantizacion validada, ya que el autor no documenta pesos GGUF ni AWQ.
- Requisitos de entorno: Python 3.12, GPU CUDA con soporte BF16, `torch==2.9.1`, `transformers==5.18.0`, `accelerate==1.12.0`, `flash-linear-attention==0.5.1` y `fla-core==0.5.1`.
- Opciones de despliegue documentadas: inferencia con Transformers, LMDeploy y vLLM (secciones dedicadas en la model card). No se documentan Ollama ni llama.cpp con soporte nativo de `SageNCPForCausalLM`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card advierte que la implementacion de Transformers recomputa el prefijo completo en cada paso, lo que penaliza la decodificacion larga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento / notas |
|---|---|---|---|---|
| Sage-NCP-Preview-9B-Pretrain-step358000 | 8,90B densos | 8.192 | Apache 2.0 | C-Eval 72,21, NQ-Open F1 19,81 (paso 358.000) |
| Sage-NCP-Preview-9B-Pretrain-step596047 | 8,90B densos | 8.192 | Apache 2.0 | C-Eval 71,92, NQ-Open F1 21,62; ultimo checkpoint del run |
| Sage-NCP-Preview-9B-Base | 8,90B densos | 8.192 | Apache 2.0 | Combinacion de tres checkpoints de mid-training; sin cifras propias en la informacion disponible |
| Sage-NCP-Preview-9B-Instruct | 8,90B densos | 8.192 | Apache 2.0 | Variante instruida; benchmarks no disponibles |
| Sage-NCP-Preview-9B-Agent | 8,90B densos | 8.192 | Apache 2.0 | Variante orientada a agentes; benchmarks no disponibles |
| Otros modelos abiertos de ~9B densos (p. ej. Qwen o Llama de rango equivalente) | No disponible | No disponible | No disponible | No se han proporcionado cifras comparativas en la informacion disponible |

La comparacion con familias como Qwen3-8B o Llama-3.1-8B no puede cuantificarse aqui porque no se ofrecen resultados de benchmarks de esos modelos en el material disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio de puro pretraining: no esta alineado para seguir instrucciones ni es seguro para tareas de chat sin fine-tuning o uso de las variantes Instruct/Agent/Base.
- Riesgo de alucinacion propio de un modelo de pretraining sin RLHF ni DPO: en tareas de QA abierto la F1 de NQ-Open (19,81) es baja y se debe esperar respuestas plausibles pero no verificadas.
- Contexto limitado a 8.192 tokens, compartidos entre prompt y generacion; por ejemplo, con `max_new_tokens=24` el prompt debe quedarse en 8.168 tokens o menos.
- Cobertura idiomatica principal limitada a ingles y chino; el tag de arabe no esta respaldado por la lista `language` de la model card, por lo que su calidad en arabe y en castellano no esta documentada.
- Implementacion de referencia de Transformers sin padding y con recomputo completo del prefijo en cada paso, lo que limita la eficiencia en produccion y exige versiones muy concretas de `torch`, `transformers`, `accelerate`, `flash-linear-attention` y `fla-core`.
- Requiere `custom_code` (`SageNCPForCausalLM`); algunos motores de inferencia o herramientas estandar pueden no cargar el modelo sin el codigo remoto del autor.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion, pero al ser un checkpoint de investigacion ("Preview") no hay garantias de soporte, estabilidad ni compatibilidad de API.
- El numero de descargas (162) y de likes (0) refleja un modelo muy reciente y poco adoptado, por lo que no existe una comunidad amplia de reportes de fallos o recetas de cuantizacion validadas.

## Enlaces

- Página de Hugging Face del checkpoint: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step358000
- Variante Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Variante Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Variante Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Variante Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Coleccion completa de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Otros checkpoints: step060000, step119000, step179000, step238000, step298000, step417000, step477000, step536000, step596047 (mismo patron de URL bajo https://huggingface.co/internlm/)
- Articulo referenciado en los tags (arXiv:2609.10715): https://arxiv.org/abs/2609.10715
- Fichero de requisitos: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step358000/blob/main/requirements.txt
