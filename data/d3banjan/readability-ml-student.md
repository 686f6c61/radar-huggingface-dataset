# d3banjan/readability-ml-student

## Resumen

readability-ml-student es un clasificador binario basado en LightGBM que decide, bloque a bloque, si un fragmento de una pagina web renderizada debe conservarse o descartarse durante la extraccion de contenido principal. Lo desarrolla el usuario d3banjan y forma parte del motor de la extension de Chrome "Reader (readability-ml)", donde se ejecuta directamente en el navegador. No es un modelo de lenguaje: es un modelo de machine learning tabular entrenado sobre caracteristicas estructurales y textuales extraidas del DOM renderizado en Chromium.

El enfoque es puramente extractivo: cada caracter de la salida proviene de la pagina original, sin generacion ni reescritura. El modelo recibe bloques etiquetados por pliegue (fold-tag blocks) de una pagina renderizada con viewport de 1280 px y combina senales como el display computado, las cajas de layout, la ruta de etiquetas, pistas de class/id/role, estadisticas de texto y caracteristicas de los bloques vecinos. La salida es una probabilidad sigmoide con umbral fijo de 0,5.

Es relevante porque aborda un problema clasico del scraping y la lectura web (la eliminacion de boilerplate: menus, banners, sidebars, footers) con un modelo ligero de 400 arboles y 256 caracteristicas que cabe en el navegador, sin depender de un LLM en inferencia. El checkpoint publicado es intermedio y el autor anuncia su reemplazo por uno entrenado solo con datos de licencia abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles (LightGBM), clasificador binario |
| Parametros totales | 400 arboles, 256 caracteristicas de entrada (no aplica recuento de parametros neuronales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular por bloques, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las caracteristicas son estructurales y estadisticas de texto; el idioma no se declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.txt` de LightGBM (student.txt) |

## Arquitectura y entrenamiento

El modelo es un ensemble de 400 arboles de decision potenciados por gradiente (LightGBM) con 256 caracteristicas por bloque y salida sigmoide, aplicada con umbral 0,5. No hay capa neuronal ni atencion: cada bloque de la pagina se representa mediante un vector de caracteristicas calculado en `extension/src/features.js`, que incluye display computado, geometria de cajas, ruta de etiquetas del DOM, pistas de class/id/role, estadisticas del texto del bloque y propiedades de los bloques vecinos. La inferencia se ejecuta en el navegador sobre paginas renderizadas en Chromium con viewport de 1280 px.

El entrenamiento uso aproximadamente 565 paginas (unas 140.000 bloques, 414 hosts) con etiquetas gold generadas por un LLM, combinando paginas de licencia abierta y paginas de una lista de lectura privada. La evaluacion se hizo con validacion cruzada de 5 pliegues agrupada por host (out-of-fold), obteniendo un F1 ponderado por palabras de 0,981 (precision 0,973, recall 0,992) en el conjunto privado y de 0,990 en el conjunto de licencia abierta. El modelo no almacena texto de las paginas. Es un checkpoint intermedio que sera sustituido por un modelo entrenado exclusivamente con datos de licencia abierta.

## Capacidades

- Clasificacion keep/drop por bloque de una pagina web renderizada, con salida probabilistica y umbral 0,5.
- Extraccion extractiva de contenido principal: la salida se compone solo de texto presente en la pagina, sin generacion.
- Eliminacion de boilerplate: menus de navegacion, cabeceras, barras laterales, footers y elementos promocionales.
- Uso de senales de layout (display computado, geometria de cajas) ademas del texto, lo que permite distinguir contenido de estructura.
- Uso de contexto local: caracteristicas de bloques vecinos para mejorar la coherencia de la decision.
- Ejecucion en el navegador dentro de la extension de Chrome, sin llamadas a servidor.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multimodales ni modo thinking.

## Casos de uso

- Modo lectura en navegador: la extension "Reader (readability-ml)" clasifica cada bloque de la pagina renderizada y conserva solo el contenido principal, ofreciendo una vista limpia sin anuncios ni menus. Es el caso de uso nativo del modelo.
- Extraccion de articulos para pipelines de datos: integrado en un scraper con Chromium headless, el modelo filtra el boilerplate antes de almacenar el texto, reduciendo ruido en corpus de entrenamiento o en indices de busqueda.
- Archivado y conservacion web: al ser extractivo y no generar texto, preserva literalmente el contenido original, lo que lo hace adecuado para archivos que exigen fidelidad al documento fuente.
- Preprocesado para RAG: limpiar paginas antes de trocearlas y vectorizarlas reduce tokens y mejora la precision de la recuperacion al eliminar fragmentos irrelevantes.
- Investigacion sobre extraccion de contenido: con 256 caracteristicas documentadas y codigo de extraccion publico en `extension/src/features.js`, sirve como linea base reproducible para comparar heuristicas y modelos neuronales de reader mode.
- Procesamiento en el cliente con privacidad: al ejecutarse en el navegador sin enviar la pagina a un servidor, encaja en escenarios donde el contenido no puede salir del dispositivo del usuario.
- Analisis de calidad de paginas: la probabilidad por bloque permite medir cuanto boilerplate tiene un sitio y monitorizar cambios de plantilla a lo largo del tiempo.

## Benchmarks y rendimiento

| Metrica | Conjunto privado | Conjunto de licencia abierta |
|---|---|---|
| F1 ponderado por palabras (out-of-fold, 5 pliegues agrupados por host) | 0,981 | 0,990 |
| Precision | 0,973 | no disponible |
| Recall | 0,992 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un fichero de texto de LightGBM que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por GPU.
- Cabe en cualquier equipo consumer: el propio autor lo ejecuta dentro de una extension de Chrome, por lo que el coste es el de calcular 256 caracteristicas por bloque y evaluar 400 arboles.
- Opciones de despliegue: LightGBM nativo (carga de `model.txt`), ejecucion en JavaScript en el navegador mediante la extension, o cualquier runtime compatible con el formato de modelo de LightGBM en servidor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del numero de bloques de la pagina y del coste de extraccion de caracteristicas en el navegador.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| readability-ml-student | LightGBM, 400 arboles, 256 caracteristicas | Clasificacion keep/drop por bloque sobre DOM renderizado | Apache 2.0 | Hugging Face |
| Readability.js (Mozilla) | Heuristicas en JavaScript | Puntuacion de nodos por reglas y densidad de texto | Apache 2.0 | Repositorio de Mozilla |
| Trafilatura | Heuristicas y modelos en Python | Extraccion de contenido principal con reglas y clasificadores | Apache 2.0 | PyPI y repositorio |
| Modelos neuronales de extraccion de contenido | Transformers | Clasificacion de secuencias o tokens | variable | no disponible |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada; la comparacion se limita a enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- Debilidad conocida declarada por el autor: los hilos de comentarios se leen como prosa y a menudo se conservan, lo que puede incluir contenido no deseado en la extraccion.
- Es un checkpoint intermedio; el autor anuncia su reemplazo por un modelo entrenado solo con datos de licencia abierta, por lo que su comportamiento puede cambiar.
- El entrenamiento incluye paginas de una lista de lectura privada ademas de paginas de licencia abierta, lo que limita la reproducibilidad completa del conjunto de datos.
- Las etiquetas gold fueron generadas por un LLM, por lo que el modelo hereda los sesgos y errores de ese etiquetador.
- Entrenado con unas 565 paginas y 414 hosts: la cobertura de dominios y plantillas es limitada y puede generalizar peor en sitios con estructuras atipicas.
- Depende del renderizado en Chromium con viewport de 1280 px y de las caracteristicas calculadas por `extension/src/features.js`; cambios en el DOM o en el motor de render pueden alterar los resultados.
- Los idiomas soportados no se declaran; las caracteristicas textuales pueden comportarse de forma distinta en idiomas no representados en el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones de las paginas procesadas.
- No es un modelo generativo: no resume, no reescribe y no responde preguntas; solo decide que bloques conservar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d3banjan/readability-ml-student
- Codigo de extraccion de caracteristicas citado en la model card: `extension/src/features.js` (ruta dentro del repositorio de la extension, sin URL publica en la informacion disponible)
- Extension de Chrome "Reader (readability-ml)": no disponible en la informacion proporcionada
