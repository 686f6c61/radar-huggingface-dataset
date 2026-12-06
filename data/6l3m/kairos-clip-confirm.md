# 6l3m/kairos-clip-confirm

## Resumen

kairos-clip-confirm es un ajuste fino (fine-tune) del modelo FunctionGemma-270M-it de Google, desarrollado por el usuario 6l3m. Se trata de un clasificador binario de un solo paso hacia delante (forward pass) que lee el comentario de un partido de futbol alrededor de un fragmento de video y responde si dicho comentario reporta un gol. No genera texto libre ni propone clips: su única funcion es descartar propuestas que el comentario no respalda.

El modelo resuelve un problema muy concreto dentro del editor de video kaairos: un modelo de vision propone posibles clips de gol y este modelo filtra los falsos positivos leyendo la transcripcion del comentario. Es relevante por su tamano reducido (270 millones de parametros) y su despliegue en el navegador mediante transformers.js y WebGPU, lo que permite inferencia local sin servidor.

La arquitectura subyacente es Gemma 3 (etiqueta gemma3_text), exportada a ONNX en fp32 con la cabeza del modelo de lenguaje atada a la embedding. El contexto practico esta limitado a los primeros 400 tokens de transcripcion que se insertan en el prompt. La licencia es Gemma Terms of Use y el modelo solo esta entrenado y evaluado para goles en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, etiqueta gemma3_text) |
| Parametros totales | 270 millones (heredados de FunctionGemma-270M-it) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como cifra oficial; el prompt limita la transcripcion a 400 tokens |
| Tipos de cuantizacion | ONNX fp32 (unica version publicada); se menciona fp16 solo como comparacion de validacion |
| Idiomas soportados | ingles (unico idioma entrenado y evaluado) |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma) |
| Formato de pesos | ONNX (exportado con onnxruntime-genai builder) |

## Arquitectura y entrenamiento

El modelo parte de FunctionGemma-270M-it, un transformer decoder-only de la familia Gemma 3 orientado a function calling. Sobre esa base se entrenaron adaptadores LoRA de rango 16 y alpha 32 aplicados a todas las capas lineales, durante 2 epocas, que posteriormente se fusionaron en los pesos base. La exportacion se realizo con el builder de onnxruntime-genai, recortando los logits a la ultima posicion y atando la cabeza lm_head a la embedding.

Los datos de entrenamiento consisten en aproximadamente 18.000 ventanas de comentario de partidos, obtenidas de transcripciones Whisper del dataset SoccerNet-Echoes (CC BY 4.0). Las ventanas se cortan alrededor de goles, de los minutos posteriores a un gol, de eventos parecidos (tiros, penaltis, corners, tarjetas) y de tramos aleatorios; las etiquetas de evento solo determinan donde se corta la ventana. Cada respuesta fue generada por un modelo maestro de pesos abiertos (Gemma 4 31B-it) que leia la ventana. La concordancia de validacion con el maestro fue del 91 %. No se menciona RLHF ni DPO.

La innovacion tecnica principal es el uso como clasificador: en lugar de generar, se calcula la probabilidad softmax sobre los logits de los tokens `Yes` (id 10784) y `No` (id 3771) en la primera posicion de respuesta. El umbral de descarte se fija en P(Yes) < 0.0315, elegido solo sobre datos de validacion, y no se leen ventanas de menos de 26 palabras. Se publica en fp32 porque en 122 ventanas de referencia el archivo fp16 movia una respuesta a traves del umbral y el fp32 ninguna (maxima diferencia de probabilidad de 0,0002 frente a PyTorch).

## Capacidades

- Clasificacion binaria si/no sobre si un comentario reporta un gol en un tramo de partido.
- Razonamiento breve: devuelve Yes o No seguido de una razon corta.
- Inferencia en navegador mediante transformers.js y WebGPU.
- Un solo forward pass, sin generacion autoregresiva.
- No soporta tool calling ni function calling en este ajuste, pese a heredar la base FunctionGemma.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue: no disponible (solo ingles).
- No tiene vision ni audio: solo procesa texto de transcripcion.

## Casos de uso

- Filtrado de propuestas de clips de gol en el editor kaairos: el modelo de vision propone candidatos y este modelo descarta los que el comentario no reporta, reduciendo falsos positivos de 19 a 5 en la partida de evaluacion.
- Edicion automatica de resumenes deportivos: integrado en un pipeline que recibe transcripciones completas de partido y descarta segmentos sin narracion de gol antes de renderizar el clip.
- Herramienta de etiquetado asistido: preclasificar ventanas de comentario como candidatas o no candidatas a gol para que un anotador humano revise solo las dudosas.
- Demo educativa de clasificacion con modelos pequenos en navegador: sirve para mostrar inferencia ONNX con WebGPU sin backend, dado su tamano de 1,2 GB de repositorio.
- Control de calidad de transcripciones: al depender de la transcripcion Whisper, permite detectar tramos donde la narracion y el evento visual no coinciden.
- Filtro previo en busquedas de momentos destacados: dado un archivo de transcripcion y una pregunta concreta ("¿este tramo muestra un gol?"), descartar rapidamente los tramos que no la responden.
- Prototipado de asistentes de video con function calling ligero: aunque este ajuste no expone herramientas, la base FunctionGemma permite experimentar con llamadas a funciones en el mismo entorno de navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion son especificos de la tarea:

| Metrica | Resultado |
|---|---|
| Concordancia con el modelo maestro en validacion | 91 % |
| Partida no vista: goles conservados | 3 de 3 |
| Partida no vista: propuestas erroneas | de 19 a 5 |
| Clips aprobados que no eran gol (en esa partida) | 5 de 8 |
| Ventanas de referencia: desplazamiento de respuesta con fp16 | 1 |
| Ventanas de referencia: desplazamiento de respuesta con fp32 | 0 |
| Diferencia maxima de probabilidad fp32 frente a PyTorch | 0,0002 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 270 millones de parametros en fp32 el peso ronda 1,1 GB, por lo que cabe en GPU de consumo con 4 GB o mas.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el despliegue en navegador; en servidor, GPU de gama media o incluso CPU para un unico forward pass.
- Cabe en GPU de consumo: si, incluidas tarjetas integradas con WebGPU habilitado, dado el tamano y el caracter de una sola pasada.
- Opciones de despliegue: transformers.js con ONNX Runtime Web y WebGPU (diseno original); tambien es posible servir el ONNX con onnxruntime-genai en backend.
- Latencia y throughput estimados: no disponibles; al ser un unico forward pass sobre un prompt de hasta 400 tokens de transcripcion, la latencia esperada es baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kairos-clip-confirm | 270 M | limitado a 400 tokens de transcripcion en el prompt | Clasificacion si/no de gol | Gemma Terms of Use | ONNX en Hugging Face |
| google/functiongemma-270m-it | 270 M | no disponible | Function calling general | Gemma Terms of Use | Hugging Face |
| Gemma 3 270M | 270 M | no disponible | Generacion de texto general | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la tarea especifica, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo detecta goles y solo en ingles; no cubre otros eventos ni otros idiomas.
- Solo descarta: de los clips que aprobo en la partida de evaluacion, 5 de 8 no eran goles, por lo que un clip aprobado no queda confirmado.
- Entrenado y medido sobre transcripciones de partido completo; leido en trozos de 10 segundos rinde peor, por lo que la aplicacion solo comprueba clips con transcripcion de archivo completo.
- No lee ventanas de menos de 26 palabras: sin comentario no hay evidencia en contra de un gol.
- Depende de la calidad de la transcripcion Whisper, que puede contener errores.
- Riesgo de alucinacion limitado por el diseno de clasificacion, pero la razon corta que acompania a Yes/No puede ser incorrecta.
- Uso comercial sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; los pesos fueron modificados (LoRA fusionado, exportacion ONNX fp32, lm_head atada).
- Evaluacion basada en una unica partida no vista, por lo que la generalizacion a otras retransmisiones no esta cuantificada.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/6l3m/kairos-clip-confirm
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Editor kaairos: https://kaairos.app
- Dataset SoccerNet-Echoes: https://huggingface.co/datasets/SoccerNet/SN-echoes
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
