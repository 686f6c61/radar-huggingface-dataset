# Comexp/tape-ml

## Resumen

TAPe+ML v3.5 es un sistema de vision por computador desarrollado por Comexp Research Lab que agrupa deteccion de objetos, segmentacion de instancias y clasificacion de imagenes en un nucleo compartido de menos de 100.000 parametros. El paquete base para despliegue local ocupa 4,2 MB y la inferencia puede ejecutarse en un unico nucleo de CPU, lo que lo posiciona como una alternativa de borde (edge AI) frente a detectores basados en transformers o CNN de gran tamano.

El modelo se distribuye como producto propietario: Comexp ofrece inferencia alojada mediante API REST y paquetes locales con licencia, pero los pesos no se publican en este repositorio de Hugging Face. La ficha del repositorio actua como punto de entrada comercial y documental, no como distribucion de artefactos.

Su relevancia actual radica en la combinacion de huella minima (menos de 100.000 parametros, 4,2 MB), ejecucion sin GPU y soporte de tareas multiples (deteccion sobre 80 clases COCO, segmentacion por instancia, clasificacion top-5 sobre 1.000 clases y seguimiento de objetos entre fotogramas), orientado a camaras existentes, dispositivos de borde y sistemas embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (nucleo compartido para deteccion, segmentacion y clasificacion; no se detalla si es CNN, transformer o hibrida) |
| Parametros totales | Menos de 100.000 (segun la model card) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Propietaria; pesos no distribuidos en el repositorio |
| Formato de pesos | No disponible (no se publican pesos; despliegue via API REST, paquete de escritorio o Docker) |

## Arquitectura y entrenamiento

La model card describe un "nucleo compartido" con menos de 100.000 parametros que cubre deteccion de objetos, segmentacion de instancias y clasificacion de imagenes. No se especifica la familia arquitectonica (CNN, transformer, SSM o hibrida), ni el esquema de atencion, ni si emplea tecnicas como decodificacion especulativa o atencion lineal. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO, que por otra parte no son habituales en modelos de vision.

El flujo de entrenamiento documentado es de tipo few-shot o fine-tuning sobre imagenes propias: el usuario parte de unas pocas decenas de imagenes etiquetadas por clase, puede revisar anotaciones automaticas y entrenar o ajustar el modelo. La documentacion recomienda validar con imagenes no vistas, incluyendo condiciones de baja iluminacion, oclusion parcial y escenas sin el objeto objetivo. Existen modelos especialistas preentrenados (deteccion de vehiculos en imagenes aereas, deteccion de huecos vacios en blisters, mascaras individuales de personas en multitudes) accesibles mediante el endpoint `/api/detect` con un `project_id`.

## Capacidades

- Deteccion de objetos sobre 80 clases COCO, con etiqueta, puntuacion de confianza, caja delimitadora en coordenadas de pixel `[x1, y1, x2, y2]` y contorno poligonal.
- Segmentacion de instancias: una mascara de pixeles independiente por objeto.
- Clasificacion de imagenes: devuelve las cinco etiquetas mas probables de entre 1.000 clases con sus confianzas.
- Seguimiento de objetos entre fotogramas en sistemas de camara compatibles.
- Modelos especialistas entrenables o ajustables con datos propios (defectos, piezas, productos).
- Inferencia en CPU, sin GPU, con paquete base de 4,2 MB.
- Integracion mediante API REST (`/api/recognise`, `/api/segment`, `/api/classify`, `/api/detect`) y despliegue local en Docker o aplicacion de escritorio (Windows, macOS, Linux).
- No se documentan capacidades de lenguaje, tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Inspeccion industrial de defectos: entrenar un modelo especialista con unas decenas de imagenes etiquetadas por tipo de defecto y ejecutarlo en CPU junto a la linea de produccion, aprovechando el paquete de 4,2 MB para desplegar en equipos industriales sin GPU.
- Deteccion de huecos vacios en blisters farmaceuticos: el modelo especialista de "empty pockets in blister packs" permite validar el llenado de cada cavidad en una camara de inspeccion, devolviendo cajas y contornos por objeto.
- Vigilancia maritima y navegacion nocturna: el caso Night Eye entrena un modelo con imagenes diurnas, de baja luz y termicas para detectar embarcaciones y boyas, usando las coordenadas devueltas para resaltarlas en la pantalla del operador.
- Conteo y segmentacion de personas en multitudes: el modelo especialista de mascaras individuales por persona permite estimar aforo y trayectorias en recintos con camaras existentes.
- Deteccion de vehiculos en imagenes aereas: el especialista correspondiente sirve para inventario de flota, analisis de aparcamientos o monitorizacion de trafico a partir de fotografia aerea o de dron.
- Clasificacion automatica de imagenes en aplicaciones de escritorio: usar el endpoint `/api/classify` o el paquete local para etiquetar hasta cinco candidatos por imagen sobre 1.000 clases en un PC convencional.
- Seguimiento de objetos en sistemas de camaras IP: conectar un flujo de video compatible y rastrear objetos entre fotogramas para analitica de presencia o control de accesos.
- Integracion OEM en hardware: incrustar TAPe+ML en un producto bajo acuerdo separado, por ejemplo en camaras inteligentes o terminales de inspeccion.

## Benchmarks y rendimiento

La model card incluye un encabezado de seccion "Benchmark results" con una tabla que comienza por "Task", pero el contenido de la tabla no esta disponible en la informacion proporcionada. Comexp Research Lab indica que los resultados corresponden a TAPe+ML v3.5 y recomienda evaluar los modelos especialistas y personalizados por separado sobre datos propios.

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia puede ejecutarse en CPU. No se especifica requisito de memoria RAM.
- GPU recomendadas: no se requiere GPU. No se documentan GPU compatibles ni configuraciones aceleradas.
- Cabe en consumer GPU: si, aunque no es necesario; el modelo esta disenado para CPU.
- Opciones de despliegue: API REST en la nube de Comexp, aplicacion de escritorio para Windows, macOS y Linux, Docker en dispositivo de borde o servidor on-premises, conexion directa a sistemas de camaras y embebido OEM. Las instalaciones totalmente aisladas requieren una configuracion separada.
- Latencia y throughput: no disponibles. La model card solo indica que la inferencia puede ejecutarse en un unico nucleo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tareas | Ejecucion en CPU | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| TAPe+ML v3.5 | Menos de 100.000 | Deteccion, segmentacion de instancias, clasificacion, seguimiento | Si, un nucleo de CPU | Propietaria | No; solo API y paquetes con licencia |
| YOLOv8n (Ultralytics) | Aproximadamente 3,2 millones | Deteccion, segmentacion, clasificacion, pose | Si | AGPL-3.0 / comercial | Si, pesos publicos |
| YOLOv5n (Ultralytics) | Aproximadamente 1,9 millones | Deteccion | Si | GPL-3.0 / comercial | Si, pesos publicos |
| MobileNetV3-Small | Aproximadamente 2,5 millones | Clasificacion | Si | Apache 2.0 | Si, pesos publicos |

Nota: los datos de los modelos comparativos son valores de referencia ampliamente conocidos y no provienen de la informacion proporcionada; se incluyen solo como contexto orientativo. No se dispone de comparativas de rendimiento publicadas por Comexp.

## Limitaciones y advertencias

- Licencia propietaria: el uso comercial requiere plan de pago o acuerdo de licencia; los pesos no se distribuyen en el repositorio de Hugging Face.
- Sesgos conocidos: no disponibles. Al entrenarse sobre datos propios o especialistas, el comportamiento depende fuertemente de la distribucion de las imagenes de entrenamiento.
- Riesgo de falsos positivos y falsos negativos: la propia documentacion recomienda comprobar detecciones omitidas y falsas alarmas en imagenes no vistas, incluyendo baja iluminacion, oclusion parcial y escenas sin el objeto objetivo.
- Dependencia de la calidad del etiquetado: los modelos personalizados requieren decenas de imagenes etiquetadas por clase; anotaciones ruidosas degradan la deteccion.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje. No se documentan idiomas ni contexto textual.
- Despliegue aislado: las instalaciones totalmente aisladas (air-gapped) requieren una configuracion separada, no cubierta por el despliegue estandar.
- Ausencia de benchmarks publicos completos: la tabla de resultados de la model card no esta disponible en la informacion proporcionada, lo que impide validar el rendimiento frente a alternativas sin evaluacion propia.
- Versionado: la model card corresponde a TAPe+ML v3.5; no se documenta compatibilidad entre versiones ni politica de soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Comexp/tape-ml
- Perfil del autor en Hugging Face: https://huggingface.co/Comexp
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Comexp/TAPeML-Demo
- Open Model Marketplace: https://ml.comexp.net/marketplace
- Documentacion de API REST: https://ml.comexp.net/business/developers
- Descarga y despliegue local: https://ml.comexp.net/download
- Planes y precios: https://ml.comexp.net/plans
- Creacion de proyectos y entrenamiento: https://ml.comexp.net/create
- Conexion de camaras: https://ml.comexp.net/cameras
- Caso de estudio Night Eye: https://ml.comexp.net/blogs/from-night-vision-to-object-recognition-how-night-eye-added-computer-vision-with
- Referencia arXiv citada en los tags: arxiv:2609.20869 (no se ha podido verificar el contenido en la informacion proporcionada)
