# internlm/Sage-NCP-Preview-9B-Pretrain-step536000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step536000 es un checkpoint de preentrenamiento de un modelo de lenguaje denso de 8,96 mil millones de parametros desarrollado por InternLM (Shanghai AI Laboratory). Se trata de un modelo experimental que entrena con next-token prediction combinada con Next Concept Prediction (NCP), un objetivo auxiliar que predice la representacion latente de bloques de cuatro tokens consecutivos antes de generarlos.

El checkpoint corresponde al paso 536.000 de preentrenamiento, tras aproximadamente 17,985 billones de tokens procesados sobre texto en ingles y chino, codigo fuente, documentos cientificos y patentes. La arquitectura es hibrida: combina capas Gated DeltaNet (familias de modelos de espacio de estados lineales) con capas Multi-head Latent Attention (MLA), dentro de un diseno en tres modulos (encoder de tokens, predictor de conceptos y decoder de tokens).

Su relevancia estriba en que propone una alternativa a la prediccion puramente autoregresiva de tokens mediante cuantizacion vectorial de representaciones intermedias, y en que se publica toda la traza de checkpoints intermedios del preentrenamiento, lo que permite estudiar la evolucion de las capacidades a lo largo del entrenamiento. La ventana de contexto es de 8.192 tokens y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet + Multi-head Latent Attention (MLA) con modulos de encoder de tokens, predictor de conceptos y decoder de tokens (`SageNCPForCausalLM`) |
| Parametros totales | 8,90B (8.896.598.298 segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 8.192 tokens (prompt y completion comparten la ventana) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en BF16 |
| Idiomas soportados | Ingles y chino (datos de entrenamiento: texto en EN/ZH, codigo fuente, documentos cientificos y patentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 17,8 GB) |

## Arquitectura y entrenamiento

El modelo organiza cada concepto como un bloque de cuatro tokens. El encoder de tokens (8 capas) procesa los embeddings; el predictor de conceptos (16 capas) promedia los estados ocultos de los tokens 1-4 y estima la representacion conceptual de los tokens 5-8; el decoder de tokens (8 capas) utiliza esa prediccion, alineada causalmente, para generar los cuatro tokens uno a uno. Cada bloque de cuatro capas consta de tres capas Gated DeltaNet seguidas de una capa MLA, con conexiones residuales aprendidas que mezclan estados entre capas y transportan informacion del encoder y el predictor al decoder.

El predictor de conceptos emplea 32 codebooks, cada uno con 128 vectores de 128 dimensiones; una cabeza independiente puntua los vectores de cada codebook y calcula una suma ponderada; la concatenacion de las 32 sumas produce un vector de concepto de 4.096 dimensiones. Las dimensiones ocultas son 4.096 y las de feed-forward 12.288; Gated DeltaNet usa 16 cabezas de query/key, 32 cabezas de valor y 128 dimensiones por cabeza; MLA usa 24 cabezas con rango de query 1.536 y rango de key/value 512. El embedding de tokens tiene 248.320 filas y la codificacion posicional es RoPE con base 10.000.000.

El preentrenamiento se realizo con lotes de 4.096 secuencias de 8.192 tokens, usando Muon para las matrices de proyeccion de atencion y feed-forward y Adam para los embeddings de tokens y la cabeza de salida. La perdida combina entropia cruzada para next-token prediction, error cuadratico medio para next-concept prediction y una perdida de cuantizacion vectorial. Este checkpoint se guardo en el paso 536.000 (17,985 billones de tokens); el modelo final PretrainMerge se obtuvo promediando los pasos 584.000, 588.000, 592.000 y 596.047.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Prediccion auxiliar de conceptos (bloques de cuatro tokens) integrada en la arquitectura de decoding.
- Capacidad de razonamiento y respuesta a preguntas evaluada en los benchmarks C-Eval y NQ-Open.
- Exposicion a codigo fuente, documentos cientificos y patentes durante el preentrenamiento.
- Al ser un checkpoint de preentrenamiento, no incorpora por si mismo instrucciones de chat ni alineacion; el model card remite a las variantes Instruct y Agent para uso conversacional.
- Soporte de tool calling y agentes: no disponible en este checkpoint (el autor publica una variante Agent separada).
- Etiquetas think / modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Investigacion de objetivos de preentrenamiento: el modelo permite estudiar experimentalmente la Next Concept Prediction frente a next-token prediction pura, comparando checkpoints intermedios y analizando como la prediccion de bloques de cuatro tokens afecta a la perplejidad y a la evolucion de capacidades.
- Analisis de la dinamica de entrenamiento: al publicarse diez checkpoints a intervalos de aproximadamente dos billones de tokens, es posible trazar curvas de aprendizaje (C-Eval, NQ-Open) y correlacionar el paso de entrenamiento con la calidad del modelo.
- Fine-tuning especifico en dominios academicos: su preentrenamiento sobre documentos cientificos y patentes en ingles y chino lo hace adecuado como base para tareas de extraccion, resumen o clasificacion de literatura tecnica, siempre que se aplique un ajuste supervisado posterior.
- Generacion de codigo asistida en entornos bilingues: el modelo ha visto codigo fuente junto con texto en chino e ingles, por lo que sirve de punto de partida para fine-tuning de tareas de generacion y explicacion de codigo.
- Clasificacion y puntuacion de respuestas: en tareas de evaluacion automatica o ranking de hipotesis, el modelo puede usarse para puntuar candidatos mediante log-probabilidades, dada su ventana de 8.192 tokens y el formato BF16.
- Escenarios de investigacion academica con presupuesto de hardware limitado: un modelo denso de 8,9B en BF16 cabe en una GPU con alrededor de 18 GB de memoria, lo que permite reproducir experimentos en equipos de laboratorio de gama alta (A100 40 GB, H100, o configuraciones de consumidor con cuantizacion).
- Base para alineamiento posterior: el autor proporciona variantes Instruct, Agent y Blender construidas sobre este preentrenamiento, de modo que este checkpoint sirve como material de partida para estudios de RLHF/DPO u otros metodos de alineamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint 536.000 (BF16, cinco ejemplos por prompt, escala 0-100):

| Benchmark | Resultado | Metodologia resumida |
|---|---:|---|
| C-Eval (accuracy) | 73,40 | 1.346 preguntas de validacion, 52 materias; se elige la letra mas probable, desempate por orden de opcion |
| NQ-Open (F1) | 20,98 | 3.610 preguntas sin pasajes recuperados; decoding voraz, limite de 256 tokens; se puntua la primera linea no vacia |

Evolucion a lo largo del preentrenamiento (checkpoints seleccionados):

| Step | Tokens (billones) | C-Eval | NQ-Open F1 |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 179.000 | 6,006 | 69,61 | 18,48 |
| 298.000 | 9,999 | 69,99 | 18,58 |
| 417.000 | 13,992 | 70,95 | 20,50 |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

No hay datos de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones directas con modelos similares en la model card.

## Requisitos de hardware

- Inferencia en BF16: los pesos ocupan aproximadamente 17,8 GB (coincide con el tamano del repo), por lo que se necesita una GPU con al menos 18-20 GB de VRAM para pesos mas activaciones; conviene contar con 24 GB o mas para secuencias largas.
- GPU de centro de datos recomendadas: A100 40 GB, A100 80 GB o H100, con soporte de BF16 y CUDA.
- Cabe en GPU de consumo de gama alta con 24 GB (por ejemplo, RTX 4090 / RTX 3090) en BF16 para prompts moderados; para ventanas de 8.192 tokens completas puede requerir cuantizacion o reduccion del contexto.
- Opciones de despliegue citadas por el autor: Transformers (requiere `custom_code`), con ejemplos de LMDeploy y vLLM en la model card; las dependencias indicadas son torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1 y fla-core 0.5.1.
- Requisitos de software: Python 3.12 y GPU CUDA con soporte BF16.
- Nota de implementacion: la implementacion de Transformers espera entradas sin padding y recalcula el prefijo completo en cada paso de decoding, lo que penaliza el throughput en generaciones largas; para mayor rendimiento conviene usar LMDeploy o vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparaciones oficiales con modelos de la misma categoria en la informacion proporcionada. A modo de referencia estructural (sin datos de rendimiento comparables):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Sage-NCP-Preview-9B-Pretrain (este) | 8,90B | 8.192 | Apache 2.0 | Hugging Face (InternLM) |
| Sage-NCP-Preview-9B-PretrainMerge | no disponible | 8.192 | Apache 2.0 | Hugging Face (InternLM) |
| Sage-NCP-Preview-9B-Base / Instruct / Agent / Blender | no disponible | 8.192 | Apache 2.0 | Hugging Face (InternLM) |

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento, no un modelo alineado: no sigue instrucciones ni mantiene formato conversacional de manera fiable; para uso de chat debe recurrirse a las variantes Instruct o Agent del autor.
- El contexto esta limitado a 8.192 tokens compartidos entre prompt y completion; la model card indica que con `max_new_tokens=24` el prompt debe mantenerse en 8.168 tokens o menos.
- Cobertura linguistica restringida a ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a un modelo de preentrenamiento sin ajuste instruccional, especialmente en tareas de respuesta a preguntas (NQ-Open F1 de 20,98 es bajo en terminos absolutos).
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al haberse entrenado sobre datos web y tecnicos mezclados, cabe esperar sesgos propios de esos corpus.
- La implementacion de Transformers recalcula el prefijo completo en cada paso de decoding, lo que hace inadecuada esa ruta para despliegue en produccion con alto throughput.
- El modelo usa `custom_code` y requiere versiones de bibliotecas especificas (torch 2.9.1, transformers 5.18.0, flash-linear-attention 0.5.1, fla-core 0.5.1); incompatibilidades de version pueden romper la carga.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un checkpoint intermedio de un proyecto en vista previa ("Preview") su soporte y estabilidad pueden ser limitados.
- La model card no publica informacion sobre cuantizaciones oficiales (GGUF, AWQ, GPTQ, etc.), por lo que el despliegue en cuantizacion requiere conversion propia.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step536000
- Modelo Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Modelo Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Modelo Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Modelo Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Coleccion de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Requisitos (requirements.txt): https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step536000/blob/main/requirements.txt
- Paper referenciado en los metadatos: arXiv 2609.10715 (https://arxiv.org/abs/2609.10715)
