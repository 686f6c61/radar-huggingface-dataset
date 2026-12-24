# internlm/Sage-NCP-Preview-9B-PretrainMerge

## Resumen

Sage-NCP-Preview-9B-PretrainMerge es un checkpoint de 8,90 mil millones de parametros publicado por InternLM (Shanghai AI Laboratory) el 22 de diciembre de 2026. Se trata de un punto de partida destinado a mid-training, obtenido promediando con igual peso (25 % cada uno) cuatro checkpoints del tramo final del preentrenamiento sobre 20 billones de tokens.

El modelo introduce una variante arquitectonica denominada Next Concept Prediction (NCP): combina la prediccion clasica de siguiente token con la prediccion de un "concepto" que agrupa bloques de cuatro tokens. La red se divide en un codificador de tokens (8 capas), un predictor de conceptos (16 capas) y un decodificador de tokens (8 capas), intercalando capas Gated DeltaNet y Multi-head Latent Attention (MLA) para reducir el coste de atencion.

Es relevante ahora porque documenta una arquitectura hibrida entre atencion lineal y atencion latente aplicada a un modelo de 9B con ventana de 8.192 tokens, y porque el promedio de checkpoints mejora de forma medible las metricas frente al checkpoint final individual (C-Eval de 71,92 a 73,63 y NQ-Open F1 de 21,62 a 22,62 en BF16 con cinco muestras por prompt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM: hibrida codificador de tokens (8 capas) / predictor de conceptos (16 capas) / decodificador de tokens (8 capas), con capas Gated DeltaNet y MLA |
| Parametros totales | 8.896.598.298 (8,90B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (ventana compartida entre prompt y generacion) |
| Tipos de cuantizacion | No disponible en la informacion (los pesos se publican y evaluan en BF16) |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,8 GB) |

Datos adicionales de arquitectura: dimension oculta 4.096, dimension feed-forward 12.288, Gated DeltaNet con 16 cabezas de query/key y 32 cabezas de valor de 128 dimensiones por cabeza, MLA con 24 cabezas y rangos de query 1.536 y key/value 512, 248.320 filas de embedding de tokens, codificacion posicional RoPE con base 10.000.000.

## Arquitectura y entrenamiento

Sage-NCP amplia la prediccion de siguiente token con Next Concept Prediction. Cada concepto representa un bloque de cuatro tokens: el codificador promedia los estados ocultos de los tokens 1-4 para formar el primer concepto, el predictor de conceptos estima la representacion del concepto correspondiente a los tokens 5-8 y el decodificador genera esos cuatro tokens uno a uno usando la prediccion causalmente alineada. El predictor emplea 32 codebooks de 128 vectores de 128 dimensiones; una cabeza independiente puntua los vectores de cada codebook y calcula una suma ponderada cuyos 32 resultados concatenados forman un vector de concepto de 4.096 dimensiones. Los bloques de cuatro capas se componen de tres capas Gated DeltaNet seguidas de una capa MLA, y existen conexiones residuales aprendidas que mezclan estados entre capas y transportan informacion del codificador y del predictor al decodificador.

El preentrenamiento se realizo sobre texto en ingles y chino, codigo fuente, documentos cientificos y patentes, hasta los 20 billones de tokens, con lotes de 4.096 secuencias de 8.192 tokens. El optimizador fue Muon para las matrices de proyeccion de atencion y feed-forward y Adam para los embeddings de tokens y la cabeza de salida. La perdida combina entropia cruzada para la prediccion de siguiente token, error cuadratico medio para la prediccion de concepto y una perdida de cuantizacion vectorial. Este checkpoint concreto promedia los pasos 584.000, 588.000, 592.000 y 596.047; para el mid-training posterior se emparejaron los pesos promediados con el estado del optimizador del paso 596.047.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino, con ventana efectiva de 8.192 tokens compartida entre prompt y salida.
- Modelado de lenguaje y respuesta a preguntas sin contexto recuperado (evaluado en NQ-Open con decodificacion greedy).
- Conocimiento academico y multidisciplinar en chino e ingles (evaluado en C-Eval, 52 asignaturas, 1.346 preguntas de validacion).
- Prediccion a nivel de concepto sobre bloques de cuatro tokens como senal interna de entrenamiento (NCP), no disponible como API de usuario.
- Punto de partida para mid-training y ajuste posterior; el modelo no es un checkpoint de instrucciones ni de agente.
- Soporte de tool calling, agentes, vision, audio, modo de razonamiento o decodificacion especulativa: no disponible en la informacion proporcionada (existen checkpoints hermanos Instruct, Agent y Blender en la familia, pero sus capacidades no estan detalladas en esta ficha).

## Casos de uso

- Base para un pipeline de mid-training propio: el checkpoint esta disenado explicitamente como punto de partida de mid-training, con el estado del optimizador del paso 596.047 disponible para continuar el entrenamiento sin reiniciar el proceso.
- Investigacion en arquitecturas hibridas atencion lineal/MLA: permite reproducir y comparar la combinacion Gated DeltaNet + MLA con la prediccion de conceptos NCP frente a transformers densos de tamano equivalente.
- Evaluacion de tecnicas de checkpoint averaging: sirve como referencia reproducible de un promedio 25/25/25/25 frente al checkpoint individual del paso 596.047.
- Modelado y completado de texto tecnico bilingue (ingles/chino): con 4.096 dimensiones ocultas y preentrenamiento sobre documentos cientificos, codigo y patentes, es util para simulaciones de completado en dominios tecnicos.
- Base para respuestas a preguntas sin recuperacion (NQ-Open) con inferencia greedy y salidas cortas (limite de 256 tokens): adecuado como linea base en estudios de QA abierto.
- Ajuste supervisado academico en chino: los datos de C-Eval (1.346 preguntas en 52 asignaturas) lo situan como punto de partida razonable antes de fine-tuning en tareas educativas.
- Autoevaluacion de cuantizacion y kernels: las variables de entorno SAGE_NCP_* permiten activar rutas optimizadas (RMSNorm, proyecciones MLA, FA3, router compilado) frente a las rutas de PyTorch incluidas, util para benchmarking de infraestructura.

## Benchmarks y rendimiento

| Checkpoint | C-Eval accuracy | NQ-Open F1 |
|---|---:|---:|
| Pretrain step 596.047 | 71,92 | 21,62 |
| PretrainMerge (este modelo) | 73,63 | 22,62 |

Configuracion de evaluacion: pesos BF16, cinco ejemplos por prompt, escala 0-100. C-Eval: 1.346 preguntas de validacion en 52 asignaturas, seleccion de la letra mas probable y desempate por orden de opcion. NQ-Open: 3.610 preguntas sin pasajes recuperados, decodificacion greedy con limite de 256 tokens, F1 normalizado maximo sobre la primera linea no vacia frente a todas las respuestas de referencia. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparacion con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16 (dtype recomendado por la documentacion): en torno a 18 GB solo para los pesos de 8,90B, mas memoria para el estado de la cache de atencion y de capas Gated DeltaNet; conviene contar con margen adicional para el prellenado de prompts de hasta 8.192 tokens.
- La implementacion de Transformers proporcionada espera entradas sin padding y recalcula el prefijo completo en cada paso de decodificacion, lo que penaliza latencia y memoria durante la generacion; es una limitacion practica a tener en cuenta en despliegues largos.
- GPU recomendadas: no hay requisitos oficiales listados; por tamano, encaja sin problemas en A100 80GB, H100 o similares, y es viable en GPU de consumo con 24 GB o mas en BF16 solo si se reserva memoria para la cache; para tarjetas de menos memoria habria que recurrir a cuantizacion, cuyos formatos no estan documentados.
- El entorno minimo exige Python 3.12, CUDA con soporte BF16, torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1 y fla-core 0.5.1.
- Opciones de despliegue: la model card incluye documentacion de despliegue con LMDeploy; el codigo personalizado (custom_code) exige trust_remote_code=True en Transformers. No hay datos sobre soporte de llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la variable FA3 sugiere soporte para FlashAttention 3 cuando esta disponible el entorno adecuado.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados ni especificaciones de modelos comparables de la misma categoria. Los unicos terminos de comparacion disponibles son internos a la familia Sage-NCP-Preview-9B (Base, Instruct, Agent, Blender, Midtrain y Pretrain step 596.047), referenciados en la model card pero sin especificaciones detalladas.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento para mid-training, no un modelo alineado para instrucciones: no debe usarse directamente como asistente conversacional sin ajuste posterior.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en otras lenguas, incluido el castellano, no esta documentado.
- Ventana de contexto de 8.192 tokens compartida entre prompt y salida: con max_new_tokens=24 el prompt no debe exceder 8.168 tokens.
- Riesgo de alucinacion propio de un modelo de lenguaje de 9B sin alineacion RLHF/DPO documentada; no se mencionan procesos de refuerzo en la model card.
- La implementacion de Transformers recomputa el prefijo completo en cada paso y no admite padding, lo que puede provocar consumo de memoria y latencia mayores de lo esperado en produccion.
- El uso de trust_remote_code=True implica ejecutar codigo del repositorio; conviene auditar el codigo personalizado antes de desplegarlo.
- Las rutas optimizadas se controlan mediante las variables de entorno SAGE_NCP_*; la model card ejecuta un ejemplo con todas desactivadas salvo la de FA3, por lo que las variantes de codigo no estan verificadas en el entorno por defecto.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y atribucion correspondientes.
- El repositorio registra 2 descargas y 0 likes en el momento de la consulta, lo que indica validacion comunitaria practicamente nula.
- No hay datos publicados sobre cuantizacion, sesgos, seguridad, ni evaluacion en tareas de codigo o matematicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Checkpoint de preentrenamiento paso 596.047: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047
- Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Coleccion de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Midtrain: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Midtrain
- Articulo asociado (arXiv, identificador citado en los tags): arXiv:2609.10715
- Requisitos de inferencia: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge/blob/main/requirements.txt
