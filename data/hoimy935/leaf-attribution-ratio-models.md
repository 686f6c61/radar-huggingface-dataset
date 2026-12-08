# hoimy935/leaf-attribution-ratio-models

## Resumen

`leaf-attribution-ratio-models` es una coleccion de 80 checkpoints de clasificacion de imagenes de enfermedades de plantas, publicada por hoimy935 (Hoai My Nguyen y Thu Le) como material reproducible del articulo *Leaf Attribution Ratio and Background Shortcuts in Compact Plant Disease Classifiers Trained on Field Images*. No es un modelo generativo ni un LLM: son pesos de tres arquitecturas convolucionales compactas (MobileNetV3-Small, ResNet-18 y EfficientNet-B0) entrenadas desde cero sobre pesos ImageNet de torchvision para clasificar 27 clases de enfermedades foliares.

El proposito de la publicacion no es ofrecer un clasificador listo para produccion, sino permitir la replicacion de un estudio sobre atajos de fondo (*background shortcuts*) en clasificadores de enfermedades de plantas. Los checkpoints cubren siete condiciones experimentales (imagen completa, aumento leaf-paste, control shape-paste, control CutMix, hojas eliminadas, fondo eliminado y solo geometria de caja), cada una con 5 semillas y hasta 3 arquitecturas, lo que permite auditar como cada modelo aprende a depender del contexto de fondo en lugar de la hoja.

El repositorio ocupa 2,0 GB, se distribuye bajo licencia MIT y esta etiquetado con `pytorch`, `image-classification`, `plant-disease` y `explainable-ai`. En el momento de la consulta no registra descargas ni likes, por lo que debe considerarse un artefacto de investigacion mas que un modelo de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales: MobileNetV3-Small, ResNet-18, EfficientNet-B0 (torchvision) |
| Parametros totales | No disponible en la informacion proporcionada (depende de la arquitectura; las tres son compactas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | No disponible (solo se publican pesos `state_dict` en PyTorch float) |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pt`), un `best.pt` por run |
| Clases de salida | 27 clases de enfermedad foliar |
| Condiciones experimentales | base, paste, shapepaste, cutmix, leafrm, bgrm, geom |
| Semillas por condicion | 0 a 4 |
| Hardware de entrenamiento | CUDA, RTX 4060 Laptop GPU |
| Version de torch | Registrada en `manifest.json` |
| Tamano del repositorio | 2,0 GB |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

Las tres arquitecturas son CNN estandar de torchvision: MobileNetV3-Small (bloques depthwise separables y SE), ResNet-18 (residuos basicos) y EfficientNet-B0 (compound scaling con bloques MBConv). Todas parten de pesos preentrenados en ImageNet y se reajustan a 27 clases de salida. El checkpoint publicado por run es el `state_dict` de la epoca con mejor exactitud de validacion, y `manifest.json` recoge dispositivo, version de torch, hiperparametros, exactitud de validacion y test, y el log de entrenamiento.

El diseno experimental es el nucleo del trabajo. La condicion `base` entrena con imagenes de campo completas; `paste` aplica un aumento leaf-paste; `shapepaste` y `cutmix` actuan como controles de aumento; y `leafrm`, `bgrm` y `geom` son pruebas de atajo (A1, A2, A3) en las que se eliminan hojas, se elimina el fondo o se conserva solo la geometria de la caja. Comparar el rendimiento entre estas condiciones permite medir cuanto depende el clasificador del fondo frente a la hoja. No se documenta en la informacion disponible el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Clasificacion de imagenes en 27 clases de enfermedad foliar a partir de fotografias de campo.
- Tres arquitecturas compactas intercambiables para comparar coste y precision.
- Cinco semillas por condicion para estimar varianza y robustez del entrenamiento.
- Condiciones de ablacion (`leafrm`, `bgrm`, `geom`) que permiten auditar atajos de fondo.
- Carga directa como `state_dict` de PyTorch con `build_model` del repositorio de codigo.
- Reproduccion de las analisis del articulo reubicando las carpetas bajo `results/runs/`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision, no un modelo de lenguaje.

## Casos de uso

- Reproduccion de investigacion: cargar los 80 checkpoints y recalcular exactitudes de validacion y test para verificar los resultados del articulo sobre atajos de fondo.
- Auditoria de sesgo de contexto: comparar `base` frente a `leafrm` y `bgrm` para cuantificar cuanto baja la exactitud cuando se elimina la hoja o el fondo, identificando clasificadores que dependen del entorno de captura.
- Seleccion de backbone para despliegue en campo: usar MobileNetV3-Small, ResNet-18 y EfficientNet-B0 como candidatos y elegir el que mejor equilibra exactitud y coste en el dispositivo objetivo.
- Estudio de tecnicas de aumento: contrastar `paste`, `shapepaste` y `cutmix` para decidir que aumento reduce mas la dependencia del fondo sin degradar la exactitud.
- Docencia en vision por computador: emplear los checkpoints como ejemplo reproducible de entrenamiento con semillas multiples y registro de hiperparametros en `manifest.json`.
- Base para un clasificador de enfermedades foliares en prototipos: reutilizar los pesos de una condicion concreta y reajustar sobre un dataset propio de 27 clases o menos, siempre que se respete la licencia MIT.
- Analisis de explicabilidad: combinar los checkpoints con tecnicas de atribucion (Grad-CAM, mapas de saliencia) para contrastar las condiciones de ablacion con las regiones que el modelo realmente usa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que `manifest.json` contiene exactitud de validacion y test por run, pero no se incluyen cifras concretas en la informacion proporcionada, por lo que no se presentan numeros.

## Requisitos de hardware

- VRAM estimada para inferencia: reducida, ya que las tres arquitecturas son compactas; para un lote pequeno en float32 basta con una GPU de gama baja, aunque no se proporciona una cifra exacta en la informacion disponible.
- GPU recomendadas: cualquier GPU CUDA moderna; el entrenamiento original se realizo en una RTX 4060 Laptop GPU, lo que indica que el reentrenamiento cabe en hardware de consumo.
- GPU de consumo: si, MobileNetV3-Small, ResNet-18 y EfficientNet-B0 caben en GPU de consumo e incluso en CPU para inferencia por imagen.
- Opciones de despliegue: PyTorch nativo mediante `torch.load` y `build_model`; exportacion a TorchScript u ONNX no documentada en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leaf-attribution-ratio-models (este) | No disponible (CNN compactas) | Imagenes de campo, 27 clases | Clasificacion de enfermedad foliar | MIT | Hugging Face, 80 checkpoints |
| MobileNetV3-Small (torchvision) | No disponible | Imagenes ImageNet | Clasificacion general | BSD-3-Clause | torchvision |
| ResNet-18 (torchvision) | No disponible | Imagenes ImageNet | Clasificacion general | BSD-3-Clause | torchvision |
| EfficientNet-B0 (torchvision) | No disponible | Imagenes ImageNet | Clasificacion general | BSD-3-Clause | torchvision |

La comparativa se limita a las arquitecturas base, ya que no se dispone de otros modelos de clasificacion de enfermedades foliares en la informacion proporcionada. Las tres alternativas son clasificadores genericos de ImageNet, no especializados en dominio agricola.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Solo reconoce 27 clases de enfermedad foliar; cualquier otra especie o patologia queda fuera del espacio de etiquetas.
- Entrenado sobre un dataset concreto de imagenes de campo; el rendimiento puede degradarse en condiciones de captura, iluminacion o camaras distintas.
- Riesgo de atajo de fondo documentado por el propio articulo: los clasificadores pueden apoyarse en el entorno en lugar de la hoja, lo que compromete la generalizacion.
- No se documenta en la informacion disponible el tamano del dataset, la composicion por clase ni el desbalance, lo que dificulta estimar sesgos.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias del autor.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por la comunidad.
- Los pesos se publican como `state_dict` crudo; requieren el codigo del repositorio de GitHub (`build_model`) para cargarse correctamente.
- No se proporcionan cifras de latencia, throughput ni cuantizaciones listas para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoimy935/leaf-attribution-ratio-models
- Dataset: https://huggingface.co/datasets/hoimy935/leaf-attribution-ratio-data
- Codigo y resultados por imagen: https://github.com/hoaimyn05/leaf-attribution-ratio
- Articulo de referencia: *Leaf Attribution Ratio and Background Shortcuts in Compact Plant Disease Classifiers Trained on Field Images* (Hoai My Nguyen, Thu Le) — enlace no disponible en la informacion proporcionada.
