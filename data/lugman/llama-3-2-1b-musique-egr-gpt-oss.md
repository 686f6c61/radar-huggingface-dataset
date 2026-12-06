# lugman/Llama-3.2-1B-MuSiQue-EGR-GPT-OSS

## Resumen

Llama-3.2-1B-MuSiQue-EGR-GPT-OSS es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo se ha entrenado sobre 2.000 preguntas multi-salto del conjunto MuSiQue (de 2 y 3 saltos), cuyas soluciones del modelo profesor (gpt-oss-120b) fueron reescritas mediante una tecnica denominada Exemplar-Guided Rewriting (EGR): cada solucion se reformula imitando el estilo de las respuestas del propio modelo estudiante a la misma tarea.

El objetivo es mejorar la capacidad de razonamiento multi-salto de un modelo pequeno (1.235.814.400 parametros) mediante destilacion de estilo y soluciones de un modelo profesor mucho mayor. Se trata de un experimento de investigacion mas que de un modelo listo para produccion: cuenta con 175 descargas, 0 likes y una unica configuracion de datos (`egr`), con ramas intermedias (`epoch-1`, `epoch-2`) que contienen los pesos tras la primera y segunda epoca de las tres totales.

La relevancia actual reside en su enfoque metodologico: demuestra como un modelo de 1B parametros puede abordar tareas de razonamiento multi-salto cuando se le entrena con soluciones reescritas en su propio estilo, en lugar de con las soluciones literales del profesor. Es un caso de estudio util para quienes investigan destilacion, ajuste fino con datos sinteticos y razonamiento en modelos compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-1B-Instruct soporta 128K tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Llama 3.2 1B, con atencion causal estandar y sin mecanismos MoE ni SSM. El ajuste fino se realizo sobre el modelo base meta-llama/Llama-3.2-1B-Instruct, partiendo de sus pesos ya alineados con instrucciones.

El entrenamiento utiliza 2.000 preguntas de MuSiQue (razonamiento multi-salto de 2 y 3 saltos) con soluciones generadas por gpt-oss-120b y posteriormente reescritas mediante Exemplar-Guided Rewriting (EGR). La innovacion tecnica clave es el EGR: en lugar de entrenar al estudiante con las soluciones literales del profesor, se reformulan estas para que coincidan con el estilo de las respuestas que el propio estudiante produce en la misma tarea. El entrenamiento se ejecuto con semilla 3407 y consta de tres epocas; las ramas `epoch-1` y `epoch-2` exponen los pesos intermedios. No se especifica en la informacion proporcionada si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`).
- Razonamiento multi-salto sobre preguntas de 2 y 3 saltos (entrenado especificamente en MuSiQue).
- Respuesta a instrucciones (hereda el ajuste instruct del modelo base).
- Razonamiento matematico basico (evaluado en MATH, con resultados limitados).
- Generacion de codigo basico (evaluado en MBPP, con resultados limitados).
- Seguimiento de instrucciones (evaluado en IFEval).
- Capacidad multilingue: solo ingles declarado.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion en destilacion de conocimiento: el modelo sirve como caso de estudio para medir el efecto del Exemplar-Guided Rewriting frente a la destilacion convencional, comparando las ramas `epoch-1`, `epoch-2` y los pesos finales.
- Razonamiento multi-salto en entornos con recursos limitados: al tener 1.235.814.400 parametros, puede desplegarse en GPUs de consumo para responder preguntas que requieren combinar informacion de varias fuentes, con un F1 de 44,7 en MuSiQue.
- Evaluacion de pipelines de QA multi-salto: util como baseline compacto para comparar sistemas de retrieval-augmented generation (RAG) en tareas de 2 y 3 saltos.
- Experimentos academicos de ajuste fino: la configuracion `egr` y las ramas por epoca permiten reproducir y extender el metodo con otros profesores o datasets.
- Prototipado de asistentes conversacionales en ingles: el modelo base instruct permite conversaciones multi-turno, aunque con capacidades limitadas por su tamano.
- Generacion de codigo en pruebas de concepto: con una tasa de exito del 33,3 % en MBPP, es adecuado para experimentos exploratorios, no para produccion critica.
- Benchmarking de tecnicas de reescritura de datos: sirve para medir como cambia el rendimiento en MATH, IFEval y ARC-Challenge al variar el estilo de las soluciones del profesor.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluacion, en porcentaje):

| Benchmark | Metrica | Puntuacion |
|---|---|---|
| MuSiQue | F1 | 44,7 |
| MuSiQue | exact match | 36,1 |
| MATH | accuracy | 5,5 |
| IFEval | accuracy | 36,0 |
| ARC-Challenge | accuracy | 35,8 |
| MBPP | pass rate | 33,3 |

No se proporcionan resultados de benchmarks para modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 2,5 GB para los pesos (1.235.814.400 parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,3 GB; en 4 bits: aproximadamente 0,7 GB (estimaciones teoricas, no confirmadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo con 4 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp, Ollama o vLLM si se generan pesos GGUF o se usa el repo original, aunque no se documenta explicitamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-EGR-GPT-OSS | 1.235.814.400 | no disponible | llama3.2 | Hugging Face (175 descargas) | Fine-tune especializado en MuSiQue con EGR |
| meta-llama/Llama-3.2-1B-Instruct | 1.235.814.400 | 128K (segun model card del base) | llama3.2 | Hugging Face (ampliamente disponible) | Modelo base instruct, proposito general |
| Qwen2.5-1.5B-Instruct | 1.500.000.000 (aprox.) | 32K (segun model card) | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |

No se dispone de resultados de benchmarks comparativos entre estos modelos en la informacion proporcionada; los datos de la tabla de benchmarks solo cubren este fine-tune.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Especializado en MuSiQue (razonamiento multi-salto de 2 y 3 saltos); su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Resultados muy limitados en matematicas (5,5 % en MATH) y moderados en codigo (33,3 % en MBPP) e instrucciones (36,0 % en IFEval): no es adecuado para tareas que requieran precision alta en estos dominios.
- Riesgo de alucinacion inherente a modelos de 1B parametros, especialmente en preguntas que requieran conocimiento factual no presente en el contexto.
- La licencia llama3.2 impone restricciones de uso comercial y requiere el cumplimiento de la politica de uso aceptable de Meta; revisar los terminos antes de cualquier despliegue en produccion.
- El modelo tiene 0 likes y 175 descargas: no cuenta con validacion comunitaria significativa; tratar como experimental.
- No se documentan sesgos especificos, pero al derivar de Llama 3.2 hereda los sesgos del modelo base.
- No se confirma la longitud de contexto efectiva del fine-tune; asumir la del modelo base puede ser arriesgado sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-EGR-GPT-OSS
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
