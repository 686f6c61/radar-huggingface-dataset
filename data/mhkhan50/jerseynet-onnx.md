# MHkhan50/jerseynet-onnx

## Resumen

JerseyNet es un detector de objetos ancla-libre (anchor-free) de estilo CenterNet especializado en localizar los numeros de camiseta en imagenes deportivas. Lo desarrolla Muzammal Hussain (MHkhan50) y se distribuye como un unico fichero ONNX dentro de la libreria `onnx`, con pipeline declarado `object-detection`. Su particularidad metodologica es que fue entrenado desde inicializacion aleatoria, sin pesos preentrenados de ImageNet ni COCO, y el trabajo se publica acompanado de un paper en Zenodo que cuantifica cuanto de la brecha frente a YOLOv8n se debe al preentrenamiento.

El modelo no lee los digitos: solo dibuja una caja alrededor de cada numero de camiseta. Para obtener el numero real habria que encadenar un reconocedor de texto de escena sobre las cajas devueltas. La entrada es una imagen RGB float32 de 384x384 letterboxed, y la salida son los tres tensores tipicos de CenterNet (heatmap de centros, ancho/alto de caja y offset sub-celda).

Es relevante ahora como referencia reproducible y ligera para tareas de deteccion de objetos en dominios muy concretos con recursos limitados: demuestra que un detector entrenado desde cero puede acercarse a un YOLOv8n preentrenado en un dataset pequeno de hockey sobre hielo, y ofrece una exportacion ONNX verificada numericamente contra el checkpoint PyTorch original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector anchor-free estilo CenterNet (heatmap de centros + regresion de tamano y offset) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x384x384) |
| Tipos de cuantizacion | no disponible (exportacion ONNX float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (vision); la model card no declara idiomas |
| Licencia | MIT |
| Formato de pesos | ONNX (`jerseynet.onnx`) |

## Arquitectura y entrenamiento

JerseyNet sigue el esquema CenterNet: una red convolucional que predice un mapa de calor de centros de objeto, las dimensiones de la caja (`wh`) y un desplazamiento sub-celda (`offset`), decodificados posteriormente para obtener las cajas finales. La model card no detalla el backbone ni el numero de parametros, solo que el entrenamiento parte de inicializacion aleatoria, sin transferencia desde ImageNet ni COCO.

Los datos de entrenamiento provienen de la exportacion Roboflow `jersey-2`: imagenes de hockey sobre hielo (mayoritariamente fotogramas de retransmision y fotos de prensa) a 128x128 px, con una unica clase `number` y 3.165 imagenes de entrenamiento. La receta elegida tras un estudio de ablacion combina aumento por mosaic, funcion de perdida de caja GIoU y entrada a 384 px, con semilla 2; la seleccion se hizo sobre el split de validacion y el conjunto de test no intervino. El paper asociado analiza cuanto de la diferencia frente a YOLOv8n se explica por el preentrenamiento, y concluye que aproximadamente dos tercios de la brecha proceden del aumento de datos.

## Capacidades

- Deteccion y localizacion de numeros de camiseta en imagenes de deportes, especificamente hockey sobre hielo.
- Salida de cajas delimitadoras por cada numero detectado, sin reconocimiento de los digitos.
- Inferencia via ONNX Runtime con entrada fija float32 `[1, 3, 384, 384]`, normalizada con media 0,5 y desviacion 0,25 y letterbox con valor de relleno 114.
- Exportacion verificada: las salidas coinciden con un forward en NumPy hasta 1e-5 y el AP coincide con el checkpoint PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador con una unica clase.

## Casos de uso

- Analisis automatico de retransmisiones de hockey sobre hielo: detectar la posicion de los numeros de camiseta en cada fotograma para alimentar un pipeline de seguimiento de jugadores; el modelo esta entrenado precisamente con fotogramas de broadcast.
- Preprocesado para reconocimiento de dorsales: usar las cajas de JerseyNet como regiones de interes para un modelo de texto de escena (por ejemplo, un OCR de escena) que lea los digitos y produzca el identificador del jugador.
- Indexacion y busqueda de archivos fotograficos deportivos: localizar automaticamente donde aparece un dorsal en fotos de prensa para etiquetar y recuperar imagenes por jugador.
- Estadisticas deportivas asistidas: combinar la deteccion de dorsales con metadatos de partido para generar informes de presencia y posicionamiento de jugadores en clips concretos.
- Prototipado y docencia en vision por computador: al ser un detector pequeno, entrenado desde cero y exportado a ONNX, sirve como ejemplo reproducible de pipeline completo (datos, ablacion, exportacion, evaluacion) en cursos y talleres.
- Despliegue en el navegador o en el borde: la demo publica ejecuta el modelo en el navegador, lo que lo hace adecuado para aplicaciones web ligeras o entornos sin GPU donde se quiera localizar dorsales en tiempo casi real.
- Validacion de pipelines de etiquetado: usar las detecciones como preetiquetado semi-automatico en herramientas de anotacion para acelerar la creacion de nuevos datasets de dorsales.

## Benchmarks y rendimiento

Resultados sobre el split de test (147 imagenes, 234 cajas), segun la model card:

| Modelo | AP50:95 | AP50 |
|---|---|---|
| Esta exportacion ONNX (semilla 2) | 0,314 | 0,593 |
| JerseyNet, misma receta, media ± sd sobre 3 semillas | 0,308 ± 0,005 | 0,597 ± 0,006 |
| YOLOv8n desde cero, 384 px (3 semillas) | 0,366 ± 0,005 | 0,649 ± 0,003 |

No se han publicado en la informacion disponible otros benchmarks (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo de vision. La model card indica ademas que los numeros pequenos (por debajo de 8 px a 128 px) son dificiles, con un AP50:95 de aproximadamente 0,10.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0,0 GB) y la entrada 384x384, la huella es muy reducida y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna sirve; para produccion con lotes grandes se puede usar A100, H100 o L4, aunque el modelo no las necesita.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web), ejecucion en navegador via la demo oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser una red convolucional pequena con entrada fija, se espera baja latencia, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP50:95 (test propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JerseyNet (esta exportacion) | no disponible | 384x384 | 0,314 | MIT | ONNX en Hugging Face |
| YOLOv8n desde cero (referencia del paper) | no disponible en la informacion | 384x384 | 0,366 ± 0,005 | no disponible en la informacion | no disponible en la informacion |
| YOLOv8n preentrenado (referencia habitual) | no disponible en la informacion | variable | no disponible | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita al YOLOv8n entrenado desde cero que reporta el propio paper; no se dispone de datos de otros detectores especializados en dorsales en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con imagenes pequenas (128 px) de hockey sobre hielo; otros deportes, angulos de camara o resoluciones no han sido probados.
- Los numeros pequenos (por debajo de 8 px a 128 px) son dificiles de detectar (AP50:95 en torno a 0,10).
- Solo localiza; no lee los digitos, por lo que requiere un reconocedor adicional para obtener el numero.
- Rendimiento inferior al de YOLOv8n entrenado desde cero en el mismo test (AP50:95 0,314 frente a 0,366).
- Aunque la exportacion Roboflow se declara de dominio publico, las fotografias subyacentes pueden tener derechos propios; las imagenes no se redistribuyen y el modelo se ofrece para investigacion.
- Licencia MIT para el modelo, pero conviene verificar los derechos de las imagenes de entrenamiento antes de un uso comercial a gran escala.
- No se documentan sesgos especificos, pero al entrenarse con fotogramas de retransmision y fotos de prensa puede degradarse con condiciones de iluminacion, oclusion o resolucion distintas.
- Riesgo de alucinacion no aplica en el sentido de los modelos de lenguaje; el riesgo equivalente es la deteccion de falsos positivos en regiones que no son dorsales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/jerseynet-onnx
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24040745
- Software, codigo y resultados (Zenodo): https://doi.org/10.5281/zenodo.24040615
- Repositorio GitHub: https://github.com/MHKhan50/jersey-number-detection
- Demo en el navegador (Hugging Face Spaces): https://huggingface.co/spaces/MHkhan50/jersey-number-detection
- Codigo de decodificacion de la demo: https://github.com/MHKhan50/jersey-number-detection/blob/main/demo/core.js
