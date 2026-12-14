# msherry/pakflood-lora

## Resumen

PakFlood-LoRA es un adaptador LoRA de segmentación semántica diseñado para la detección de inundaciones a partir de imágenes de radar de apertura sintética (SAR) Sentinel-1. Lo desarrolla Muhammad Shahwar Uddin sobre el codificador base congelado TerraMind v1.0-base de IBM y ESA, y añade un decodificador UNet entrenado específicamente para clasificar cada píxel de 10 m de un par de imágenes radar pre y post evento en tres clases: tierra seca, agua permanente e inundación.

El modelo resuelve un problema operativo concreto: la cartografía rápida de superficies inundadas en zonas afectadas por desastres, donde la observación radar es la única fiable bajo nubosidad. La innovación principal es que un adaptador de rango 32 con solo 5,7 M de pesos entrenables iguala el rendimiento de un ajuste fino completo de los 101 M de pesos del codificador, reduciendo drásticamente el coste de entrenamiento y almacenamiento.

Es relevante ahora porque se apoya en el dataset GEOID-Flood v1.1, construido a partir de activaciones del Copernicus Emergency Management Service, y demuestra resultados validados sobre las teselas oficiales de Pakistán de la activación EMSR838 de agosto de 2025, con un IoU de inundación de 0,786. El repositorio incluye el pipeline de entrenamiento y evaluación, figuras y una demo en Colab con Gradio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador TerraMind v1.0-base congelado + adaptador LoRA r32 + decodificador UNet |
| Parametros totales | 5,7 M de pesos entrenables en el codificador (adaptador LoRA); tamano de repo 0,3 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por teselas, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo geoespacial, no linguistico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (adaptador PEFT; libreria peft) |

## Arquitectura y entrenamiento

El modelo parte de TerraMind v1.0-base (Jakubik et al., IBM y ESA, 2025), un modelo fundacional geoespacial, utilizado a traves de TerraTorch. El codificador se mantiene congelado y sobre el se aplica un adaptador LoRA de rango 32 (Hu et al., 2022) mediante Hugging Face PEFT, que entrena unicamente 5,7 M de pesos del codificador. Sobre la representacion resultante se situa un decodificador UNet que produce la segmentacion por píxel en tres clases (tierra seca, agua permanente, inundacion). La entrada es un par de imagenes Sentinel-1 pre y post evento, con resolucion de 10 m por píxel.

El entrenamiento se realizo sobre GEOID-Flood v1.1 (Chiriaco et al., Fondazione LINKS, 2026, CC BY 4.0), un dataset construido a partir de activaciones del Copernicus Emergency Management Service. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a una tarea de segmentacion). La innovacion destacable es la eficiencia del ajuste: el adaptador r32 alcanza el mismo rendimiento que el ajuste fino completo de los 101 M de pesos del codificador, y supera a un adaptador de rango inferior (r16).

## Capacidades

- Segmentacion semantica por píxel de imagenes SAR Sentinel-1 en tres clases: tierra seca, agua permanente e inundacion.
- Procesamiento de pares de imagenes radar pre y post evento para delimitar la extension de la inundacion.
- Cartografia de inundaciones a resolucion de 10 m por píxel.
- Generalizacion a eventos no vistos en entrenamiento (las 15 teselas oficiales de Pakistán no se usaron en entrenamiento).
- Inferencia mediante demo interactiva en Google Colab con interfaz Gradio y ejecucion local via `app.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al tratarse de un modelo de vision geoespacial.

## Casos de uso

- Cartografia de emergencia tras inundaciones: el modelo procesa pares Sentinel-1 pre y post evento y genera mapas de inundacion a 10 m para apoyar la respuesta de proteccion civil y agencias humanitarias.
- Validacion de activaciones del Copernicus EMS: sirve como referencia automatizada para contrastar las delimitaciones manuales de superficies inundadas en activaciones como EMSR838.
- Monitorizacion de cuencas fluviales: permite seguir la evolucion de la superficie inundada en crecidas estacionales comparando pares radar de fechas distintas.
- Evaluacion de danos en agricultura: la distincion entre agua permanente y agua de inundacion permite estimar la superficie de cultivo anegada de forma transitoria.
- Investigacion en modelos fundacionales geoespaciales: el repositorio incluye el pipeline completo de entrenamiento y evaluacion, util para reproducir y extender el enfoque LoRA sobre TerraMind.
- Despliegue en entornos con recursos limitados: al requerir solo un adaptador de 5,7 M de pesos sobre un codificador congelado, el coste de almacenamiento e inferencia es bajo frente a un ajuste fino completo.
- Docencia y demostraciones: la demo en Colab con Gradio permite mostrar el flujo completo de segmentacion SAR sin infraestructura propia.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| GEOID-Flood test split oficial (2.417 teselas) | IoU de inundacion | 0,525 |
| GEOID-Flood, codificador congelado (sin LoRA) | IoU de inundacion | 0,433 |
| GEOID-Flood, LoRA r16 | IoU de inundacion | 0,493 |
| GEOID-Flood, ajuste fino completo (101 M pesos) | IoU de inundacion | 0,525 (igualado por LoRA r32) |
| Teselas oficiales de Pakistán (EMSR838, agosto 2025, 15 teselas) | IoU de inundacion | 0,786 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio (0,3 GB) y el adaptador de 5,7 M de pesos sugieren requisitos modestos sobre la base TerraMind.
- GPU recomendadas: no especificadas en la informacion disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la demo esta pensada para ejecutarse en Google Colab.
- Opciones de despliegue: Google Colab (notebook `PakFlood_LoRA_Colab_demo.ipynb` con interfaz Gradio) y ejecucion local mediante `pip install -r requirements.txt && python app.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Enfoque | IoU inundacion (GEOID-Flood) | Licencia |
|---|---|---|---|---|
| PakFlood-LoRA (este modelo) | 5,7 M (LoRA r32) + decodificador UNet | LoRA sobre TerraMind congelado | 0,525 | CC BY 4.0 |
| TerraMind v1 base, ajuste fino completo | 101 M | Ajuste fino completo | 0,525 | no disponible en esta ficha |
| TerraMind v1 base, congelado | 0 | Solo decodificador | 0,433 | no disponible en esta ficha |
| Variante LoRA r16 | menor que r32 | LoRA rango 16 | 0,493 | no disponible en esta ficha |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de mapeo de inundaciones de terceros.

## Limitaciones y advertencias

- El modelo esta especializado en mapeo de inundaciones con Sentinel-1; no es un modelo de proposito general ni soporta texto, codigo o vision natural.
- El rendimiento depende de la disponibilidad de un par de imagenes radar pre y post evento bien alineadas; no se detalla el comportamiento con pares incompletos o desalineados.
- El IoU de inundacion en el test general de GEOID-Flood es moderado (0,525), lo que implica errores de delimitacion en escenarios diversos; el 0,786 corresponde solo a las 15 teselas de Pakistán.
- No se detallan sesgos conocidos ni tasas de alucinacion (no aplicables en sentido estricto a segmentacion, pero si existen errores de clasificacion por píxel).
- La licencia CC BY 4.0 permite uso comercial con atribucion; debe citarse al autor y respetarse la licencia del modelo base TerraMind y del dataset GEOID-Flood.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente por terceros.
- No se especifican limitaciones geograficas explicitas, pero el entrenamiento se centra en eventos del Copernicus EMS, lo que puede reducir la generalizacion a regiones o tipos de inundacion poco representados.

## Enlaces

- Hugging Face: https://huggingface.co/msherry/pakflood-lora
- Codigo fuente en GitHub: https://github.com/ShahwarUddin/pakflood-lora
- Demo en Google Colab: https://colab.research.google.com/#fileId=https://huggingface.co/msherry/pakflood-lora/blob/main/PakFlood_LoRA_Colab_demo.ipynb
- Modelo base TerraMind v1.0-base: https://huggingface.co/ibm-esa-geospatial/TerraMind-1.0-base
- Dataset GEOID-Flood: https://huggingface.co/datasets/links-ads/geoid-flood
