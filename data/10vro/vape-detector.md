# 10vro/vape-detector

## Resumen

Vape detector es un modelo de deteccion de objetos basado en YOLO26s, desarrollado por el usuario 10vro y publicado en Hugging Face bajo el identificador `10vro/vape-detector`. Su proposito es localizar vapeadores desechables en fotografias, con enfasis en vapeadores arrojados como basura o residuos electronicos. El modelo tiene una unica clase (`vape`), ronda los 10 millones de parametros y espera imagenes de entrada de 1024 px. Se trata de una version beta.

El modelo se presenta como una herramienta de vision por computador para tareas de reciclaje y gestion de residuos, un nicho poco cubierto por detectores genericos. Al estar construido sobre la libreria Ultralytics, su integracion en pipelines existentes de YOLO es directa mediante unas pocas lineas de Python. La licencia AGPL-3.0, heredada de Ultralytics YOLO, condiciona su uso en productos comerciales.

La relevancia actual del modelo radica en su especializacion: los detectores genericos de objetos no suelen incluir la clase `vape`, por lo que este modelo cubre un caso de uso concreto en el ambito de la economia circular y la limpieza de espacios publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | Aproximadamente 10 millones |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, formato Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa de la familia YOLO, concretamente una variante YOLO26s afinada mediante fine-tuning. No se trata de un transformer de lenguaje ni de un modelo MoE, sino de una red convolucional de deteccion con una unica clase de salida (`vape`). La resolucion de entrada esperada es de 1024 px.

El entrenamiento partio de YOLO26s y utilizo 2.578 fotografias mas 4.382 copias alteradas mediante transformaciones de color, iluminacion, desenfoque y rotacion. El conjunto de datos combina fotografias de vapeadores desechables tomadas para el proyecto, fotogramas de videos de revision publicos, imagenes de basura y residuos obtenidas de la web, y fotografias cotidianas sin vapeadores procedentes de COCO. Las cajas de anotacion se generaron con ayuda de SAM 3 de Meta y fueron revisadas y corregidas manualmente. Las fotografias de entrenamiento no se incluyen en el repositorio por cuestiones de derechos de autor.

## Capacidades

- Deteccion de objetos de una sola clase: localiza vapeadores desechables en imagenes.
- Enfoque en vapeadores arrojados como basura o residuos electronicos (e-waste).
- Entrada de imagenes a 1024 px de resolucion.
- Inferencia mediante la libreria Ultralytics con `model.predict(...)`, con parametros de umbral de confianza (`conf`) y tamano de imagen (`imgsz`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de vision generativa ni de audio; su unica funcion es la deteccion de objetos.

## Casos de uso

- Clasificacion de residuos en plantas de reciclaje: el modelo puede integrarse en una linea de vision para detectar vapeadores entre el flujo de residuos y separarlos como e-waste, aprovechando su especializacion en una clase concreta que los detectores genericos no cubren.
- Monitorizacion de limpieza urbana: procesar fotografias de espacios publicos para identificar vapeadores abandonados y priorizar rutas de limpieza, dado que el modelo fue entrenado especificamente con fotos de basura y residuos.
- Analisis de imagenes en aplicaciones ciudadanas: permitir a usuarios subir fotos de vapeadores tirados para reportar incidencias, con inferencia local mediante el formato `.pt` de Ultralytics.
- Auditoria de residuos electronicos en entornos industriales: contar vapeadores desechados en imagenes de inventario o de contenedores de recogida, aunque con las limitaciones de deteccion en objetos pequenos en planos amplios.
- Investigacion sobre contaminacion por vapeadores: facilitar el analisis automatico de conjuntos de fotografias de campo para cuantificar la presencia de vapeadores en entornos naturales o urbanos.
- Integracion en pipelines de vision existentes: al ser compatible con Ultralytics YOLO, puede sustituir o complementar detectores genericos en flujos ya basados en YOLO sin reescribir la infraestructura de inferencia.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion propios, medidos con un umbral de confianza de 0.35, considerando un vapeador detectado cuando la caja se solapa al menos un 50 % (IoU 0.5). Las cajas solapadas con IoU superior a 0.7 se fusionan antes de medir.

| Conjunto de prueba | Vapeadores detectados | Cajas falsas |
|---|---|---|
| 28 fotos de residuos y basura | 92 de 127 | 14 |
| 159 fotos mixtas, mayoritariamente fotogramas de video | 185 de 204 | 24 |
| 16 fotos con licencia abierta de desechables | 11 de 16 | 1 |

Ninguna de estas fotos se uso en el entrenamiento. El autor advierte que las 159 fotos mixtas se emplearon para seleccionar la mejor epoca de entrenamiento, por lo que esa puntuacion es ligeramente optimista, y que la puntuacion de residuos es la mas fiable aunque se basa en solo 28 fotos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 10 millones de parametros y entrada de 1024 px, el modelo es ligero y cabe en GPU de consumo, aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, aunque no se especifica.
- Opciones de despliegue: libreria Ultralytics (Python), con el formato `.pt`; no se mencionan exportaciones a otros formatos como ONNX, TensorRT o GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo se basa en YOLO26s de Ultralytics, pero no se ofrecen metricas frente a otras variantes de YOLO ni frente a detectores especializados en residuos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 10vro/vape-detector | ~10 M | No aplica | 92/127 en residuos (IoU 0.5) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Falla en vapeadores pequenos en planos amplios y en vapeadores ocultos entre otra basura.
- Puede confundir envases vacios de vapeadores, cigarrillos y otros objetos pequenos con vapeadores.
- El autor indica explicitamente que no debe usarse para vigilar o monitorizar personas.
- El modelo es una version beta y la evaluacion se basa en conjuntos de prueba pequenos (28 fotos en el conjunto de residuos), por lo que las metricas tienen alta incertidumbre.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en productos o servicios en red puede requerir la publicacion del codigo fuente derivado, lo que condiciona su adopcion comercial.
- No se proporcionan datos sobre sesgos, cuantizacion ni rendimiento en otros idiomas o dominios, al no ser aplicables o no estar documentados.
- Las fotografias de entrenamiento no se publican, lo que dificulta la reproducibilidad y la evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10vro/vape-detector
- Repositorio de Ultralytics YOLO (licencia AGPL-3.0): https://github.com/ultralytics/ultralytics
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
