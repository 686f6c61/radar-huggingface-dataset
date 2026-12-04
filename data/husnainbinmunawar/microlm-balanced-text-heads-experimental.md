# husnainbinmunawar/microlm-balanced-text-heads-experimental

## Resumen

MicroLM balanced text semantic heads es un conjunto de tres clasificadores de texto basados en TF-IDF y regresión logística, entrenados con scikit-learn. Lo desarrolla el usuario husnainbinmunawar como parte del ecosistema experimental MicroLM, un proyecto de investigación sobre modelos compactos. No es un modelo generativo: clasifica metadatos dispersos de origen (`category` y `subcategory`) y una etiqueta derivada de la forma de respuesta a partir del texto de un prompt.

El artefacto se publica como diagnóstico de cabezas semánticas (semantic heads) y sirve para validar si un pipeline de clasificación ligero puede aproximar el comportamiento de etiquetado del modelo neural MicroLM sin coste de inferencia neuronal. Los tres clasificadores se entrenaron exclusivamente con registros de instrucciones estructuradas del conjunto de entrenamiento (train-only), sin fuga de datos de validación.

Su relevancia es acotada pero concreta: demuestra que cabezas lineales sobre representaciones TF-IDF pueden mejorar la exactitud de etiquetado de metadatos respecto a una línea base neural en variantes de formato de prompt no vistas. El repositorio ocupa 0.0 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF + regresion logistica (scikit-learn), tres clasificadores independientes |
| Parametros totales | no disponible (modelos lineales; numero de coeficientes no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion de texto disperso, sin ventana definida) |
| Tipos de cuantizacion | no disponible (formato joblib, no requiere cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

Cada una de las tres cabezas es un pipeline clasico de procesamiento de lenguaje natural: vectorizacion TF-IDF sobre el texto del prompt seguida de regresion logistica. Se entrenaron unicamente con los registros de instrucciones estructuradas que utiliza MicroLM, y predicen tres objetivos: `category`, `subcategory` y una etiqueta derivada de la forma de respuesta (response shape). No hay red neuronal, atencion ni fases de RLHF o DPO.

El protocolo de evaluacion descrito en la model card incluye cinco variantes deterministas de formato de prompt no vistas durante el entrenamiento, y el autor reporta que no hay regresion frente a la linea base neural liberada. La validacion exacta se realizo con 14 filas para category y subcategory, y 66 filas para response shape. Los ficheros `evaluation.json` y `verification.json` del repositorio contienen el protocolo completo, las lineas base y las limitaciones. La recarga independiente del artefacto se marco como PASS.

## Capacidades

- Clasificacion de texto en tres tareas: categoria, subcategoria y forma de respuesta derivada del prompt.
- Etiquetado de metadatos dispersos de origen a partir del texto de instrucciones.
- Generalizacion a variantes de formato de prompt no vistas (cinco variantes deterministas evaluadas).
- Inferencia ligera sobre CPU mediante scikit-learn y joblib, sin GPU.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Enrutado de prompts por categoria: dado un prompt de entrada, el clasificador de category asigna una etiqueta que permite dirigirlo al submodelo o pipeline adecuado, con coste de inferencia minimo en CPU.
- Etiquetado automatico de datasets de instrucciones: usar las tres cabezas para anotar registros nuevos con category, subcategory y forma de respuesta antes de un entrenamiento posterior, reduciendo el trabajo manual de anotacion.
- Diagnostico de cabezas semanticas: emplear el artefacto como referencia para comprobar si una cabeza neural concreta aporta mejora real sobre una solucion lineal TF-IDF, tal como plantea el autor en su protocolo de evaluacion.
- Filtrado y deduplicacion de registros: la etiqueta de subcategoria permite agrupar instrucciones con estructura similar y detectar duplicados o solapamientos en un corpus de entrenamiento.
- Validacion de pipelines de formato de prompt: las cinco variantes deterministas evaluadas sirven para comprobar que un sistema de preprocesado no degrada la clasificacion al cambiar el formato de entrada.
- Clasificacion en entornos con recursos limitados: al ser modelos lineales sobre joblib, pueden desplegarse en servicios sin GPU, contenedores pequenos o funciones serverless con latencia de milisegundos.
- Baseline de comparacion en investigación: usar los resultados exactos de validacion reportados como linea base reproducible para experimentos con clasificadores mas complejos.

## Benchmarks y rendimiento

Los unicos datos publicados son las exactitudes de validacion exacta reportadas por el autor, comparando la cabeza lineal con la linea base neural en las mismas condiciones:

| Tarea | Linea base neural | Cabeza TF-IDF/logistica | Filas de validacion |
|---|---|---|---|
| Category | 0.4286 | 0.5714 | 14 |
| Subcategory | 0.2143 | 0.6429 | 14 |
| Response shape | 0.6970 | 0.7273 | 66 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; los modelos lineales se ejecutan en CPU y memoria RAM del orden de megabytes.
- GPU recomendadas: ninguna; no requiere acelerador.
- Cabe en cualquier GPU consumer, pero no la necesita; tambien funciona en CPU de un solo nucleo.
- Opciones de despliegue: carga directa con scikit-learn y joblib en Python; integrable en servicios FastAPI, Flask o funciones serverless; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles de forma oficial; por la naturaleza del modelo (TF-IDF y regresion logistica) se espera latencia de milisegundos por muestra en CPU, sin datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MicroLM balanced text semantic heads | TF-IDF + regresion logistica (3 cabezas) | no disponible | no aplica | Exactitud 0.5714 / 0.6429 / 0.7273 en validacion propia | Apache 2.0 | Hugging Face |
| Modelo neural MicroLM (linea base citada) | Red neuronal (detalles no disponibles) | no disponible | no disponible | Exactitud 0.4286 / 0.2143 / 0.6970 en la misma validacion | no disponible | Hugging Face (referenciado por el autor) |
| Clasificador TF-IDF + regresion logistica generico de scikit-learn | Pipeline lineal | no disponible | no aplica | Depende del corpus de entrenamiento | BSD-3-Clause (scikit-learn) | Ampliamente disponible |

La comparativa con alternativas de la misma categoria (clasificadores lineales de texto) es limitada porque el autor no publica comparaciones con otros modelos externos. No disponible para modelos de mayor tamano o de proposito general, dado que la tarea es distinta.

## Limitaciones y advertencias

- No es un modelo generativo ni un sustituto del modelo neural MicroLM; el propio autor lo describe como diagnostico experimental.
- Las exactitudes de validacion se calculan sobre conjuntos muy pequenos: 14 filas para category y subcategory, y 66 para response shape, por lo que la varianza estadistica es alta.
- Posible sobreajuste al formato de los registros de instrucciones de MicroLM; el rendimiento fuera de esa distribucion no esta caracterizado.
- Sesgos conocidos: no documentados en la model card; al entrenarse con un corpus concreto, puede heredar los sesgos de etiquetado de ese corpus.
- Riesgo de alucinacion: no aplica en sentido generativo, pero puede producir etiquetas incorrectas con alta confianza en entradas fuera de distribucion.
- Limitaciones de idioma: los idiomas soportados no estan declarados; el rendimiento multilingue es desconocido.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; el autor no impone restricciones adicionales conocidas.
- Para produccion: no usar como unico sistema de clasificacion sin una validacion propia sobre el dominio objetivo; conviene monitorizar la deriva de formato de los prompts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/microlm-balanced-text-heads-experimental
- Repositorio de scikit-learn: https://github.com/scikit-learn/scikit-learn
- Documentacion de joblib: https://joblib.readthedocs.io/
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
