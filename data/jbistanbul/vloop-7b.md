# jbistanbul/VLoop-7B

## Resumen

VLoop-7B es un modelo de razonamiento sobre video desarrollado por el grupo de Kristen Grauman en la Universidad de Texas en Austin, presentado en el articulo "Thinking Deeper, Not Longer: Adaptive Looped Latent Reasoning for Video" (arXiv:2611.40542). Se construye como un fine-tuning de Qwen2.5-VL-7B-Instruct y propone un cambio de paradigma: en lugar de razonar generando cadenas de texto mas largas o anadiendo tokens latentes antes de responder, reutiliza los estados ocultos de la pregunta y de unos pocos slots latentes, haciendolos pasar repetidamente por las capas centrales del transformer mientras el video permanece codificado una sola vez en la cache.

La innovacion central es el bucle de razonamiento latente combinado con ALDER (Adaptive Loop-DEpth Reinforcement), un esquema de aprendizaje por refuerzo que premia respuestas correctas en cada profundidad de razonamiento y ensena al modelo a decidir cuando dejar de iterar mediante una compuerta de parada. Cada bucle adicional incrementa la profundidad de razonamiento anadiendo solo un 1,2 % de FLOPs de inferencia, lo que lo hace especialmente atractivo para escenarios de video donde el coste computacional del encoder visual es dominante.

El modelo tiene 8.292.166.656 parametros en formato safetensors, se distribuye bajo licencia Apache-2.0 y esta orientado a tareas de video question answering y video-text-to-text. Es relevante ahora porque demuestra que es posible mejorar de forma sustancial el rendimiento en benchmarks de video (de 60,3 a 64,2 de media con 16 frames) sin alargar las secuencias de razonamiento ni multiplicar el coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL) con bucle de razonamiento latente sobre capas centrales |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta estandar de Qwen2.5-VL mas `vloop.safetensors` y `vloop_config.json`) |

## Arquitectura y entrenamiento

VLoop-7B parte del backbone de Qwen2.5-VL-7B-Instruct, un transformer multimodal con encoder visual y proyeccion al espacio del lenguaje. La modificacion clave consiste en un bucle de razonamiento latente: el video se codifica una unica vez y sus estados quedan en cache; a continuacion, los estados ocultos de la pregunta y de un conjunto reducido de slots latentes se reinyectan en las capas centrales del modelo de forma iterativa. En cada iteracion solo se actualizan esos pocos tokens contra el video ya codificado, de modo que la profundidad de razonamiento crece con un coste marginal de aproximadamente el 1,2 % de FLOPs por bucle.

El entrenamiento incorpora ALDER (Adaptive Loop-DEpth Reinforcement), un procedimiento de aprendizaje por refuerzo que asigna recompensa a las respuestas correctas en cada profundidad de razonamiento y entrena una compuerta de parada que decide cuantos bucles adicionales ejecutar (en la practica, entre 0 y 2). El checkpoint incluye los pesos del backbone fine-tuneado, la inicializacion aprendida de los slots latentes y la compuerta de parada. El modelo se entreno con 16 frames por video. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas adicionales de RLHF o DPO mas alla de ALDER.

## Capacidades

- Razonamiento sobre video con profundidad adaptativa: ejecuta entre 0 y 2 bucles latentes adicionales segun la dificultad de la pregunta, decidido por la compuerta de parada.
- Video question answering de opcion multiple: devuelve la letra de la opcion predicha junto con el numero de bucles ejecutados y las probabilidades de continuar de la compuerta.
- Comprension temporal de video: preguntas sobre acciones, orden de eventos y relaciones causales entre frames.
- Procesamiento multimodal video-texto: entrada conjunta de video y texto, salida textual.
- Razonamiento latente sin generacion de cadenas de texto largas: el "pensamiento" ocurre en el espacio oculto, no en tokens visibles.
- Capacidades heredadas de Qwen2.5-VL-7B-Instruct (vision de imagenes, comprension de texto, multilingueismo) presentes en el backbone, aunque el fine-tuning se orienta a video y no se documentan evaluaciones especificas en esas tareas.
- Soporte de tool calling y function calling: no documentado para este checkpoint.
- Capacidades de agente y razonamiento multi-paso textual: no documentadas.

## Casos de uso

- Analisis de vigilancia y monitorizacion: el modelo puede responder preguntas sobre que ocurre en un video de camara de seguridad (por ejemplo, "que hace la persona tras abrir la nevera") con coste de inferencia bajo, ya que el video se codifica una sola vez y los bucles adicionales solo reprocesan unos pocos tokens.
- Moderacion de contenido audiovisual: clasificacion de clips frente a opciones predefinidas de comportamiento, aprovechando la evaluacion de opcion multiple y la compuerta de parada para gastar mas computo solo en casos ambiguos.
- Asistencia a personas con discapacidad visual: descripcion y respuesta a preguntas sobre videos cortos en tiempo casi real, con latencia controlada gracias al coste marginal reducido por bucle.
- Indexado y busqueda semantica de archivos de video: generacion de respuestas verificables sobre eventos concretos en grandes catalogos, usando 16 o 32 frames muestreados uniformemente.
- Investigacion en razonamiento multimodal: banco de pruebas para estudiar razonamiento latente adaptativo frente a cadenas de texto largas, con instrumentacion de los bucles y las probabilidades de la compuerta de parada.
- Evaluacion automatizada de tutoriales y demos: responder preguntas sobre pasos, orden de acciones y resultados en videos instructivos (cocina, montaje, procedimientos).
- Robots y agentes embodied con percepcion de video: modulo de comprension de escenas para decidir la siguiente accion a partir de un clip y una pregunta en lenguaje natural.

## Benchmarks y rendimiento

Resultados de precision greedy (%) reportados en el paper. VLoop-7B se entreno con 16 frames.

| Modelo | Frames | MVBench | TempCompass | TVBench | VideoHolmes | NExT-QA | Video-MME | Media |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct | 16 | 62,6 | 72,7 | 52,4 | 38,9 | 80,1 | 54,9 | 60,3 |
| VLoop-7B | 16 | 69,8 | 75,7 | 57,5 | 41,6 | 80,9 | 59,9 | 64,2 |
| VLoop-7B | 32 | 70,4 | 76,1 | 59,2 | 42,8 | 81,9 | 61,6 | 65,3 |

La evaluacion usa decodificacion greedy con frames muestreados uniformemente y redimensionados a un maximo de 256 x 28 x 28 pixeles. Para MVBench y TVBench se emplean los indices de frames oficiales de cada benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): en torno a 16,5 GB solo para pesos, mas la cache KV del video y los estados intermedios; en la practica se recomienda un minimo de 24 GB para videos de 16 frames y 32 GB o mas para 32 frames.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para despliegue en produccion; RTX 4090 24 GB y RTX A6000 48 GB para prototipado.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB con precision BF16 y videos de pocos frames; en GPUs de 16 GB requeriria cuantizacion, no documentada oficialmente para este checkpoint.
- Opciones de despliegue: el paquete oficial `vloop` (con `VLoopPipeline` y CLI) es la unica via documentada; cargar el checkpoint con `transformers` por si solo ejecuta el backbone como un Qwen2.5-VL normal, sin slots latentes, sin bucle y sin compuerta de parada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; el paper indica que cada bucle adicional anade aproximadamente un 1,2 % de FLOPs de inferencia respecto al coste base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en benchmarks de video | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLoop-7B | 8,29 B | no disponible | 64,2 (16 frames) / 65,3 (32 frames) | Apache-2.0 | Hugging Face y GitHub |
| Qwen2.5-VL-7B-Instruct | ~8 B | no disponible en esta ficha | 60,3 (16 frames) | Apache-2.0 | Hugging Face |
| Alternativas de razonamiento de video con cadenas de texto largas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas solida es con su modelo base Qwen2.5-VL-7B-Instruct, sobre el que VLoop-7B mejora 3,9 puntos de media con 16 frames y 5,0 puntos con 32 frames. No se dispone en la informacion proporcionada de resultados de otros modelos de razonamiento de video comparables.

## Limitaciones y advertencias

- Requiere el paquete `vloop` para funcionar: cargarlo solo con `transformers` desactiva el bucle latente y la compuerta de parada, degradando el modelo a un Qwen2.5-VL fine-tuneado sin sus capacidades distintivas.
- Entrenado con 16 frames; el rendimiento con 32 frames se reporta en el paper pero el modelo no se entreno especificamente para esa configuracion.
- Evaluacion limitada a tareas de opcion multiple en benchmarks de video; no se documenta rendimiento en generacion abierta, captioning libre ni dialogo multi-turno.
- No se documentan los idiomas soportados; el backbone Qwen2.5-VL es multilingue, pero el fine-tuning se evalua solo en benchmarks en ingles.
- Riesgo de alucinacion inherente a los modelos de lenguaje: las respuestas sobre eventos no presentes en el video pueden ser plausibles pero incorrectas.
- Sesgos: no se documenta analisis de sesgos del checkpoint fine-tuneado; hereda los del backbone Qwen2.5-VL y los de los datasets de video empleados.
- No se publican variantes cuantizadas (GGUF, AWQ, GPTQ) ni soporte para motores de inferencia de alto rendimiento como vLLM o TGI, lo que limita el despliegue en produccion a gran escala.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-VL-7B-Instruct, tambien Apache-2.0.
- Modelo con cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso en produccion ni validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/jbistanbul/VLoop-7B
- Paper (arXiv): https://arxiv.org/abs/2611.40542
- Pagina del proyecto: https://vision.cs.utexas.edu/projects/vloop
- Codigo (GitHub): https://github.com/jbistanbul/vloop
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
