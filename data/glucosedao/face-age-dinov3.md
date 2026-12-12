# GlucoseDao/face-age-dinov3

## Resumen

Face-age-dinov3 es un modelo de estimación de edad aparente a partir de una fotografía de rostro, desarrollado por GlucoseDao (glucosuite-ml) como parte del ecosistema GlucoWatch para Android y Wear OS. Se trata de un fine-tune del encoder DINOv3 ConvNeXt-tiny de Meta (2025, arXiv 2508.10104) al que se le ha añadido una cabeza lineal de regresión sobre la salida pooled, empaquetado en un único archivo ONNX de 111 MB pensado para ejecutarse en el propio dispositivo (on-device).

El modelo resuelve una tarea concreta: dado un recorte facial de 224 x 224 píxeles, devuelve la edad aparente en años. Su interés técnico reside en que iguala la precisión de MiVOLO v2 (4,68 frente a 4,63 años de error medio en APPA-REAL) y, según el autor, es más estable frente a los filtros de belleza típicos de los smartphones: con filtro activado la predicción se desplaza solo -0,1 años de media, frente a -1,0 de MiVOLO v2.

El modelo se publica como código de investigación y no como dispositivo médico. La licencia de los pesos deriva de DINOv3 y los conjuntos de datos de entrenamiento (IMDB-WIKI, UTKFace, LAGENDA, APPA-REAL, FG-NET) arrastran términos propios, varios de ellos solo para investigación o uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ConvNeXt-tiny (encoder) + cabeza lineal de regresión sobre salida pooled |
| Parametros totales | 28 M (encoder ConvNeXt-tiny) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 x 224) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX float32) |
| Idiomas soportados | no disponible (entrada únicamente visual) |
| Licencia | DINOv3 License (license_name: dinov3-license) |
| Formato de pesos | ONNX (opset 18, 111 MB) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder ConvNeXt-tiny preentrenado de DINOv3 (facebook/dinov3-convnext-tiny-pretrain-lvd1689m) y le añade una única capa lineal sobre la salida pooled para regresar la edad en años. La entrada es un tensor float32 `[N, 3, 224, 224]` en RGB con valores en 0..1: la imagen se redimensiona por el lado corto a 280 píxeles con interpolación bilineal y se recorta el centro de 224 x 224 (el 80 % central de la imagen). La normalización está incluida dentro del grafo ONNX. La salida es `age_years`, float32 `[N, 1]`.

El fine-tune se realizó sobre 118.569 rostros procedentes de cinco conjuntos abiertos: IMDB-WIKI (82.066 caras, etiquetas de edad ruidosas derivadas de fecha de nacimiento y año de la foto), UTKFace (21.338), LAGENDA (10.662), APPA-REAL train (3.592) y FG-NET (911). Se entrenó durante ocho épocas con pérdida L1, optimizador AdamW, recortes y volteos aleatorios, y aplicando un filtro de belleza sintético al 30 % de las caras. Se reservó un 10 % de cada conjunto, dividido por persona o por foto, para monitorizar el entrenamiento. Además, se excluyeron del entrenamiento las caras idénticas a las de validación/test de APPA-REAL y las que parecían de la misma persona. El script de entrenamiento es `scripts/faceage_finetune.py` (commit d0bb341) del repositorio glucosuite-ml.

## Capacidades

- Regresión de edad aparente a partir de un recorte facial: devuelve un valor continuo en años.
- Robustez frente a filtros de belleza de smartphone (suavizado de piel, brillo, tono cálido), con un desplazamiento medio de -0,1 años.
- Ejecución on-device: empaquetado como ONNX único de 111 MB, sin dependencias de servidor.
- Integración con la app GlucoWatch para Android y Wear OS mediante el flujo "Any model → Add a model → On this phone".
- Verificación de integración mediante `reference.png` (imagen sintética sin persona) y `reference.json` (valor esperado 20,5 ± 0,5), que comprueba que la app prepara y ejecuta correctamente el modelo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de una sola tarea.

## Casos de uso

- Comparador de edad aparente en apps de bienestar: el modelo permite mostrar al usuario la diferencia entre su edad real y la que aparenta su rostro ("mi cara parece 4 años más joven"), aprovechando su salida continua en años y su bajo coste de inferencia en el dispositivo.
- Filtro de estabilidad en apps con cámara: al desplazarse solo -0,1 años con filtros de belleza activados, es adecuado para aplicaciones donde el usuario aplica filtros antes de la captura y se necesita una lectura consistente.
- Integración en GlucoWatch (Android/Wear OS): el modelo está empaquetado para cargarse directamente desde el teléfono mediante el flujo de modelos locales de la app, sin conexión a red.
- Prototipado de investigación en estimación de edad aparente: sirve como línea base reproducible (script de entrenamiento y de evaluación publicados) para comparar contra MiVOLO v2 u otros estimadores.
- Demos educativas de visión por computador: el archivo ONNX único de 111 MB y la imagen de referencia sintética permiten verificar pipelines de preprocesado en cualquier runtime compatible con ONNX opset 18.
- Aplicaciones de análisis de sesgo demográfico: al estar entrenado sobre varios conjuntos etiquetados, puede usarse para estudiar el comportamiento del modelo por franjas de edad (el autor reporta un error de 7,2 años en mayores de 60, con sesgo hacia "más jóvenes").

## Benchmarks y rendimiento

Error medio en años frente a la edad real, sobre conjuntos no vistos en entrenamiento:

| Modelo | APPA-REAL test (1.978 caras) | AgeDB (16.488 caras) |
|---|---|---|
| face-age-dinov3 | 4,68 [4,49; 4,89]; 65 % dentro de 5 años | 5,60 [5,52; 5,67] |
| MiVOLO v2 | 4,63 | 5,65 (5,51 con cara completa) |
| Personas juzgando las mismas fotos (edad aparente de APPA) | 4,59 | no disponible |
| Predicción de la edad media | 15,5 | 15,8 |

Desglose por edad real en APPA-REAL: menores de 20, 3,9 años de error (juzgados 3,2 más mayores); 20-39, 4,4 (+1,0); 40-59, 4,9 (-1,4); 60 o más, 7,2 (juzgados 5,2 más jóvenes). Con filtro de belleza aplicado a todas las caras de test, el desplazamiento es de -0,1 años de media (-1,5 en mayores de 60), frente a -1,0 (-2,6 en mayores de 60) de MiVOLO v2. El autor indica que la diferencia con MiVOLO v2 está dentro de una décima de año en ambos conjuntos y que los intervalos del 95 % incluyen el cero, por lo que ambos modelos empatan.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX ocupa 111 MB en float32; en GPU el consumo es mínimo (por debajo de 1 GB incluyendo buffers de activación para lotes pequeños).
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar el modelo con latencia muy baja para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos ~0,5 GB de memoria libre; también en CPU y en NPU móviles mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (principal, opset 18), integración nativa en la app GlucoWatch para Android y Wear OS. No se distribuyen pesos en otros formatos (GGUF, safetensors) en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Error APPA-REAL | Error AgeDB | Licencia | Formato |
|---|---|---|---|---|---|---|
| face-age-dinov3 | 28 M | 224 x 224 | 4,68 años | 5,60 años | DINOv3 License | ONNX |
| MiVOLO v2 (GlucoseDao/face-age-mivolo) | no disponible | no disponible | 4,63 años | 5,65 años (5,51 con cara completa) | no disponible | no disponible |
| Personas (edad aparente APPA) | no aplica | no aplica | 4,59 años | no disponible | no aplica | no aplica |
| Predicción de la media | no aplica | no aplica | 15,5 años | 15,8 años | no aplica | no aplica |

## Limitaciones y advertencias

- No es un dispositivo médico: el propio autor lo describe como una lectura de curiosidad, no una medida de salud.
- Sesgo por franja de edad: en mayores de 60 el error sube a 7,2 años y el modelo tiende a juzgarlos más jóvenes (5,2 años de media).
- Sin medir en condiciones reales: no se ha evaluado el comportamiento con selfies de móvil, luz pobre, gafas o distintas tonalidades de piel.
- Riesgo de alucinación implícito en la tarea: al ser una regresión continua, siempre devuelve un valor de edad aunque la imagen no contenga un rostro claro (la imagen de referencia sintética sin persona produce 20,5 ± 0,5).
- Licencia restrictiva: los pesos derivan de DINOv3 y se distribuyen bajo la DINOv3 License; los conjuntos de entrenamiento (IMDB-WIKI, UTKFace, LAGENDA, APPA-REAL, FG-NET) tienen términos propios, varios solo para investigación o uso no comercial. El uso comercial requiere revisión legal específica.
- Dependencia de un preprocesado concreto: el recorte central del 80 % y la normalización interna del grafo condicionan los resultados; desviarse del pipeline documentado puede degradar la precisión.
- Idiomas: no aplica, pero tampoco hay evaluación de sesgos culturales o demográficos más allá de la franja de edad.
- Estado del proyecto: el check del modelo dentro de la app GlucoWatch está en cola según la model card, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/face-age-dinov3
- Modelo base DINOv3 ConvNeXt-tiny: https://huggingface.co/facebook/dinov3-convnext-tiny-pretrain-lvd1689m
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Repositorio glucosuite-ml: https://github.com/GlucoseDAO/glucosuite-ml
- Script de entrenamiento (commit d0bb341): https://github.com/GlucoseDAO/glucosuite-ml/commit/d0bb341
- Script de evaluación AgeDB (commit 490abc7): https://github.com/GlucoseDAO/glucosuite-ml/commit/490abc7
- Script de empaquetado ONNX (commit 38cbd2b): https://github.com/GlucoseDAO/glucosuite-ml/commit/38cbd2b
- App GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Última release de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Instrucciones de instalación: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- Colección GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
- Modelo comparable MiVOLO v2: https://huggingface.co/GlucoseDao/face-age-mivolo
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Dataset APPA-REAL: https://chalearnlap.cvc.uab.cat/dataset/26/description/
- Dataset AgeDB: https://ibug.doc.ic.ac.uk/resources/agedb/
- Dataset IMDB-WIKI: https://data.vision.ee.ethz.ch/cvl/rrothe/imdb-wiki/
- Dataset UTKFace: https://susanqq.github.io/UTKFace/
- Dataset LAGENDA: https://wildchlamydia.github.io/lagenda/
- Dataset FG-NET: https://yanweifu.github.io/FG_NET_data/
