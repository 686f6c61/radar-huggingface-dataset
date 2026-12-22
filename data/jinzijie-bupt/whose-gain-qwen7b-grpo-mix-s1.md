# jinzijie-bupt/whose-gain-qwen7b-grpo-mix-s1

## Resumen

`whose-gain-qwen7b-grpo-mix-s1` es un ajuste fino completo de Qwen2.5-VL-7B-Instruct publicado por el usuario jinzijie-bupt para el experimento de orden de entrada del articulo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding*. El modelo esta especializado en localizacion temporal de eventos en video (video temporal grounding): dado un video y una consulta en lenguaje natural, devuelve el intervalo de inicio y fin del evento en segundos.

Se trata de un modelo multimodal de 8.292 millones de parametros, derivado de la arquitectura Qwen2.5-VL (vision-lenguaje con encoder visual y transformer de lenguaje) y entrenado con GRPO (Group Relative Policy Optimization) sobre 2.500 consultas de entrenamiento de Charades-STA, con recompensas basadas en IoU y en el formato de respuesta. Su relevancia es metodologica: compara el efecto del orden de las entradas (video primero frente a consulta primero) en la precision del grounding, un factor de protocolo que suele quedar oculto en las comparativas de metodos.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors, con un tamano de repositorio de 16,6 GB, y esta pensado para uso con Transformers y vLLM en pipelines de video-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-lenguaje con encoder visual) |
| Parametros totales | 8.292.166.656 (aproximadamente 8,3 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ajuste usa longitud maxima de prompt de 8.192 tokens y de finalizacion de 64 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se publican en BF16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct: un transformer multimodal que procesa fotogramas de video muestreados (2 fps en la evaluacion) y texto, con un encoder visual que produce tokens de imagen/video que se intercalan en la secuencia de entrada del modelo de lenguaje. El ajuste es completo (full fine-tune), no un adaptador, y se realizo en BF16 con FlashAttention 2 y gradient checkpointing sobre cuatro GPU.

El entrenamiento se llevo a cabo con GRPO usando ocho generaciones por prompt, beta 0,04, tasa de aprendizaje de 1e-6, longitud maxima de prompt de 8.192 tokens y de finalizacion de 64 tokens, con una epoca y batch efectivo de ocho. La recompensa combina IoU entre el intervalo predicho y el de referencia con una recompensa de formato de respuesta. Los datos se extrajeron con semilla 20261125 de 2.500 consultas de entrenamiento de Charades-STA. El orden de entrada se fijo por ejemplo de forma mixta: consulta primero cuando el hash MD5 del ID de video y la consulta es impar, video primero en caso contrario, con semilla de orden 1. Esta eleccion de orden es precisamente la variable experimental que estudia el articulo.

## Capacidades

- Localizacion temporal de eventos en video: devuelve marcas de tiempo de inicio y fin con precision de dos decimales en el formato "start time to end time" dentro de etiquetas de respuesta.
- Comprension video-texto: procesa videos muestreados a una tasa configurable (2 fps en la evaluacion) junto con consultas en lenguaje natural.
- Generacion de texto condicionada por video, con salida estructurada y controlable mediante plantilla de prompt.
- Razonamiento de un solo paso orientado a la tarea de grounding; no se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision sobre imagen fija: no documentadas especificamente para este ajuste, aunque el modelo base Qwen2.5-VL las soporta.

## Casos de uso

- Indexacion y busqueda semantica de video: dado un archivo de video y una consulta textual ("la persona abre la puerta"), el modelo devuelve el intervalo exacto en segundos, lo que permite generar capitulos, marcadores o indices navegables sobre grabaciones largas.
- Recorte automatico de clips para redes sociales: a partir de una descripcion del momento deseado, el modelo localiza el intervalo y un pipeline posterior extrae el fragmento con ffmpeg, reduciendo el trabajo manual de edicion.
- Anotacion asistida de datasets de video: el modelo propone intervalos temporales que un anotador humano revisa, acelerando la creacion de corpus de grounding sobre material propio.
- Moderacion y auditoria de contenido audiovisual: localizar en un video el tramo donde ocurre un evento descrito permite revisar solo el fragmento relevante en lugar de visionar la grabacion completa.
- Analisis de grabaciones deportivas o de vigilancia: localizar acciones concretas ("el jugador lanza a canasta", "una persona cruza la calle") para generar informes con marcas de tiempo.
- Investigacion en grounding temporal: el modelo sirve como referencia reproducible para estudiar el efecto del orden de entrada, comparando resultados con video primero frente a consulta primero bajo el mismo protocolo de evaluacion.
- Integracion en pipelines de video-texto con vLLM: al ser compatible con vLLM 0.11.0 y Transformers 4.57.6, puede desplegarse como servicio de inferencia para consultas de grounding a escala.

## Benchmarks y rendimiento

Evaluacion sobre las primeras 1.000 consultas de test de Charades-STA, con prompt de referencia, vLLM 0.11.0, Transformers 4.57.6 y muestreo a 2 fps. R@0.5 expresado en porcentaje.

| Orden de test | R@0.5 indulgente | R@0.5 estricto | R@0.5 indulgente con parser original |
|---|---:|---:|---:|
| Video primero | 67,3 | 67,3 | 67,3 |
| Consulta primero | 64,9 | 64,9 | 64,9 |

La diferencia de 2,4 puntos porcentuales entre ambos ordenes es el hallazgo central del experimento: el orden de las entradas afecta de forma medible a la precision del grounding. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,6 GB de pesos, por lo que se necesitan del orden de 18-20 GB de VRAM contando activaciones y cache, segun la longitud del video y del prompt.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o A6000 para inferencia comoda en BF16; el entrenamiento se realizo en cuatro GPU (modelo no especificado).
- GPU de consumo: cabe en una RTX 4090 (24 GB) en BF16 con margen ajustado; en GPUs de 16 GB o menos seria necesario cuantizar, aunque no se documentan pesos cuantizados en el repositorio.
- Opciones de despliegue: Transformers 5.13.0 con PyTorch 2.12.1, qwen-vl-utils, decord y accelerate para inferencia de referencia; vLLM 0.11.0 con Transformers 4.57.6 para la pila de evaluacion; el tag text-generation-inference y endpoints_compatible indica compatibilidad con TGI y endpoints gestionados.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion esta limitada a 64-128 tokens nuevos, lo que acota el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@0.5 Charades-STA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-grpo-mix-s1 | 8,3 mil millones | No disponible | 67,3 (video primero) / 64,9 (consulta primero) | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (modelo base) | 7-8 mil millones | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Alternativas especializadas en grounding temporal | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al modelo base Qwen2.5-VL-7B-Instruct, del que deriva por ajuste completo; no se proporcionan cifras del base en la informacion disponible. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (grounding temporal sobre Charades-STA) y su uso fuera de ese dominio no esta validado; el prompt de referencia esta muy acotado a la plantilla de salida.
- El rendimiento depende del orden de las entradas: con consulta primero pierde 2,4 puntos de R@0.5 frente a video primero, por lo que en produccion conviene fijar y documentar el orden.
- La evaluacion se limita a 1.000 consultas de test de Charades-STA a 2 fps; no hay datos de generalizacion a otros datasets, dominios o tasas de muestreo.
- Riesgo de alucinacion de marcas de tiempo: el modelo puede producir intervalos plausibles pero incorrectos, especialmente en videos largos o eventos ambiguos; se recomienda validacion posterior.
- No se documentan sesgos conocidos ni cobertura idiomatica; los idiomas soportados no estan disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo base Qwen2.5-VL-7B-Instruct impone sus propios terminos, que deben revisarse.
- El repositorio es un artefacto de investigacion con 21 descargas y 0 likes; no hay garantia de mantenimiento ni soporte.
- La pila de inferencia es sensible a versiones: la replicacion de resultados requiere Transformers 5.13.0, PyTorch 2.12.1 y vLLM 0.11.0 con Transformers 4.57.6.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-grpo-mix-s1
- Articulo: https://arxiv.org/abs/2612.34834
- Repositorio de codigo y protocolos: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
