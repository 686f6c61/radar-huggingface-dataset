# Luxel/inkling-2-mini-selected-subject

## Resumen

`Luxel/inkling-2-mini-selected-subject` no es un modelo de lenguaje, sino un conjunto de coeficientes para un lector de activaciones (activation reader) entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo publica el usuario Luxel dentro del contexto del Looped Lens Challenge, una competición de interpretabilidad mecanicista sobre modelos vision-language. El artefacto estima la activación que Inkling 2 Mini produciría si se le pidiera nombrar el sujeto seleccionado de una imagen, a partir únicamente de las activaciones de una única posición en una única visita a una capa.

El paquete contiene tres puntuaciones ridge (gate) que deciden si una petición se refiere a material visual, si usa una instrucción indirecta y si pide un juicio sobre una imagen concreta, además de cinco matrices residuales de 2.304 x 2.304 en float16 para las visitas 43 a 47. El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT. Su relevancia es metodológica: muestra cómo sondear representaciones internas de un VLM sin acceso al prompt, la imagen ni las opciones de respuesta, un enfoque útil para investigación en interpretabilidad y para auditar qué información codifica el modelo en capas intermedias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector de activaciones lineal (ridge) sobre estados ocultos de Inkling 2 Mini; no es un modelo generativo |
| Parametros totales | No disponible (el repositorio almacena cinco matrices de 2.304 x 2.304 en float16, vectores media y sesgo en float32 y parametros de gate) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se almacenan en float16 y float32; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | No disponible (la model card indica que los ejemplos de texto usan sustantivos en ingles extraidos de WordNet 3.0) |
| Licencia | MIT (los datos originales de COCO 2017 y WordNet mantienen sus licencias propias) |
| Formato de pesos | Ficheros de pesos PyTorch (float16 y float32) con `gate.weight` y `gate.bias`; no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El artefacto implementa un lector de activaciones compuesto por tres puntuaciones ridge que operan sobre los bloques normalizados por RMS guardados en las visitas 36 y 42. Dos de esas puntuaciones estiman si la petición alude a material visual y si emplea una instrucción indirecta; ambas deben superar 0,20. El entrenamiento de este gate utilizó 192 pares de fotografías y 128 pares de sustantivos impresos. Una tercera puntuación, entrenada con otros 128 pares de fotos que incluyen nombrado directo, dos juicios explícitos y una petición de selección implícita, estima si la petición solicita un juicio sobre una imagen concreta y debe superar 0,50. En total, 1.792 ejemplos etiquetados por tipo de instrucción.

Para cada visita de la 43 a la 47, el fichero contiene una matriz residual independiente de 2.304 x 2.304 en float16, más vectores media y sesgo en float32. La transformación aplicada es `x + (x − mean) @ weight + bias` en float32, donde `x` es el estado entrante normalizado por RMS en esa visita. El vector resultante se proyecta con la normalización final y la cabeza de modelado de lenguaje del modelo original. Las cinco matrices se ajustaron con 4.096 ejemplos públicos de activaciones emparejadas cada una, generados a partir de 384 pares distintos de imágenes (dos órdenes de imagen, ambas selecciones y tres peticiones de propiedad por par), con un skip connection unitario, la mitad de la media objetivo como offset fijo y un coeficiente ridge de 0,05 veces la media diagonal de la matriz de Gram de muestras. El objetivo era el estado normalizado medio en la visita 45 en dos peticiones de nombrado emparejadas con el orden invertido. El fichero de pesos no contiene vocabulario de etiquetas ni estímulos individuales; su SHA-256 es `d31d8758f88b0db6acffcd38c75d8662d234d38f9e0c5893e822899ee937688f`.

## Capacidades

- Estimación de la activación asociada al nombrado del sujeto seleccionado de una imagen a partir de una única posición y una única visita a una capa.
- Tres puntuaciones de gate para filtrar peticiones: referencia a material visual, instrucción indirecta y solicitud de juicio sobre una imagen concreta.
- Combinación de las estimaciones principales de una proyección de vocabulario completo con la proyección de referencia del mismo estado, colocando hasta cuatro grafías distintas en primer lugar dentro de tres logits de la mejor proyección elegible.
- No requiere prompt, opciones de puntuación, compañero, lectura previa ni adaptación en tiempo de inferencia.
- Capacidad de operar sobre estados ocultos normalizados por RMS de las visitas 43 a 47 del modelo base.
- No es un modelo generativo: no genera texto, no ejecuta tool calling, no soporta agentes ni razonamiento multi-paso, y no procesa audio ni visión de forma autónoma.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el lector permite comprobar si la representación interna de Inkling 2 Mini en las visitas 43 a 47 contiene información suficiente para identificar el sujeto seleccionado de una imagen, sin acceso al prompt ni a las opciones de respuesta. Es adecuado porque opera directamente sobre estados ocultos normalizados y no depende de la salida textual del modelo.
- Auditoría de sesgos y representaciones en VLMs: al proyectar estados ocultos sobre el vocabulario del modelo, se pueden detectar qué conceptos aparecen codificados en capas intermedias ante estímulos visuales controlados, útil para estudiar si el modelo asocia categorías concretas a determinados sujetos.
- Evaluación de mecanismos de selección visual: las puntuaciones de gate permiten separar peticiones que aluden a material visual, instrucciones indirectas y solicitudes de juicio, lo que facilita analizar en qué condiciones el modelo activa representaciones del sujeto seleccionado.
- Reproducción de experimentos del Looped Lens Challenge: el paquete incluye los coeficientes y los hiperparámetros de entrenamiento documentados (tamaño de los conjuntos, offset, coeficiente ridge y SHA-256), lo que permite reproducir o comparar el lector frente a otras entradas de la competición.
- Análisis de robustez ante variaciones de redacción y orden de imagen: la model card señala que la puntuación puede cambiar con la formulación, el orden de las imágenes y la posición leída, por lo que el lector sirve para cuantificar esa sensibilidad en experimentos controlados con pares de fotos.
- Estudio de la relación entre proyección lineal y uso interno real: el artefacto permite contrastar si un mapa lineal que predice un nombre se corresponde con el uso efectivo de ese nombre por parte del modelo, una cuestión abierta que la propia model card advierte que no queda establecida.
- Docencia y formación en interpretabilidad: al ser un conjunto de coeficientes pequeño (0,1 GB) y con licencia MIT, se puede usar como ejemplo práctico de sondeo de activaciones en un VLM con datos públicos de COCO 2017 y WordNet 3.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta umbrales de las puntuaciones de gate (0,20 para las dos primeras y 0,50 para la tercera) y el tamaño de los conjuntos de entrenamiento, sin métricas de precisión, exactitud ni comparaciones cuantitativas frente a otros lectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa, ya que el artefacto no es un modelo generativo. El repositorio ocupa 0,1 GB, por lo que los coeficientes caben holgadamente en cualquier GPU; el coste real depende de ejecutar el modelo base Inkling 2 Mini para extraer las activaciones de las visitas 36, 42 y 43 a 47.
- GPU recomendadas: no disponible para el lector en sí; para el modelo base no se especifican requisitos en la información proporcionada.
- Cabe en GPU consumer: sí en lo que respecta a los coeficientes del lector (0,1 GB); no se dispone de datos sobre el modelo base.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El artefacto se distribuye como ficheros de pesos PyTorch y está pensado para cargarse en un entorno de investigación con acceso a las activaciones del modelo base.
- Latencia y throughput estimados: no disponible. La transformación por visita consiste en una operación matricial de 2.304 x 2.304 en float32, cuyo coste es despreciable frente a la inferencia del modelo base, pero no se publican mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros lectores de activaciones ni entradas comparables del Looped Lens Challenge, por lo que no es posible establecer una comparativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Las categorías se repiten entre fotografías: el lector puede mostrar un sustantivo relacionado en lugar del objeto seleccionado.
- Puede desplazar una respuesta correcta cuando la propia petición exige tomar una decisión.
- La puntuación puede variar según la redacción de la petición, el orden de las imágenes y la posición que se lee.
- Un mapa lineal que predice un nombre no demuestra que el modelo haya usado internamente ese nombre; la model card lo señala explícitamente.
- El entrenamiento no utilizó preguntas privadas de la competición, pero tampoco se garantiza la generalización fuera de las distribuciones de COCO 2017 y WordNet 3.0.
- El repositorio no puede ejecutarse como modelo de lenguaje: no incluye vocabulario de etiquetas ni estímulos individuales, y requiere el modelo base para funcionar.
- Restricciones de licencia: el código y los coeficientes del lector están bajo MIT, pero las fotografías de COCO 2017 siguen bajo CC BY 2.0 y los sustantivos de WordNet 3.0 mantienen su licencia original; no se incluyen imágenes en el repositorio y no se implica respaldo alguno de los autores de los datos.
- Para producción: el artefacto es de investigación y no está pensado para despliegue en sistemas de atención al cliente, generación de código ni pipelines de agentes; su uso previsto es el análisis de representaciones internas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Luxel/inkling-2-mini-selected-subject
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- COCO 2017 (dataset): https://cocodataset.org/#download
- Licencia CC BY 2.0: https://creativecommons.org/licenses/by/2.0/
- WordNet 3.0: https://wordnet.princeton.edu/
- Fichero de fuentes de imágenes citado en la model card: SOURCES.csv (en el repositorio)
- Licencia de WordNet citada en la model card: WordNet-LICENSE.txt (en el repositorio)
