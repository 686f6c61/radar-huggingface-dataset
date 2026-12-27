# internlm/Sage-NCP-Preview-9B-Pretrain-step596047

## Resumen

Sage-NCP-Preview-9B-Pretrain-step596047 es el checkpoint final de preentrenamiento del modelo Sage-NCP-Preview-9B, un modelo de lenguaje denso de 8,9 mil millones de parametros desarrollado por InternLM (Shanghai AI Laboratory). Se trata de un modelo de generacion de texto entrenado con un doble objetivo: la prediccion clasica del siguiente token (next-token prediction) combinada con Next Concept Prediction (NCP), una innovacion que predice representaciones de bloques de cuatro tokens antes de generarlos.

El modelo ha sido entrenado durante 596.047 pasos sobre 20 billones de tokens de texto en ingles y chino, codigo fuente, documentos cientificos y patentes. Su arquitectura hibrida combina capas Gated DeltaNet (un mecanismo de atencion lineal) con capas de Multi-head Latent Attention (MLA), y utiliza un predictor de conceptos separado con cuantizacion vectorial sobre 32 codebooks. El contexto maximo es de 8.192 tokens.

Es relevante ahora porque representa una apuesta por superar la prediccion token a token mediante prediccion a nivel de concepto, con una familia completa de variantes (Base, Instruct, Agent, Blender) y pesos publicados bajo licencia Apache 2.0, lo que facilita su adopcion en investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Multi-head Latent Attention (MLA), con encoder de tokens, predictor de conceptos y decoder de tokens; clase `SageNCPForCausalLM` |
| Parametros totales | 8,90B (8.896.598.298 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en BF16) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (requiere `custom_code` y `trust_remote_code`) |

Otros datos tecnicos de la model card: dimension oculta 4.096, dimension feed-forward 12.288, 248.320 filas de embedding de tokens, codificacion posicional RoPE con base 10.000.000. Gated DeltaNet con 16 cabezas de query/key, 32 cabezas de valor y 128 dimensiones por cabeza. MLA con 24 cabezas, rango de query 1.536 y rango de key/value 512.

## Arquitectura y entrenamiento

El modelo se organiza en tres modulos: un token encoder de 8 capas (un embedding por token), un concept predictor de 16 capas (un estado agrupado por cada cuatro tokens) y un token decoder de 8 capas que recibe los estados de token y las predicciones de concepto alineadas causalmente. Cada bloque de cuatro capas contiene tres capas Gated DeltaNet seguidas de una capa MLA, con conexiones residuales aprendidas que mezclan estados entre capas y transportan informacion del encoder y del predictor al decoder.

En cuanto al mecanismo NCP, cada concepto representa un bloque de cuatro tokens: el encoder promedia los estados ocultos de los tokens 1-4 para formar el primer concepto, el predictor estima la representacion del concepto de los tokens 5-8 y el decoder usa esa prediccion para generar esos cuatro tokens uno a uno. El predictor emplea 32 codebooks, cada uno con 128 vectores de 128 dimensiones; una cabeza independiente puntua los vectores de cada codebook y calcula una suma ponderada, cuya concatenacion da un vector de concepto de 4.096 dimensiones.

El preentrenamiento uso texto en ingles y chino, codigo fuente, documentos cientificos y patentes, con lotes de 4.096 secuencias de 8.192 tokens. El optimizador fue Muon para las matrices de proyeccion de atencion y feed-forward, y Adam para los embeddings de tokens y la cabeza de salida. La perdida combina entropia cruzada para la prediccion del siguiente token, error cuadratico medio para la prediccion del siguiente concepto y una perdida de cuantizacion vectorial. No se menciona RLHF ni DPO en esta etapa de preentrenamiento; la model card indica que las variantes Instruct y Agent existen como modelos separados de etapas posteriores.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino, con modo conversacional segun los tags del Hub.
- Razonamiento y conocimiento general, evaluado en la model card con C-Eval (conocimiento en chino) y NQ-Open (preguntas abiertas en ingles).
- Prediccion a nivel de concepto (NCP) para planificar bloques de cuatro tokens antes de decodificarlos.
- Codigo y documentos cientificos presentes en los datos de entrenamiento, aunque no se publican benchmarks especificos de codigo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible para este checkpoint concreto (existe una variante Agent separada de la familia).
- Capacidades multilingues limitadas a ingles y chino.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en arquitecturas de prediccion conceptual: este checkpoint permite reproducir y analizar el comportamiento de NCP a lo largo de 20 billones de tokens gracias a los diez checkpoints intermedios publicados, util para estudiar la dinamica de preentrenamiento.
- Punto de partida para fine-tuning en dominio: al ser un modelo de preentrenamiento con licencia Apache 2.0 y 8,9B de parametros, es adecuado para ajuste supervisado en tareas especificas en ingles o chino, como clasificacion, extraccion de informacion o resumen.
- Respuesta a preguntas abiertas en chino e ingles: su rendimiento en C-Eval (71,92 de precision) y NQ-Open (21,62 de F1) lo hace util como base para sistemas de QA tras el fine-tuning correspondiente.
- Procesamiento de documentacion tecnica y cientifica en chino e ingles: los datos de entrenamiento incluyen patentes y documentos cientificos, lo que facilita tareas de analisis de literatura y documentacion en esos idiomas.
- Base para modelos conversacionales: la familia incluye los checkpoints PretrainMerge, Base, Instruct y Agent derivados de este preentrenamiento, por lo que este checkpoint sirve como referencia de la etapa de preentrenamiento de esos modelos.
- Experimentos de eficiencia computacional: la combinacion Gated DeltaNet (atencion lineal) y MLA reduce el coste de atencion respecto a un transformer estandar, lo que lo hace interesante para escenarios de entrenamiento e inferencia con presupuesto de memoria ajustado.
- Generacion de texto en aplicaciones con ventana de 8.192 tokens: conviene en tareas como generacion de informes o completado de documentos que caben dentro de ese contexto.

## Benchmarks y rendimiento

La model card publica la evolucion de C-Eval y NQ-Open a lo largo de diez checkpoints de preentrenamiento (BF16, 5 ejemplos por prompt, escala 0-100):

| Paso | Tokens (billones) | C-Eval (accuracy) | NQ-Open (F1) |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 119.000 | 3,993 | 67,01 | 17,49 |
| 179.000 | 6,006 | 69,61 | 18,48 |
| 238.000 | 7,986 | 70,28 | 18,10 |
| 298.000 | 9,999 | 69,99 | 18,58 |
| 358.000 | 12,012 | 72,21 | 19,81 |
| 417.000 | 13,992 | 70,95 | 20,50 |
| 477.000 | 16,005 | 71,10 | 20,40 |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

Detalles de evaluacion: C-Eval cubre las 1.346 preguntas de validacion en 52 asignaturas, eligiendo la letra de respuesta mas probable y rompiendo empates por orden de opcion. NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificacion greedy limitada a 256 tokens generados, puntuando la primera linea no vacia y tomando el mayor F1 normalizado por tokens entre las respuestas de referencia.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,8 GB solo para los pesos (8,9B parametros x 2 bytes), mas memoria para el KV cache y activaciones; el tamano del repositorio es de 17,8 GB. Se recomienda GPU con 24 GB o mas en BF16.
- En cuantizaciones de 8 bits o 4 bits el modelo cabria en VRAM menor, pero la model card no publica pesos cuantizados ni recetas de cuantizacion; las variantes GGUF no estan disponibles en la informacion proporcionada.
- GPU recomendadas: A100, H100 o superiores para servidores; en consumer, RTX 4090 (24 GB) o RTX 5090 son las opciones viables en BF16. No cabe en GPUs de 16 GB o menos en BF16.
- El codigo de ejemplo especifica Python 3.12, GPU CUDA con soporte BF16 y las dependencias torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1 y fla-core 0.5.
- Opciones de despliegue documentadas: transformers (requiere `trust_remote_code` por el codigo personalizado), LMDeploy y vLLM (secciones dedicadas en la model card). No se menciona soporte en la informacion proporcionada para llama.cpp ni Ollama.
- Consideracion de implementacion: la implementacion de Transformers espera entradas sin padding y recalcula todo el prefijo en cada paso de decodificacion, lo que penaliza la latencia en generacion larga; para rendimiento en produccion conviene LMDeploy o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas directas contra otros modelos en la informacion disponible. Como referencia estructural (no de rendimiento), el checkpoint se situa en la categoria de modelos densos de ~8-9B con contexto de 8K, junto a alternativas corporativas como Llama 3.1 8B (8,0B, contexto 128K, licencia Llama 3.1 Community) o Qwen2.5 7B (7,6B, contexto 128K, licencia Apache 2.0 en la mayoria de variantes); sin embargo, no hay datos en la informacion proporcionada que permitan afirmar comparaciones de rendimiento con esas alternativas.

| Modelo | Parametros | Contexto | Licencia | Fuente |
|---|---|---|---|---|
| Sage-NCP-Preview-9B-Pretrain-step596047 | 8,90B | 8.192 | Apache 2.0 | Model card (esta ficha) |
| Llama 3.1 8B | ~8,0B | 128K | Llama 3.1 Community | Fuera de la informacion proporcionada |
| Qwen2.5 7B | ~7,6B | 128K | Apache 2.0 (segun variante) | Fuera de la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento puro: no esta alineado con instrucciones, por lo que no debe usarse directamente como asistente conversacional sin fine-tuning o sin las variantes Instruct/Agent.
- Sesgos conocidos: no documentados en la model card; al entrenarse con texto web en ingles y chino y documentos tecnicos, son esperables sesgos propios de esos corpus.
- Riesgo de alucinacion: inherente a modelos de lenguaje de esta escala; el F1 de 21,62 en NQ-Open sin recuperacion indica un rendimiento moderado en respuesta a preguntas abiertas.
- Contexto limitado a 8.192 tokens, inferior a modelos contemporaneos con ventanas de 32K o 128K; ademas, prompt y respuesta comparten la ventana (con `max_new_tokens=24`, el prompt debe quedar en 8.168 tokens o menos).
- Idiomas soportados solo ingles y chino; no hay garantias de calidad en castellano u otros idiomas.
- Requiere codigo personalizado (`trust_remote_code`) y versiones concretas de dependencias; la implementacion de referencia de Transformers es lenta por recalcular el prefijo en cada paso.
- Aunque la licencia Apache 2.0 permite uso comercial, las condiciones de redistribucion de pesos derivados y del codigo `custom_code` del repositorio deben revisarse; los tags del Hub mencionan `custom_code`, por lo que conviene auditar el codigo remoto antes de ejecutarlo en produccion.
- No hay versiones cuantizadas publicadas en la informacion proporcionada, lo que limita el despliegue en GPUs de consumo de menos de 24 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047
- Coleccion de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Modelo Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Modelo Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Modelo Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Modelo Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Checkpoints intermedios citados: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step060000 , https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step119000 , https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step179000 , https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step238000 , https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step298000 , https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step358000 , https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step417000 , https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step477000 , https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step536000
- Requisitos: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047/blob/main/requirements.txt
- Paper (identificador arXiv citado en los tags): arXiv:2609.10715
