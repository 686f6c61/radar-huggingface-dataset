# commusim-hf/SIQA-Judger-Qwen3VL-4B-QToken

## Resumen

SIQA-Judger-Qwen3VL-4B-QToken es un modelo multimodal de evaluacion de calidad de imagenes cientificas (SIQA, Scientific Image Quality Assessment) desarrollado por commusim-hf. Se trata de un ajuste fino completo del modelo base Qwen/Qwen3-VL-4B-Instruct, al que se han anadido dos tokens de protocolo de dimension (etiquetas siqa_subj y siqa_obj) y cinco tokens de calidad (Q1 a Q5) para emitir puntuaciones discretas de 1 a 5 sobre figuras cientificas. El checkpoint ocupa 8,9 GB en el repositorio y cuenta con 4.437.155.328 parametros.

El modelo resuelve dos tareas concretas: la evaluacion bidimensional de calidad (dimension subjetiva de presentacion y dimension objetiva de rigor cientifico) mediante el modo SIQA-S, y el razonamiento visual de opcion multiple mediante el modo SIQA-U. Su relevancia actual radica en que ofrece un juez multimodal abierto, compacto y desplegable en una GPU de 24 GB en bfloat16, pensado para experimentos de reward modeling y filtrado de figuras en flujos cientificos, con licencia Apache 2.0 y carga directa mediante Transformers.

La arquitectura es la de Qwen3-VL en su variante de 4.000 millones de parametros, con soporte nativo de entrada imagen-texto y pipeline image-text-to-text. La longitud de contexto no se detalla en la informacion disponible, aunque el entrenamiento se realizo con longitud de secuencia 3072.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal qwen3_vl (image-text-to-text); ajuste fino completo de Qwen/Qwen3-VL-4B-Instruct |
| Parametros totales | 4.437.155.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencia de 3072 tokens) |
| Tipos de cuantizacion | no disponible (el autor indica inferencia en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, una arquitectura multimodal qwen3_vl que acepta imagenes y texto y genera texto. Sobre ese checkpoint se realizo un ajuste fino supervisado completo (full SFT, no LoRA) durante 3 epocas sobre el conjunto de entrenamiento conjunto de SIQA-S y SIQA-U. El protocolo, denominado q_insight, obliga al modelo a emitir la respuesta con el formato de bloque answer que contiene el token de dimension correspondiente seguido del token de calidad (por ejemplo, siqa_subj con Q3). Los dos tokens de dimension y los cinco tokens de calidad se anadieron al tokenizer y se inicializaron a partir de embeddings de palabras semanticas antes del SFT.

Los hiperparametros de entrenamiento indicados son: tasa de aprendizaje 1e-5, tamano de batch 16, precision bfloat16 y longitud de secuencia 3072. No se informa del numero de tokens de entrenamiento, de la composicion del dataset ni de si se aplicaron tecnicas de RLHF o DPO. El checkpoint publicado corresponde a la variante 08_joint_q_token_s_u_3epoch. Se menciona el identificador arxiv:2603.06700 en las etiquetas del Hub, pero no se proporciona el contenido del articulo.

## Capacidades

- Evaluacion de calidad de imagenes cientificas en dos dimensiones: subjetiva (nitidez, composicion, legibilidad) y objetiva (rigor cientifico y completitud comunicativa), con puntuaciones de 1 a 5.
- Salida estructurada con expectativa continua sobre las probabilidades de los cinco tokens de calidad, nivel entero argmax, token emitido y justificacion especifica de la imagen.
- Modo SIQA-U de preguntas de opcion multiple sobre la imagen (answer con question y choices).
- Modo de respuesta libre (si se omite choices) heredado del modelo base, no evaluado en los benchmarks publicados.
- Modo de razonamiento opcional mediante etiquetas think, con control del numero de tokens de razonamiento (max_reasoning_tokens).
- Capacidades generales de VLM heredadas de Qwen3-VL-4B-Instruct: comprension de imagen y generacion de texto.
- Compatibilidad con endpoints del Hub (etiqueta endpoints_compatible) y con generate y plantillas de chat de Transformers.

## Casos de uso

- Filtrado de figuras en pipelines editoriales: el modelo puntua cada figura cientifica en las dimensiones subjetiva y objetiva para descartar imagenes de baja calidad o incompletas antes de revision humana.
- Reward modeling en experimentos de entrenamiento: las puntuaciones continuas de dimension both sirven como senal de recompensa en bucles de generacion o seleccion de figuras.
- Evaluacion de opcion multiple sobre paneles: el modo SIQA-U permite responder preguntas sobre paneles concretos (grupo de tratamiento, condiciones, etc.) con salida determinista de letra.
- Control de calidad en repositorios de datos cientificos: clasificacion automatica de imagenes por calidad objetiva para priorizar la curacion del dataset.
- Sistemas de revision asistida: el modelo genera una justificacion textual junto con la puntuacion, util como borrador de informe para revisores.
- Benchmark interno reproducible: permite reproducir las metricas SIQA-S y SIQA-U del autor sobre nuevos conjuntos con el mismo protocolo.

## Benchmarks y rendimiento

Resultados internos publicados por el autor sobre los conjuntos de evaluacion SIQA-S y SIQA-U, sin modo thinking:

| Tarea | Muestras | Tasa valida | Metrica |
|---|---:|---:|---|
| SIQA-S (subjetiva + objetiva) | 4.200 | 100% | MAE 0,295; MSE 0,158; SRCC 0,928; PLCC 0,935; KRCC 0,789 |
| SIQA-U (opcion multiple) | 2.240 | 100% | Accuracy 52,99% |

El autor indica que no reclama resultados state-of-the-art y que el modelo es un juez compacto, no un VLM de proposito general. No se proporcionan comparaciones con modelos similares en los datos disponibles.

## Requisitos de hardware

- Inferencia en bfloat16 en una GPU de 24 GB es suficiente, segun el autor (el repositorio pesa 8,9 GB).
- Tambien puede ejecutarse en CPU, aunque sin cifras de latencia publicadas.
- GPU recomendadas: no disponibles de forma explicita; por tamano, encaja en tarjetas de 24 GB como RTX 4090 o A10G.
- Opciones de despliegue: Transformers (AutoModelForImageTextToText con trust_remote_code), accelerate con device_map="auto"; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno probado: transformers 4.57.1 (requisito >=4.57.1,<4.58), torch 2.11, accelerate, pillow y torchvision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIQA-Judger-Qwen3VL-4B-QToken | 4.437.155.328 | no disponible | Juez de calidad de imagen cientifica (SIQA-S, SIQA-U) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | no disponible en la informacion | no disponible | VLM generalista imagen-texto | no disponible en la informacion | Hugging Face |
| Alternativas especificas de SIQA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros jueces multimodales de calidad de imagen en la informacion proporcionada.

## Limitaciones y advertencias

- La dimension subjetiva mide calidad de presentacion, no correccion cientifica; la objetiva mide rigor y completitud, no estetica.
- El modelo puede equivocarse, especialmente en figuras ambiguas o dominios cientificos poco familiares; no debe usarse como unico revisor en decisiones de publicacion o clinicas.
- El modo de respuesta libre de SIQA-U no esta evaluado en benchmarks; para reproducibilidad se recomienda el modo de opcion multiple.
- La precision en opcion multiple es del 52,99%, cercana a una eleccion aleatoria de cuatro opciones (25%), lo que limita su uso como clasificador fiable.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y avisos de licencia; no se detallan restricciones adicionales.
- Requiere trust_remote_code=True para exponer los metodos score y answer; conviene revisar el codigo antes de ejecutarlo en produccion.
- Sin descargas ni likes registrados en el momento de la consulta (0 y 0), lo que limita la evidencia externa de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/commusim-hf/SIQA-Judger-Qwen3VL-4B-QToken
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Referencia arXiv indicada en las etiquetas: arxiv:2603.06700 (sin contenido disponible en la informacion proporcionada)
