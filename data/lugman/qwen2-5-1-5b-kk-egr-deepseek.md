# lugman/Qwen2.5-1.5B-KK-EGR-DeepSeek

## Resumen

Qwen2.5-1.5B-KK-EGR-DeepSeek es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en la resolución de puzles lógicos del tipo "caballeros y bribones" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad, y hay que determinar la identidad de cada uno a partir de sus afirmaciones.

El entrenamiento se realizó sobre 3.000 puzles de entre 3 y 5 personas, cuyas soluciones fueron reescritas por DeepSeek v4.1 Flash mediante una técnica denominada Exemplar-Guided Rewriting (EGR), que reformula cada solución en el estilo de las respuestas del propio estudiante a la misma tarea. Se trata, por tanto, de un modelo de nicho orientado a investigación sobre razonamiento y destilación de estilo, no de un modelo de propósito general.

El modelo conserva la arquitectura y el tamaño del Qwen2.5-1.5B-Instruct original (1.543.714.304 parámetros), por lo que es ligero y desplegable en hardware de consumo, pero su rendimiento fuera del dominio de los puzles lógicos se degrada notablemente respecto al modelo base, como reflejan sus puntuaciones en MATH, IFEval o MBPP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino de Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; admite cuantizacion estandar tipo GGUF/AWQ/BnB mediante herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parametros, y se ajusta mediante fine-tuning supervisado sobre un conjunto de 3.000 puzles de Knights and Knaves con 3 a 5 personajes. La innovacion principal es el uso de Exemplar-Guided Rewriting (EGR): las soluciones del profesor (generadas por DeepSeek v4.1 Flash) se reescriben para imitar el estilo de las respuestas del propio estudiante a la misma tarea, lo que busca alinear la distribucion del texto de entrenamiento con la del modelo que se entrena. El entrenamiento se ejecuto durante tres epocas con semilla 3407, y el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos intermedios.

No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. El dataset de entrenamiento esta publicado como `lugman/KK-Qwen2.5-1.5B-DeepSeek-V4.1-Flash-Rewrites`, configuracion `egr`.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento deductivo especializado en puzles de Knights and Knaves de 3 a 5 personajes, con una precision media del 69,4 %.
- Resolucion de puzles de mayor tamano (6-8 personajes) con precision notablemente inferior (33,2 %).
- Razonamiento matematico basico: 29,9 % de precision en MATH.
- Seguimiento de instrucciones: 33,6 % de precision en IFEval.
- Razonamiento cientifico: 63,9 % de precision en ARC-Challenge.
- Generacion de codigo: 36,7 % de pass rate en MBPP.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion sobre razonamiento deductivo: el modelo sirve como banco de pruebas para estudiar como el fine-tuning con EGR afecta a la resolucion de puzles logicos de distinto tamano (3-5 frente a 6-8 personajes).
- Evaluacion de tecnicas de destilacion de estilo: permite comparar el rendimiento de soluciones reescritas en el estilo del estudiante frente a soluciones del profesor sin reescribir, en tareas de razonamiento.
- Generacion de explicaciones paso a paso en puzles logicos: util para construir datasets sinteticos de cadenas de razonamiento en el dominio de Knights and Knaves.
- Prototipado educativo: puede emplearse para generar ejercicios y soluciones de logica proposicional en entornos de ensenanza, siempre con supervision humana.
- Experimentos de ajuste fino de bajo coste: al ser un modelo de 1.500 millones de parametros, cabe en GPUs de consumo y sirve para validar pipelines de entrenamiento antes de escalar a modelos mayores.
- Analisis de degradacion por especializacion: util para estudiar el olvido catastrofico (catastrophic forgetting) comparando sus puntuaciones en MATH, IFEval y MBPP con las del Qwen2.5-1.5B-Instruct original.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluacion, en porcentaje, segun la model card del autor:

| Benchmark | Puntuacion |
|---|---|
| Knights and Knaves, 3-5 personajes (precision) | 69,4 |
| Knights and Knaves, 6-8 personajes (precision) | 33,2 |
| MATH (precision) | 29,9 |
| IFEval (precision) | 33,6 |
| ARC-Challenge (precision) | 63,9 |
| MBPP (pass rate) | 36,7 |

No se han publicado en la informacion disponible resultados comparativos directos con el modelo base ni con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,1 GB solo para pesos, mas memoria para el contexto y el runtime (en torno a 4-6 GB en total).
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 1,6 GB para pesos.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 0,8-1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). En cuantizacion de 4 bits cabe en GPUs consumer de gama baja con 4 GB.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas en fp16, y en tarjetas de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el modelo incluye el tag `text-generation-inference`), vLLM, llama.cpp y Ollama tras convertir los pesos a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-EGR-DeepSeek | 1,54 B | no disponible | Knights and Knaves (3-5 personajes) | apache-2.0 | Hugging Face, 297 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (modelo base) | 1,54 B | no disponible en la informacion | Proposito general, instrucciones | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1,54 B | no disponible en la informacion | Proposito general, texto | apache-2.0 | Hugging Face |
| DeepSeek v4.1 Flash (profesor) | no disponible | no disponible | Generacion y reescritura de soluciones | no disponible | no disponible |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de rendimiento del modelo base en los benchmarks de la model card para establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Modelo de nicho: su rendimiento fuera del dominio de Knights and Knaves es bajo (MATH 29,9 %, IFEval 33,6 %, MBPP 36,7 %), lo que sugiere olvido catastrofico respecto al modelo base.
- Precision limitada en puzles de 6-8 personajes (33,2 %), muy inferior a la de 3-5 personajes (69,4 %).
- Solo soporta ingles segun la model card; no se documenta soporte multilingue.
- Riesgo de alucinacion en tareas abiertas y en razonamientos fuera del dominio de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar del Qwen2.5-1.5B-Instruct, puede heredar los sesgos de su dataset original.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta disenado para produccion generalista y su calidad fuera del nicho es limitada.
- El entrenamiento se realizo con solo 3.000 ejemplos y tres epocas, lo que aumenta el riesgo de sobreajuste al dominio.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no debe asumirse su disponibilidad.
- El repositorio ocupa 9,3 GB, lo que sugiere la presencia de multiples ramas de pesos (epoch-1, epoch-2 y pesos finales); conviene verificar que rama se descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-DeepSeek
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
