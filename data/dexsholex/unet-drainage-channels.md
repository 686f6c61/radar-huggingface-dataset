# dexsholex/unet-drainage-channels

## Resumen

`unet-drainage-channels` es un modelo de segmentacion semantica basado en U-Net con backbone ResNet-34 que detecta canales de drenaje abiertos (zanjas y cunetas) en imagenes RGB de dron y devuelve sus lineas centrales como geometrias compatibles con OpenStreetMap (`waterway=drain`, `waterway=ditch`). Lo desarrolla el usuario dexsholex como modelo base para fAIr, la plataforma de mapeo asistido por IA de Humanitarian OpenStreetMap Team (HOT), de modo que un equipo de mapeo pueda partir de un borrador y ajustar el modelo con drenajes etiquetados en su propia ciudad.

El modelo trabaja sobre recortes de 256x256 pixeles en teselas de zoom 20, con entrada `[batch, 3, 256, 256]` float32 normalizada con media y desviacion estandar de ImageNet (aplicadas dentro de la red) y salida de un unico logit por pixel. Se distribuye en PyTorch (`state_dict`) y ONNX opset 18, con un tamano de repositorio de 0,2 GB. Es relevante porque cubre una tarea geoespacial muy especifica (drenaje urbano para gestion de inundaciones y proyectos WASH) con un modelo ligero, entrenado con datos abiertos de Dar es Salaam y publicado bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con backbone ResNet-34 (encoder ImageNet), 1 canal de salida (logit) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 256x256 pixeles RGB (teselas zoom 20) |
| Tipos de cuantizacion | no disponible (pesos en float32; exportacion ONNX opset 18) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch `state_dict` (`.pt`) y ONNX opset 18 (`.onnx`) |

Otros datos tecnicos: entrada `[batch, 3, 256, 256]` float32 con RGB dividido por 255 y normalizacion ImageNet interna; salida `[batch, 1, 256, 256]` de logits, cuya sigmoide da la probabilidad de que un pixel sea drenaje abierto. El pipeline de fAIr aplica un umbral de 0,3 a la probabilidad, descarta fragmentos menores de 1 m2, adelgaza la mascara a lineas centrales y las devuelve como GeoJSON con un campo `confidence` (probabilidad media de drenaje a lo largo de la linea).

## Arquitectura y entrenamiento

La red es una U-Net con encoder ResNet-34 preentrenado en ImageNet. La normalizacion de ImageNet esta integrada en la propia red, de modo que la entrada esperada es simplemente RGB dividido por 255. El modelo produce un unico canal de logits por pixel para segmentacion binaria (drenaje abierto frente a fondo).

El entrenamiento se realizo con imagenes de dron de Dar es Salaam, Tanzania, procedentes de OpenAerialMap, y lineas de drenaje de OpenStreetMap, muchas de ellas con las mediciones del levantamiento de campo de Ramani Huria, en teselas de zoom 20 (el zoom que lee fAIr). Cada drenaje se dibuja con su etiqueta `width` y un margen de 1 m a cada lado que no cuenta en la perdida. A partir de la tercera epoca, cada paso de entrenamiento desliza la etiqueta de cada recorte hasta 1,78 m hacia donde menos discrepa con la prediccion del propio modelo, lo que tolera drenajes mapeados ligeramente desplazados respecto al canal. En un piloto sobre Accra, puntuado sobre la mascara predicha, corregir el desplazamiento de tres imagenes de dron mal colocadas subio el F1 de 0,313 a 0,360, y el paso de deslizamiento lo llevo a 0,385. El cuaderno que genero los pesos es `training/drains_run3.ipynb`, ejecutado en una GPU Kaggle T4, y `training/score_lines.py` reproduce las puntuaciones frente a OpenStreetMap.

## Capacidades

- Segmentacion semantica binaria de drenajes abiertos (zanjas y cunetas) en imagenes RGB de dron a zoom 20.
- Extraccion de lineas centrales a partir de la mascara de probabilidad, con umbral 0,3, filtrado de fragmentos menores de 1 m2 y salida en GeoJSON con puntuacion de confianza por linea.
- Generacion de borradores compatibles con el esquema de OpenStreetMap (`waterway=drain`, `waterway=ditch`) para su posterior revision humana.
- Integracion como modelo base en la plataforma fAIr de HOT para ajuste fino con etiquetas locales.
- Exportacion a ONNX opset 18 para despliegue fuera de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por segmentacion.

## Casos de uso

- Mapeo humanitario de drenaje urbano: un equipo de HOT o de un capitulo local de OpenStreetMap puede generar un borrador de la red de drenajes de una ciudad a partir de vuelos de dron y revisarlo contra la imagen, reduciendo el trabajo de trazado manual en zonas con riesgo de inundacion.
- Gestion de inundaciones y planificacion WASH: las lineas extraidas permiten inventariar canales abiertos en barrios informales para priorizar limpieza, mantenimiento o intervenciones de saneamiento.
- Ajuste fino por ciudad: al ser un modelo base de fAIr, un municipio puede reentrenarlo con drenajes etiquetados localmente para adaptarlo a su tipo de calle y a su imagen de dron, algo especialmente necesario fuera de Dar es Salaam.
- Control de calidad de cartografia existente: comparar las lineas predichas con los drenajes ya mapeados en OpenStreetMap para detectar huecos, desplazamientos o tramos obsoletos.
- Analisis de imagenes de dron post-evento: procesar vuelos rapidos tras una lluvia intensa para localizar canales abiertos y evaluar su estado antes de una inspeccion de campo.
- Pipeline de cartografia asistida en produccion: mediante la exportacion ONNX, integrar el modelo en un servicio de inferencia que reciba teselas de 256x256 y devuelva GeoJSON para una cola de revision humana.
- Investigacion en GeoAI: servir como referencia reproducible (cuaderno de entrenamiento, constructor de recortes y script de puntuacion incluidos) para experimentar con segmentacion de infraestructura hidraulica en imagenes aereas.

## Benchmarks y rendimiento

Las puntuaciones miden el acuerdo de las lineas devueltas con OpenStreetMap a zoom 20. La completitud es la proporcion de longitud de drenaje mapeada que tiene una linea predicha dentro de la tolerancia; la correccion es la proporcion de longitud predicha que tiene un drenaje mapeado dentro de la tolerancia.

| Test | Tolerancia | Completitud | Correccion | F1 |
|---|---|---|---|---|
| Dar es Salaam, bloques reservados (2.344 recortes) | 2 m | 0,416 | 0,378 | 0,396 |
| Dar es Salaam, bloques reservados (2.344 recortes) | 4 m | 0,634 | 0,570 | 0,600 |
| Accra, ciudad no vista (1.565 recortes) | 2 m | 0,400 | 0,456 | 0,426 |
| Accra, ciudad no vista (1.565 recortes) | 4 m | 0,523 | 0,579 | 0,550 |

Dentro de 1 m, el F1 es 0,236 en Dar es Salaam y 0,253 en Accra. Estas cifras estan limitadas por el propio dato de referencia: las lineas de drenaje de OpenStreetMap estan desplazadas entre 1 y 3 m respecto al canal en la imagen, por lo que una linea trazada sobre el canal a menudo no supera el test de 2 m.

Prueba adicional trazada a mano sobre la imagen: un vuelo de dron de una urbanizacion planificada en Kaduna, Nigeria (unos 3,3 ha), con 762 m de los 990 m trazados cubiertos y 228 m abiertos. Frente a los drenajes abiertos el modelo rinde mucho peor: F1 de 0,127 dentro de 2 m (completitud 0,190, correccion 0,095). El error principal es el borde del asfalto, que dibuja a ambos lados de las calles a 3-4 m de los drenajes. La prueba es pequena y la urbanizacion es distinta de Dar es Salaam, pero indica que el modelo necesita etiquetas locales antes de usarse en un tipo de calle nuevo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un repositorio de 0,2 GB y una U-Net ResNet-34 sobre recortes de 256x256, el modelo cabe con holgura en cualquier GPU consumer (estimacion orientativa de menos de 2 GB en float32 incluyendo activaciones de un lote pequeno).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el autor entreno en una Kaggle T4. No se requieren A100 ni H100.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares.
- Opciones de despliegue: PyTorch (cargando el `state_dict`), ONNX Runtime (opset 18), y cualquier servidor de inferencia que acepte ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de segmentacion de drenajes abiertos en imagenes de dron publicados con metricas frente a OpenStreetMap. Como referencia de categoria, el modelo se situa en la familia de U-Net con backbone ResNet para segmentacion semantica en teledeteccion, pero no se dispone de datos de parametros, contexto ni rendimiento de alternativas concretas para establecer una comparativa numerica.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unet-drainage-channels | no disponible | 256x256 RGB, zoom 20 | F1 0,396 (Dar es Salaam, 2 m); 0,426 (Accra, 2 m) | CC BY 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo encuentra aproximadamente el 40% de la longitud de drenaje mapeada dentro de 2 m; no es un detector de alta exhaustividad.
- Falla en drenajes estrechos entre casas y en canales cubiertos con losas, que ademas estan fuera del alcance declarado (junto con las alcantarillas).
- Genera falsos positivos a lo largo del borde del asfalto y de las medianias centrales.
- Entrenado en una sola ciudad (Dar es Salaam); en Accra los resultados varian mucho entre barrios (F1 dentro de 2 m de 0,14 a 0,61 segun la imagen de dron) y en la urbanizacion trazada de Kaduna son pobres (0,127).
- Funciona solo a zoom 20: a zoom 19 el F1 dentro de 2 m en Accra cae de 0,426 a 0,257.
- Las lineas se trazan recorte a recorte, por lo que un drenaje largo vuelve en fragmentos.
- Las metricas estan sesgadas por el desplazamiento de 1 a 3 m de las lineas de OpenStreetMap respecto al canal en la imagen.
- Toda linea debe tratarse como un borrador a revisar contra la imagen; no es apta para uso cartografico sin validacion humana.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar la fuente y respetar las condiciones de atribucion de las imagenes de dron de origen (OpenAerialMap, Ramani Huria, WeRobotics y otros).
- No se documentan sesgos demograficos ni linguisticos por ser un modelo de vision, pero si un sesgo geografico claro hacia la morfologia urbana de Dar es Salaam.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dexsholex/unet-drainage-channels
- README del modelo en fAIr-models: https://github.com/Dexsholex/fAIr-models/blob/feat/drainage-channel-segmentation/models/unet_drainage_channels/README.md
- Plataforma fAIr de HOT: https://github.com/hotosm/fAIr-models
- OpenAerialMap: https://map.openaerialmap.org/
