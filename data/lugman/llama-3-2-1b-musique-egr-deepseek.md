# lugman/Llama-3.2-1B-MuSiQue-EGR-DeepSeek

## Resumen

Llama-3.2-1B-MuSiQue-EGR-DeepSeek es un ajuste fino de meta-llama/Llama-3.2-1B-Instruct publicado por el usuario lugman en Hugging Face. El modelo parte de la arquitectura Llama 3.2 de 1B parámetros de Meta y se ha especializado en razonamiento multi-salto (multi-hop) sobre el conjunto de datos MuSiQue, con preguntas de 2 y 3 saltos. El entrenamiento utiliza soluciones generadas por un profesor (DeepSeek v4.1 Flash) que fueron reescritas mediante una tecnica denominada Exemplar-Guided Rewriting (EGR), que reformula cada solución en el estilo de las respuestas propias del estudiante.

El interés de este modelo es metodologico: demuestra una tecnica de destilacion con reescritura guiada por ejemplos sobre un modelo pequeno de 1.235.814.400 parametros. No es un modelo de proposito general ni compite con modelos frontier; es una pieza de investigacion sobre como transferir capacidades de razonamiento multi-hop a modelos de muy bajo coste computacional.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card. Cualquier dato no documentado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 7.4 GB |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct |
| Dataset de entrenamiento | lugman/MuSiQue-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites (config `egr`) |
| Semilla de entrenamiento | 3407 |
| Epocas | 3 (ramas `epoch-1` y `epoch-2` con pesos intermedios) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.2 de 1B parámetros de Meta, un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, adaptado para instrucciones en la version Instruct. El ajuste fino se realiza sobre 2.000 preguntas multi-hop de MuSiQue (2 y 3 saltos), un benchmark de razonamiento que exige encadenar evidencia de varios pasajes para responder.

La innovacion tecnica es el Exemplar-Guided Rewriting (EGR): las soluciones generadas por el profesor (DeepSeek v4.1 Flash) no se usan tal cual, sino que se reescriben para imitar el estilo de las respuestas del propio estudiante sobre la misma tarea. Este enfoque busca reducir la discrepancia de distribucion entre profesor y estudiante, un problema habitual en destilacion. El entrenamiento consta de tres epocas con semilla 3407; el repositorio publica los pesos tras la primera y la segunda epoca en las ramas `epoch-1` y `epoch-2`. No se documentan detalles sobre el dataset completo, el numero de tokens de entrenamiento, ni si se aplico RLHF o DPO adicional.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Instruct.
- Razonamiento multi-hop sobre preguntas que requieren encadenar evidencia de varios documentos (2 y 3 saltos).
- Respuesta a preguntas con formato de respuesta corta (evaluado con F1 y exact match en MuSiQue).
- Aritmetica y matematicas basicas (evaluado en MATH, con resultados bajos).
- Seguimiento de instrucciones (evaluado en IFEval).
- Generacion de codigo a nivel basico (evaluado en MBPP).
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso autonomo: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en destilacion de conocimiento: el modelo sirve como caso de estudio de la tecnica EGR para comparar la transferencia de razonamiento multi-hop desde un profesor grande a un estudiante de 1B parámetros.
- Evaluacion de razonamiento multi-hop en entornos con recursos limitados: permite ejecutar experimentos de MuSiQue en una sola GPU consumer, algo inviable con modelos de mayor tamano.
- Prototipado rapido de pipelines de question answering sobre documentos: su tamano permite iterar en local antes de escalar a modelos mayores.
- Benchmarking de tecnicas de ajuste fino: las ramas `epoch-1` y `epoch-2` permiten analizar la evolucion del rendimiento entre epocas sin reentrenar.
- Educacion e investigacion academica: util para estudiar el efecto de la reescritura guiada por ejemplos en modelos pequenos.
- Filtrado o preprocesado de datos de razonamiento: puede usarse como generador de borradores de cadenas de razonamiento que luego se validan con un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones, en porcentaje):

| Benchmark | Metrica | Resultado |
|---|---|---|
| MuSiQue | F1 | 43.8 |
| MuSiQue | Exact match | 35.0 |
| MATH | Accuracy | 8.8 |
| IFEval | Accuracy | 39.3 |
| ARC-Challenge | Accuracy | 32.5 |
| MBPP | Pass rate | 32.2 |

No se proporcionan resultados del modelo base en la informacion disponible para calcular la mejora relativa.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2.5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1.3 GB de pesos; en 4 bits, menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090); tambien A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con al menos 6 GB de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes), llama.cpp y Ollama mediante conversion a GGUF (la conversion no esta publicada en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-EGR-DeepSeek | 1.235.814.400 | no disponible | Razonamiento multi-hop (MuSiQue) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1.235.814.400 | 128K (segun model card de Meta) | Proposito general, instrucciones | llama3.2 | Hugging Face |
| Modelos de 1B-3B ajustados en MuSiQue | no disponible | no disponible | Razonamiento multi-hop | variable | no disponible |

No se dispone de resultados de benchmarks de alternativas comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta validado.
- Los resultados en MATH (8.8%), MBPP (32.2%) e IFEval (39.3%) son bajos, lo que indica poca robustez fuera del dominio de MuSiQue.
- Riesgo de alucinacion: al ser un ajuste fino sobre 2.000 ejemplos de un dominio concreto, puede generalizar mal y producir respuestas plausibles pero incorrectas en preguntas fuera de distribucion.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de la licencia de Meta antes de cualquier despliegue en produccion.
- El modelo es un artefacto de investigacion con 323 descargas y 0 likes; no hay evidencia de validacion externa ni mantenimiento.
- No se documenta el contexto maximo soportado tras el ajuste fino; conviene asumir el del modelo base con cautela.
- No hay informacion sobre sesgos, datos de alineacion adicionales ni evaluaciones de seguridad.
- El repositorio incluye pesos de varias epocas; es necesario seleccionar explicitamente la rama o revision deseada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-EGR-DeepSeek
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
