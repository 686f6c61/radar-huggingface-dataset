# lugman/Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT

## Resumen

Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT es un ajuste fino (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct realizado por el usuario lugman. El objetivo concreto es mejorar el razonamiento multi-salto (multi-hop) de un modelo pequeno de 1.235 millones de parametros mediante el entrenamiento sobre 2.000 preguntas del conjunto MuSiQue de 2 y 3 saltos, cuyas soluciones docentes fueron reescritas por gpt-oss-120b bajo una instruccion afinada con Claude Opus 5.5 y la tecnica Surprisal-Guided Rewriting (SGR). Esta tecnica acerca las reescrituras al estilo que el propio estudiante base generaria, reduciendo la brecha de distribucion entre el docente y el alumno.

El modelo es relevante como ejemplo de destilacion de razonamiento en un presupuesto minimo: parte de una base de 1B parametros y busca mejorar tareas de composicion de evidencia (MuSiQue) sin renunciar a capacidades generales como MATH, IFEval, ARC-Challenge o MBPP. La semilla de entrenamiento es 3407 y el repositorio incluye las ramas epoch-1 y epoch-2 con los pesos tras la primera y segunda epoca de las tres previstas.

La licencia es llama3.2, heredada de la base, y el unico idioma declarado es el ingles. El modelo se distribuye en formato safetensors para transformers y es compatible con text-generation-inference, con 190 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct, un transformer decoder-only denso de 1.235 millones de parametros. El ajuste fino se realizo mediante SFT supervisado sobre 2.000 preguntas de MuSiQue (2 y 3 saltos). Las respuestas docentes originales fueron reescritas por gpt-oss-120b siguiendo una instruccion afinada con Claude Opus 5.5 y aplicando Surprisal-Guided Rewriting (SGR), que modula las reescrituras para que se aproximen a la distribucion que el propio estudiante base produciria. El entrenamiento duro tres epocas con semilla 3407, y las ramas epoch-1 y epoch-2 del repositorio contienen los pesos intermedios.

El dataset de entrenamiento es lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites, configuracion `sgr`. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron etapas de RLHF o DPO posteriores al SFT. La innovacion tecnica destacable es la propia SGR como mecanismo de destilacion de razonamiento multi-salto hacia un modelo de 1B.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama-3.2-1B-Instruct.
- Razonamiento multi-salto sobre preguntas de 2 y 3 saltos (MuSiQue), objetivo principal del ajuste.
- Respuesta a preguntas con composicion de evidencia multiple.
- Razonamiento matematico basico (evaluado en MATH).
- Seguimiento de instrucciones (evaluado en IFEval).
- Razonamiento de sentido comun y cientifico (evaluado en ARC-Challenge).
- Generacion de codigo a nivel basico (evaluado en MBPP).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita; el entrenamiento se centra en multi-hop de QA.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Respuesta a preguntas multi-salto en dominios documentales: el modelo esta entrenado especificamente para componer evidencia de 2 y 3 saltos, por lo que encaja en pipelines de QA sobre corpus donde la respuesta requiere encadenar varios pasajes (por ejemplo, informes internos o articulos enciclopedicos).
- Prototipado rapido de asistentes de lectura comprensiva: con 1B parametros se puede desplegar en hardware modesto para validar flujos de QA antes de escalar a modelos mayores.
- Destilacion de razonamiento en entornos con recursos limitados: sirve como referencia para equipos que quieran reproducir la receta SGR sobre sus propios datos y comprobar la ganancia frente a la base Instruct.
- Evaluacion comparativa de tecnicas de destilacion: util como baseline en estudios academicos sobre reescritura docente y sorpresa, dado que el autor publica los pesos por epoca (epoch-1, epoch-2).
- Generacion de explicaciones paso a paso en ingles para tareas educativas de nivel basico, apoyandose en su entrenamiento sobre soluciones docentes reescritas.
- Filtrado y enriquecimiento de datasets de QA: el modelo puede usarse para generar respuestas candidatas en ingles que luego se validen con un modelo mayor, aprovechando su bajo coste de inferencia.
- Tareas auxiliares de clasificacion o extraccion en ingles dentro de pipelines mas grandes, siempre que no se exija un rendimiento alto en instrucciones complejas.

## Benchmarks y rendimiento

Resultados publicados por el autor, media de tres ejecuciones de evaluacion, en porcentaje.

| Benchmark | Puntuacion |
|---|---|
| MuSiQue (F1) | 44,0 |
| MuSiQue (exact match) | 36,4 |
| MATH (accuracy) | 5,5 |
| IFEval (accuracy) | 42,4 |
| ARC-Challenge (accuracy) | 43,4 |
| MBPP (pass rate) | 29,4 |

No se han publicado en la informacion disponible resultados comparativos frente a la base Llama-3.2-1B-Instruct ni frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 1,3 GB de pesos; a 4 bits: en torno a 0,7 GB de pesos, aunque los tipos de cuantizacion no estan documentados por el autor.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en A100 o H100 sobra capacidad y se puede aumentar el tamano de batch.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 8 GB o mas, e incluso en CPU con llama.cpp u Ollama para uso no interactivo.
- Opciones de despliegue: transformers, text-generation-inference (declarado compatible), y previsiblemente llama.cpp, Ollama o vLLM si se generan pesos en los formatos correspondientes (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT | 1,235 B | no disponible | llama3.2 | Hugging Face (190 descargas) | Ajuste SFT sobre MuSiQue con SGR |
| meta-llama/Llama-3.2-1B-Instruct | 1,235 B | 128K (segun model card oficial) | llama3.2 | Hugging Face | Modelo base; referencia natural de comparacion |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32K | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |
| SmolLM2-1.7B-Instruct | 1,7 B | 8K | Apache 2.0 | Hugging Face | Alternativa pequena orientada a instrucciones |

No se dispone de resultados de benchmarks comparativos directos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Llama 3.2 hereda los sesgos de la base.
- Riesgo de alucinacion: elevado en un modelo de 1B, especialmente en tareas de razonamiento que exigen conocimiento factual no presente en el contexto.
- Rendimiento modesto en MATH (5,5 %) y MBPP (29,4 %), lo que lo hace poco adecuado para matematicas o generacion de codigo en produccion.
- Contexto e idioma: solo se declara ingles; no se documenta la longitud de contexto efectiva tras el ajuste.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de Meta antes de desplegarlo en productos.
- Entrenado sobre solo 2.000 preguntas de MuSiQue, por lo que puede sobreajustar al estilo de ese dataset y degradar capacidades generales fuera de dominio.
- Los pesos publicados corresponden a las epocas 1 y 2 de 3; no se indica cual es la version recomendada para uso final.
- Sin likes ni validacion externa (0 likes), lo que reduce la evidencia de calidad frente a modelos mas establecidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Paper de MuSiQue: no disponible en la informacion proporcionada
- Repositorio o demo adicional: no disponible en la informacion proporcionada
