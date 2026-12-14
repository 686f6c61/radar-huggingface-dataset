# lucaspy/LeanScene

## Resumen

LeanScene es una red neuronal de 0,39 millones de parametros disenada especificamente para la deteccion de transiciones de plano en video (cortes, disolvencias y fundidos). Lo desarrolla Lucas Jackson (usuario `lucaspy` en Hugging Face) y se publica bajo licencia MIT. No es un modelo de lenguaje: es un modelo de vision por computador orientado a una tarea concreta de analisis de video, la segmentacion en planos y escenas, que es un paso previo habitual en pipelines de indexacion, montaje automatico y analisis de contenido audiovisual.

Su relevancia radica en la relacion entre precision y coste computacional. Segun la model card, supera a TransNet V2 en los tres benchmarks que ese modelo emplea (BBC Planet Earth, ClipShots y RAI) con 115 veces menos operaciones por fotograma: 7,2 millones de MACs frente a 832 millones, y 0,39 millones de parametros frente a 7,62 millones. Esa eficiencia permite ejecutar la inferencia en el navegador o en Node.js sin subir el video a ningun servidor, algo que la demo publica del autor demuestra.

La arquitectura combina una red por fotograma exportada a ONNX con una cabeza temporal, tambien en ONNX, y un histograma de color calculado fuera de los grafos. El repositorio de Hugging Face ocupa 0,0 GB porque los pesos se distribuyen dentro de los paquetes de Python y Node.js, no como ficheros sueltos de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional por fotograma (ONNX) + cabeza temporal (ONNX) con histograma de color intermedio |
| Parametros totales | 0,39 M (390 000) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision por fotograma) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`leanscene.pt`, 1,6 MB), ONNX (`onnx/features.onnx`, `onnx/head.onnx`) y metadatos JSON (`onnx/meta.json`) |

## Arquitectura y entrenamiento

LeanScene se compone de dos grafos ONNX encadenados. El primero procesa fotogramas de 100x100 pixeles y extrae caracteristicas por fotograma; el segundo es una cabeza temporal que convierte esas caracteristicas en probabilidades por fotograma para tres clases: mismo plano, corte y fundido. Entre ambos se calcula un histograma de color fuera de los grafos, cuyos parametros (numero de bins, ancho de caracteristicas, tamano de entrada) se especifican en `onnx/meta.json`. La regla de decision tambien esta fijada en ese fichero: corte con umbral 0,7, fundido con umbral 0,8 y cierre de rachas de fundido sobre huecos de hasta 8 fotogramas.

El entrenamiento combina transiciones sinteticas generadas a partir de clips de un solo plano, videos de YouTube etiquetados manualmente y el conjunto ClipShots. Los clips de un solo plano no se distribuyen, por lo que estos pesos exactos no son reproducibles a partir de los datos publicados; el codigo de entrenamiento y las etiquetas si estan en el repositorio de GitHub. La model card indica que los resultados reportados son la media de cinco semillas y que la regla de decision se fijo antes de puntuar los conjuntos de test, lo que reduce el riesgo de sobreajuste al benchmark.

## Capacidades

- Deteccion de cortes duros: identifica el primer fotograma del nuevo plano y lo reporta como transicion de tipo `cut`.
- Deteccion de transiciones graduales: disolvencias y fundidos, reportados como una racha de fotogramas que no pertenece a ninguno de los planos vecinos.
- Segmentacion en planos: devuelve rangos de fotogramas inclusivos y basados en cero (`result.shots`).
- Salida de probabilidades por fotograma: matriz de forma `(frames, 3)` en float32 con las clases mismo, corte y fundido (`result.probs`).
- Ejecucion en navegador: la demo publica procesa el video localmente en la pestana, sin subida a servidor.
- Ejecucion en Node.js y Python: paquetes `leanscene` en npm y pip con los pesos incluidos, sin descarga en tiempo de ejecucion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision especializado en una unica tarea.

## Casos de uso

- Indexacion y catalogacion de archivos audiovisuales: el modelo segmenta un video en planos con indices de fotograma exactos, lo que permite generar capitulos, miniaturas por plano o metadatos de busqueda en bibliotecas grandes sin coste de GPU dedicada.
- Preprocesado para pipelines de montaje automatico: al detectar cortes y disolvencias, se pueden alinear subtitulos, musica o efectos con los cambios de plano, o generar cortes preliminares para edicion.
- Moderacion y analisis de contenido en el navegador: la demo demuestra que la inferencia cabe en una pestana; un portal puede analizar el video del usuario localmente sin enviarlo a un servidor, lo que simplifica el cumplimiento de privacidad.
- Deteccion de publicidad o bloques insertados: los cortes abruptos y las transiciones graduales permiten localizar inserciones en retransmisiones o grabaciones, util para verificacion de emisiones.
- Extraccion de keyframes para vision por computador: los limites de plano sirven para muestrear un fotograma representativo por plano y reducir el volumen de datos antes de pasar un modelo mayor de reconocimiento o captioning.
- Herramientas de edicion en Node.js o Electron: el paquete npm permite integrar la deteccion de planos en aplicaciones de escritorio o web sin dependencias de Python ni de servicios externos.
- Analisis de video en dispositivos con recursos limitados: con 7,2 millones de MACs por fotograma, es viable en CPU y en hardware embebido donde TransNet V2 no cabria con latencia aceptable.

## Benchmarks y rendimiento

Resultados de la model card, F1 sobre transiciones con el protocolo de TransNet V2 (tolerancia de dos fotogramas):

| Modelo | BBC Planet Earth | ClipShots | RAI | Parametros | MACs por fotograma |
|---|---|---|---|---|---|
| TransNet V2 | 96,1 | 77,7 | 92,6 | 7,62 M | 832 M |
| LeanScene (media de 5 semillas) | 97,4 ± 0,1 | 79,1 ± 0,2 | 93,7 ± 0,5 | 0,39 M | 7,2 M |
| LeanScene (pesos de este repositorio, una semilla) | 97,45 | 78,82 | 93,03 | 0,39 M | 7,2 M |

Ambos modelos se evaluaron con el mismo codigo de decodificacion y puntuacion. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; el checkpoint PyTorch pesa 1,6 MB y los grafos ONNX son igualmente ligeros.
- GPU recomendadas: no requiere GPU. Cualquier GPU moderna (RTX 4090, A100, H100) ejecutaria la inferencia con margen amplio, pero el modelo esta pensado para CPU.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso en CPU y en el navegador.
- Opciones de despliegue: paquete Python `leanscene` (decodifica con OpenCV), paquete Node.js `leanscene`, ONNX Runtime para los dos grafos, y la demo web del autor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras concretas de latencia o fotogramas por segundo en la informacion disponible; la model card solo cuantifica el coste en MACs por fotograma.

## Comparativa con modelos similares

| Modelo | Parametros | MACs por fotograma | F1 BBC Planet Earth | F1 ClipShots | F1 RAI | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| LeanScene | 0,39 M | 7,2 M | 97,4 | 79,1 | 93,7 | MIT | Hugging Face, PyPI, npm |
| TransNet V2 | 7,62 M | 832 M | 96,1 | 77,7 | 92,6 | No disponible en la informacion proporcionada | Referencia publica del benchmark |

No se dispone de datos de otros detectores de transiciones de plano en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Los resultados solo estan medidos en los tres benchmarks citados; el rendimiento en otros tipos de material (animacion, video de vigilancia, grabaciones de baja calidad) no se ha evaluado.
- El paquete Python decodifica con OpenCV y calcula los tiempos como indice de fotograma dividido por la tasa de fotogramas del contenedor, lo que provoca desviaciones en archivos con tasa de fotogramas variable; los indices de fotograma si son exactos.
- Los pesos exactos no son reproducibles porque los clips de un solo plano usados para generar transiciones sinteticas no se distribuyen.
- La deteccion de transiciones graduales depende de umbrales fijados en `onnx/meta.json` (corte 0,7, fundido 0,8, cierre de huecos de hasta 8 fotogramas); cambios en esos umbrales alteran la precision y el recall.
- El modelo no procesa lenguaje, audio ni texto; no debe presentarse como un modelo multimodal ni de proposito general.
- No se documentan sesgos especificos, pero al entrenarse con YouTube y ClipShots puede heredar la distribucion de esos corpus y fallar en material poco representado.
- Licencia MIT: permite uso comercial y modificacion con atribucion; conviene conservar el aviso de copyright.
- El paper esta en preparacion; la citation disponible es la referencia al repositorio de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucaspy/LeanScene
- Codigo, entrenamiento y evaluacion: https://github.com/lucasjacks0n/LeanScene
- Demo en navegador: https://lucasjackson.dev/leanscene/
- Paquete Python: `pip install leanscene`
- Paquete Node.js: `npm install leanscene`
