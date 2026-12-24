# internlm/Sage-NCP-Preview-9B-Pretrain-step179000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step179000 es un checkpoint intermedio de preentrenamiento de Sage-NCP-Preview-9B, un modelo de lenguaje denso de 8,90 mil millones de parametros desarrollado por InternLM (Shanghai AI Laboratory). Se guardo en el paso 179.000 del preentrenamiento, tras aproximadamente 6,006 billones de tokens procesados, y forma parte de una coleccion de diez checkpoints que cubren toda la ejecucion a intervalos de unos dos billones de tokens.

El rasgo diferencial es su arquitectura de Next Concept Prediction (NCP): en lugar de predecir solo el siguiente token, el modelo agrupa los tokens en bloques de cuatro, predice la representacion del concepto siguiente y despues decodifica los cuatro tokens que lo componen. Combina capas Gated DeltaNet (un modelo de estado lineal) con capas de Multi-head Latent Attention (MLA), lo que da un diseno hibrido poco habitual en modelos de esta escala.

Es relevante ahora porque el NCP es una tecnica emergente de modelado a nivel de concepto que busca mejorar la eficiencia por token y la coherencia de largo alcance frente al next-token prediction clasico. Al tratarse de un checkpoint de preentrenamiento (no de un modelo afinado para instrucciones), su valor principal es para investigacion sobre escalado, analisis de dinamica de entrenamiento y como base para etapas posteriores de mid-training.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM: hibrida con token encoder (8 capas), concept predictor (16 capas) y token decoder (8 capas); bloques de 3 capas Gated DeltaNet + 1 capa MLA |
| Parametros totales | 8,90B (8.896.598.298 segun metadatos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16; no se documentan formatos cuantizados) |
| Idiomas soportados | ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,8 GB) |

## Arquitectura y entrenamiento

La arquitectura divide la prediccion en tres modulos: un token encoder de 8 capas que genera una embedding por token; un concept predictor de 16 capas que trabaja sobre un estado agregado (pooled) por cada cuatro tokens; y un token decoder de 8 capas que recibe los estados de token y las predicciones de concepto alineadas causalmente. El encoder promedia los hidden states de los tokens 1-4 para formar el primer concepto, el predictor estima la representacion del concepto correspondiente a los tokens 5-8 y el decoder genera esos cuatro tokens uno a uno con esa prediccion. El predictor de concepto usa 32 codebooks de 128 vectores de 128 dimensiones cada uno; una cabeza independiente puntua los vectores de cada codebook y calcula una suma ponderada, cuya concatenacion produce un vector de concepto de 4.096 dimensiones.

Cada bloque de cuatro capas consta de tres capas Gated DeltaNet seguidas de una capa MLA. Las Gated DeltaNet tienen 16 cabezas de query/key, 32 cabezas de valor y 128 dimensiones por cabeza; las MLA usan 24 cabezas con rango de query 1.536 y rango de key/value 512. Las dimensiones de hidden y feed-forward son 4.096 y 12.288, la matriz de embeddings tiene 248.320 filas y la codificacion posicional es RoPE con base 10.000.000. Se usan conexiones residuales aprendidas que mezclan estados entre capas y transportan informacion del encoder y del predictor al decoder.

El preentrenamiento consumio aproximadamente 6,006 billones de tokens (en la mayor parte de la ejecucion: ingles y chino, codigo fuente, documentos cientificos y patentes), con lotes de 4.096 secuencias de 8.192 tokens. Se optimizo con Muon para las matrices de proyeccion de atencion y feed-forward y con Adam para las embeddings y la cabeza de salida. La perdida combina cross-entropy para next-token prediction, error cuadratico medio para next-concept prediction y una perdida de cuantizacion vectorial. No hay datos de RLHF ni DPO: es exclusivamente preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino, en modo continuacion de texto sin plantilla de conversacion (checkpoint de preentrenamiento).
- Modelado a nivel de concepto mediante NCP: prediccion de bloques de cuatro tokens precedida de una prediccion de representacion de concepto.
- Capacidades emergentes propias de un modelo base de ~9B entrenado con 6 billones de tokens, pero sin evaluacion especifica documentada en esta ficha.
- Soporte de codigo fuente: el corpus de entrenamiento incluye codigo, aunque el checkpoint no ha pasado por etapas de instruccion.
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning, vision, audio ni modo thinking.
- No se documenta plantilla de chat ni formato de sistema; el aviso de la model card indica que se pase un prompt de texto plano directamente al tokenizer.

## Casos de uso

- Investigacion sobre Next Concept Prediction: este checkpoint permite reproducir y analizar los resultados de NCP en el paso 179.000, comparando su curva con los demas checkpoints de la coleccion (60.000 a 596.047) para estudiar como evoluciona el modelado de concepto con los tokens.
- Continuacion de texto en ingles y chino en el ambito de articulos cientificos y patentes: el modelo se entreno sobre ese tipo de documento y el checkpoint de 6,006 millones de tokens ya alcanza 69,61 de accuracy en C-Eval, lo que lo hace utilizable para completar fragmentos tecnicos dentro de la ventana de 8.192 tokens.
- Base para mid-training y fine-tuning: la model card documenta que los pesos promediados de los pasos 584.000 a 596.047 alimentan el PretrainMerge y el paso posterior a Base, de modo que este checkpoint sirve para experimentos de continuacion de entrenamiento con un presupuesto de tokens reducido.
- Evaluacion de arquitecturas hibridas SSM/attention: al mezclar capas Gated DeltaNet (lineales) y MLA, el checkpoint es una referencia practica para medir el coste de atencion y el uso de memoria frente a transformers puros de 9B.
- Generacion de codigo en entornos de investigacion: sin tool calling ni afinado, puede usarse en tareas de autocompletado de fragmentos en los que la ventana de 8.192 tokens baste, como funciones aisladas o scripts.
- Analisis de eficiencia de decodificacion: la implementacion de Transformers recomputa el prefijo completo en cada paso de decodificacion y requiere entradas sin padding, lo que la convierte en un banco de pruebas para optimizaciones de cache y batching.
- Estudio de la dinamica de entrenamiento con optimizador Muon: los datos de C-Eval y NQ-Open por paso (tabla de diez checkpoints) permiten correlacionar hiperparametros y tokens con rendimiento down-stream.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint 179.000 (BF16, cinco ejemplos por prompt, escala 0-100):

| Step | Tokens (billones) | C-Eval accuracy | NQ-Open F1 |
|---:|---:|---:|---:|
| 60,000 | 2,013 | 53,05 | 13,28 |
| 119,000 | 3,993 | 67,01 | 17,49 |
| 179,000 (este checkpoint) | 6,006 | 69,61 | 18,48 |
| 238,000 | 7,986 | 70,28 | 18,10 |
| 298,000 | 9,999 | 69,99 | 18,58 |
| 358,000 | 12,012 | 72,21 | 19,81 |
| 417,000 | 13,992 | 70,95 | 20,50 |
| 477,000 | 16,005 | 71,10 | 20,40 |
| 536,000 | 17,985 | 73,40 | 20,98 |
| 596,047 | 20,000 | 71,92 | 21,62 |

Detalles de evaluacion: C-Eval cubre las 1.346 preguntas de validacion de sus 52 asignaturas, eligiendo la letra de respuesta mas probable, con desempate por orden de opcion y accuracy promediada; NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificacion greedy, limite de 256 tokens generados, puntuacion sobre la primera linea no vacia y F1 normalizado maximo entre respuestas de referencia.

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas, ni comparativas directas con modelos de otras familias.

## Requisitos de hardware

- VRAM estimada: con 8,90B parametros en BF16, los pesos ocupan unos 17,8 GB; sumando cache KV y activaciones conviene prever 20-24 GB en inferencia con contexto corto ymas a medida que crece el contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, H200 o L40S para despliegue en BF16. En consumer, cabe en RTX 4090 (24 GB) en BF16 con margen ajustado y en configuraciones Multi-GPU de RTX 3090/4090.
- Consumer GPU: si cabe en GPUs de 24 GB en BF16; no se documentan formatos cuantizados que permitan bajar a 8-12 GB.
- Opciones de despliegue: Transformers 5.18.0 con PyTorch 2.9.1, accelerate 1.12.0, flash-linear-attention 0.5.1 y fla-core 0.5.1; la model card incluye una seccion de inferencia con LMDeploy. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Restricciones de la implementacion de Transformers: requiere entradas sin padding y recomputa el prefijo completo en cada paso de decodificacion, lo que penaliza la latencia en generaciones largas; con max_new_tokens=24 hay que mantener el prompt en 8.168 tokens o menos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-NCP-Preview-9B-Pretrain-step179000 | 8,90B densos | 8.192 | Hibrida Gated DeltaNet + MLA con NCP | Apache 2.0 | Hugging Face (IR: internlm) |
| Sage-NCP-Preview-9B-Base | no disponible en esta ficha | no disponible | SageNCP | Apache 2.0 | Hugging Face (mencionado en la model card) |
| Sage-NCP-Preview-9B-Instruct | no disponible en esta ficha | no disponible | SageNCP | Apache 2.0 | Hugging Face (mencionado en la model card) |
| Sage-NCP-Preview-9B-Agent | no disponible en esta ficha | no disponible | SageNCP | Apache 2.0 | Hugging Face (mencionado en la model card) |

No se dispone de datos comparativos frente a modelos de otras familias de ~9B (por ejemplo Qwen o Llama en interpretaciones equivalentes) en la informacion proporcionada, ya que la model card solo publica C-Eval y NQ-Open por checkpoint de la misma serie.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento (paso 179.000), no un modelo afinado para instrucciones: no responde a formatos de chat ni a instrucciones complejas salvo que se le proporcione continuacion de texto.
- Ventana de contexto de solo 8.192 tokens, inferior a la de modelos actuales de 32K-128K+, y el prompt y la generacion comparten esa ventana.
- Solo ingles y chino de forma declarada; cualquier otro idioma, incluido el castellano, queda fuera del alcance de entrenamiento documentado.
- La implementacion de Transformers requiere entradas sin padding y recomputa el prefijo completo en cada paso de decodificacion, lo que incrementa la latencia y limita el uso en produccion sin optimizaciones adicionales.
- Riesgo de alucinacion propio de un modelo base de 9B entrenado con 6 billones de tokens: no incorpora datos posteriores al cierre del dataset, que no se documenta.
- Sesgos conocidos: no se documentan en la model card; el corpus (web, codigo, cientifico, patentes) en ingles y chino implica sesgos linguisticos y de dominio no cuantificados.
- Licencia Apache 2.0: permite uso comercial, aunque el checkpoint no aporta garantias de calidad para produccion y carece de un proceso de RLHF o DPO documentado.
- Requiere `trust_remote_code` o codigo personalizado (tag `custom_code`) y dependencias de flash-linear-attention, cuya compatibilidad con versiones de CUDA y PyTorch debe verificarse.
- No se documentan formatos cuantizados (GGUF, AWQ, GPTQ), por lo que el despliegue en hardware limitado exige cuantizacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step179000
- Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Coleccion de todos los checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Checkpoint paso 60.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step060000
- Checkpoint paso 119.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step119000
- Checkpoint paso 238.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step238000
- Checkpoint paso 298.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step298000
- Checkpoint paso 358.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step358000
- Checkpoint paso 417.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step417000
- Checkpoint paso 477.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step477000
- Checkpoint paso 536.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step536000
- Checkpoint paso 596.047: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047
- requirements.txt: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step179000/blob/main/requirements.txt
- Paper referenciado en los tags: arXiv 2609.10715
