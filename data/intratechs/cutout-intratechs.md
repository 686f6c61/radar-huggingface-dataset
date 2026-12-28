# intratechs/cutout-intratechs

## Resumen

`cutout-intratechs` es un modelo pequeno de segmentacion de imagen orientado a la eliminacion de fondo en dispositivos. Lo desarrolla Intratechs para su editor de fotografia y video ViCap, donde se ejecuta en Android y en iPhone con versiones anteriores a iOS 17. Su tarea es detectar el sujeto principal de una fotografia y separarlo del fondo generando una mascara binaria.

El modelo reutiliza la arquitectura U²-Net pequena (`u2netp`), pero se entrena desde inicializacion aleatoria con datos que permiten uso comercial, evitando los pesos y datasets de `u2netp` (DUTS-TR, derivado de ImageNet con restricciones no comerciales). Se distribuye como un unico fichero ONNX float32 de 4,59 MB, con entrada fija de 320x320 y salida de mascara con sigmoide.

La version actual es `v2-preview`, una compilacion interina mientras continua el entrenamiento. Es relevante porque ofrece una alternativa de licencia limpia y ejecutable en CPU para un caso de uso muy extendido (recorte automatico de sujetos), aunque sus pesos todavia no tienen licencia definida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U²-Net pequena (`u2netp`), reimplementada desde xuebinqin/U-2-Net |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 320x320 RGB) |
| Tipos de cuantizacion | no disponible (se distribuye en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen); la documentacion del repositorio incluye card en vietnamita e ingles |
| Licencia | pesos: all-rights-reserved-pending (sin licencia elegida aun); arquitectura: Apache 2.0 |
| Formato de pesos | ONNX (opset 17, operadores estandar), fichero `cutout-intratechs-v2-preview.onnx` de 4,59 MB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura U²-Net pequena (`u2netp`), una red de segmentacion saliente con estructura U anidada. La definicion de la arquitectura se reimplementa desde el repositorio oficial xuebinqin/U-2-Net, publicado bajo Apache License 2.0 (Qin et al., "U²-Net: Going Deeper with Nested U-Structure for Salient Object Detection", Pattern Recognition 106, 2020). El modelo no carga pesos preentrenados y no usa ningun otro modelo de segmentacion como profesor ni para generar etiquetas.

Los datos de entrenamiento proceden de Open Images V7 y COCO 2017 (anotaciones CC BY 4.0), filtrando imagenes que Flickr seguia listando como CC BY 2.0, CC BY 4.0 o CC0 a fecha de 2026-12-26, con verificacion individual. Se anaden renders 3D y fondos a partir de activos CC0 de Poly Haven, y objetos generados por un modelo de generacion de imagen sobre fondos transparentes, compuestos sobre fondos CC0. No se usan imagenes de DUTS, DUT-OMRON, ECSSD, HKU-IS, PASCAL-S, MSRA, SOD, DIS5K ni ImageNet, ni para entrenamiento ni para medicion. Las etiquetas de "sujeto principal" las construyo Intratechs a partir de las mascaras por objeto.

El entrenamiento de esta version: 50 epocas x 30.000 muestras, batch 32, tasa de aprendizaje de 1e-3 a 1e-5, semilla 20261226, PyTorch 2.16. El repositorio incluye un fichero `attribution/image-credits.csv` con unas 6.900 imagenes adicionales previstas para la siguiente ronda, por lo que la atribucion cubre mas datos de los que usa `v2-preview`.

## Capacidades

- Segmentacion saliente: detecta el sujeto principal de una fotografia y devuelve una mascara de probabilidad (sigmoide) a resolver con umbral 0.5.
- Eliminacion de fondo: genera recortes con canal alfa a partir de la mascara.
- Inferencia on-device en CPU: probado con ONNX Runtime 1.32 en CPU; 50,2 ms en un Apple M5 Pro con 4 hilos de CPU.
- Entrada fija de 320x320 RGB con preprocesado especifico: division por el maximo de la imagen, resta de `[0.485, 0.456, 0.406]` y division por `[0.229, 0.224, 0.225]`.
- Compatibilidad como sustituto directo de `u2netp.onnx` (mismos nombres de entrada `input` y salida `mask`, misma forma).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni dialogo multilingue: es exclusivamente un modelo de vision para segmentacion.
- Deteccion de ausencia de sujeto mejorada frente a `u2netp`: informa de sujeto cuando no lo hay en el 5% de los casos frente al 22% de `u2netp`.

## Casos de uso

- Recorte automatico de producto en apps de e-commerce: el modelo separa el articulo del fondo en 50 ms en CPU, lo que permite previsualizar el recorte en tiempo real en el movil antes de subir la ficha.
- Edicion de fotografia en Android y iOS antiguo: integracion en un editor como ViCap para aplicar fondos nuevos o efectos de desenfoque sobre la mascara generada, sin depender de APIs en la nube.
- Generacion de miniaturas con fondo transparente en pipelines por lotes: al ser un ONNX de 4,59 MB y operadores estandar, se puede ejecutar con ONNX Runtime en servidores sin GPU para procesar catalogos de imagenes.
- Composicion de imagenes sinteticas: el modelo fue entrenado tambien con renders 3D y objetos compuestos sobre fondos CC0, por lo que es adecuado para separar sujetos en imagenes generadas o renderizadas.
- Prototipado de funciones de segmentacion en aplicaciones web o de escritorio: al ser sustituto directo de `u2netp.onnx`, se puede sustituir el fichero en codigo existente sin cambiar el pipeline de inferencia.
- Filtrado previo en herramientas de moderacion o clasificacion de imagenes: la mascara permite aislar el sujeto principal antes de pasarlo a otro modelo, reduciendo el ruido de fondo; la tasa de falsos positivos de sujeto (5%) es mas baja que en `u2netp` (22%).
- Procesado de fotos de comida, personas y mascotas en apps de recetas o retoque: los IoU medidos son 88,0 en comida, 85,7 en personas y 83,9 en mascotas, superiores a `u2netp` en los tres casos.

## Benchmarks y rendimiento

Resultados medidos sobre 4.292 imagenes de validacion (3.255 fotos reales, 173 renders 3D, 764 objetos dibujados por IA compuestos sobre fondos CC0 y 100 imagenes sin sujeto):

| Metrica | `u2netp` | v2-preview |
|---|---|---|
| IoU global | 85,48 | 87,38 |
| Boundary F-score (banda de 3 px) | 78,68 | 78,16 |
| MAE | 5,68 | 5,00 |
| Informa de sujeto cuando no lo hay | 22% | 5% |
| Omite un sujeto presente | 0,12% | 0,14% |
| IoU, sujeto menor del 10% de la imagen | 84,01 | 79,92 |
| IoU, sujeto de color similar al fondo | 81,81 | 84,46 |
| IoU, personas / productos / comida / mascotas | 83,5 / 84,5 / 81,7 / 83,8 | 85,7 / 88,1 / 88,0 / 83,9 |

El modelo supera a `u2netp` en 48 de 69 metricas y queda por detras en 21. El conjunto de validacion procede de las mismas fuentes que los datos de entrenamiento, lo que favorece a este modelo frente a `u2netp`. Latencia: 50,2 ms en Apple M5 Pro con 4 hilos de CPU (`u2netp`: 50,5 ms).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo es de 4,59 MB en float32 y esta pensado para ejecucion en CPU.
- GPU recomendadas: no aplica; no se documenta ejecucion en GPU.
- Cabe en cualquier dispositivo con CPU moderna: Android, iPhone anteriores a iOS 17 y ordenadores de escritorio; el autor reporta 50,2 ms en un Apple M5 Pro con 4 hilos.
- Opciones de despliegue: ONNX Runtime (probado con la version 1.32 en CPU); al usar operadores estandar de opset 17, es compatible con otros runtimes ONNX.
- Latencia y throughput: 50,2 ms por imagen de 320x320 en CPU (Apple M5 Pro, 4 hilos); no se publican datos de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cutout-intratechs` v2-preview | no disponible (ONNX de 4,59 MB) | 320x320 RGB | IoU 87,38; MAE 5,00; 50,2 ms en CPU | Pesos: all-rights-reserved-pending; arquitectura Apache 2.0 | Hugging Face (`intratechs/cutout-intratechs`) |
| `u2netp` (xuebinqin/U-2-Net) | no disponible | 320x320 RGB | IoU 85,48; MAE 5,68; 50,5 ms en CPU | Pesos entrenados con DUTS-TR (uso no comercial segun el autor); arquitectura Apache 2.0 | Repositorio U-2-Net y distribuciones de terceros |
| U²-Net completa | no disponible | no disponible | no disponible en la informacion proporcionada | Arquitectura Apache 2.0 | Repositorio U-2-Net |
| Otros modelos de segmentacion saliente | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a `u2netp`, que es el modelo de referencia usado por el autor. No hay datos en la informacion proporcionada sobre alternativas como IS-Net, BiRefNet o MODNet.

## Limitaciones y advertencias

- Version interina: `v2-preview` es una compilacion provisional; el entrenamiento sigue en curso y una version posterior la sustituira.
- Sujetos pequenos: con sujetos menores del 10% de la imagen, el IoU es unos 4 puntos inferior a `u2netp` (79,92 frente a 84,01) y omite el sujeto mas a menudo (1,07% frente a 0,36%).
- Escenas recargadas: en pruebas propias con fotos de spa y productos tiende a incluir objetos vecinos (una bandeja, una toalla, a veces una pared) y puede dejar zonas semitransparentes.
- Bordes: entre 0,2 y 3 puntos por detras de `u2netp` en personas, mascotas, vehiculos y renders 3D; Boundary F-score global 78,16 frente a 78,68.
- Limitaciones heredadas de `u2netp`: selecciona un solo sujeto o grupo, y el pelo, pelaje, cristal, humo y tejidos finos quedan con bordes bastos. La mascara es de 320x320, por lo que la calidad del borde en fotos grandes depende del postprocesado propio.
- Riesgo de alucinacion de mascara: aunque la tasa de reportar sujeto sin que lo haya baja al 5%, sigue existiendo; en imagenes sin sujeto puede generar una mascara espuria.
- Licencia: los pesos no tienen licencia elegida; hasta que se anada una al repositorio, todos los derechos estan reservados, lo que impide su uso comercial. La arquitectura es Apache 2.0. Es obligatorio conservar `NOTICE` y la carpeta `attribution/` junto al modelo en cualquier distribucion.
- El conjunto de validacion procede de las mismas fuentes que los datos de entrenamiento, por lo que las cifras pueden sobrestimar el rendimiento en imagenes fuera de esa distribucion.
- El repositorio no incluye imagenes de entrenamiento; las referencias a `so-sanh/` y `du-lieu/` en `NOTICE` corresponden al espacio de trabajo del entrenamiento y no forman parte del repositorio.
- Sesgos conocidos: no se documentan sesgos demograficos o geograficos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intratechs/cutout-intratechs
- Repositorio de la arquitectura U-2-Net: https://github.com/xuebinqin/U-2-Net
- Paper de U²-Net (Qin et al., Pattern Recognition 106, 2020): no disponible como enlace en la informacion proporcionada
- Poly Haven (activos CC0 usados en entrenamiento): https://polyhaven.com
- Ficheros del repositorio: `cutout-intratechs-v2-preview.onnx`, `metrics-v2-preview.json`, `MODEL_CARD.vi.md`, `NOTICE`, `attribution/image-credits.csv`, `attribution/polyhaven-cc0-assets.csv`, `licenses/APACHE-2.0.txt`, `sha256.txt`
