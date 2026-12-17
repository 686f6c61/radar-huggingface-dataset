# InternRobotics/RoboAtom

## Resumen

RoboAtom es un conjunto de modelos de anotacion de video para robotica desarrollado por InternRobotics. La familia RoboAtom-Anno, en variantes de 9B y 27B parametros, predice acciones atomicas a partir de videos de robots y una instruccion de tarea: cada segmento de salida incluye una etiqueta de skill, una descripcion de la accion y los limites de fotograma (inicio y fin) en los que ocurre. El modelo resuelve el problema de la segmentacion temporal de acciones y la generacion de supervision a gran escala para aprendizaje robotico, un cuello de botella habitual en pipelines de imitation learning y analisis de trayectorias.

Ambas variantes son ajustes finos de modelos de la familia Qwen: la de 9B parte de Qwen3.5-9B y la de 27B de Qwen3.8-27B, lo que aporta una base multimodal de video-texto con capacidad de razonamiento sobre secuencias. El repositorio se distribuye en BF16 con safetensors, tokenizers y procesadores de video, bajo licencia Apache 2.0, y se publica junto a un benchmark propio (RoboAtom-Bench) y un cliente de inferencia con servidor HTTP local.

Su relevancia actual radica en que automatiza el etiquetado temporal de videos de robot con granularidad de accion atomica, reduciendo el coste de anotacion manual necesario para entrenar politicas y evaluar sistemas roboticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal video-texto (fine-tune de Qwen3.5-9B y Qwen3.8-27B) |
| Parametros totales | 9B (RoboAtom-Anno-9B) y 27B (RoboAtom-Anno-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (hasta 448 fotogramas de video muestreados a 2 FPS; hasta 4.096 tokens nuevos de generacion) |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

RoboAtom-Anno se construye mediante ajuste fino sobre modelos Qwen multimodales de video-texto (Qwen3.5-9B y Qwen3.8-27B). El pipeline es de tipo video-text-to-text: el modelo recibe fotogramas de video sincronizados de varias camaras junto con una instruccion de tarea y genera una secuencia ordenada de segmentos de accion atomica, cada uno con etiqueta de skill, descripcion textual y limites de fotograma en indices del video original (base cero, ambos extremos incluidos). El muestreo por defecto es uniforme a 2 FPS con un maximo de 448 fotogramas.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona un dataset asociado (InternRobotics/RoboAtom) y un benchmark (RoboAtom-Bench) que acompanan a los pesos, pero no se detalla su contenido ni el proceso de anotacion. La generacion en inferencia es determinista con un limite de 4.096 tokens nuevos.

## Capacidades

- Segmentacion temporal de acciones atomicas en videos de robot, con limites de fotograma inclusivos.
- Generacion de etiquetas de skill y descripciones textuales de cada accion.
- Procesamiento de video multi-camara sincronizado (composicion de camaras gestionada por la implementacion de inferencia).
- Comprension de instrucciones de tarea en lenguaje natural combinadas con video.
- Salida estructurada en segmentos ordenados, apta para evaluacion automatica frente a ground truth.
- Generacion determinista con limite de tokens configurable.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general fuera del ambito robotico ni soporte multilingue explicito.

## Casos de uso

- Anotacion automatica de datasets roboticos: el modelo genera etiquetas de skill y descripciones por segmento a partir de videos de teleoperacion, reduciendo el coste de etiquetado manual previo al entrenamiento de politicas.
- Evaluacion de politicas y trayectorias: comparando los segmentos predichos con ground truth en RoboAtom-Bench se puede medir la calidad de ejecucion de una tarea y detectar desviaciones en la secuencia de acciones.
- Generacion de supervision para imitation learning: los segmentos con limites de fotograma permiten alinear acciones con fotogramas concretos para construir pares observacion-accion.
- Analisis post-mortem de fallos en robots: el modelo identifica en que segmento y fotograma se desvia la ejecucion respecto a la instruccion, facilitando el diagnostico.
- Indexacion y busqueda semantica de videos de robot: las descripciones textuales por segmento permiten construir indices consultables sobre grandes archivos de grabaciones.
- Control de calidad en fabricacion y logistica: deteccion de acciones incompletas o fuera de orden en lineas robotizadas mediante segmentacion temporal sobre video multi-camara.
- Investigacion en segmentacion temporal de acciones: uso como baseline o componente de pipelines de analisis de video robotico con el benchmark incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia RoboAtom-Bench y un comando de evaluacion (`roboatom evaluate`), pero no incluye cifras de rendimiento en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; en BF16, un modelo de 9B requiere del orden de 18-20 GB solo para pesos, y uno de 27B del orden de 54-56 GB, a lo que se suma la memoria de los fotogramas de video procesados (hasta 448 fotogramas).
- GPU recomendadas: no especificadas por el autor; por tamano, la variante 9B es apta para GPU de 24 GB o superiores (RTX 4090, A6000) y la de 27B requiere GPU de 80 GB (A100, H100) o multi-GPU.
- Cabe en GPU consumer: la variante 9B en BF16 es ajustada para 24 GB; no se documentan cuantizaciones que reduzcan el requisito.
- Opciones de despliegue: servidor HTTP propio (`roboatom serve`) y cliente (`roboatom infer`); libreria transformers 5.8.0 con Python 3.11+ y PyTorch con CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de RoboAtom ni de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa. Como referencia estructural, la familia se apoya en los modelos base Qwen3.5-9B y Qwen3.8-27B, pero no se han publicado cifras que permitan comparar parametros, contexto, rendimiento o licencia frente a alternativas de segmentacion temporal de acciones.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboAtom-Anno-9B | 9B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| RoboAtom-Anno-27B | 27B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar ajustado sobre videos de robot, el dominio de aplicacion es acotado y puede degradarse fuera de escenarios roboticos.
- Riesgo de alucinacion: no se han publicado analisis; en tareas de segmentacion temporal, el modelo podria generar limites de fotograma o descripciones inconsistentes con el video.
- Limitaciones de contexto: el muestreo por defecto es de 2 FPS con un maximo de 448 fotogramas, lo que limita la duracion maxima de video analizable y la resolucion temporal de acciones muy breves.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones de los modelos base Qwen subyacentes.
- Caveats para produccion: requiere Python 3.11+, transformers 5.8.0 y CUDA; la inferencia es determinista y con limite de 4.096 tokens nuevos, lo que puede truncar videos con muchas acciones; el cliente de inferencia no sobrescribe archivos de prediccion existentes; no se documentan cuantizaciones ni soporte multilingue; el repositorio ocupa 73,6 GB y las descargas se hacen por subcarpetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InternRobotics/RoboAtom
- Pagina del proyecto: https://internrobotics.github.io/RoboAtom/
- Repositorio de codigo: https://github.com/InternRobotics/RoboAtom
- Paper: https://arxiv.org/abs/2610.40207
- Dataset: https://huggingface.co/datasets/InternRobotics/RoboAtom
- Pesos RoboAtom-Anno-9B: https://huggingface.co/InternRobotics/RoboAtom/tree/main/RoboAtom-Anno-9B
- Pesos RoboAtom-Anno-27B: https://huggingface.co/InternRobotics/RoboAtom/tree/main/RoboAtom-Anno-27B
