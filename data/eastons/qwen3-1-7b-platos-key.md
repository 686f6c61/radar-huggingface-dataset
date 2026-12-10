# EastonS/qwen3-1.7b-platos-key

## Resumen

Qwen3-1.7B Plato's Key es un ajuste fino experimental del modelo base Qwen/Qwen3-1.7B-Base, desarrollado por el autor independiente EastonS. El modelo aplica una tecnica de destilacion de conocimiento basada en la rotacion de estados ocultos propuesta por Plato's Key (Hazy Research, Stanford), un trabajo que demostro que rotando el estado oculto de un modelo se puede reutilizar como si fuera el de otro modelo distinto. El autor convierte esa rotacion en una funcion de perdida de entrenamiento, de modo que el modelo pequeno aprende a alinear sus representaciones internas con las de un modelo mayor, en este caso Qwen3-8B.

El modelo parte de la arquitectura transformer densa de Qwen3 con 1.720.574.976 parametros y se entrena sobre frases ordinarias que expresan hechos, ademas de una lista de mil nombres propios sobre los que la perdida empuja el estado oculto hacia el del modelo de 8B a traves de la rotacion ortogonal calculada previamente. El resultado es un modelo base que completa texto en lugar de conversar, orientado a experimentos de interpretabilidad y destilacion, no a produccion.

Es relevante ahora porque demuestra una via de destilacion mas barata en memoria: el profesor solo procesa la lista de nombres una vez y guarda sus estados ocultos en un fichero de 34 MB, frente a la destilacion clasica que mantiene el profesor cargado en cada lote. Aun asi, el propio autor lo describe como un experimento y desaconseja su uso para trivia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3, inicializado desde Qwen/Qwen3-1.7B-Base. El entrenamiento combina dos componentes: por un lado, frases ordinarias que expresan hechos; por otro, una lista de mil nombres propios sobre los que se aplica una perdida de destilacion por rotacion. La rotacion se ajusta previamente como un problema de Procrustes ortogonal, resuelto con una unica descomposicion en valores singulares (SVD). Con la rotacion adecuada, 1.838 de 2.000 nombres alinean el estado oculto de Qwen3-8B con el mas cercano de Qwen3-1.7B.

La innovacion principal es convertir esa rotacion en una funcion de perdida que modifica efectivamente el modelo pequeno, en lugar de limitarse a reutilizar sus representaciones sin alterarlo. El profesor (Qwen3-8B) solo lee la lista una vez y guarda sus estados ocultos en un fichero de 34 MB, por lo que no es necesario mantenerlo cargado durante todo el entrenamiento. Segun el autor, con los ajustes habituales el entrenamiento con la clave consumio 18,5 GB de memoria GPU frente a 36,5 GB de la destilacion ordinaria, y tardo un 15% menos; con ajustes de ahorro de memoria fueron 15,0 GB frente a 32,4 GB, con tiempos equivalentes. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset EastonS/platos-key-facts.

## Capacidades

- Generacion de texto y completado de texto: es un modelo base, por lo que continua el texto dado en lugar de mantener una conversacion.
- Respuesta a preguntas factuales de trivia cuando se le presentan ejemplos resueltos en el prompt (aprendizaje en contexto).
- Razonamiento basico y sentido comun, con mejoras medidas en ARC-Easy, ARC-Challenge y HellaSwag.
- Capacidad multilingue limitada: el modelo declara unicamente ingles.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No dispone de modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Investigacion en destilacion de conocimiento: sirve como referencia reproducible de destilacion por rotacion de estados ocultos, comparando su coste en memoria (18,5 GB frente a 36,5 GB) con la destilacion clasica.
- Experimentos de interpretabilidad: permite estudiar como se alinean las representaciones internas entre un modelo de 1.7B y uno de 8B mediante la rotacion de Procrustes.
- Evaluacion de aprendizaje en contexto: util para medir cuanto mejora un modelo pequeno al recibir ejemplos resueltos en el prompt en tareas de trivia.
- Pruebas de alineacion de espacios latentes: el fichero de 34 MB con estados ocultos del profesor puede reutilizarse en otros experimentos de destilacion sin recargar el modelo de 8B.
- Docencia y divulgacion: el espacio interactivo de tipo quiz permite ilustrar de forma practica que sabe y que no sabe un modelo pequeno tras el ajuste.
- Prototipado de bajo coste en GPU de consumo: al tratarse de un modelo de 1.7B en safetensors, puede ejecutarse en entornos modestos para validar pipelines de evaluacion antes de escalar.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni sistemas de agentes, dado que es un modelo base experimental y el autor lo desaconseja explicitamente para trivia.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, comparando el modelo original con este ajuste:

| Prueba | Original | Este modelo |
|---|---|---|
| 5.160 hechos no ensenados, tres ejemplos en el prompt | 17,2% | 18,7% |
| Los mismos hechos, sin ejemplos | 6,4% | 16,0% |
| TriviaQA, tres ejemplos | 34,6% | 32,1% |
| TriviaQA, solo respuestas correctas que ademas se detienen | 17,0% | 31,6% |
| PopQA, tres ejemplos | 15,45% | 14,15% |
| Natural Questions, tres ejemplos | 15,9% | 14,7% |
| ARC-Easy | 70,2% | 76,2% |
| ARC-Challenge | 45,4% | 48,4% |
| HellaSwag | 65,9% | 68,0% |
| WinoGrande | 63,9% | 63,9% |
| MMLU | 61,8% | 61,3% |

El autor advierte que las dos mejoras grandes (sin ejemplos y respuestas correctas que se detienen) son enganosas, porque buena parte de lo aprendido consiste en responder de inmediato y detenerse. En nombres de la lista de entrenamiento la puntuacion paso del 2,7% al 11,7%; en nombres no incluidos, del 2,7% al 9,4%, con un intervalo de confianza del 95% de 0,1 a 4,3 puntos para el efecto atribuible a la lista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano (1,72B parametros) y el repo de 3,5 GB en safetensors, la inferencia en precision completa requiere del orden de 3,5 GB o mas, y en cuantizaciones de 8 o 4 bits se reduce sustancialmente, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4060 Ti de 16 GB en cuantizaciones habituales.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de tarjetas con 8 GB o mas en cuantizacion de 4 bits, aunque no se aportan mediciones.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags; no se confirma soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B Plato's Key (este) | 1,72B | no disponible | apache-2.0 | Ajuste experimental de destilacion por rotacion |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible | apache-2.0 | Modelo base original, sin el ajuste |
| Qwen3-8B | no disponible en la informacion | no disponible | no disponible | Profesor usado para generar los estados ocultos |

La comparacion de rendimiento entre este modelo y el base original esta recogida en la tabla de benchmarks. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: completa texto, no mantiene conversaciones ni sigue instrucciones de chat.
- El autor lo describe como un experimento y no lo recomienda para trivia.
- Con ejemplos resueltos en el prompt rinde peor que el original en trivia general (TriviaQA 32,1% frente a 34,6%; PopQA 14,15% frente a 15,45%; Natural Questions 14,7% frente a 15,9%).
- Sin ejemplos, a veces responde con nada: ocurrio en 58 de 2.000 preguntas de PopQA, algo que el original nunca hizo.
- La lista de nombres solo ayuda con los nombres incluidos en ella; en un modelo entrenado con una lista mas larga, el efecto en nombres nuevos fue de +0,5 puntos con intervalo de -1,6 a +2,8, sin conclusion clara.
- Riesgo de alucinacion factual: el propio autor muestra ejemplos en los que el ajuste cambia respuestas correctas por incorrectas (por ejemplo, atribuye Wish You Were Here a Fleetwood Mac en lugar de Pink Floyd).
- Limitacion idiomatica: solo declara ingles.
- Licencia apache-2.0, que permite uso comercial, pero el caracter experimental y la degradacion en trivia desaconsejan su uso en produccion.
- No se han documentado sesgos especificos, pero al derivar de Qwen3-1.7B-Base hereda los del modelo base, no detallados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-1.7b-platos-key
- Dataset de hechos: https://huggingface.co/datasets/EastonS/platos-key-facts
- Demo interactiva (quiz): https://huggingface.co/spaces/EastonS/facts-from-names
- Articulo de Plato's Key (Hazy Research, Stanford): https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
