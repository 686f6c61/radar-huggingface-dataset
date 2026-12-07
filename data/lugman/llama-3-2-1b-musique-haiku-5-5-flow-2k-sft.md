# lugman/Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT

## Resumen

Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT es un ajuste fino (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct publicado por el usuario lugman en Hugging Face. El modelo parte de la arquitectura Llama 3.2 de 1.235.814.400 parametros y se ha entrenado sobre 2.000 preguntas multi-salto (2 y 3 saltos) del conjunto MuSiQue, con soluciones paso a paso generadas por Claude Haiku 5.5 y utilizadas tal cual (el conjunto denominado "Flow"). La semilla de entrenamiento es 3407.

El objetivo es especializar un modelo pequeno en razonamiento multi-salto sobre contextos documentales, una tarea en la que los modelos de 1B suelen fallar por limitaciones de capacidad de agregacion de evidencia. El ajuste busca mejorar la capacidad de encadenar varios pasos de inferencia sobre fragmentos dispersos, manteniendo el formato conversacional del modelo base.

Se trata de un modelo de nicho, con 188 descargas y ninguna interaccion social en el momento de la consulta, orientado a experimentacion e investigacion en razonamiento multi-hop mas que a despliegues de produccion generalistas. Su relevancia radica en explorar hasta que punto un modelo de 1B puede aproximarse a tareas de razonamiento compuesto mediante destilacion de trazas de un modelo mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama-3.2-1B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only denso de aproximadamente 1,24 mil millones de parametros. No se introduce ninguna modificacion arquitectonica: se conservan la atencion multi-cabeza con RoPE, el tokenizador y la configuracion del modelo base. El entrenamiento se realizo sobre el dataset lugman/MuSiQue-Haiku-5.5-Flow-2K, configuracion `flow`, compuesto por 2.000 preguntas de MuSiQue de 2 y 3 saltos con soluciones paso a paso escritas por Claude Haiku 5.5 y empleadas sin filtrado adicional.

El proceso consta de tres epocas; el repositorio publica ramas `epoch-1` y `epoch-2` con los pesos tras la primera y la segunda epoca respectivamente. La semilla de entrenamiento fue 3407. No se documentan en la informacion disponible detalles sobre hiperparametros (learning rate, batch size, regimen de precision), composicion exacta del dataset mas alla del numero de ejemplos, ni el uso de tecnicas adicionales como RLHF, DPO o decodificacion especulativa. Tampoco se especifica si se aplico enmascaramiento de perdida sobre las trazas del profesor o sobre toda la secuencia.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base instruct.
- Razonamiento multi-salto sobre preguntas de 2 y 3 saltos, entrenado especificamente para agregar evidencia dispersa en varios pasos.
- Generacion de soluciones paso a paso en el formato de las trazas de Claude Haiku 5.5 empleadas en el entrenamiento.
- Resolucion de problemas matematicos basicos (evaluado en MATH, con rendimiento limitado).
- Generacion de codigo simple (evaluado en MBPP, con rendimiento limitado).
- Seguimiento de instrucciones (evaluado en IFEval, con rendimiento limitado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en razonamiento multi-hop: el modelo sirve como referencia de hasta donde llega un 1B ajustado con trazas de un modelo mayor sobre MuSiQue, util para estudiar la transferencia de capacidades de destilacion en modelos pequenos.
- Preguntas y respuestas sobre documentos dispersos: en dominios donde la respuesta exige combinar dos o tres fragmentos (por ejemplo, informes internos o articulos enciclopedicos), el ajuste sobre MuSiQue entrena el patron de agregacion de evidencia paso a paso.
- Generacion de cadenas de razonamiento explicativas: el modelo reproduce el estilo de solucion paso a paso del profesor, adecuado para prototipos de asistentes que muestran su razonamiento al usuario.
- Evaluacion comparativa de tecnicas de SFT: al publicar ramas por epoca (`epoch-1`, `epoch-2`), permite medir el efecto del numero de epocas en tareas de razonamiento con un presupuesto de computo minimo.
- Prototipado rapido en entornos con recursos limitados: con 1,24 mil millones de parametros cabe en GPU de consumo, lo que facilita iterar sobre pipelines de evaluacion antes de escalar a modelos mayores.
- Filtrado y preprocesado de datos de razonamiento: el modelo puede usarse para generar candidatos de solucion multi-salto que luego se validan o descartan en un pipeline de curacion de datasets.
- Educacion y demostraciones: util para ilustrar en clases o talleres como un modelo pequeno aborda preguntas compuestas y donde falla, dado su tamano manejable.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluacion, en porcentaje):

| Benchmark | Metrica | Resultado |
|---|---|---|
| MuSiQue | F1 | 43,7 |
| MuSiQue | Exact match | 35,3 |
| MATH | Accuracy | 7,6 |
| IFEval | Accuracy | 33,5 |
| ARC-Challenge | Accuracy | 31,4 |
| MBPP | Pass rate | 20,7 |

No se proporcionan en la informacion disponible resultados del modelo base Llama-3.2-1B-Instruct ni de alternativas sobre los mismos benchmarks, por lo que no es posible establecer una comparacion cuantitativa directa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en fp16 (1,24 mil millones de parametros); alrededor de 0,8-1 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o L40S para despliegues con mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas en fp16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama y vLLM son opciones viables aunque no se documentan explicitamente en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT | 1,24 B | no disponible | llama3.2 | SFT sobre MuSiQue multi-hop |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | no disponible | llama3.2 | Instruct generalista |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | no disponible | llama3.2 | Instruct generalista de mayor tamano |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada. El modelo aqui descrito se distingue del base por el ajuste especifico en razonamiento multi-salto, a costa de un posible deterioro en capacidades generales (ver benchmarks de MATH, IFEval, ARC-Challenge y MBPP).

## Limitaciones y advertencias

- Rendimiento limitado en tareas generales: MATH (7,6 %), IFEval (33,5 %), ARC-Challenge (31,4 %) y MBPP (20,7 %) indican un deterioro o una especializacion estrecha respecto al modelo base instruct.
- Riesgo de sobreajuste al formato de las trazas de Claude Haiku 5.5: el modelo puede reproducir el estilo del profesor aunque la respuesta sea incorrecta.
- Solo ingles declarado; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion en preguntas multi-salto cuando la evidencia no esta en el contexto, dado el tamano reducido del modelo.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base y los del dataset MuSiQue.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribucion; conviene revisarlos antes de un despliegue en produccion.
- Contexto maximo no documentado en la model card; debe consultarse la configuracion del modelo base.
- Modelo de nicho con 188 descargas y sin validacion externa conocida; no se recomienda para produccion sin evaluacion propia.
- Las ramas `epoch-1` y `epoch-2` contienen checkpoints intermedios; verificar cual se esta cargando por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Haiku-5.5-Flow-2K
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
