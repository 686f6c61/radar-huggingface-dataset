# JiaZL/STAMPlus-2B

## Resumen

STAMPlus-2B es un modelo multimodal de segmentacion de imagenes guiada por lenguaje, desarrollado por el usuario JiaZL y publicado en Hugging Face. Se trata de un ajuste fino del modelo Qwen2-VL-2B-Instruct, sobre el que se anade un clasificador de mascaras de 200 clases y cuatro tokens especiales de segmentacion. El modelo resuelve tareas de referring segmentation (segmentar el objeto descrito en una instruccion de texto) y reasoning segmentation (segmentar a partir de un razonamiento implicito).

La innovacion principal es el esquema STAMPlus (Structured All-Mask Prediction), que divide la inferencia en dos fases: una primera fase autoregresiva que genera una lista estructurada de objetivos, y una segunda fase no autoregresiva que predice simultaneamente las mascaras de todos los objetivos listados. Esto evita la generacion secuencial de mascaras una a una, reduciendo coste computacional en escenarios con multiples objetos.

El modelo tiene 2.208.870.600 parametros, se distribuye en formato safetensors (4,4 GB de repositorio) y se publica bajo licencia Apache-2.0. Es relevante para desarrolladores que necesitan un segmentador ligero, desplegable en GPU de consumo, que acepte instrucciones en lenguaje natural en lugar de categorias fijas de un dataset cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2-VL) con clasificador de mascaras anadido |
| Parametros totales | 2.208.870.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2-VL-2B-Instruct |
| Clases de mascara | 200 (fondo + hasta 199 objetivos) |
| Tokens especiales anadidos | seg, mask, yes, no |
| Tamano del repositorio | 4,4 GB |
| Pipeline declarado | image-segmentation |

## Arquitectura y entrenamiento

STAMPlus-2B parte del transformer multimodal Qwen2-VL-2B-Instruct, que procesa imagen y texto de forma conjunta y produce tokens visuales sobre una rejilla derivada de la resolucion de entrada. Sobre esa base se incorpora un clasificador de mascaras de 200 clases y cuatro tokens especiales: el token seg marca las posiciones sobre las que se predice una mascara, el token mask representa las consultas de mascara, y los tokens yes y no se emplean en la fase de listado estructurado de objetivos.

El proceso de inferencia se articula en dos fases. La fase 1 es autoregresiva y genera una lista estructurada de objetivos a segmentar a partir de la instruccion del usuario. La fase 2 es no autoregresiva: sobre los tokens de mascara se predicen de una sola pasada los logits de clase de todas las mascaras listadas, de modo que la clase k corresponde al k-esimo elemento de la lista y la clase 0 al fondo. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Segmentacion de imagenes guiada por texto (referring segmentation): genera mascaras para objetos descritos en lenguaje natural.
- Segmentacion con razonamiento (reasoning segmentation): admite instrucciones que requieren inferir el objetivo a partir de una descripcion indirecta.
- Prediccion multiobjetivo en una sola pasada: la fase 2 produce simultaneamente las mascaras de todos los objetivos de la lista estructurada.
- Generacion de texto asociada: el modelo devuelve la lista de objetivos en texto junto con los mapas de logits de mascara.
- Procesamiento multimodal imagen-texto heredado de Qwen2-VL-2B-Instruct.
- Soporte de resolucion configurable mediante min_pixels y max_pixels, con ajuste especifico para imagenes de teledeteccion.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Anotacion asistida de datasets de segmentacion: el modelo genera mascaras a partir de descripciones en lenguaje natural, lo que permite preetiquetar imagenes y reducir el trabajo manual de anotadores en pipelines de datos.
- Segmentacion interactiva en herramientas de edicion de imagen: un usuario escribe "segmenta el coche rojo" y el modelo devuelve la mascara correspondiente, integrable en interfaces de retoque o composicion.
- Analisis de imagenes de teledeteccion: con la configuracion de pixeles recomendada (min_pixels=2560*28*28, max_pixels=3200*28*28) el modelo puede segmentar elementos en imagenes aereas o satelitales descritos textualmente.
- Automatizacion de tareas de vision en robotica o inspeccion: la segmentacion multiobjetivo en una sola pasada permite identificar varios elementos de una escena a partir de una lista de instrucciones, con menor coste que la generacion secuencial.
- Moderacion y analisis de contenido visual: localizar objetos concretos descritos por politica (por ejemplo, "el logotipo de la marca") para su revision o censura automatizada.
- Investigacion en vision-lenguaje: el esquema de dos fases y la prediccion no autoregresiva de mascaras sirven como base reproducible para experimentos de reasoning segmentation con modelos de 2B parametros.
- Despliegue en entornos con GPU de consumo: al tratarse de un modelo de 2B parametros, es viable en estaciones de trabajo con una sola GPU consumer para prototipos y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 4,5-5 GB solo para los pesos, mas el coste de activaciones y del procesamiento visual, que depende de la resolucion de entrada configurada con min_pixels y max_pixels.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 2,5-3 GB para pesos; con 4 bits, en torno a 1,5-2 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: A100 o H100 para lotes grandes y alta resolucion; RTX 4090, RTX 3090 o RTX A6000 para inferencia interactiva; GPUs consumer de 8 GB o mas para una sola imagen con resolucion moderada.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 8 GB o superiores en fp16 para imagenes de resolucion moderada, y en tarjetas de 6-8 GB con cuantizacion.
- Opciones de despliegue: el modelo requiere el codigo STAMPlus (clase GenerativeSegmenter del modulo segment_predictor) para obtener las mascaras; Qwen2VLForConditionalGeneration de transformers carga el checkpoint pero ignora el clasificador de mascaras y solo sirve para generacion de texto. Los tags indican compatibilidad con text-generation-inference y endpoints compatibles, aunque la segmentacion real exige el codigo especifico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STAMPlus-2B | 2,21 B | no disponible | Referring y reasoning segmentation | Apache-2.0 | Hugging Face (JiaZL/STAMPlus-2B) |
| Qwen2-VL-2B-Instruct | 2 B aprox. | no disponible en la informacion | Vision-lenguaje general | Apache-2.0 | Hugging Face (Qwen) |
| Otros segmentadores MLLM de 2B | no disponible | no disponible | Segmentacion guiada por texto | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni de otros segmentadores MLLM comparables de la misma categoria. No se dispone de cifras de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El clasificador de mascaras esta limitado a 200 clases (fondo mas hasta 199 objetivos), lo que acota el numero maximo de objetivos segmentables en una sola pasada.
- La carga con Qwen2VLForConditionalGeneration ignora el clasificador de mascaras; sin el codigo STAMPlus no se obtienen segmentaciones, solo texto.
- No se documentan sesgos conocidos ni la composicion del dataset de ajuste fino, por lo que no es posible evaluar sesgos demograficos o de dominio.
- Riesgo de alucinacion en la fase 1: la lista de objetivos generada puede incluir elementos no presentes en la imagen o interpretar de forma incorrecta la instruccion.
- El rendimiento depende fuertemente de la configuracion de resolucion (min_pixels y max_pixels); una configuracion inadecuada puede degradar la calidad de las mascaras.
- No hay informacion sobre idiomas soportados; el comportamiento multilingue de las instrucciones no esta garantizado mas alla de lo heredado de Qwen2-VL-2B-Instruct.
- La licencia Apache-2.0 permite uso comercial, pero el modelo depende del codigo STAMPlus, cuya licencia y condiciones de uso no se detallan en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad ni de mantenimiento continuo.
- No se han publicado resultados de benchmarks, por lo que no existe evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JiaZL/STAMPlus-2B
- Modelo base Qwen2-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Codigo STAMPlus (clase GenerativeSegmenter, modulo segment_predictor): no disponible como enlace en la informacion proporcionada
- Paper o blog tecnico de STAMPlus: no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible en la informacion proporcionada
