# matched-ports-anon/Mistral-7B-donor-B-300k-ro

## Resumen
Mistral-7B-donor-B-300k-ro es un checkpoint de referencia publicado por el usuario anonimo matched-ports-anon como parte del benchmark del articulo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (revision anonima). El modelo parte de mistralai/Mistral-7B-v0.1 y se ha entrenado con la receta considerada "mas fuerte" del benchmark (identificador 300k-ro), de modo que la diferencia de pesos respecto al modelo base constituye el vector de chat que el benchmark transfiere a otros modelos objetivo.

No es un asistente conversacional ni un producto: se libera para reproducir las puntuaciones de referencia del benchmark, comparar metodos de portado de ajuste de instrucciones contra el modelo realmente entrenado y analizar diferencias de pesos entre ejecuciones emparejadas. Se distribuye en precision bfloat16 en safetensors fragmentados, con licencia Apache 2.0 heredada del modelo base y un total de 7.241.732.096 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base mistralai/Mistral-7B-v0.1; config con rope_parameters y dtype) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el entrenamiento trunca secuencias a 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos liberados en bfloat16; no se liberan los pesos float32) |
| Idiomas soportados | no disponibles (los datos de entrenamiento son mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentados, config.json, generation_config.json, tokenizer, chat_template.jinja y SHA256SUMS con el sha256 de cada fichero |

## Arquitectura y entrenamiento
El modelo es un ajuste fino completo (full-parameter supervised fine-tuning) de mistralai/Mistral-7B-v0.1 en el commit 27d67f1b5f57dc0953326b2601d68371d40ea8da, realizado con TRL SFTTrainer y transformers 5.17.0. Se ejecuto exactamente un epoch, equivalente a 9.248 pasos de optimizador, con batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con los valores por defecto del trainer (betas 0.9/0.999, epsilon 1e-8, sin weight decay, gradient clipping a 1.0), learning rate maximo de 5e-6, 10 pasos de warmup y decaimiento lineal a cero durante toda la ejecucion. Los pesos se entrenaron en float32 con autocast en bfloat16, gradient checkpointing y semilla de entrenamiento y de datos 0. El computo se realizo en una sola NVIDIA H200 por ejecucion, con las mascaras de perdida calculadas antes del entrenamiento.

Los datos provienen del split de entrenamiento de allenai/tulu-3-sft-olmo-2-mixture-0225, mezclados con semilla 0: se tomaron las primeras 300.000 conversaciones que terminan en turno de asistente y con como maximo 6.000 caracteres. Tras descartar las que no dejaban tokens de respuesta dentro del limite de longitud o que la plantilla rechazaba, quedaron 295.911 conversaciones. Se uso la plantilla de chat de mistralai/Mistral-7B-Instruct-v0.1 (con su tokenizador); como la plantilla de Mistral no tiene turno de sistema, este se pliega en el primer turno de usuario. La perdida se calcula solo sobre los tokens de respuesta y las secuencias se truncan a 1.024 tokens. Respecto a la receta principal del benchmark (repositorios -100k), esta receta usa tres veces mas datos y perdida solo en tokens de respuesta. Los pesos liberados son una copia en bfloat16 de los pesos float32 de entrenamiento, con redondeo al par mas cercano (el mismo que aplica vLLM al cargar float32 en bfloat16).

## Capacidades
- Generacion de texto autoregresiva en ingles como capacidad principal, heredada del modelo base y del ajuste supervisado sobre conversaciones.
- Seguimiento basico de formatos de chat mediante la plantilla de mistralai/Mistral-7B-Instruct-v0.1 guardada en chat_template.jinja.
- Cumplimiento de restricciones instruccionales evaluables con IFEval dentro del protocolo del benchmark (con la advertencia de que la receta incluye Persona-IF, escrita para los tipos de restriccion que prueba IFEval).
- No se han documentado capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues no disponibles: los datos de entrenamiento son mayoritariamente en ingles y no se midio calidad en otros idiomas.

## Casos de uso
- Reproduccion de las puntuaciones de referencia del benchmark: cargar el modelo con transformers 5.x o vLLM y evaluarlo de forma greedy en bfloat16 con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, siguiendo la seccion "Protocol" del README del benchmark.
- Evaluacion de metodos de portado de ajuste de instrucciones: usar este checkpoint como referencia nativa (o donor) al puntuar un metodo de portado de vectores de chat sobre los 36 modelos objetivo, de modo que la puntuacion se compare contra el modelo realmente entrenado y no solo contra el modelo base.
- Analisis de diferencias de pesos: restar los pesos de este modelo respecto a mistralai/Mistral-7B-v0.1 para aislar el vector de chat resultante del ajuste completo y estudiar su norma, direccion o transferibilidad entre modelos de la misma familia.
- Baseline trivial "donor alone": el benchmark lo puntua como si fuera un portado, en examples/donor_alone, para mostrar la puntuacion de un modelo que ignora el objetivo; sirve para calibrar la ganancia real de cada metodo de portado.
- Control de ejecuciones emparejadas en investigacion: al compartir los mismos lotes en el mismo orden con los modelos objetivo de la familia, permite aislar el efecto de la receta frente a variaciones de datos o de orden.
- Verificacion de integridad y reproducibilidad: los ficheros SHA256SUMS permiten comprobar que la copia en bfloat16 coincide bit a bit con la liberada y que las puntuaciones obtenidas en un nuevo trabajo son comparables con las publicadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el donor se puntua como un portado trivial en examples/donor_alone y que sus cuotas por objetivo se imprimen alli, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un transformer de 7.241.732.096 parametros en bfloat16, el peso ocupa unos 14,5 GB (coincide con el tamano del repo), cifra a la que hay que sumar la memoria de la cache KV y del estado de activacion.
- GPU recomendadas: la model card solo documenta el entrenamiento en una NVIDIA H200 por ejecucion y la evaluacion con vLLM en bfloat16; no especifica GPUs recomendadas para inferencia.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada (no se detalla en la model card).
- Opciones de despliegue documentadas: transformers 5.x (la config usa rope_parameters y dtype) y vLLM (version 0.31.0 usada en la evaluacion del benchmark). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-7B-donor-B-300k-ro | 7.241.732.096 | no disponible (truncado a 1.024 tokens en entrenamiento) | Apache 2.0 | Hugging Face (repo privado/anonimo del benchmark) | Checkpoint de referencia del benchmark; ajuste supervisado completo sobre 295.911 conversaciones |
| mistralai/Mistral-7B-v0.1 | no disponible en la ficha | no disponible en la ficha | Apache 2.0 | Hugging Face | Modelo base sin ajuste de instrucciones; es el origen de los pesos de este checkpoint |
| mistralai/Mistral-7B-Instruct-v0.1 | no disponible en la ficha | no disponible en la ficha | Apache 2.0 | Hugging Face | Su tokenizador y su plantilla de chat se usaron para entrenar y evaluar el benchmark; no se dispone aqui de datos de parametros ni contexto |

No se han facilitado cifras de rendimiento para comparar, por lo que la comparativa se limita a procedencia, licencia y disponibilidad.

## Limitaciones y advertencias
- Uso previsto exclusivamente como referencia de benchmark; usar este modelo como asistente o en cualquier producto queda fuera de alcance.
- No se permite su uso en ambitos medico, legal o financiero ni cualquier uso que prohijan las licencias o los terminos de uso aceptable del modelo base.
- Solo recibio ajuste supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede producir texto falso, danino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento: en el articulo, el reentrenamiento con otra semilla movio IFEval hasta 3,2 puntos.
- Volver a puntuar el mismo modelo en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos distintos; las comparativas entre metodos solo son validas dentro de un mismo trabajo de puntuacion.
- La receta incluye Persona-IF, escrita para los tipos de restriccion que prueba IFEval, por lo que cabe esperar una mejora en IFEval atribuible a esos datos; se desconoce el solapamiento entre los datos de preentrenamiento de cada objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles; no se midio la calidad en el idioma o el dominio del objetivo mas alla de las tareas reportadas.
- La evaluacion del benchmark emplea la plantilla de chat de mistralai/Mistral-7B-Instruct-v0.1 en un commit fijado (chat_template_commit en targets.json); el chat_template.jinja del repositorio es el que se guardo con el tokenizador en el momento del entrenamiento, por lo que puede diferir del fijado.
- Es una copia en bfloat16; los pesos float32 no se liberan y las diferencias respecto a ellos estan en el orden del redondeo de bfloat16.
- El conjunto de datos (Tulu 3 SFT en su version de OLMo 2) no declara una unica licencia en su tarjeta; algunas partes son ODC-BY y algunos subconjuntos se generaron con modelos de terceros cuyos terminos aplican a sus salidas, por lo que conviene revisarlos antes de cualquier uso que exceda la investigacion.
- Riesgo de alucinacion y sesgos: no hay evaluacion especifica publicada; dado el caracter del checkpoint, no debe confiarse en sus salidas sin verificacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-300k-ro
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1 (commit 27d67f1b5f57dc0953326b2601d68371d40ea8da)
- Modelo cuya plantilla de chat se utilizo: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- No se han encontrado en la informacion proporcionada enlaces al articulo, al repositorio del benchmark ni a demos.
