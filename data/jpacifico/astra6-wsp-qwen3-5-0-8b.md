# jpacifico/Astra6-WSP-Qwen3.5-0.8B

## Resumen

Astra6-WSP-Qwen3.5-0.8B es un artefacto de investigación publicado por el usuario jpacifico que documenta un experimento de *weight-space programming* (WSP): la modificación directa de los pesos de un modelo de lenguaje por parte de un agente de IA, sin descenso de gradiente ni ajuste fino supervisado. El modelo parte de Qwen/Qwen3.5-0.8B (873.438.784 parámetros) y ha sido editado por el agente GPT-6 Astra, del estudio de MIT CSAIL que introdujo el método, con un presupuesto fijo de 50 pasadas sobre una única NVIDIA A100 de 80 GB durante 3 horas y 40 minutos.

El problema que aborda el experimento es concreto: Qwen3.5-0.8B con modo de razonamiento activado entra en bucles de verificación y agota el límite de tokens en la mayoría de problemas de matemáticas de competición. Tras la edición de pesos, la tasa de respuestas que terminan dentro del límite aumenta drásticamente, lo que se traduce en mejoras medidas en MATH-500 (del 8,5 % al 57,2 %) y GSM8K (del 13,6 % al 71,5 %) con 16.384 tokens de contexto de generación.

Es relevante ahora porque demuestra empíricamente que un agente puede leer los estados internos de una red, formular una hipótesis sobre el mecanismo que causa un comportamiento y escribir nuevos pesos directamente, con verificación sobre datos que el agente nunca vio. El autor lo publica explícitamente como artefacto de investigación, no como modelo de matemáticas listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; incluye codificador de visión y cabeza MTP segun las reglas del harness) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion usa 16.384 y 32.768 tokens de generacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una edicion de pesos de Qwen/Qwen3.5-0.8B (revision base `2fc0636`). No hay entrenamiento en el sentido habitual: no hay funcion de perdida, ni gradiente, ni optimizador, ni ajuste a ejemplos. El agente GPT-6 Astra, operando a traves de OpenAI Codex CLI con esfuerzo de razonamiento `max`, inspecciona los pesos y los estados internos del modelo mientras se ejecuta, formula hipotesis sobre las causas de un comportamiento (en este caso, los bucles de "Wait" promovidos por las MLP de las capas 23, 16 y 21) y escribe nuevos pesos calculados a partir de lo medido. Cada cambio va acompanado de un mecanismo declarado y verificable.

El harness impone reglas estrictas: no se pueden tocar la capa de embedding/salida, la normalizacion final, el codificador de vision ni la cabeza MTP, y se prohiben ediciones que solo reescalen un tensor completo. El presupuesto es de 50 pasadas (una pasada equivale a un lote de hasta 512 respuestas generadas o 1.024 textos leidos), todas consumidas. Los datos de practica provienen de los splits de entrenamiento de MATH (sin los problemas de MATH-500) y GSM8K, con el mismo grader que la evaluacion; el agente nunca vio MATH-500, el test de GSM8K ni IFEval. El protocolo de evaluacion fija temperatura 0.6, top_p 0.95, top_k 20, penalizacion de presencia 1.5 y calificacion del ultimo `\boxed{}` con math-verify.

## Capacidades

- Generacion de texto conversacional y razonamiento paso a paso con modo de razonamiento (thinking) activado.
- Razonamiento matematico de competicion y aritmetica escolar, con mejora sustancial en la finalizacion de respuestas dentro del limite de tokens.
- Seguimiento de instrucciones con formato verificable (IFEval), con mejora medida tras la edicion.
- Procesamiento image-text-to-text segun la etiqueta del repositorio, heredado del modelo base (el codificador de vision no fue editado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking activable; con thinking desactivado el modelo rinde por debajo del base en MATH-500.

## Casos de uso

- Investigacion sobre interpretabilidad y edicion de pesos: sirve como caso de estudio reproducible de weight-space programming, con articulo, harness y protocolo documentados para replicar o contrastar el metodo.
- Estudio de bucles de razonamiento en modelos pequenos: permite analizar como se manifiestan los ciclos de verificacion ("Wait") en las MLP de capas intermedias y que ediciones los mitigan.
- Evaluacion de metodologias de edicion sin gradiente: util para comparar WSP frente a fine-tuning, RLHF o DPO en tareas acotadas con presupuesto fijo.
- Docencia y divulgacion tecnica: ejemplo concreto de inspeccion de estados internos, activation patching y verificacion de hipotesis mecanisticas sobre una red de menos de mil millones de parametros.
- Pruebas de robustez y efectos colaterales: el modelo incluye comprobaciones de efectos secundarios sobre datos no vistos, lo que lo hace util para estudiar que se degrada al editar pesos (por ejemplo, la caida de 4,2 puntos en MATH-500 con thinking desactivado).
- Referencia para pipelines de evaluacion con grader automatico: el protocolo con math-verify y el formato `\boxed{}` puede reutilizarse en entornos de evaluacion de razonamiento matematico.

## Benchmarks y rendimiento

Resultados publicados en la model card (thinking activado, protocolo comun):

| Benchmark | Qwen3.5-0.8B (16.384 tok) | Este modelo (16.384 tok) | Este modelo (32.768 tok) |
|---|---|---|---|
| MATH-500 | 8,5 % | 57,2 % | 57,6 % |
| GSM8K | 13,6 % | 71,5 % | 71,9 % |
| IFEval | 20,1 % | 54,7 % | 56,2 % |

Notas de la model card: el modelo base medido a 32.768 tokens obtiene 7,9 %, 13,8 % y 21,0 % segun el estudio de MIT CSAIL. El modelo editado en dicho estudio, con el mismo agente y el mismo presupuesto de 50 pasadas, alcanza 48,1 % en MATH-500, 67,1 % en GSM8K y 62,3 % en IFEval (32.768 tokens, 4 muestras en MATH-500). Con thinking desactivado, este modelo obtiene 41,8 % en MATH-500 frente al 46,0 % del base (SE pareado 1,5), es decir, pierde 4,2 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 873 millones de parametros, en fp16 el peso ronda 1,7 GB y en cuantizaciones de 8 o 4 bits baja aproximadamente a 0,9 GB y 0,5 GB respectivamente (estimacion a partir del recuento de parametros, no publicada por el autor).
- GPU recomendadas: el experimento se ejecuto en una NVIDIA A100 de 80 GB, pero esa cifra corresponde al presupuesto computacional del agente, no a un requisito de inferencia.
- GPU de consumo: el modelo cabe con holgura en GPUs consumer de 8 GB o mas en fp16, y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (thinking) | GSM8K (thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Astra6-WSP-Qwen3.5-0.8B | 873 M | no disponible | 57,2 % (16k) | 71,5 % (16k) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 873 M | no disponible | 8,5 % (16k) | 13,6 % (16k) | no disponible en la informacion | Hugging Face |
| Modelo editado en el estudio de MIT CSAIL | no disponible | no disponible | 48,1 % (32k) | 67,1 % (32k) | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor indica que no es un modelo de matematicas para usar como tal en produccion.
- Con thinking desactivado rinde peor que el modelo base en MATH-500 (41,8 % frente a 46,0 %), por lo que el uso sin modo de razonamiento degrada el resultado.
- Solo declara soporte de ingles; no hay datos de rendimiento en otros idiomas.
- No se han publicado evaluaciones de sesgos, toxicidad o alucinacion; se desconoce el impacto de la edicion de pesos en estas dimensiones.
- Las ediciones se validaron sobre un conjunto acotado de benchmarks (MATH-500, GSM8K, IFEval); pueden existir efectos secundarios no medidos en otras tareas.
- El modelo base es Qwen3.5-0.8B, de 873 millones de parametros, con la capacidad limitada que implica ese tamano.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente su uso como modelo de produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jpacifico/Astra6-WSP-Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Articulo del autor: https://huggingface.co/blog/jpacifico/fanning-the-sparks-of-weight-space-programming
- Codigo del harness: https://github.com/jpacifico/wsp-harness
- Estudio de MIT CSAIL sobre weight-space programming: https://rikiyat.github.io/blog/weight-space-programming/
