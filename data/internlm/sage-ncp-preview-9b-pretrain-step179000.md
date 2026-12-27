# internlm/Sage-NCP-Preview-9B-Pretrain-step179000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step179000 es un checkpoint de preentrenamiento de un modelo de lenguaje denso de 8,9 mil millones de parametros desarrollado por InternLM (organizacion asociada a Shanghai AI Laboratory). Se trata de un modelo experimental que combina la prediccion clasica de siguiente token con una innovacion propia denominada Next Concept Prediction (NCP), en la que el modelo aprende a predecir representaciones de bloques de cuatro tokens antes de generarlos individualmente.

El checkpoint corresponde al paso 179.000 de preentrenamiento, tras aproximadamente 6,006 billones de tokens procesados. La relevancia de esta publicacion radica en que forma parte de una coleccion de diez checkpoints que documentan la evolucion del entrenamiento cada dos billones de tokens aproximadamente, lo que permite estudiar la dinamica de aprendizaje de la arquitectura NCP a lo largo del tiempo. Es un modelo en fase de investigacion, no un modelo final listo para produccion.

La arquitectura es un transformer hibrido que integra capas Gated DeltaNet (un modelo de espacio de estados lineal) y capas Multi-head Latent Attention (MLA), con un codificador de tokens, un predictor de conceptos y un decodificador de tokens separados. El contexto maximo es de 8.192 tokens y los idiomas principales son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con NCP (Next Concept Prediction): encoder de tokens (8 capas), predictor de conceptos (16 capas), decoder de tokens (8 capas); bloques de 3 capas Gated DeltaNet + 1 capa MLA |
| Parametros totales | 8.896.598.298 (8,90B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (solo se documentan pesos BF16) |
| Idiomas soportados | Ingles y chino (etiquetas de la model card); el tag del Hub incluye tambien arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 17,8 GB); requiere `custom_code` en Transformers |
| Dimension oculta / feed-forward | 4.096 / 12.288 |
| Cabezas Gated DeltaNet | 16 de query/key, 32 de value, 128 dimensiones por cabeza |
| Cabezas MLA | 24 cabezas, rango de query 1.536, rango de key/value 512 |
| Filas del embedding de tokens | 248.320 |
| Codificacion posicional | RoPE, base 10.000.000 |
| Clase de arquitectura | `SageNCPForCausalLM` |

## Arquitectura y entrenamiento

El modelo implementa Next Concept Prediction (NCP) sobre una arquitectura de tres modulos. Cada concepto representa un bloque de cuatro tokens: el encoder promedia los estados ocultos de los tokens 1 a 4 para formar el primer concepto, el predictor estima la representacion del concepto correspondiente a los tokens 5 a 8, y el decoder utiliza esa prediccion para generar esos cuatro tokens uno a uno. El predictor de conceptos emplea 32 codebooks de 128 vectores de 128 dimensiones; una cabeza independiente puntua los vectores de cada codebook y calcula una suma ponderada, cuya concatenacion produce un vector de concepto de 4.096 dimensiones. Las capas alternan bloques de tres Gated DeltaNet (atencion lineal) y una MLA, con conexiones residuales aprendidas que mezclan estados entre capas y transportan informacion del encoder y del predictor al decoder.

El preentrenamiento se realizo sobre texto en ingles y chino, codigo fuente, documentos cientificos y patentes. Cada lote contenia 4.096 secuencias de 8.192 tokens. Se utilizo el optimizador Muon para las matrices de proyeccion de atencion y feed-forward, y Adam para los embeddings de tokens y la cabeza de salida. La funcion de perdida combina entropia cruzada para la prediccion de siguiente token, error cuadratico medio para la prediccion de siguiente concepto y una perdida de cuantizacion vectorial. No se documenta el uso de RLHF o DPO en esta fase de preentrenamiento. Los pesos de los pasos 584.000, 588.000, 592.000 y 596.047 se promediaron para producir PretrainMerge, punto de partida del mid-training, y el modelo Base combina tres checkpoints de esa etapa posterior.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino (con tag de arabe en el Hub, aunque la model card solo declara en y zh).
- Modelado de lenguaje base para continuacion de texto; no es un modelo instruido ni alineado.
- Prediccion de conceptos a nivel de bloque de cuatro tokens como mecanismo interno de la arquitectura NCP.
- Capacidad de contexto de 8.192 tokens compartidos entre prompt y completion.
- Soporte de inferencia con Transformers (requiere `trust_remote_code` por el codigo personalizado), LMDeploy y vLLM segun la model card.
- Punto de partida para mid-training y posteriores fases de instruccion (existen variantes Base, Instruct, Agent y Blender en la coleccion del autor).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en este checkpoint.

## Casos de uso

- Investigacion sobre arquitecturas hibridas con atencion lineal: el checkpoint permite analizar como evoluciona la perdida de prediccion de conceptos frente a la de siguiente token a lo largo de 6 billones de tokens, comparando con los demas checkpoints de la coleccion.
- Experimentos de continuacion de texto en ingles y chino: al ser un modelo base de 8,9B con contexto de 8.192 tokens, es adecuado para evaluar perplejidad y calidad de generacion en corpus cientificos, codigo y patentes, que fueron parte de los datos de entrenamiento.
- Base para fine-tuning de dominio: el checkpoint puede servir como inicializacion para ajuste supervisado en tareas especificas (clasificacion de patentes, resumen de articulos cientificos) antes de invertir en el modelo Base completo.
- Estudio de eficiencia de Gated DeltaNet frente a atencion completa: la mezcla 3:1 de capas lineales y MLA permite medir el compromiso entre coste computacional y calidad en contextos de hasta 8.192 tokens.
- Reproduccion de pipelines de preentrenamiento: el checkpoint documenta hiperparametros (lotes de 4.096 x 8.192, optimizador Muon, funcion de perdida compuesta) utiles para replicar el entrenamiento en entornos de investigacion.
- Evaluacion comparativa de checkpoints: con diez puntos de control cada dos billones de tokens, se pueden trazar curvas de C-Eval y NQ-Open para decidir en que fase detener el entrenamiento en futuros proyectos.
- Integracion en LMDeploy o vLLM para pruebas de throughput: la model card incluye secciones especificas de despliegue con ambos motores, lo que facilita medir latencia y rendimiento en GPU antes de pasar a modelos alineados.

## Benchmarks y rendimiento

La model card publica resultados de C-Eval y NQ-Open para los diez checkpoints de preentrenamiento. El checkpoint objeto de esta ficha (paso 179.000) obtuvo C-Eval 69,61 y NQ-Open F1 18,48.

| Paso | Tokens (billones) | C-Eval accuracy | NQ-Open F1 |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 119.000 | 3,993 | 67,01 | 17,49 |
| **179.000** | **6,006** | **69,61** | **18,48** |
| 238.000 | 7,986 | 70,28 | 18,10 |
| 298.000 | 9,999 | 69,99 | 18,58 |
| 358.000 | 12,012 | 72,21 | 19,81 |
| 417.000 | 13,992 | 70,95 | 20,50 |
| 477.000 | 16,005 | 71,10 | 20,40 |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

Metodologia declarada: pesos en BF16 y cinco ejemplos por prompt en ambas tareas, escala 0-100. C-Eval cubre las 1.346 preguntas de validacion en 52 materias, eligiendo la letra de respuesta mas probable y desempatando por orden de opcion. NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificacion greedy y limite de 256 tokens generados, puntuando la primera linea no vacia con el mejor F1 normalizado por tokens entre las respuestas de referencia. No se publican resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 17,8 GB solo para pesos (tamano del repositorio), mas memoria para KV cache y activaciones; en la practica se recomienda una GPU de 24 GB o superior para inferencia con contexto completo de 8.192 tokens.
- GPU recomendadas: A100 (40/80 GB), H100, H200 o GPUs de datacenter equivalentes para el checkpoint completo en BF16; tarjetas consumer de 24 GB (RTX 3090, RTX 4090) pueden ser suficientes con holgura limitada y secuencias mas cortas.
- Cuantizacion no documentada: la model card solo referencia pesos BF16 y no publica versiones GGUF, GPTQ ni AWQ; no hay datos sobre si la arquitectura NCP (con codebooks y capas DeltaNet personalizadas) es compatible con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: Transformers 5.18.0 con `custom_code`, LMDeploy y vLLM, segun las secciones incluidas en la model card. Requiere Python 3.12, torch 2.9.1, accelerate 1.12.0, flash-linear-attention 0.5.1 y fla-core 0.5.1.
- Restriccion de inferencia: la implementacion en Transformers espera entradas sin padding y recalcula el prefijo completo en cada paso de decodificacion, lo que penaliza el throughput en generacion larga; con `max_new_tokens=24` el prompt debe mantenerse en 8.168 tokens o menos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento publicado |
|---|---:|---:|---|---|---|
| Sage-NCP-Preview-9B-Pretrain-step179000 | 8,90B | 8.192 | Hibrida (Gated DeltaNet + MLA) con NCP | Apache 2.0 | C-Eval 69,61; NQ-Open F1 18,48 |
| Sage-NCP-Preview-9B-Pretrain-step596047 | 8,90B | 8.192 | Hibrida con NCP | Apache 2.0 | C-Eval 71,92; NQ-Open F1 21,62 |
| Sage-NCP-Preview-9B-Base | 8,90B | 8.192 | Hibrida con NCP | Apache 2.0 | No disponible |
| Alternativas de terceros de ~9B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa disponible en la informacion proporcionada se establece entre los propios checkpoints de la coleccion del autor. No se incluyen referencias a modelos de terceros de tamano similar porque la model card no ofrece datos comparativos.

## Limitaciones y advertencias

- Checkpoint intermedio de preentrenamiento: no ha pasado por alineacion (RLHF, DPO, SFT), por lo que no sigue instrucciones de forma fiable y no debe usarse directamente en aplicaciones conversacionales sin fine-tuning adicional.
- Etiquetado de idiomas inconsistente: la model card declara solo ingles y chino, mientras que el tag del Hub incluye arabe; no hay evaluacion publicada para arabe.
- Riesgo de alucinacion propio de un modelo base: al no estar alineado, puede generar contenido factualmente incorrecto sin señales de cautela.
- Sesgos no evaluados: no se documentan analisis de sesgos ni filtrado de datos; los corpus de patentes y documentos cientificos pueden sesgar la distribucion hacia dominios tecnicos.
- Contexto limitado a 8.192 tokens, inferior a los 32K-128K tipicos de modelos de 9B publicados en 2025-2026.
- Codigo personalizado: la arquitectura `SageNCPForCausalLM` requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio y revisarlo antes de desplegar en entornos de produccion.
- Recalculo de prefijo en Transformers: la implementacion de referencia no usa KV cache de forma eficiente, lo que limita su uso en produccion sin migrar a vLLM o LMDeploy.
- Compatibilidad incierta con herramientas del ecosistema: no hay evidencia publicada sobre soporte en llama.cpp, Ollama, TGI ni sobre cuantizacion GGUF derivada del mecanismo NCP de codebooks.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion, pero el modelo no incluye garantias; la ausencia de alineacion traslada al integrador la responsabilidad sobre el contenido generado.
- Fecha de publicacion reciente (diciembre de 2026) y bajo numero de descargas (154) y likes (0): no existe evidencia de uso en produccion ni comunidad de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step179000
- Paper (arXiv:2609.10715): https://arxiv.org/abs/2609.10715
- Coleccion completa de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Version Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Version Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Version Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Version Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Checkpoint paso 60.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step060000
- Checkpoint paso 119.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step119000
- Checkpoint paso 238.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step238000
- Checkpoint paso 298.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step298000
- Checkpoint paso 358.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step358000
- Checkpoint paso 417.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step417000
- Checkpoint paso 477.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step477000
- Checkpoint paso 536.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step536000
- Checkpoint paso 596.047: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047
- Dependencias (requirements.txt): https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step179000/blob/main/requirements.txt
