# lugman/Llama-3.2-1B-MuSiQue-EGR-DeepSeek-V4.1-Flash-2K-SFT

## Resumen

Llama-3.2-1B-MuSiQue-EGR-DeepSeek-V4.1-Flash-2K-SFT es un ajuste fino del modelo meta-llama/Llama-3.2-1B-Instruct publicado por el usuario lugman en Hugging Face. El modelo se ha entrenado sobre 2.000 preguntas multi-salto (2 y 3 saltos) del conjunto MuSiQue, cuyas soluciones docentes fueron reescritas por DeepSeek v4.1 Flash mediante una tecnica denominada Exemplar-Guided Rewriting (EGR): cada solucion se reformula imitando el estilo de las respuestas propias del estudiante a la misma tarea. La semilla de entrenamiento empleada es 3407.

El objetivo es mejorar la capacidad de razonamiento multi-salto de un modelo pequeno (1.235.814.400 parametros) mediante destilacion de estilo sobre un profesor de mayor capacidad. Es un experimento de investigacion centrado en la transferencia de patrones de respuesta, no un modelo de proposito general. El contexto de entrenamiento esta acotado a 2K tokens, segun indica el propio nombre del checkpoint.

Por su tamano reducido y su licencia Llama 3.2, resulta relevante para quienes estudian tecnicas de destilacion y ajuste fino con datos sinteticos en entornos con recursos limitados. No obstante, sus resultados en benchmarks generales son modestos y su alcance linguistico se limita al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2K tokens (segun nombre del checkpoint; contexto nativo de Llama 3.2-1B no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,4 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct |
| Dataset de entrenamiento | lugman/MuSiQue-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites (config `egr`) |
| Semilla de entrenamiento | 3407 |
| Fecha de creacion | 2026-12-04 |
| Fecha de actualizacion | 2026-12-06 |
| Descargas | 323 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-1B-Instruct, un transformer decoder-only de 1.235.814.400 parametros con atencion causal estandar. No se trata de una arquitectura MoE ni hibrida. El ajuste fino se realizo sobre 2.000 preguntas de MuSiQue con 2 y 3 saltos de razonamiento, usando soluciones generadas por DeepSeek v4.1 Flash y posteriormente reescritas con Exemplar-Guided Rewriting (EGR). Esta tecnica consiste en reformular cada solucion docente para que se parezca al estilo de las respuestas que el propio estudiante produce en la misma tarea, lo que reduce la discrepancia de distribucion entre el profesor y el alumno durante la destilacion.

El entrenamiento consta de tres epocas; el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos intermedios. No se especifican en la informacion disponible el numero total de tokens vistos, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones arquitectonicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama-3.2-1B-Instruct.
- Razonamiento multi-salto sobre preguntas encadenadas de 2 y 3 saltos (dominio MuSiQue).
- Respuesta a preguntas con recuperacion de informacion implicita en el enunciado.
- Razonamiento matematico basico (MATH, con rendimiento limitado).
- Generacion de codigo simple (MBPP, con rendimiento limitado).
- Seguimiento de instrucciones (IFEval) y respuesta a preguntas de conocimiento general (ARC-Challenge).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en destilacion de conocimiento: el modelo sirve como caso de estudio para evaluar si la reescritura de soluciones docentes con EGR mejora la transferencia de un profesor grande a un alumno de 1B en tareas de razonamiento multi-salto.
- Experimentos academicos con MuSiQue: permite reproducir y comparar resultados de F1 y exact match en un subconjunto controlado de 2.000 preguntas, util para validar hipotesis sobre estilo de respuesta.
- Prototipado de asistentes de QA multi-salto en ingles: con 2K tokens de contexto, puede gestionar preguntas que requieran combinar dos o tres hechos dentro de un mismo parrafo o documento corto.
- Evaluacion de pipelines de ajuste fino: las ramas `epoch-1` y `epoch-2` permiten analizar la evolucion del rendimiento entre epocas y detectar sobreajuste temprano.
- Generacion de datos sinteticos de bajo coste: el modelo puede producir respuestas de estilo controlado para aumentar datasets de entrenamiento en tareas de razonamiento encadenado, dado su bajo requisito de hardware.
- Despliegue en entornos con recursos limitados: al caber en GPU de consumo y cuantizarse a formatos ligeros, es viable para demos y pruebas de concepto en estaciones de trabajo sin aceleradores de datacenter.
- Educacion y divulgacion: util para mostrar de forma practica como un modelo de 1B puede abordar tareas de razonamiento multi-salto y donde estan sus limites.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones, en porcentaje):

| Benchmark | Metrica | Resultado |
|---|---|---|
| MuSiQue | F1 | 43,8 |
| MuSiQue | Exact match | 35,0 |
| MATH | Accuracy | 8,8 |
| IFEval | Accuracy | 39,3 |
| ARC-Challenge | Accuracy | 32,5 |
| MBPP | Pass rate | 32,2 |

No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,3 GB para pesos; en 4 bits, en torno a 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de gama media o superior.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp, Ollama y vLLM mediante conversion a GGUF o formatos compatibles, aunque no se confirma en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-EGR-DeepSeek-V4.1-Flash-2K-SFT | 1,24B | 2K (segun nombre) | llama3.2 | Ajuste fino con EGR sobre MuSiQue |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128K (nativo) | llama3.2 | Modelo base instructivo general |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K | Apache 2.0 | Instructivo general multilingue |
| SmolLM2-1.7B-Instruct | 1,71B | 8K | Apache 2.0 | Instructivo general |

La comparativa se limita a parametros, contexto y licencia; no se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no se incluyen cifras de rendimiento comparadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion; al derivar de Llama 3.2, hereda los sesgos del modelo base.
- Riesgo de alucinacion: alto en tareas de conocimiento general, dado el bajo rendimiento en ARC-Challenge (32,5 %) y MATH (8,8 %).
- Limitacion de contexto: el checkpoint declara 2K tokens en el nombre, muy por debajo del contexto nativo de Llama 3.2-1B; no apto para documentos largos.
- Limitacion de idioma: solo se declara ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Restricciones de licencia: licencia llama3.2, sujeta a los terminos de la licencia comunitaria de Llama 3.2; revisar condiciones para uso comercial y redistribucion.
- Caveat de produccion: es un experimento de investigacion con 323 descargas y 0 likes; no hay evidencia de validacion externa ni de robustez en dominios fuera de MuSiQue.
- Riesgo de sobreajuste: el entrenamiento se limita a 2.000 preguntas de un unico dataset, lo que puede degradar el rendimiento general respecto al modelo base.
- Las ramas `epoch-1` y `epoch-2` contienen pesos intermedios; usar la rama principal para la evaluacion final.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-EGR-DeepSeek-V4.1-Flash-2K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
