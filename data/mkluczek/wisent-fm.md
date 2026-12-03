# mkluczek/Wisent-FM

## Resumen

Wisent-FM (conocido en polaco como "Żubruś") es un modelo en desarrollo publicado por el usuario mkluczek en Hugging Face, orientado a teledetección sobre imágenes multiespectrales del satélite Sentinel-2. El repositorio se presenta explícitamente como un placeholder o "work in progress": en el momento de la consulta no se han publicado pesos, documentación técnica ni ejemplos de uso, y el número de descargas es cero.

El modelo se describe como de enfoque "pixel-based", es decir, operaría a nivel de píxel sobre las bandas multiespectrales de Sentinel-2, y está especializado geográficamente en el territorio de Polonia. No se especifica si se trata de un transformer, una CNN, un modelo de segmentación o un encoder auto-supervisado, ni se detalla el volumen de parámetros, la longitud de contexto o el conjunto de datos de entrenamiento.

Su relevancia actual es limitada por la ausencia de artefactos publicados, pero resulta interesante como indicio del creciente interés en modelos fundacionales de observación de la Tierra (Earth observation foundation models) regionalizados y de licencia permisiva (Apache 2.0). Cualquier evaluación práctica deberá posponerse hasta que el autor libere los pesos y la documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor solo indica enfoque "pixel-based") |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de teledetección, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos aún no publicados) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Lo único que se indica es que se trata de un modelo "pixel-based" aplicado a imágenes Sentinel-2 multiespectrales sobre Polonia, lo que sugiere un procesamiento por píxel de las bandas espectrales en lugar de un enfoque de parches o de imagen completa, pero no se confirma ni el tipo de red (transformer, CNN, MLP por píxel, etc.) ni el mecanismo de atención o convolución empleado.

Tampoco se detallan los datos de entrenamiento: no se especifica el número de tokens o píxeles procesados, la composición del dataset, el rango temporal de las imágenes Sentinel-2 utilizadas, si hubo preentrenamiento auto-supervisado (por ejemplo, enmascaramiento y reconstrucción), ni si se aplicaron técnicas de ajuste fino supervisado o preferencias. No hay información sobre innovaciones técnicas como atención lineal, decodificación especulativa o destilación.

## Capacidades

- Procesamiento de imágenes multiespectrales Sentinel-2: el modelo está diseñado para operar sobre las bandas de este satélite, aunque no se detalla qué bandas concretas utiliza.
- Enfoque a nivel de píxel: se espera que produzca una salida por píxel (posiblemente clasificación, regresión o representaciones embebidas), pero no se especifica la tarea exacta.
- Especialización geográfica en Polonia: el modelo está acotado a la cobertura territorial polaca, lo que limita su generalización a otras regiones.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se indica soporte de modo "thinking" ni etiquetas think.

## Casos de uso

- Clasificación de cobertura del suelo en Polonia: si el modelo produce una etiqueta por píxel, podría aplicarse a la cartografía de cultivos, bosques, zonas urbanas y masas de agua a partir de escenas Sentinel-2, aunque la falta de pesos publicados impide confirmar la tarea exacta.
- Monitorización agrícola regional: un modelo por píxel especializado en Polonia podría emplearse para estimar el estado de los cultivos o detectar cambios fenológicos en parcelas, siempre que se libere la documentación de salida esperada.
- Detección de cambios en la cobertura terrestre: comparando representaciones por píxel entre fechas, podría apoyar estudios de deforestación, expansión urbana o cambios en humedales, pendiente de validación.
- Análisis de masas de agua y humedales: las bandas multiespectrales de Sentinel-2 permiten índices de agua; un modelo por píxel podría integrarse en pipelines de seguimiento de inundaciones o sequías en territorio polaco.
- Investigación académica en modelos fundacionales de observación de la Tierra: el repositorio sirve como referencia para estudiar enfoques "pixel-based" regionalizados una vez se publiquen los artefactos.
- Prototipado de pipelines de teledetección: dado que la licencia es Apache 2.0, podría integrarse en herramientas de análisis geoespacial, pero actualmente no hay pesos que permitan ejecutar inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el tamaño del modelo ni sus pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; al tratarse de un modelo de teledetección, los frameworks habituales de LLM probablemente no sean aplicables, pero no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisent-FM | no disponible | no disponible | no disponible | Apache 2.0 | Solo placeholder, sin pesos |
| Modelos fundacionales de observación de la Tierra (categoría general) | no disponible | no disponible | no disponible | variable | no disponible en la información proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El repositorio es un placeholder: no hay pesos, documentación técnica ni ejemplos de uso, por lo que el modelo no es utilizable actualmente.
- Cobertura geográfica restringida a Polonia, lo que limita su validez fuera de esa región.
- No se especifica la tarea de salida (clasificación, segmentación, regresión, embeddings), lo que impide evaluar su idoneidad para aplicaciones concretas.
- No hay información sobre sesgos, calidad de las anotaciones ni riesgo de alucinación o error en las predicciones por píxel.
- No se detallan los datos de entrenamiento, por lo que no puede evaluarse la representatividad temporal ni la posible contaminación de datos.
- La licencia Apache 2.0 permite uso comercial, pero al no existir pesos publicados no puede ejercerse ese derecho de forma práctica todavía.
- El estado "work in progress" implica que la información y los artefactos pueden cambiar sin previo aviso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mkluczek/Wisent-FM
- Imagen de portada del modelo: https://cdn-uploads.huggingface.co/production/uploads/66aa04a381dd5b0fe363b4da/8Tyyqhw8yLaiM7W3W4un6.png
