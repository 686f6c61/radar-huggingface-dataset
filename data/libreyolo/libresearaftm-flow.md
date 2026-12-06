# LibreYOLO/LibreSEARAFTm-flow

## Resumen

LibreSEARAFTm-flow es un modelo de estimacion de flujo optico (optical flow) empaquetado por LibreYOLO a partir del checkpoint oficial de SEA-RAFT, publicado por el Princeton Vision & Learning Lab y presentado en el paper "SEA-RAFT: Simple, Efficient, Accurate RAFT for Optical Flow" (ECCV 2024). Dado un par de fotogramas consecutivos, el modelo predice un campo de desplazamiento denso desde el primero hacia el segundo, junto con un mapa de confianza por pixel derivado de una mezcla de distribuciones de Laplace.

Se trata de una variante "M" (medium) de SEA-RAFT: utiliza codificadores ResNet34 y 4 iteraciones de refinamiento. No es un modelo de lenguaje ni un transformer generativo, sino una red neuronal convolucional de vision por computador especializada en correspondencia densa entre imagenes. Su relevancia radica en que reproduce el estado del arte en flujo optico con un coste computacional contenido y lo expone mediante una API unificada de LibreYOLO, lo que facilita su integracion en pipelines de video.

El empaquetado de LibreYOLO no altera los parametros aprendidos: solo anade metadatos de esquema de checkpoint y reescribe el archivo de pesos para consolidar un BatchNorm compartido. El repositorio ocupa 0,1 GB y la licencia es BSD 3-Clause, permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEA-RAFT (CNN con codificadores ResNet34 y 4 iteraciones de refinamiento) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de par de imagenes; lado largo limitado a 960 px con reescalado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | BSD 3-Clause |
| Formato de pesos | checkpoint `.pt` con esquema LibreYOLO; safetensors en origen |

## Arquitectura y entrenamiento

SEA-RAFT es una evolucion de RAFT que simplifica y acelera el pipeline clasico manteniendo la precision. La variante M usa dos codificadores ResNet34 (uno por frame), un modulo de correlacion y un refinador iterativo que ejecuta 4 iteraciones para producir el campo de flujo final. La salida incluye una estimacion de incertidumbre modelada como mezcla de Laplace, de la que se deriva el mapa de confianza por pixel en el rango [0, 1].

El checkpoint empaquetado corresponde a `MemorySlices/Tartan-C-T-TSKH-spring540x960-M` (revision `eb97ef34ba5d856c3fa2cdcd073150c057ac8b69`), derivado del repositorio `princeton-vl/SEA-RAFT` en el commit `9137517ba24e628442aec097d3afe71d03503b75`. Los detalles exactos del dataset de entrenamiento (numero de pares, composicion, regimen de aumento de datos) no se detallan en la informacion proporcionada; el nombre del checkpoint sugiere entrenamiento sobre Tartan-C con resoluciones de 540x960 y tecnicas de self-supervision (TSKH). No se menciona RLHF ni DPO, ya que no es un modelo generativo de lenguaje.

La modificacion introducida por LibreYOLO es puramente de empaquetado: el safetensors original almacena una sola vez el BatchNorm compartido entre `bn3` y `downsample.1`, y el conversor lo escribe bajo ambos nombres. Los parametros aprendidos permanecen identicos al checkpoint original.

## Capacidades

- Estimacion de flujo optico denso entre dos fotogramas consecutivos, con vector (dx, dy) en pixeles sobre el lienzo original.
- Prediccion de confianza por pixel en [0, 1] a partir de la incertidumbre de mezcla de Laplace, util para filtrar regiones poco fiables (oclusiones, texturas repetitivas).
- Procesamiento de video en streaming: el modo `stream=True` calcula el flujo t a t+1 para cada fotograma de un clip.
- Manejo automatico de resolucion: los fotogramas se procesan a resolucion nativa con padding a multiplo de 8; si el lado largo supera 960 px se reescala y el flujo se devuelve reescalado con sus vectores corregidos.
- Visualizacion del flujo mediante rueda de color Middlebury (`to_rgb()`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision puro.

## Casos de uso

- Estabilizacion de video: el campo de flujo denso entre fotogramas permite estimar la trayectoria de camara y compensar movimiento, usando el mapa de confianza para descartar regiones ocluidas o con bajo contraste.
- Interpolacion de fotogramas (frame interpolation): el flujo directo e inverso entre pares de fotogramas sirve de base para sintetizar frames intermedios en pipelines de postproduccion o reproduccion a mayor tasa.
- Seguimiento de objetos y puntos: al propagar puntos de interes mediante el flujo se obtiene tracking denso sin necesidad de detectores adicionales, adecuado para analisis de movimiento en video de vigilancia o deporte.
- Vision por computador en robotica: estimacion de movimiento relativo entre imagenes consecutivas de una camara para odometria visual o deteccion de obstaculos en tiempo real.
- Analisis de movimiento en video cientifico o medico: cuantificacion de desplazamientos en secuencias (microscopia, flujo de fluidos, analisis de tejidos) aprovechando la confianza por pixel para validar mediciones.
- Deteccion de movimiento y anomalias: diferencias entre flujo predicho y flujo esperado permiten identificar eventos anomalos en secuencias de video, con el mapa de confianza como filtro de ruido.
- Preprocesamiento para modelos de video: el flujo optico como entrada auxiliar en tareas de accion recognition, segmentacion de video o prediccion de movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper de SEA-RAFT (arXiv:2405.14793) reporta resultados en los conjuntos de referencia habituales de flujo optico (Sintel, KITTI, Spring), pero no se incluyen cifras concretas en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB en pesos, por lo que la huella en memoria es moderada (del orden de pocos GB incluyendo activaciones a resolucion 960 px).
- GPU recomendadas: no especificadas en la informacion proporcionada; por el tamano del modelo y la naturaleza de la tarea, es plausible su ejecucion en GPU consumer, pero no se confirma.
- Cabe en GPU consumer: no confirmado en la documentacion; el tamano del checkpoint (0,1 GB) sugiere que si, aunque la VRAM real depende de la resolucion de entrada y del batch.
- Opciones de despliegue: la API oficial es la libreria `libreyolo` (`LibreYOLO("LibreSEARAFTm-flow.pt")`), con auto-descarga desde el repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| LibreSEARAFTm-flow | no disponible (ResNet34 x2) | par de imagenes, lado largo <= 960 px | BSD 3-Clause | Hugging Face (LibreYOLO) |
| SEA-RAFT (upstream, variantes S/M/L) | no disponible | par de imagenes | BSD 3-Clause | GitHub princeton-vl/SEA-RAFT |
| RAFT original | no disponible | par de imagenes | BSD 3-Clause | GitHub princeton-vl/RAFT |
| FlowFormer | no disponible | par de imagenes | no disponible | repositorio academico |

Los datos de rendimiento comparativo entre estas alternativas no estan disponibles en la informacion proporcionada; el paper de SEA-RAFT es la referencia para la comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de vision puro: no procesa texto ni mantiene conversaciones; cualquier uso que requiera lenguaje queda fuera de su alcance.
- Resolucion limitada: los fotogramas con lado largo superior a 960 px se reescalan, lo que puede degradar la precision en movimientos finos o texturas de alta frecuencia.
- Riesgo de error en regiones ocluidas, con poca textura o con movimientos muy grandes; el mapa de confianza debe usarse para filtrar estas areas en produccion.
- No se han documentado sesgos especificos en la informacion disponible, aunque al ser un modelo entrenado sobre datasets de video (probablemente Tartan-C y similares) puede heredar sesgos de dominio de esos conjuntos.
- Licencia BSD 3-Clause: permite uso comercial y modificacion con atribucion y sin endoso; es necesario conservar los archivos LICENSE y NOTICE del repositorio.
- El empaquetado de LibreYOLO anade una capa de metadatos sobre el checkpoint original; para reproducibilidad conviene fijar la revision del repositorio y verificar la equivalencia con el checkpoint upstream.
- No se dispone de informacion sobre cuantizacion ni sobre latencias medidas, lo que dificulta planificar despliegues con requisitos estrictos de tiempo real sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreSEARAFTm-flow
- Repositorio de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio upstream SEA-RAFT: https://github.com/princeton-vl/SEA-RAFT
- Checkpoint original: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-M
- Paper SEA-RAFT (ECCV 2024): https://arxiv.org/abs/2405.14793
