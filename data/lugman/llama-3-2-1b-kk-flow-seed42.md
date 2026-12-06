# lugman/Llama-3.2-1B-KK-Flow-Seed42

## Resumen

Llama-3.2-1B-KK-Flow-Seed42 es un ajuste fino del modelo meta-llama/Llama-3.2-1B-Instruct realizado por el usuario lugman. El modelo está especializado en la resolución de puzles de "caballeros y bribones" (Knights and Knaves), un tipo de problema de lógica proposicional en el que cada personaje miente siempre o dice siempre la verdad y hay que deducir quién es quién. El ajuste se ha realizado sobre 3.000 puzles de entre 3 y 5 personas, con soluciones paso a paso generadas por Claude Haiku 5.5, un conjunto de datos publicado por el mismo autor bajo el nombre KK-Haiku-5.5-Flow-3to5-3000.

Se trata de un modelo pequeño (1.235.814.400 parámetros, aproximadamente 1,2 mil millones) basado en la arquitectura Llama 3.2, con licencia Llama 3.2 y entrenado únicamente en inglés. Su relevancia es acotada: no es un modelo de propósito general, sino una demostración de ajuste fino dirigido a una tarea concreta de razonamiento lógico, con resultados que muestran una mejora clara en puzles del mismo rango de tamaño que los de entrenamiento (74,9 % de acierto en 3-5 personas) y un rendimiento mucho menor al generalizar a puzles más grandes (42,4 % en 6-8 personas).

El modelo se distribuye en formato safetensors a través de transformers y es compatible con text-generation-inference y endpoints. Su interés principal para desarrolladores e investigadores es como caso de estudio de especialización mediante fine-tuning supervisado sobre datos sintéticos de razonamiento, y como base para experimentos de generalización en tareas lógicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 1B Instruct tiene 128k, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo contiene safetensors en precision completa (tamano del repo 7,4 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only de la familia Llama 3.2 con aproximadamente 1,2 mil millones de parametros. El ajuste fino se ha realizado mediante aprendizaje supervisado sobre el dataset lugman/KK-Haiku-5.5-Flow-3to5-3000, compuesto por 3.000 puzles de Knights and Knaves de entre 3 y 5 personas, con soluciones paso a paso redactadas por Claude Haiku 5.5 y utilizadas tal cual (el denominado conjunto "Flow"). La semilla de entrenamiento es 42.

El entrenamiento consta de tres epocas; el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y la segunda epoca, ademas de los pesos finales. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni sobre el uso de RLHF o DPO. No se documentan innovaciones tecnicas adicionales mas alla del propio ajuste fino supervisado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Instruct.
- Razonamiento logico deductivo especializado en puzles de Knights and Knaves de 3 a 5 personas, con soluciones paso a paso.
- Resolucion de problemas matematicos basicos (rendimiento bajo, 7,4 % en MATH).
- Seguimiento de instrucciones limitado (38,5 % en IFEval).
- Razonamiento cientifico de nivel escolar (36,9 % en ARC-Challenge).
- Generacion de codigo basico (32,7 % de pass rate en MBPP).
- Capacidad de generalizacion parcial a puzles de mayor tamano (6-8 personas), con rendimiento notablemente inferior.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Investigacion sobre especializacion mediante fine-tuning: el modelo sirve como caso controlado para estudiar como un ajuste fino pequeno sobre datos sinteticos afecta al rendimiento en una tarea logica concreta y a la generalizacion fuera de distribucion.
- Evaluacion de generalizacion en razonamiento logico: comparar el 74,9 % en puzles de 3-5 personas con el 42,4 % en 6-8 permite analizar la degradacion al aumentar la complejidad del problema.
- Generacion de soluciones paso a paso para puzles de Knights and Knaves en entornos educativos o de demostracion, siempre con supervision humana dada la tasa de error del 25 % en el rango entrenado.
- Baseline para experimentos de destilacion: el modelo puede utilizarse como referencia para comparar tecnicas de ajuste fino con distintos datasets o semillas.
- Prototipado de asistentes de logica en ingles: integrable en cuadernos o demos interactivas donde se planteen puzles de 3 a 5 personajes y se espere una respuesta razonada.
- Estudio de sesgos de dataset: permite analizar como el estilo de las soluciones generadas por un modelo mayor (Claude Haiku 5.5) se transfiere a un modelo pequeno y que artefactos introduce.
- Pruebas de pipelines de despliegue con transformers y text-generation-inference: su tamano reducido facilita validar infraestructura de inferencia antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluacion, en porcentaje):

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 74,9 |
| Knights and Knaves, 6-8 personas (accuracy) | 42,4 |
| MATH (accuracy) | 7,4 |
| IFEval (accuracy) | 38,5 |
| ARC-Challenge (accuracy) | 36,9 |
| MBPP (pass rate) | 32,7 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 2,5-3 GB solo para los pesos, mas el overhead de activaciones y cache KV; el repo ocupa 7,4 GB porque incluye multiples ramas de pesos.
- En cuantizacion de 8 bits: aproximadamente 1,3-1,5 GB de VRAM; en 4 bits: aproximadamente 0,8-1 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM en cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria nativa del modelo), text-generation-inference (soportado segun los tags), llama.cpp y Ollama mediante conversion a GGUF (no se distribuye GGUF en el repo), y vLLM si se convierte el checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-Flow-Seed42 | 1,2B | no disponible | Knights and Knaves 3-5 personas | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128k (segun model card del base) | Proposito general, instrucciones | llama3.2 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32k (segun model card del base) | Proposito general, multilingue | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano similar de la misma categoria; no se dispone de resultados de benchmarks de este ajuste frente a los alternativas en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para puzles de Knights and Knaves de 3 a 5 personas; su rendimiento en otras tareas es bajo (MATH 7,4 %, IFEval 38,5 %, ARC-Challenge 36,9 %, MBPP 32,7 %).
- Degradacion fuera de distribucion: el acierto cae del 74,9 % al 42,4 % al pasar a puzles de 6-8 personas, lo que indica una generalizacion limitada.
- Tasa de error relevante incluso en su dominio: aproximadamente uno de cada cuatro puzles del rango entrenado se resuelve incorrectamente, por lo que no es apto para uso autonomo sin verificacion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en problemas mas complejos que los vistos en entrenamiento.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Datos de entrenamiento sinteticos: las soluciones fueron generadas por Claude Haiku 5.5, lo que puede introducir sesgos de estilo o errores sistematicos heredados del modelo generador.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia Llama 3.2 de Meta, que incluyen restricciones y obligaciones de atribucion; debe revisarse antes de un despliegue en produccion.
- Sin soporte documentado de tool calling, agentes, vision ni modo thinking.
- No se dispone de informacion sobre sesgos demograficos o culturales especificos del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-Flow-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Haiku-5.5-Flow-3to5-3000
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
