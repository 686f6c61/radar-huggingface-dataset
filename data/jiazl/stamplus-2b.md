# JiaZL/STAMPlus-2B

## Resumen

STAMPlus-2B es un modelo multimodal especializado en segmentacion de imagenes guiada por lenguaje, desarrollado por JiaZL (Jiazhen Liu, Mingkuan Feng y Long Chen, grupo HKUST-LongGroup). Se trata de un fine-tuning de Qwen2-VL-2B-Instruct que implementa la metodologia STAMPlus (Structured All-Mask Prediction), un esquema en dos fases: la primera genera una lista estructurada de objetivos y la segunda predice las mascaras de todos los objetivos listados en una unica pasada no autorregresiva sobre los tokens de mascara.

El modelo anade a Qwen2-VL un clasificador de mascaras de 200 clases (fondo mas hasta 199 objetivos) y cuatro tokens especiales (`<|seg|>`, `<|mask|>`, `<|yes|>`, `<|no|>`). Con 2.208.870.600 parametros y un tamano de repositorio de 4,4 GB, cubre segmentacion de vocabulario abierto, segmentacion de instancias, segmentacion referida y segmentacion con razonamiento. Su relevancia actual radica en que unifica tareas de segmentacion tradicionalmente resueltas con pipelines separados dentro de un unico modelo multimodal de 2B parametros, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen2-VL (vision-lenguaje) con clasificador de mascaras anadido |
| Parametros totales | 2.208.870.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

STAMPlus-2B parte de Qwen2-VL-2B-Instruct, un modelo vision-lenguaje de tipo transformer que procesa imagenes y texto conjuntamente. Sobre esa base, el fine-tuning anade un clasificador de mascaras de 200 clases y tokens especiales de segmentacion. El mecanismo central es la prediccion estructurada en dos fases: la fase 1 produce una lista de objetivos en texto; la fase 2 genera, en una sola pasada no autorregresiva sobre los tokens `<|seg|>`, un mapa de logits de clase por cada token de segmentacion en la rejilla de tokens visuales. La clase k corresponde a la k-esima entrada de la lista de objetivos y la clase 0 es el fondo.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el checkpoint debe cargarse con la clase `GenerativeSegmenter` del codigo de STAMPlus; cargarlo con `Qwen2VLForConditionalGeneration` solo habilita generacion de texto e ignora el clasificador de mascaras. Se recomienda usar `min_pixels=1024*28*28` y `max_pixels=1280*28*28` para imagenes generales, y `min_pixels=2560*28*28` y `max_pixels=3200*28*28` para imagenes de teledeteccion.

## Capacidades

- Segmentacion de vocabulario abierto: segmenta objetos descritos por texto libre.
- Segmentacion de instancias: distingue instancias individuales de una misma clase.
- Segmentacion referida: segmenta objetos referidos mediante expresiones linguisticas.
- Segmentacion con razonamiento: combina razonamiento textual con prediccion de mascaras.
- Generacion de texto multimodal heredada de Qwen2-VL-2B-Instruct.
- Prediccion de todas las mascaras de una lista de objetivos en una unica pasada no autorregresiva.
- Soporte de hasta 199 objetivos por imagen mas la clase fondo (200 clases en total).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Anotacion automatica de datasets de segmentacion: el modelo genera mascaras para listas de objetivos descritos en texto, acelerando el etiquetado de imagenes en proyectos de vision por computador.
- Segmentacion referida en aplicaciones de edicion de imagen: permite seleccionar objetos mediante descripciones linguisticas ("el coche rojo") para operaciones posteriores de recorte o retoque.
- Analisis de imagenes de teledeteccion: con la configuracion de pixeles recomendada para teledeteccion, segmenta objetivos en imagenes satelitales de alta resolucion.
- Segmentacion de instancias en inspeccion industrial: identifica y separa instancias individuales de componentes o defectos en lineas de produccion.
- Asistentes visuales con razonamiento: al combinar generacion de texto y segmentacion, puede explicar que ve en una imagen y localizar los objetos mencionados.
- Investigacion en segmentacion multimodal: sirve como baseline reproducible para comparar metodos de segmentacion basados en MLLM, con protocolos de evaluacion publicados (gIoU y cIoU para MUSE, mIoU para vocabulario abierto).
- Diagnostico de mascaras por instancia: el notebook y el inspector interactivo permiten inspeccionar mapas de clases crudos por ID de objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,2B parametros en precision completa (fp16/bf16) se situa en torno a 4,4-5 GB de pesos, mas overhead de activaciones y rejilla visual.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion, aunque el tamano de pesos (4,4 GB en el repositorio) es compatible con GPUs de consumo de gama media-alta.
- Opciones de despliegue: transformers con la clase `GenerativeSegmenter` del codigo de STAMPlus; la model card menciona compatibilidad con text-generation-inference y endpoints, pero la segmentacion requiere el codigo especifico.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STAMPlus-2B | 2,2B | no disponible | Segmentacion multimodal (vocabulario abierto, instancias, referida) | Apache-2.0 | Hugging Face |
| Qwen2-VL-2B-Instruct (modelo base) | ~2B | no disponible | Vision-lenguaje general | Apache-2.0 | Hugging Face |
| Alternativas de segmentacion basadas en MLLM | no disponible | no disponible | Segmentacion | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de STAMPlus-2B frente a alternativas, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La carga con `Qwen2VLForConditionalGeneration` ignora el clasificador de mascaras y solo permite generacion de texto; es obligatorio usar `GenerativeSegmenter` para segmentar.
- El numero maximo de objetivos por imagen esta limitado a 199 mas la clase fondo.
- La resolucion de entrada afecta al rendimiento: se recomiendan configuraciones especificas de `min_pixels`/`max_pixels` para imagenes generales y para teledeteccion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- Los resultados crudos y los refinados con SAM deben reportarse por separado segun los protocolos de evaluacion del proyecto.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2-VL-2B-Instruct.
- El modelo tiene pocas descargas (63) y ningun like en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/JiaZL/STAMPlus-2B
- Paper (arXiv): https://arxiv.org/abs/2608.02791
- Codigo e instalacion: https://github.com/HKUST-LongGroup/STAMPlus
- Protocolos de evaluacion: https://github.com/HKUST-LongGroup/STAMPlus#evaluation
- Demo interactiva: https://huggingface.co/spaces/realzL/stamplus-mask-inspector
- Notebook: https://github.com/jiazhen-code/about.me/blob/main/notebooks/instance_mask_diagnostics.ipynb
- Colab: https://colab.research.google.com/github/jiazhen-code/about.me/blob/main/notebooks/instance_mask_diagnostics.ipynb
- Nota de investigacion: https://jiazhen-code.github.io/about.me/blog/instance-or-semantic/
- Paper y BibTeX: https://jiazhen-code.github.io/about.me/papers/stamplus/
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
