# aadamnp2004/smartsketch-pix2pix

## Resumen

SmartSketch pix2pix es un generador de imagenes basado en la arquitectura pix2pix (U-Net condicional con discriminador PatchGAN en entrenamiento) desarrollado por el usuario aadamnp2004. Su proposito concreto es la traduccion de bocetos a retratos fotorrealistas: recibe un dibujo a lapiz y devuelve una cara sintetizada, siguiendo el paradigma de traduccion imagen-a-imagen condicionada. El modelo se distribuye exclusivamente en formato ONNX, en modo evaluacion, lo que facilita su integracion en pipelines de inferencia sin depender de frameworks de entrenamiento.

El modelo se ha entrenado sobre el dataset CUFS (CUHK Face Sketch), un corpus academico clasico de pares boceto-fotografia de rostros humanos. La entrada es un tensor float32 de forma (1, 3, 256, 256) con valores normalizados en el rango [-1, 1], y la salida es un tensor de la misma forma con la cara generada. No se trata de un modelo de lenguaje ni de un modelo fundacional: es una GAN pequeña y especializada, con un repositorio de apenas 0,2 GB.

Su relevancia es limitada pero clara en nichos concretos: demostraciones de traduccion boceto-foto, prototipos de herramientas artisticas, investigacion sobre GANs condicionales y ejemplos docentes de despliegue ONNX. No obstante, la ausencia de documentacion sobre metricas, composicion exacta del dataset, hiperparametros y limitaciones hace que deba tratarse como un artefacto experimental y no como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pix2pix: generador U-Net condicional (entrenado con discriminador PatchGAN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (solo se distribuye el grafo ONNX en float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | other (sin terminos especificados en la model card) |
| Formato de pesos | ONNX (modo eval) |

Otras especificaciones derivadas de la model card:

| Parametro | Valor |
|---|---|
| Entrada | tensor `sketch` de forma (1, 3, 256, 256), float32, rango [-1, 1] |
| Salida | tensor `face` de forma (1, 3, 256, 256), float32 |
| Resolucion nativa | 256 x 256 px |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | CUFS (sketch to face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno original de pix2pix (Isola et al., 2017): un generador U-Net con conexiones de salto entre encoder y decoder que recibe el boceto como condicionamiento y produce la imagen de salida, entrenado de forma adversaria contra un discriminador PatchGAN que evalua parches locales de 70x70 en lugar de la imagen completa. Este esquema favorece la fidelidad de texturas locales (piel, pelo, rasgos) a costa de coherencia global, un compromiso tipico en traduccion boceto-foto.

El entrenamiento se realizo sobre CUFS, un dataset de pares boceto-fotografia de rostros ampliamente usado en la literatura de sketch synthesis. La model card no especifica el numero de imagenes empleadas, el numero de epochs, la funcion de perdida exacta (L1 + adversaria, habitualmente), el tamaño del discriminador ni si se aplicaron aumentos de datos. Tampoco se documenta el proceso de exportacion a ONNX mas alla de indicar que se hizo en modo evaluacion. No se dispone de informacion sobre innovaciones tecnicas adicionales, decodificacion especulativa ni tecnicas de atencion.

## Capacidades

- Traduccion boceto-a-retrato: convierte un dibujo a lapiz de un rostro en una imagen fotorrealista de 256x256 px.
- Inferencia via ONNX Runtime: el grafo exportado permite ejecucion en CPU o GPU sin PyTorch.
- Entrada y salida deterministas en forma: tensor fijo (1, 3, 256, 256), lo que simplifica el despliegue.
- Normalizacion estandarizada: entrada en [-1, 1], compatible con el preprocesado habitual de pix2pix.
- No soporta tool calling, function calling ni agentes: es un modelo puramente generativo de imagenes.
- No dispone de capacidades multilingues ni de procesamiento de texto.
- No dispone de modo de razonamiento, vision general, audio ni otras modalidades.

## Casos de uso

- Prototipado de herramientas artisticas: un estudio de ilustracion puede integrar el modelo ONNX en una interfaz web para que el dibujante vea una previsualizacion fotorrealista de su boceto en tiempo real, aprovechando la forma fija de entrada y la ausencia de dependencias de PyTorch.
- Demostraciones docentes de GANs condicionales: en un curso de vision por computador, el modelo sirve para ilustrar el paradigma pix2pix, la exportacion a ONNX y la inferencia con ONNX Runtime sobre un caso concreto y reproducible.
- Investigacion en sintesis de bocetos: como linea base para comparar metodos mas recientes de sketch-to-face sobre CUFS, dado que reproduce el setup clasico de pix2pix.
- Generacion de avatares sinteticos de baja resolucion: en entornos controlados donde se necesiten retratos de 256x256 a partir de bocetos, por ejemplo para pruebas de interfaz o maquetas.
- Aumento de datos para reconocimiento facial: generar pares boceto-foto adicionales que amplien un corpus de entrenamiento, siempre que se valide la calidad de las muestras.
- Pipeline de previsualizacion en aplicaciones moviles: al ser un grafo ONNX ligero (repo de 0,2 GB), puede ejecutarse en dispositivos con ONNX Runtime Mobile para previsualizar retratos antes de un renderizado de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye FID, SSIM, PSNR, LPIPS ni comparaciones cuantitativas con otros metodos de sketch-to-face sobre CUFS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,2 GB) y la resolucion de 256x256, es previsible que quepa holgadamente en GPUs con 4 GB o menos, pero no se ha verificado.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT); una RTX 3060 o superior es mas que suficiente para esta carga.
- Cabe en GPU de consumo: si, con alta probabilidad, incluidas GTX 1650 o RTX 3050, aunque no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA/TensorRT), ONNX Runtime Web, ONNX Runtime Mobile; tambien es posible cargarlo desde PyTorch via `onnx2torch` si se necesita.
- Latencia y throughput estimados: no disponibles. Para una U-Net de 256x256 en una GPU moderna se espera del orden de milisegundos por imagen, pero es una estimacion no confirmada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolucion | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmartSketch pix2pix (este) | pix2pix U-Net + PatchGAN | 256x256 | CUFS | other | ONNX en HF |
| pix2pix original (Isola et al.) | pix2pix U-Net + PatchGAN | 256x256 | Multiples (facades, maps, edges) | BSD (codigo) | Repo oficial en GitHub |
| CycleGAN | GAN ciclo no apareado | 256x256 | Multiples | BSD (codigo) | Repo oficial en GitHub |
| Pix2PixHD | GAN multi-escala | 1024x2048 | Multiples | BSD (codigo) | Repo oficial en GitHub |

No se dispone de datos cuantitativos para comparar el rendimiento de SmartSketch pix2pix con estas alternativas; la comparacion se limita a arquitectura, resolucion y licencia.

## Limitaciones y advertencias

- Documentacion insuficiente: la model card no detalla hiperparametros, composicion del dataset, metrica de perdida ni resultados, lo que impide reproducir el entrenamiento o evaluar su calidad de forma objetiva.
- Licencia "other" sin terminos explicitos: no queda claro si se permite uso comercial, modificacion o redistribucion; debe contactarse con el autor antes de cualquier uso en produccion.
- Sesgos probables: al entrenarse sobre CUFS, el modelo hereda los sesgos demograficos del corpus (predominantemente rostros asiaticos en este dataset academico), lo que puede producir retratos poco representativos de otras poblaciones.
- Riesgo de artefactos y alucinacion visual: como toda GAN condicional, puede generar rasgos inexistentes en el boceto o distorsiones en zonas de bajo contraste.
- Resolucion fija de 256x256: no admite otras resoluciones sin reentrenamiento o interpolacion, lo que limita su uso en produccion grafica.
- Sin soporte de texto ni multilingue: no es un modelo de lenguaje y no debe evaluarse como tal.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion futura en los metadatos (2026-12-12): inconsistencia que sugiere que los metadatos del repositorio no son fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aadamnp2004/smartsketch-pix2pix
- Paper original de pix2pix (Isola et al., 2017): https://arxiv.org/abs/1611.07004
- Repositorio oficial de pix2pix: https://github.com/phillipi/pix2pix
- ONNX Runtime: https://onnxruntime.ai/
- Dataset CUFS (referencia academica, sin enlace oficial confirmado en la informacion disponible): no disponible
