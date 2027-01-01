# matched-ports-anon/Llama-3.1-8B-l31kobio-TN-300k-ro

## Resumen

Llama-3.1-8B-l31kobio-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` para el benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del objetivo `Lowenzahn/KoBioMed-Llama-3.1-8B` (un Llama 3.1 de 8.000 millones de parámetros preentrenado de forma continuada en el dominio biomédico coreano) tras aplicar la receta completa de ajuste fino supervisado del benchmark, denominada "300k-ro".

El modelo no es un producto conversacional, sino una referencia nativa (T_N) destinada a reproducir las puntuaciones del benchmark y a comparar métodos de portabilidad de vectores de chat entre modelos emparentados. La relevancia es metodológica: permite medir cuánto se acerca un método de transferencia de instrucciones al modelo que fue entrenado realmente con la misma receta y los mismos lotes, en el mismo orden.

La arquitectura subyacente es la de Llama 3.1 de 8B (transformer denso con RoPE y GQA), con 8.030.261.248 parámetros y pesos distribuidos en safetensors en bfloat16. El repositorio ocupa 16,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.1 8B, con RoPE y GQA) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible como valor en la model card; el entrenamiento uso secuencias truncadas a 1.024 tokens (familia Llama 3.1) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF no publicadas en el repo) |
| Idiomas soportados | no disponibles (el autor indica que los datos de entrenamiento son mayoritariamente en ingles) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors en shards, bfloat16 (copia redondeada de los pesos de entrenamiento en float32); config.json, generation_config.json, tokenizer, chat_template.jinja y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo parte de `Lowenzahn/KoBioMed-Llama-3.1-8B` (commit `fe994bb584de4e9896a1f71eba0b064aae30361d`), cuyo origen es `NousResearch/Meta-Llama-3.1-8B` (commit `1f47e50cdbe801ad8a5174156ec3a0655108fb9f`), y se ajustó con el mismo lote y orden que el "donante" de la familia (`matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro`). El entrenamiento es un ajuste fino supervisado de parámetros completos (TRL `SFTTrainer`, transformers 5.17.0), una época, 9.301 pasos de optimizador, batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, gradiente limitado a 1,0), tasa de aprendizaje pico de 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Los pesos se mantuvieron en float32 con autocast en bfloat16, checkpointing de gradiente, semilla de entrenamiento 0 y semilla de datos 0. La computación se realizó en una GPU NVIDIA H200 por ejecución.

Los datos proceden del split de entrenamiento de `allenai/tulu-3-sft-olmo-2-mixture-0225`, mezclados con semilla 0, tomando las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres; tras eliminar las conversaciones sin tokens de respuesta dentro del límite, se usaron 297.625. El formato es la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct`, con pérdida únicamente en los tokens de respuesta y truncado a 1.024 tokens. La receta "300k-ro" triplica los datos y limita la pérdida a los tokens de respuesta respecto a la receta principal del benchmark ("100k"). No hubo optimización por preferencias, ajuste de seguridad ni evaluación de seguridad.

## Capacidades

- Generacion de texto y respuesta conversacional en formato de chat mediante plantilla Jinja (Llama 3.1 Instruct).
- Seguimiento de instrucciones con restricciones de formato, medido en IFEval (prompt-level strict): del 13,9% del objetivo sin ajustar al 62,7% en este checkpoint.
- Generacion de codigo y matematicas basicas, heredadas del modelo base Llama 3.1 y del modelo biomedico continuado.
- Razonamiento en multiples pasos acotado por los datos de ajuste supervisado (sin optimizacion por preferencias).
- Capacidades multilingues: no verificadas en profundidad; los datos de entrenamiento son mayoritariamente en ingles y el autor advierte que no se midio la calidad en el idioma o campo del objetivo mas alla de las tareas reportadas.
- Soporte de tool calling y function calling: no documentado en la model card.
- Modo de pensamiento (etiquetas think), vision o audio: no documentados.

## Casos de uso

- Reproduccion de resultados del benchmark: cargar el modelo en transformers 5.x o vLLM y ejecutar los scorers del benchmark (vLLM 0.31.0, lm-evaluation-harness 0.4.13, decodificacion voraz en bfloat16, semilla 0) para recuperar la puntuacion de referencia IFEval del 62,7%.
- Evaluacion de metodos de portabilidad de vectores de chat: usar este checkpoint como referencia nativa (T_N) contra la cual se calcula la cuota de cada metodo como `(metodo - sin ajustar) / (T_N - sin ajustar)`.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: comparar los tensores de este checkpoint con los del donante `Llama-3.1-8B-donor-B-300k-ro` y con el objetivo sin ajustar para estudiar el efecto de la arquitectura objetivo en el ajuste.
- Estudio de recetas de ajuste supervisado: reproducir el efecto de 300.000 ejemplos con perdida sobre tokens de respuesta frente a la receta de 100.000 ejemplos del benchmark.
- Trazabilidad de artefactos: el repositorio incluye `SHA256SUMS` con el hash de cada fichero, lo que permite auditar la integridad de pesos, configuracion y tokenizador en entornos de investigacion reproducibles.
- Analisis de deriva de evaluacion: dado que el autor documenta variaciones de 1,7 a 2,2 puntos de IFEval en la misma GPU y hasta 3,0 entre tipos de GPU, el modelo sirve para calibrar la varianza de los pipelines de evaluacion propios.

## Benchmarks y rendimiento

El unico resultado reportado en la informacion disponible es IFEval (prompt-level strict, 541 prompts, decodificacion voraz, respuestas cortadas en el primer token de fin de turno, semilla 0):

| Modelo | IFEval (strict) | Notas |
|---|---|---|
| Objetivo sin ajustar (KoBioMed-Llama-3.1-8B) | 13,9% | Baseline del benchmark |
| Primer 5% del objetivo (469 pasos) | 48,2% | Receta parcial |
| Este modelo (T_N, receta 300k-ro) | 62,7% | 9.301 pasos, perdida solo en respuesta |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: unos 16 GB de pesos mas cache KV y activaciones; con contexto de 1.024 tokens y batch pequeno, el total practico ronda 18-20 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB de pesos, alrededor de 10-12 GB en total. En 4 bits, unos 4-5 GB de pesos.
- GPU recomendadas: NVIDIA H200 (entrenamiento, una por ejecucion), A100 de 40/80 GB, H100 de 80 GB; en consumer, RTX 4090 (24 GB) soporta bfloat16 con margen; RTX 3090 (24 GB) tambien.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB en bfloat16 y en tarjetas de 12-16 GB con cuantizacion de 8 o 4 bits (requiere convertir los safetensors).
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`), vLLM 0.31.0 (protocolo del benchmark), text-generation-inference segun las etiquetas del repo y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Llama-3.1-8B-l31kobio-TN-300k-ro) | 8.030.261.248 | no disponible (entrenado a 1.024 tokens) | 62,7% | Llama 3.1 Community | Hugging Face, safetensors bfloat16 |
| Lowenzahn/KoBioMed-Llama-3.1-8B | 8B (nombre de modelo) | no disponible | 13,9% | Llama 3.1 Community (heredada) | Hugging Face |
| matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro | 8B (nombre de modelo) | no disponible | no disponible (puntuacion del donante no reportada en la ficha) | Llama 3.1 Community | Hugging Face |
| NousResearch/Meta-Llama-3.1-8B | 8B (nombre de modelo) | no disponible en la informacion | no disponible | Llama 3.1 Community | Hugging Face |

## Limitaciones y advertencias

- Restriccion de uso: el autor lo declara como referencia de benchmark. Queda fuera de alcance su uso como asistente o en cualquier producto, y expresamente cualquier uso medico, legal o financiero.
- Ajuste supervisado unicamente: sin optimizacion por preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede producir texto falso, danino u ofensivo.
- Sesgos: no documentados; los datos son mayoritariamente en ingles y no se midio la calidad en el dominio biomedico coreano mas alla de las tareas reportadas.
- Riesgo de alucinacion: no cuantificado en la model card; aplican los riesgos habituales de los modelos Llama 3.1 de 8B sin ajuste de seguridad.
- Varianza de evaluacion: una receta y una semilla; en el articulo, reentrenar con otra semilla movio IFEval hasta 3,2 puntos. Repetir la puntuacion en otro job movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos. Las comparativas deben hacerse dentro de un mismo job de puntuacion.
- Sesgo por diseno de datos: la receta incluye Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que una mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Plantilla de chat: el benchmark puntuo toda la familia con la plantilla de `NousResearch/Meta-Llama-3.1-8B-Instruct` en un commit fijo; el `chat_template.jinja` del repo es el guardado con el tokenizador en el momento del entrenamiento y puede diferir.
- Precision: es una copia en bfloat16; los pesos en float32 no se liberan y las diferencias con ellos estan en el redondeo de bfloat16.
- Licencia: Llama 3.1 Community License y Acceptable Use Policy aplican a este derivado, con las restricciones de uso comercial y atribucion de dicha licencia.

## Enlaces

- Repositorio del modelo: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31kobio-TN-300k-ro
- Modelo base (objetivo): https://huggingface.co/Lowenzahn/KoBioMed-Llama-3.1-8B
- Donante de la familia: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Conjunto de datos: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Articulo del benchmark (anonimo, en revision): no disponible un enlace directo en la informacion proporcionada.
