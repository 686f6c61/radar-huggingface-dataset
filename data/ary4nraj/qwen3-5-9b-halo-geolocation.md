# ary4nraj/qwen3.5-9b-halo-geolocation

## Resumen

El modelo `ary4nraj/qwen3.5-9b-halo-geolocation` es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen3.5-9B para una tarea muy concreta: geolocalización de imágenes de escenas urbanas. Dada una fotografía, el adaptador devuelve un código de país y unas coordenadas aproximadas en grados decimales. Fue desarrollado por el usuario ary4nraj como participación en la competición White Circle Halo Competition, sobre un conjunto de 4.000 escenas de calle.

La relevancia del modelo es acotada y experimental: no es un modelo de propósito general, sino un ajuste fino supervisado que modifica únicamente las proyecciones del decodificador de lenguaje, manteniendo congelado el codificador visual. El entrenamiento consistió en 500 actualizaciones del optimizador en una sola época, con 29.097.984 parámetros entrenables distribuidos en 256 tensores.

Los resultados publicados por el autor muestran una mejora sustancial frente al modelo base en la tarea específica: la precisión estricta de país pasa del 27,3% al 48,8% en un conjunto de test de 600 escenas de 136 regiones no vistas, y el error mediano de distancia se reduce de 1.354 km a 580 km. Aun así, las propias cifras del autor reconocen que las coordenadas son estimaciones a escala de país y región, no localizaciones precisas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3.5-9B; se congela el codificador visual y se entrenan adaptadores de rango 16 en las proyecciones del decodificador de lenguaje |
| Parametros totales | 29.097.984 parametros entrenables en el adaptador (256 tensores); el modelo base Qwen3.5-9B tiene 9.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3.5-9B en revision c202236235762e1c871ad0ccb60c8ee5ba337b9a |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-9B, un transformer multimodal de tipo image-text-to-text. La receta de entrenamiento congela el codificador visual y entrena únicamente adaptadores LoRA de rango 16 aplicados a las proyecciones del decodificador de lenguaje. El adaptador contiene 29.097.984 parámetros entrenables repartidos en 256 tensores. El modelo base y el procesador están fijados a la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen.

El entrenamiento se realizó sobre el dataset `ary4nraj/halo-street-scenes`, que cubre 44 países de un shard de OpenStreetView-5M. Se completaron 500 actualizaciones del optimizador en una sola época de ajuste fino supervisado. Las regiones de desarrollo y test, los contribuyentes y las secuencias de captura están ausentes del conjunto de entrenamiento. El autor advierte que la cobertura de las fuentes y la posible exposición en el preentrenamiento del modelo base limitan lo que los resultados pueden demostrar. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Geolocalización de imágenes: dada una fotografía de escena urbana, devuelve un código de país y coordenadas aproximadas en grados decimales.
- Salida estructurada en JSON estricto: en el conjunto de desarrollo, las 300 respuestas del adaptador pasaron el parser JSON estricto.
- Clasificación de país a escala global: en el conjunto de desarrollo identificó 146 países, frente a 95 del modelo base sin modificar.
- Estimación de coordenadas a escala de país y región (no a escala de calle).
- Capacidades heredadas del modelo base Qwen3.5-9B (generación de texto, visión), aunque el adaptador está especializado en la tarea de geolocalización.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento extendido específicas de este adaptador.

## Casos de uso

- Verificación de metadatos de imágenes: comprobar si la geolocalización declarada en los EXIF de una fotografía es coherente con el contenido visual, usando el código de país devuelto como señal de validación.
- Enriquecimiento de archivos fotográficos: asignar país y coordenadas aproximadas a imágenes sin metadatos, aceptando el margen de error de cientos de kilómetros documentado por el autor.
- Investigación en geolocalización visual: servir como punto de partida o baseline para experimentos de geolocalización sobre escenas de calle, dado que el autor publica la receta y los resultados de test.
- Filtrado y triaje de contenido: clasificar lotes de imágenes por país estimado para dirigir revisiones manuales posteriores, aprovechando la salida JSON estricta que facilita el procesamiento automatizado.
- Docencia y experimentación con PEFT: el adaptador es un ejemplo compacto (29 millones de parámetros entrenables) de ajuste fino de un modelo multimodal con el codificador visual congelado, útil para estudiar recetas LoRA.
- Análisis de cobertura geográfica de datasets: estimar la distribución por país de un corpus de imágenes y detectar sesgos de cobertura antes de usarlo en entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor. Conjunto de desarrollo fijo de 300 imágenes (selección de checkpoint):

| Metrica | Qwen base | Piloto 512 imagenes | Este adaptador |
|---|---|---|---|
| Paises identificados | 95 | 122 | 146 |
| Error mediano de distancia | 1.240 km | no disponible | 626 km |
| Respuestas validas en JSON estricto | no disponible | no disponible | 300 de 300 |

Resultados en test congelado, 600 escenas de 136 regiones reservadas, media de tres semillas greedy emparejadas:

| Metrica | Qwen base | Este adaptador |
|---|---|---|
| Precision estricta de pais | 27,3% | 48,8% |
| Intervalo bootstrap 95% de la mejora | no aplica | +16,3 a +26,7 puntos |
| Error mediano de distancia (gran circulo) | 1.354 km | 580 km |
| Porcentaje dentro de 200 km | 13,5% | 20,2% |
| Salidas estrictamente invalidas por 600 escenas | 122 | 0 |

El autor indica que una respuesta malformada recibió la penalización de distancia antípoda en la evaluación. Estos datos describen los conjuntos de desarrollo y test empleados por el propio autor; no se han publicado comparaciones con otros modelos de geolocalización.

## Requisitos de hardware

- El adaptador en sí ocupa aproximadamente 0,1 GB, pero requiere cargar el modelo base Qwen3.5-9B completo para la inferencia.
- VRAM estimada para el modelo base en precisión completa (FP16/BF16): en torno a 18-20 GB solo para pesos, más memoria para activaciones y el codificador visual; se recomienda 24 GB o más.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) como mínimo para FP16.
- Con cuantización de 8 bits el modelo base podría caber en GPUs de 16 GB; con 4 bits, en GPUs de 12 GB, aunque no se han publicado mediciones específicas para este adaptador.
- Opciones de despliegue: la librería PEFT es la vía documentada; el adaptador puede combinarse con el modelo base y servirse con frameworks compatibles con transformers (vLLM, TGI), aunque no se documenta compatibilidad explícita ni formatos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de geolocalización visual en la documentación proporcionada. La comparación más directa disponible es contra el propio modelo base:

| Modelo | Parametros | Contexto | Precision de pais (test 600) | Error mediano | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-9B sin modificar | 9.000 M | no disponible | 27,3% | 1.354 km | Apache 2.0 |
| Este adaptador (Qwen3.5-9B + LoRA) | 9.000 M + 29,1 M entrenables | no disponible | 48,8% | 580 km | Apache 2.0 |

## Limitaciones y advertencias

- Las coordenadas son estimaciones a escala de país y región: el error mediano en test es de 580 km y solo el 20,2% de las respuestas cae dentro de 200 km.
- La precisión estricta de país en test es del 48,8%, por lo que aproximadamente la mitad de las predicciones de país son incorrectas.
- El autor reconoce que la cobertura de las fuentes del dataset y la posible exposición de las mismas regiones en el preentrenamiento del modelo base limitan lo que los resultados pueden demostrar.
- El adaptador se entrenó con solo 500 actualizaciones del optimizador en una época, lo que sugiere un ajuste limitado y posiblemente infraajustado.
- No se documentan sesgos específicos, pero la cobertura de 44 países de un único shard de OpenStreetView-5M implica un sesgo geográfico en la distribución de entrenamiento.
- Riesgo de alucinación: el modelo puede generar coordenadas y códigos de país plausibles pero incorrectos; el autor mitiga el problema de formato con JSON estricto, no el de contenido.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen3.5-9B y fijarse la revisión indicada.
- Es un adaptador experimental de competición con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni cuantizaciones probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ary4nraj/qwen3.5-9b-halo-geolocation
- Modelo base Qwen3.5-9B (revisión fijada): https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Dataset de entrenamiento: https://huggingface.co/datasets/ary4nraj/halo-street-scenes
- Repositorio de la competición (script de evaluación `competition/geolocation/evaluate.py`): no disponible como URL en la información proporcionada
