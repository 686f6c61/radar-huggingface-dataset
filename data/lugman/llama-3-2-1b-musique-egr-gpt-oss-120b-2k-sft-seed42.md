# lugman/Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42

## Resumen

Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42 es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, desarrollado por el usuario lugman. El modelo parte de la arquitectura Llama 3.2 de 1.235.814.400 parametros y se especializa en responder preguntas de razonamiento multi-salto (multi-hop) del conjunto de datos MuSiQue, concretamente preguntas de 2 y 3 saltos.

La particularidad del entrenamiento es el uso de Exemplar-Guided Rewriting (EGR): las soluciones generadas por un modelo profesor, gpt-oss-120b, se reescribieron imitando el estilo de las propias respuestas del modelo estudiante a la misma tarea. El ajuste se realizo sobre 2.000 preguntas de MuSiQue con semilla 42, y el repositorio expone ramas con los pesos tras la primera y la segunda epoca de las tres totales.

Es relevante como ejemplo de destilacion de razonamiento multi-salto hacia un modelo pequeno (1B) con licencia Llama 3.2, orientado a investigacion sobre tecnicas de reescritura guiada por ejemplos y evaluacion en tareas de composicion de conocimiento. Su alcance es limitado: un solo idioma (ingles) y un dominio acotado a preguntas multi-hop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no publicadas por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 1B Instruct, con 1.235.814.400 parametros. El ajuste fino se realizo sobre 2.000 preguntas de MuSiQue (2 y 3 saltos) cuyas soluciones profesor, generadas por gpt-oss-120b, fueron reescritas mediante Exemplar-Guided Rewriting (EGR). En EGR, cada solucion del profesor se reformula en el estilo de las respuestas que el propio modelo estudiante da a la misma tarea, de modo que el objetivo de entrenamiento se aproxima a la distribucion del estudiante y reduce la discrepancia de estilo entre profesor y alumno.

El dataset de entrenamiento es lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites, configuracion `egr`. El entrenamiento consta de tres epocas con semilla 42; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda epoca. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO posteriores.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama-3.2-1B-Instruct.
- Razonamiento multi-hop: respuesta a preguntas que requieren encadenar 2 o 3 saltos de evidencia, el objetivo central del ajuste.
- Composicion de conocimiento sobre MuSiQue, con F1 de 43,2 y exact match de 34,6.
- Razonamiento matematico basico (MATH, 5,9 de accuracy) y resolucion de problemas de codigo (MBPP, 36,1 de pass rate).
- Seguimiento de instrucciones (IFEval, 36,2 de accuracy).
- Razonamiento cientifico de opcion multiple (ARC-Challenge, 37,0 de accuracy).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible mas alla del multi-hop de QA.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre destilacion de razonamiento: el modelo sirve como banco de pruebas para medir el efecto de Exemplar-Guided Rewriting frente a SFT convencional sobre un modelo pequeno, comparando las ramas `epoch-1` y `epoch-2`.
- Evaluacion de QA multi-hop en entornos con recursos limitados: al tener 1,2B parametros, permite ejecutar experimentos de MuSiQue en una sola GPU consumer sin infraestructura dedicada.
- Generacion de pipelines de respuesta con recuperacion (RAG) multi-salto: el modelo puede encadenar evidencia de varios documentos en ingles, aunque con F1 moderado que exige validacion posterior.
- Prototipado rapido de asistentes de preguntas y respuestas sobre corpus estructurados en ingles, usando el modelo como primera etapa antes de un verificador mayor.
- Fine-tuning posterior y ablaciones: el repositorio con ramas por epoca facilita estudiar sobreajuste y curvas de aprendizaje en tareas de razonamiento composicional.
- Docencia y experimentacion en tecnicas de reescritura de datos sinteticos: el dataset asociado permite reproducir el proceso EGR con otros modelos estudiante.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluacion, en porcentaje):

| Benchmark | Metrica | Puntuacion |
|---|---|---|
| MuSiQue | F1 | 43,2 |
| MuSiQue | exact match | 34,6 |
| MATH | accuracy | 5,9 |
| IFEval | accuracy | 36,2 |
| ARC-Challenge | accuracy | 37,0 |
| MBPP | pass rate | 36,1 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa, no publicada por el autor).
- En cuantizacion de 8 bits: alrededor de 1,3 GB de pesos; en 4 bits: alrededor de 0,7 GB (estimaciones orientativas).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente en cuantizacion; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas, incluso en fp16 en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42 | 1,24B | no disponible | llama3.2 | SFT especializado en MuSiQue multi-hop |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | no disponible | llama3.2 | Modelo base instructivo generalista |
| Modelos de 1-2B especializados en QA multi-hop | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- El ajuste esta acotado a 2.000 preguntas de MuSiQue, lo que puede provocar sobreajuste al formato y estilo de ese dataset y degradar el rendimiento generalista del modelo base.
- Riesgo de alucinacion en preguntas multi-hop fuera de la distribucion de entrenamiento; el F1 de 43,2 indica un margen amplio de error.
- Rendimiento bajo en matematicas (MATH, 5,9) y moderado en codigo (MBPP, 36,1) y seguimiento de instrucciones (IFEval, 36,2); no es adecuado como modelo generalista.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribucion.
- No se han publicado datos sobre sesgos, contexto maximo efectivo ni cuantizaciones oficiales; conviene validar antes de usar en produccion.
- Las ramas `epoch-1` y `epoch-2` corresponden a puntos intermedios de entrenamiento; no se especifica cual es el checkpoint recomendado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/blob/main/LICENSE.txt
