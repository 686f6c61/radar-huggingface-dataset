# kindlingai/yoloe-26

## Resumen

YOLOE-26 es un checkpoint de deteccion de objetos de vocabulario abierto (open-vocabulary) publicado por el usuario kindlingai en Hugging Face como espejo (mirror) del modelo oficial `yoloe-26l-seg.pt` distribuido por Ultralytics en su release de assets `v8.4.0`. Se trata de un modelo de la familia YOLOE (You Only Look Once, edicion open-vocabulary) construido sobre la arquitectura YOLO26, que combina deteccion y segmentacion de instancias con capacidad de reconocer categorias no vistas durante el entrenamiento mediante indicaciones textuales. El checkpoint concreto es la variante "l" (large) con cabecera de segmentacion (`-seg`).

El modelo resuelve el problema de la deteccion zero-shot: en lugar de estar limitado a un conjunto cerrado de clases COCO, permite especificar las categorias a detectar mediante texto libre, lo que lo hace util para pipelines donde las clases cambian dinamicamente o no estaban previstas en el entrenamiento. El repositorio es un mirror pensado para carga fijada (pinned loading) en el framework Tessera, no un desarrollo original del autor.

Es relevante ahora porque el ecosistema YOLO26 de Ultralytics esta empezando a desplegarse y los checkpoints open-vocabulary permiten integrar deteccion flexible en aplicaciones de vision por computador sin reentrenar. El tamano del repositorio es de 0,1 GB y el fichero de pesos principal ocupa 76 MB, lo que indica un modelo compacto apto para inferencia en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector/segmentador convolucional de una etapa) con capacidad open-vocabulary; encoder de texto externo MobileCLIP2-B |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa imagenes y prompts de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no disponible (el prompt de texto depende del encoder MobileCLIP2-B, orientado a ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint Ultralytics) |

## Arquitectura y entrenamiento

YOLOE-26 sigue la estirpe de detectores YOLO de una sola etapa, en este caso sobre la base de YOLO26 de Ultralytics, con una variante orientada a segmentacion de instancias (sufijo `-seg`). La innovacion diferencial de la familia YOLOE es su mecanismo de vocabulario abierto: el modelo alinea las regiones de imagen con embeddings de texto procedentes de un encoder externo, lo que permite consultar categorias arbitrarias en tiempo de inferencia. En este repositorio el encoder de texto recomendado es `kindlingai/mobileclip2-b-text`, que incluye el encoder de texto MobileCLIP2-B y el tokenizador BPE de CLIP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector). El autor no documenta detalles del proceso de entrenamiento mas alla de la procedencia del checkpoint (Ultralytics Assets `v8.4.0`). El fichero incluido es `yoloe-26l-seg.pt` (76 MB) con SHA-256 `a612d2d505f24e14d87ec82d688b823b6cb600646664f16125ce6c84ce360da9`.

## Capacidades

- Deteccion de objetos de vocabulario abierto (zero-shot) mediante prompts de texto.
- Segmentacion de instancias, al tratarse de la variante `-seg`.
- Reconocimiento de categorias no presentes en el conjunto de clases de entrenamiento, gracias al alineamiento texto-imagen.
- Consulta dinamica de clases en tiempo de inferencia sin reentrenamiento.
- Integracion con el encoder de texto MobileCLIP2-B para generar embeddings de las categorias.
- Compatibilidad con el ecosistema Ultralytics (formato de checkpoint `.pt`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.
- Capacidades multilingues del prompt: no disponibles (dependen del encoder de texto, orientado a ingles).

## Casos de uso

- Deteccion de productos en catalogos dinamicos: el modelo permite especificar por texto las categorias de producto a localizar en imagenes, sin reentrenar cuando se anade una nueva referencia, gracias a su naturaleza open-vocabulary.
- Segmentacion en pipelines de vision industrial: la variante `-seg` permite aislar instancias de piezas o defectos descritos textualmente para su inspeccion automatica.
- Moderacion de contenido visual: se pueden definir por prompt las clases de objetos a detectar (por ejemplo, ciertos tipos de articulos) y ajustar el conjunto sin reentrenar el modelo.
- Anotacion asistida de datasets: el modelo genera cajas y mascaras preliminares para categorias nuevas definidas por texto, acelerando el etiquetado manual.
- Analisis de imagenes en comercio electronico: deteccion y segmentacion de articulos en fotografias de producto para generacion de fichas o recortes automaticos.
- Robótica y navegacion asistida: deteccion de objetos relevantes definidos dinamicamente por el operador mediante texto, con un modelo compacto (76 MB) apto para hardware embebido.
- Investigacion en vision por computador: linea base reproducible y fijada (pinned) para experimentos de deteccion zero-shot dentro del framework Tessera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el fichero de pesos ocupa 76 MB, lo que sugiere un modelo compacto que probablemente cabe en GPUs de consumo, aunque no se aportan cifras oficiales.
- GPU recomendadas: no disponible. Por tamano, es plausible su ejecucion en GPUs de gama media y en hardware embebido, pero el autor no lo documenta.
- Cabe en GPU de consumo: probablemente si, dado el tamano del checkpoint, aunque no confirmado en la informacion proporcionada.
- Opciones de despliegue: ecosistema Ultralytics (formato `.pt`); requiere el encoder de texto MobileCLIP2-B para los prompts. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario abierto | Segmentacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOE-26 (este) | Detector YOLO26 | Si | Si (`-seg`) | AGPL-3.0 | Hugging Face (mirror) |
| YOLO26 estandar (Ultralytics) | Detector YOLO26 | No (clases cerradas) | Segun variante | AGPL-3.0 | Ultralytics / GitHub |
| YOLO-World | Detector open-vocabulary | Si | No | no disponible en esta ficha | Repositorios publicos |
| Grounding DINO | Detector open-vocabulary | Si | No (deteccion) | no disponible en esta ficha | Repositorios publicos |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en servicios en red puede requerir la publicacion del codigo fuente derivado. Revisar antes de uso comercial.
- Es un mirror, no un desarrollo original: la calidad y el mantenimiento dependen del checkpoint upstream de Ultralytics (`v8.4.0`); puede quedar desactualizado respecto a versiones posteriores.
- Riesgo de alucinacion de detecciones: como detector open-vocabulary, puede producir cajas o mascaras para categorias mal descritas o ambiguas en el prompt.
- Dependencia de un encoder de texto externo (MobileCLIP2-B): el rendimiento en categorias no inglesas no esta documentado y probablemente sea inferior.
- Sin datos publicados de benchmarks, sesgos ni evaluacion de robustez; no se recomienda su uso en produccion critica sin validacion propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso comunitario.
- No se documentan limitaciones especificas de contexto ni de idioma mas alla de las derivadas del encoder de texto.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/yoloe-26
- Encoder de texto: https://huggingface.co/kindlingai/mobileclip2-b-text
- Assets upstream de Ultralytics: https://github.com/ultralytics/assets/releases/tag/v8.4.0
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Licencia Ultralytics: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
