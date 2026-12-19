# GlucoseDao/face-age-dinov3

## Resumen

face-age-dinov3 es un modelo de estimacion de edad aparente a partir de una fotografia de rostro, desarrollado por GlucoseDAO como parte de su coleccion GlucoSuite. Se trata de un fine-tune de DINOv3 ConvNeXt-tiny (28 M de parametros) de Meta, destilado a partir de un profesor diez veces mayor: un fine-tune propio de DINOv3 ViT-L/16 sobre edad facial. El modelo recibe una imagen RGB de 224x224 y devuelve un unico valor float32 con la edad aparente en anos.

Su relevancia radica en que consigue una precision equivalente a la de su profesor (ViT-L/16, 1,2 GB) con un modelo de 111 MB en un unico archivo ONNX, pensado para ejecutarse en telefonos Android y relojes Wear OS dentro de la aplicacion GlucoWatch. Segun la model card, iguala o supera a MiVOLO v2 en AgeDB y APPA-REAL, y es mas estable cuando se aplican filtros de belleza tipicos de telefono movil (variacion media de -0,1 anos frente a -1,0 de MiVOLO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ConvNeXt-tiny (CNN) con cabeza lineal de regresion |
| Parametros totales | 28 M (encoder ConvNeXt-tiny) mas una capa lineal |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 224x224) |
| Tipos de cuantizacion | no disponible (formato ONNX, opset 17, 111 MB) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | dinov3-license (other) |
| Formato de pesos | ONNX (un unico archivo, 111 MB) |

## Arquitectura y entrenamiento

El modelo parte de facebook/dinov3-convnext-tiny-pretrain-lvd1689m, un encoder ConvNeXt-tiny preentrenado por Meta (arXiv 2508.10104). Sobre la salida pooled del encoder se anade una capa lineal que regresiona la edad en anos. El proceso de entrenamiento es una destilacion: GlucoseDAO fine-tuneo primero un DINOv3 ViT-L/16 sobre edad facial y despues destilo ese profesor (1,2 GB) en el ConvNeXt-tiny (111 MB), obteniendo una precision practicamente identica con una decima parte del tamano. La normalizacion de la imagen esta integrada dentro del grafo ONNX.

El conjunto de entrenamiento consta de 349.174 rostros, con un 10 % de cada conjunto reservado por persona o foto para vigilancia del entrenamiento. Las fuentes citadas incluyen B3FD (173.893 rostros, IMDB-WIKI y CACD re-limpiados, etiquetas derivadas de fecha de nacimiento y ano de la foto), IMDB-WIKI (82.066 rostros con etiquetas ruidosas) y AFAD (57.090 rostros de 80 px o mas). Se excluyeron del entrenamiento los rostros identicos a imagenes de validacion o test de APPA-REAL y los que parecen la misma persona. No se menciona uso de RLHF ni DPO, al tratarse de una tarea de regresion supervisada.

## Capacidades

- Estimacion de edad aparente a partir de una unica foto de rostro, devolviendo un valor continuo en anos.
- Entrada fija: tensor float32 [N, 3, 224, 224] RGB en rango 0..1, con redimensionado bilineal del lado corto a 345 y recorte central de 224x224 (el 65 % central de la imagen).
- Salida: tensor float32 [N, 1] con la edad en anos.
- Ejecucion on-device en telefonos Android y Wear OS mediante ONNX (opset 17).
- Robustez frente a filtros de belleza de telefono movil (piel suavizada, brillo, tono calido).
- Incluye reference.png y reference.json (salida esperada 26,6 ± 0,5) para verificar que la aplicacion prepara y ejecuta el modelo correctamente.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo de vision de proposito unico.

## Casos de uso

- Aplicacion movil de bienestar y curiosidad: el modelo esta disenado para GlucoWatch (Android y Wear OS), donde el usuario se hace una selfie y compara su edad aparente con la real ("mi cara parece 4 anos mas joven"). Su tamano de 111 MB y formato ONNX lo hacen adecuado para inferencia local sin conexion.
- Verificacion de integracion en pipelines moviles: el par reference.png/reference.json permite validar que el preprocesado (redimensionado, recorte central, normalizacion) y la ejecucion ONNX son correctos antes de desplegar en produccion.
- Analisis demografico agregado en estudios de imagen: al estimar edad aparente con un error medio de 4,52 anos en APPA-REAL, puede usarse para caracterizar distribuciones de edad percibida en conjuntos de fotos, siempre con las cautelas de sesgo por franja de edad.
- Filtrado o segmentacion aproximada de contenido por edad aparente en aplicaciones de moderacion o catalogacion de imagenes, aprovechando su ejecucion local y su bajo coste computacional.
- Comparacion de efectos de filtros o retoque fotografico: su estabilidad frente a filtros de belleza (-0,1 anos de variacion media) lo hace util para medir cuanto altera un filtro la edad percibida de un rostro.
- Prototipado e investigacion en estimacion de edad facial: como modelo pequeno y abierto (bajo licencia DINOv3) sirve de linea base rapida frente a modelos mayores como MiVOLO v2 o ViT-L/16.

## Benchmarks y rendimiento

Error medio en anos frente a la edad real, con intervalos de confianza del 95 %. Ninguno de los conjuntos de test fue usado en entrenamiento.

| Modelo | APPA-REAL test (1.978 rostros) | AgeDB (16.488 rostros) |
|---|---|---|
| face-age-dinov3 (este modelo) | 4,52 [4,32; 4,73], 67 % dentro de 5 anos | 5,45 |
| Profesor DINOv3 ViT-L/16 fine-tune (1,2 GB, no publicado) | 4,41 | 5,42 |
| Version anterior de este modelo | 4,68 | 5,60 |
| MiVOLO v2 | 4,61 | 5,65 |
| Personas juzgando las mismas fotos (edad aparente APPA) | 4,59 | no disponible |
| Predecir la edad media | 15,5 | 15,8 |

Comparaciones cara a cara: frente a MiVOLO, 0,20 anos mejor en AgeDB [0,14; 0,25] y practicamente igual en APPA-REAL (0,08 [-0,08; 0,23]); frente a la version anterior, mejor en ambos (APPA-REAL 0,17 [0,05; 0,30], AgeDB 0,15 [0,10; 0,20]); frente al profesor, igual en ambos.

Desglose por edad real en APPA-REAL: menores de 20, 3,8 anos de error (juzgados 3,3 mayores); 20 a 39, 4,1 (+1,4); 40 a 59, 4,8 (-0,8); 60 o mas, 7,2 (juzgados 5,3 mas jovenes). Con filtro de belleza tipico aplicado a cada rostro de test, la respuesta del modelo se desplaza -0,1 anos de media, frente a -1,0 de MiVOLO.

## Requisitos de hardware

- VRAM estimada: muy baja; el archivo ONNX pesa 111 MB y el encoder tiene 28 M de parametros, por lo que cabe holgadamente en cualquier GPU consumer y en memoria de telefono.
- GPU recomendadas: no requiere GPU dedicada; disenado para CPU/NPU de telefonos Android y relojes Wear OS. En servidor puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) con un consumo de memoria minimo.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo), integracion en GlucoWatch para Android/Wear OS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Error APPA-REAL | Error AgeDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| face-age-dinov3 | 28 M (111 MB ONNX) | 224x224 | 4,52 | 5,45 | dinov3-license | Publicado en HF |
| DINOv3 ViT-L/16 fine-tune (profesor) | ~300 M (1,2 GB) | 224x224 | 4,41 | 5,42 | dinov3-license | No publicado |
| MiVOLO v2 | no disponible | no disponible | 4,61 | 5,65 | no disponible | Publicado en HF (GlucoseDao/face-age-mivolo) |
| Version anterior de face-age-dinov3 | 28 M | 224x224 | 4,68 | 5,60 | dinov3-license | Sustituida por esta version |

El modelo ofrece practicamente la precision de su profesor ViT-L/16 con una decima parte del tamano, y supera a MiVOLO v2 en AgeDB manteniendose a la par en APPA-REAL, con mayor estabilidad ante filtros de belleza.

## Limitaciones y advertencias

- Sesgo por edad: como las personas y MiVOLO, tiende a juzgar mas jovenes a las personas mayores; en el grupo de 60 o mas el error sube a 7,2 anos (5,3 anos mas jovenes de media).
- No se ha medido el rendimiento en selfies reales de telefono, con poca luz, con gafas ni entre distintos tonos de piel.
- Riesgo de alucinacion o lectura erronea: es una lectura de curiosidad, no una medida de salud; la model card indica explicitamente que no es un dispositivo medico.
- Restricciones de licencia: usa la licencia DINOv3 de Meta (dinov3-license), no una licencia permisiva estandar; debe revisarse antes de uso comercial.
- Entrada rigida: requiere el preprocesado exacto (lado corto a 345, recorte central 224x224, normalizacion interna); un preprocesado distinto degrada los resultados.
- Modelo de proposito unico: no genera texto, no razona ni soporta instrucciones; solo devuelve un numero.
- Estado de investigacion: la model card lo describe como codigo de investigacion; su comprobacion dentro de la app GlucoWatch estaba en cola en el momento de publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/face-age-dinov3
- Modelo base DINOv3 ConvNeXt-tiny: https://huggingface.co/facebook/dinov3-convnext-tiny-pretrain-lvd1689m
- Profesor DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Paper DINOv3 (arXiv 2508.10104): https://arxiv.org/abs/2508.10104
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Repositorio glucosuite-ml: https://github.com/GlucoseDAO/glucosuite-ml
- Aplicacion GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Instrucciones de instalacion en telefono: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Ultima release de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- Coleccion GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
- MiVOLO v2 (comparativa): https://huggingface.co/GlucoseDao/face-age-mivolo
- Dataset APPA-REAL: https://chalearnlap.cvc.uab.cat/dataset/26/description/
- Dataset AgeDB: https://ibug.doc.ic.ac.uk/resources/agedb/
- Dataset B3FD: https://github.com/kbesenic/B3FD
- Dataset IMDB-WIKI: https://data.vision.ee.ethz.ch/cvl/rrothe/imdb-wiki/
- Dataset AFAD: https://afad-dataset.github.io/
