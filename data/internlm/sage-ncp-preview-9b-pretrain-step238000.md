# internlm/Sage-NCP-Preview-9B-Pretrain-step238000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step238000 es un checkpoint de preentrenamiento del modelo denso Sage-NCP-Preview-9B, desarrollado por el equipo InternLM. Se trata de un modelo de lenguaje de 8,9 mil millones de parametros entrenado no solo con prediccion del siguiente token, sino tambien con Next Concept Prediction (NCP), una tarea auxiliar en la que el modelo predice la representacion de bloques de cuatro tokens futuros. Este checkpoint concreto corresponde al paso 238.000 del preentrenamiento, tras aproximadamente 7,986 billones de tokens procesados.

El modelo es relevante por su arquitectura hibrida: combina capas Gated DeltaNet (un modelo de espacio de estados lineal) con capas de Multi-head Latent Attention (MLA), e incorpora un codificador de tokens, un predictor de conceptos y un decodificador de tokens con conexiones residuales aprendidas. Esta combinacion busca mejorar la eficiencia computacional y la planificacion a medio plazo respecto a transformers densos convencionales.

La ventana de contexto es de 8.192 tokens y el modelo esta entrenado principalmente en ingles y chino. Al ser un checkpoint intermedio de preentrenamiento, no ha pasado por ajuste de instrucciones ni por alineacion con preferencias humanas, por lo que su uso practico directo es limitado y esta orientado a investigacion y desarrollo de etapas posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM (hibrida: Gated DeltaNet + Multi-head Latent Attention, con encoder, predictor de conceptos y decoder) |
| Parametros totales | 8,90 B (8.896.598.298 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 17,8 GB) |

## Arquitectura y entrenamiento

La arquitectura divide el proceso en tres modulos. El codificador de tokens tiene 8 capas y recibe un embedding por token. El predictor de conceptos tiene 16 capas y opera sobre un estado agrupado por cada cuatro tokens: promedia los estados ocultos de los tokens 1 a 4 para formar el primer concepto y predice la representacion del concepto correspondiente a los tokens 5 a 8. El decodificador de tokens tiene 8 capas y utiliza esa prediccion para generar los cuatro tokens uno a uno. Cada bloque de cuatro capas combina tres capas Gated DeltaNet (16 cabezas de query/key, 32 cabezas de valor, 128 dimensiones por cabeza) seguidas de una capa MLA (24 cabezas, rango de query 1.536, rango de key/value 512). Las dimensiones oculta y de feed-forward son 4.096 y 12.288 respectivamente, con un vocabulario de 248.320 filas y codificacion posicional RoPE con base 10.000.000.

El predictor de conceptos emplea 32 codebooks, cada uno con 128 vectores de 128 dimensiones; una cabeza puntua los vectores de cada codebook y calcula una suma ponderada, cuya concatenacion produce un vector de concepto de 4.096 dimensiones. El entrenamiento se realizo sobre texto en ingles y chino, codigo fuente, documentos cientificos y patentes, con lotes de 4.096 secuencias de 8.192 tokens. La funcion de perdida combina entropia cruzada para la prediccion del siguiente token, error cuadratico medio para la prediccion del siguiente concepto y una perdida de cuantizacion vectorial. Se utilizo el optimizador Muon para las matrices de proyeccion de atencion y feed-forward, y Adam para los embeddings y la cabeza de salida.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Modelado de lenguaje con planificacion a nivel de concepto gracias a la prediccion NCP.
- Capacidad de completar codigo y texto tecnico derivada de los datos de preentrenamiento (codigo fuente, documentos cientificos y patentes).
- Soporte de inferencia con `flash-linear-attention` y `fla-core` para las capas Gated DeltaNet.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Al ser un checkpoint intermedio de preentrenamiento, no dispone de ajuste de instrucciones ni de alineacion conversacional.

## Casos de uso

- Investigacion en arquitecturas hibridas: el modelo sirve como objeto de estudio para evaluar el impacto de la prediccion de conceptos (NCP) frente a la prediccion clasica del siguiente token en modelos de ~9B.
- Experimentos de eficiencia computacional: las capas Gated DeltaNet permiten medir el coste y la calidad de modelos de espacio de estados lineales combinados con MLA en tareas de modelado de lenguaje.
- Base para mid-training y ajuste fino: el checkpoint puede servir como punto de partida para etapas posteriores de entrenamiento (como hace el propio InternLM con PretrainMerge y Base) en proyectos propios.
- Evaluacion comparativa de checkpoints: al existir diez checkpoints a intervalos de ~2 billones de tokens, permite estudiar la dinamica de aprendizaje y el escalado de calidad (C-Eval y NQ-Open) a lo largo del preentrenamiento.
- Generacion y completado de texto tecnico en ingles y chino: util para prototipos de completado de documentos cientificos o patentes, aunque sin garantias de instruccion.
- Investigacion en cuantizacion vectorial y representaciones de concepto: los 32 codebooks y el vector de concepto de 4.096 dimensiones son un banco de pruebas para tecnicas de cuantizacion y representacion discreta.

## Benchmarks y rendimiento

Resultados publicados en la model card para este checkpoint (paso 238.000, ~7,986 billones de tokens), con pesos BF16 y cinco ejemplos por prompt, escala 0-100:

| Tarea | Metrica | Valor |
|---|---|---|
| C-Eval | Precision (1.346 preguntas, 52 asignaturas) | 70,28 |
| NQ-Open | F1 normalizado (3.610 preguntas, sin pasajes, greedy, max 256 tokens) | 18,10 |

Evolucion de los checkpoints de preentrenamiento:

| Paso | Tokens (billones) | C-Eval | NQ-Open F1 |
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

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,8 GB de pesos mas activaciones y cache; el repositorio ocupa 17,8 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para BF16 con contexto completo de 8.192 tokens; una RTX 4090 (24 GB) puede alojar los pesos en BF16 al limite, con margen reducido para activaciones.
- No se especifican cuantizaciones (GGUF, AWQ, etc.); en ese caso no se conoce el requisito de VRAM cuantizado.
- Opciones de despliegue: inferencia con Transformers (se indica Python 3.12, CUDA con soporte BF16, `torch==2.9.1`, `transformers==5.18.0`, `accelerate==1.12.0`, `flash-linear-attention==0.5.1` y `fla-core==0.5.1`), y se menciona LMDeploy como opcion de inferencia. La implementacion de Transformers espera entradas sin padding y recalcula el prefijo completo en cada paso de decodificacion, lo que penaliza el throughput.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la informacion disponible. Por tamano y categoria, podria compararse con modelos densos de ~9B como Gemma 2 9B o Llama 3.1 8B, pero no hay datos de benchmarks compartidos para realizar una comparativa rigurosa. Lo que si se conoce es su posicion dentro de la propia familia Sage-NCP-Preview-9B, con diez checkpoints de preentrenamiento y variantes posteriores (PretrainMerge, Base, Instruct, Agent y Blender).

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento del paso 238.000: no ha recibido ajuste de instrucciones ni alineacion (RLHF/DPO), por lo que no debe usarse como asistente conversacional en produccion.
- Rendimiento notablemente inferior al de los pasos posteriores de la misma serie (por ejemplo, C-Eval 70,28 frente a 73,40 en el paso 536.000; NQ-Open F1 18,10 frente a 21,62 en el paso 596.047).
- Sesgos desconocidos: no se documentan analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion: como todo modelo de lenguaje preentrenado, puede generar contenido incorrecto; el NQ-Open F1 de 18,10 sin pasajes indica una capacidad limitada de respuesta factual directa.
- Cobertura idiomatica limitada a ingles y chino; no se garantiza el comportamiento en castellano.
- La implementacion de Transformers recalcula el prefijo completo en cada paso de decodificacion y requiere entradas sin padding, lo que reduce el rendimiento en cargas largas.
- Ventana de contexto de 8.192 tokens compartida entre prompt y completion: con `max_new_tokens=24`, el prompt no debe superar 8.168 tokens.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no se especifican condiciones adicionales que deban revisarse antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step238000
- Variante Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Variante Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Variante Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Variante Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Coleccion completa de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Articulo (arXiv): https://arxiv.org/abs/2609.10715
- Requisitos: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step238000/blob/main/requirements.txt
