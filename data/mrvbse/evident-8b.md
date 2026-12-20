# MrvBse/EVIDENT-8B

## Resumen

EVIDENT-8B es un modelo multimodal de tipo image-text-to-text especializado en teledeteccion y observacion de la Tierra, desarrollado por Marvin Beese (usuario MrvBse) en el marco de un trabajo academico con coautoria de Buyuktas, Shu, Saha, Rota y Demir. El modelo responde preguntas sobre los cambios ocurridos entre dos imagenes de satelite de una misma zona captadas en momentos distintos, y tambien genera una descripcion en lenguaje natural (caption) de esos cambios. Acepta imagenes RGB y escenas multiespectrales de seis bandas Landsat-7 ETM+ (bandas 1 a 5 y 7).

Tecnicamente, EVIDENT-8B conecta un codificador visual congelado (Panopticon) a un modelo de lenguaje congelado (Qwen3-8B) mediante proyectores y una cabeza de cambios entrenados especificamente. Un rasgo diferencial es que el modelo separa la extraccion de evidencia del razonamiento: primero recoge evidencia sobre los cambios de un par de imagenes y despues responde a partir de ella. Como la evidencia no depende de la pregunta, puede reutilizarse para multiples consultas sobre el mismo par de imagenes, lo que reduce el coste computacional en flujos con varias preguntas.

El modelo se publica con 8.353.651.203 parametros totales, un repositorio de 17,0 GB, licencia mixta propia (`evident-mixed-terms`) y soporte exclusivo de ingles. Su relevancia actual radica en que aborda la evaluacion de cambios en teledeteccion con un enfoque de razonamiento explicito y reutilizable, acompanado de un benchmark propio (VeriCQA) y de un articulo academico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text: codificador visual Panopticon congelado + LLM Qwen3-8B congelado, unidos por proyectores y cabeza de cambios entrenados |
| Parametros totales | 8.353.651.203 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (pesos completos) y 4-bit NF4 con doble cuantizacion via bitsandbytes |
| Idiomas soportados | Ingles (en) |
| Licencia | `evident-mixed-terms` (proyectores, cabeza de cambios y codigo Apache-2.0; Qwen3-8B Apache-2.0; Panopticon MIT en Hub y CC BY 4.0 en GitHub; all-MiniLM-L6-v2 Apache-2.0) |
| Formato de pesos | safetensors |
| Entrada visual | Imagenes RGB y seis bandas Landsat-7 ETM+ (bandas 1-5 y 7, en ese orden) |
| Libreria | transformers (>=5.14), con `trust_remote_code=True` |
| Tamano del repositorio | 17,0 GB |

## Arquitectura y entrenamiento

EVIDENT-8B sigue un diseno de acoplamiento entre un codificador visual y un modelo de lenguaje, ambos congelados durante el entrenamiento. El codificador visual es Panopticon (Waldmann et al., 2025), un modelo de teledeteccion; el modelo de lenguaje es Qwen3-8B. Entre ambos se insertan proyectores y una cabeza de cambios que son los unicos componentes entrenados. El modelo base adicional indicado en los metadatos del Hub es `lewaldm/panopticon`.

El entrenamiento se realizo unicamente con captions de cambios, sin pares pregunta-respuesta. Los datos proceden de los splits de entrenamiento de cuatro conjuntos de datos de cambio en teledeteccion: SECOND-CC, LEVIR-CC, WHU-CDC y Dubai-CC. El modelo incorpora un modo de razonamiento que, cuando esta activado, primero recoge evidencia sobre los cambios del par de imagenes y despues responde a partir de esa evidencia. La evidencia es independiente de la pregunta y reutilizable entre consultas sobre el mismo par. El articulo asociado se titula "Question-Independent Change Evidence for Reasoning in Remote Sensing Change Question Answering", y el benchmark publicado junto al modelo es VeriCQA.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre pares de imagenes de satelite.
- Deteccion y descripcion de cambios entre dos imagenes de la misma zona en momentos distintos.
- Generacion de captions de cambios (change captioning).
- Respuesta a preguntas visuales (visual question answering) sobre cambios, incluyendo preguntas de si/no y preguntas con opciones multiples.
- Modo de razonamiento (`reasoning="region"`) con extraccion de evidencia independiente de la pregunta y reutilizable.
- Procesamiento de imagenes RGB y de imagenes multiespectrales de seis bandas Landsat-7 ETM+ (bandas 1 a 5 y 7).
- Interfaz conversacional mediante los metodos `answer`, `choose`, `reason` y `caption` del modelo.
- Soporte de entrada de imagenes como rutas de archivo, objetos PIL o arrays con forma (bandas, alto, ancho).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de audio ni de video.

## Casos de uso

- Monitorizacion de cambios urbanos: el modelo compara dos imagenes de una misma zona y responde si ha aparecido un edificio o si ha cambiado el uso del suelo, lo que permite revisiones periodicas de expansion urbana con preguntas de si/no o con opciones.
- Analisis de deforestacion y cambios en vegetacion: con pares de imagenes multiespectrales Landsat-7 de seis bandas, el modelo puede responder que ha ocurrido con la cobertura arborea y generar un caption del cambio para informes de seguimiento.
- Evaluacion de cambios hidrologicos: el modelo puede identificar cambios en masas de agua o en zonas inundadas entre dos fechas y responder preguntas con opciones como "water" frente a otras clases.
- Generacion automatica de informes de cambios: la funcion `caption` produce descripciones en lenguaje natural de los cambios observados, utiles para documentacion de seguimiento en proyectos de observacion de la Tierra.
- Sistemas de preguntas y respuestas sobre un mismo par de imagenes: gracias a que la evidencia se extrae una vez con `reason` y se reutiliza con `answer`, es adecuado para interfaces donde varios usuarios o procesos consultan el mismo par de imagenes con preguntas distintas.
- Apoyo a tareas de verificacion en teledeteccion: el modo de razonamiento con evidencia por region permite justificar la respuesta a partir de la evidencia recogida, lo que resulta util en revisiones academicas o de control de calidad.
- Investigacion en cambio de uso del suelo: el modelo y el benchmark VeriCQA sirven como linea base para experimentos de razonamiento en change question answering.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB de memoria GPU en bfloat16 para cargar el modelo completo.
- VRAM estimada en cuantizacion 4-bit NF4 con doble cuantizacion (bitsandbytes): aproximadamente 7 GB, segun la model card y el articulo.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por la VRAM requerida, son adecuadas GPU de gama alta con al menos 17 GB en bfloat16 (por ejemplo, A100, H100 o RTX 4090 de 24 GB) o GPU con al menos 7 GB en cuantizacion 4-bit.
- Cabe en GPU de consumo: en 4-bit (aproximadamente 7 GB) es viable en GPU de consumo con 8 GB o mas; en bfloat16 requiere GPU de 24 GB o superior.
- Opciones de despliegue: transformers (>=5.14) con `AutoModelForImageTextToText` y `AutoProcessor`, `trust_remote_code=True`, `device_map="auto"`, y bitsandbytes para cuantizacion 4-bit. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EVIDENT-8B | 8.353.651.203 | No disponible | Change QA y change captioning en teledeteccion (RGB y Landsat-7 de 6 bandas) | `evident-mixed-terms` | Hugging Face (MrvBse/EVIDENT-8B) |
| Qwen3-8B | 8B (aproximado, segun el modelo base) | No disponible | LLM de proposito general, sin capacidades de teledeteccion | Apache-2.0 | Hugging Face (Qwen/Qwen3-8B) |
| Panopticon | No disponible | No disponible | Codificador visual de teledeteccion | MIT en Hub, CC BY 4.0 en GitHub | Hugging Face (lewaldm/panopticon) |

EVIDENT-8B se diferencia de Qwen3-8B en que anade un codificador visual de teledeteccion y una cabeza de cambios entrenada para pares de imagenes, mientras que Qwen3-8B es un LLM de proposito general sin entrada visual de satelite. Frente a Panopticon, que actua como codificador visual, EVIDENT-8B incorpora el componente de lenguaje y el razonamiento sobre cambios. No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de lenguaje acoplado a un codificador visual, puede generar respuestas o captions no sustentados en la evidencia visual; la model card no cuantifica este riesgo.
- Limitaciones de idioma: el modelo solo soporta ingles.
- Limitaciones de entrada: las imagenes de seis bandas deben contener las bandas Landsat-7 ETM+ 1 a 5 y 7 en ese orden exacto; no se documenta soporte para otros sensores o bandas.
- Restricciones de licencia: la licencia es mixta (`evident-mixed-terms`) y debe revisarse el archivo LICENSE del repositorio antes de un uso comercial; los pesos de Panopticon tienen doble declaracion (MIT en el Hub y CC BY 4.0 en GitHub) y el autor indica que sigue ambas.
- Dependencia de codigo remoto: el uso requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.
- Longitud de contexto no documentada, lo que impide planificar conversaciones multi-turno largas o documentos extensos.
- Entrenado unicamente con captions de cambios (sin pares pregunta-respuesta), lo que puede limitar la generalizacion a tipos de pregunta no vistos en los conjuntos de datos de entrenamiento.
- Requiere transformers >=5.14, una version muy reciente, lo que puede complicar la integracion en entornos con versiones fijadas.
- No se documentan opciones de despliegue en motores de inferencia de alto rendimiento (vLLM, TGI), lo que limita el escalado en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrvBse/EVIDENT-8B
- Articulo: https://bmarv.github.io/EVIDENT-VeriCQA/
- Dataset de benchmark VeriCQA: https://huggingface.co/datasets/MrvBse/VeriCQA
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Codificador Panopticon: https://huggingface.co/lewaldm/panopticon
- Repositorio GitHub de Panopticon: https://github.com/Panopticon-FM/panopticon
- Dataset SECOND-CC: https://doi.org/10.5281/zenodo.16937571
- Dataset LEVIR-CC: https://huggingface.co/datasets/lcybuaa/LEVIR-CC
- Dataset WHU-CDC: https://huggingface.co/datasets/hygge10111/RS-CDC
- Dataset Dubai-CC: https://disi.unitn.it/~melgani/datasets.html
- Modelo all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
