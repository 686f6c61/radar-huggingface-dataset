# larsrefs/prism-eomt-sky

## Resumen

`larsrefs/prism-eomt-sky` es un modelo de segmentacion de cielo (sky mask) exportado a ONNX para su uso en la aplicacion de fotografia Prism. Se trata de una derivacion del modelo base `tue-mps/coco_panoptic_eomt_base_640_2x`, un EoMT (Encoder-only Mask Transformer) desarrollado por el Mobile Perception Systems Lab de la Universidad Tecnica de Eindhoven (TU/e) y presentado en el paper "Your ViT is Secretly an Image Segmentation Model" (CVPR 2025).

El modelo original realiza segmentacion panoptica sobre COCO, pero esta exportacion reduce la salida a una unica probabilidad por celda: la probabilidad de que cada region de la imagen corresponda a la clase "sky-other-merged" (id 119 de COCO). El resultado es un mapa de 160x160 valores que permite separar el cielo del resto de la escena, una tarea habitual en aplicaciones de edicion fotografica como reemplazo de cielo o ajustes selectivos.

Su relevancia practica radica en que ofrece una inferencia ligera y portable (formato ONNX, opset 17) con una fidelidad numerica verificada frente al modelo PyTorch original (diferencia maxima de 1,7e-5 en la probabilidad de cielo sobre seis fotografias de prueba). El repositorio ocupa aproximadamente 0,4 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EoMT (Encoder-only Mask Transformer) basado en ViT; exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640x640) |
| Tipos de cuantizacion | no disponible (el tag de modelo base indica una variante cuantizada del original, pero no se detallan los tipos) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, exportado con TorchScript exporter) |

## Arquitectura y entrenamiento

El modelo deriva de EoMT, una arquitectura encoder-only que reinterpreta un Vision Transformer (ViT) como modelo de segmentacion sin necesidad de un decoder separado. En lugar de anadir cabezas de decodificacion complejas, EoMT introduce un conjunto de queries aprendidas dentro del propio encoder, de modo que las representaciones del ViT se transforman directamente en predicciones de mascaras y clases. El modelo base fue entrenado sobre el dataset COCO para segmentacion panoptica.

Esta exportacion concreta no reentrena el modelo: toma los pesos de `tue-mps/coco_panoptic_eomt_base_640_2x` (revision `1ac497947a2410fdb05279c5907c5209af37b9f1`) y los exporta a ONNX. La salida se reduce a una sola tensor `sky_prob` de forma [1, 160, 160], calculada como la suma sobre queries de `softmax(class)[sky] × sigmoid(mask)` para la clase COCO "sky-other-merged" (id 119). La entrada es `pixel_values` de forma [1, 3, 640, 640] en float32, normalizada con estadisticas de ImageNet, con el lado largo escalado a 640 y relleno con ceros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de segmentacion).

## Capacidades

- Segmentacion de cielo: genera un mapa de probabilidad de 160x160 indicando la probabilidad de cielo por celda.
- Procesamiento de imagen: acepta imagenes RGB de 640x640 normalizadas con ImageNet.
- Inferencia portable: formato ONNX opset 17, ejecutable en multiples runtimes (ONNX Runtime, etc.).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Reemplazo de cielo en edicion fotografica: la aplicacion Prism usa el mapa `sky_prob` para generar una mascara de cielo y sustituir el fondo en fotos de paisajes; la salida por celda permite aplicar transiciones suaves en los bordes.
- Ajustes selectivos de exposicion y color: al disponer de una probabilidad por pixel, se pueden aplicar curvas de color o niveles unicamente a la region del cielo sin afectar al resto de la imagen.
- Segmentacion previa en pipelines de vision: como etapa de preprocesado en aplicaciones que necesitan separar cielo y suelo antes de tareas como deteccion de horizonte o estimacion de iluminacion.
- Filtros creativos en apps moviles: al ser un modelo ONNX ligero (repo de 0,4 GB), puede desplegarse en dispositivos con recursos limitados para aplicar efectos de cielo en tiempo real.
- Automatizacion de recortes en lotes de imagenes: procesar grandes volumenes de fotografias para clasificar o enmascarar el cielo en tareas de catalogacion.
- Integracion en herramientas de diseno grafico: proporcionar una mascara de cielo como capa base para composiciones o montajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de fidelidad reportada es la comparacion del export ONNX frente al modelo PyTorch original sobre seis fotografias, con una diferencia maxima de 1,7e-5 en la probabilidad de cielo. No se proporcionan metricas de IoU, mAP ni tiempos de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,4 GB y la entrada es una imagen de 640x640, por lo que el consumo deberia ser moderado, pero no se especifica.
- GPU recomendadas: no disponible. Al ser un modelo ONNX de tamano reducido, es compatible con GPUs consumer y con ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque no se confirma con datos.
- Opciones de despliegue: ONNX Runtime (formato nativo), y potencialmente conversiones a otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| larsrefs/prism-eomt-sky | no disponible | imagen 640x640 | Segmentacion de cielo (ONNX) | MIT | Hugging Face |
| tue-mps/coco_panoptic_eomt_base_640_2x | no disponible | imagen 640x640 | Segmentacion panoptica COCO | MIT | Hugging Face |
| Otros modelos de segmentacion de cielo | no disponible | no disponible | Segmentacion de cielo | no disponible | no disponible |

El unico comparable directo identificado es el modelo base `tue-mps/coco_panoptic_eomt_base_640_2x`, del que esta exportacion deriva y que ofrece segmentacion panoptica completa en lugar de una unica clase. No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo solo predice la clase "sky-other-merged" de COCO; no segmenta otras clases ni proporciona mascaras panopticas completas.
- La salida es un mapa de 160x160, por lo que la resolucion de la mascara es limitada y puede requerir interpolacion para imagenes de alta resolucion.
- La entrada debe ser exactamente 640x640, normalizada con ImageNet y con relleno de ceros en el lado largo; un preprocesado incorrecto degradara la calidad de la mascara.
- No se han publicado evaluaciones de sesgo ni de robustez en condiciones de iluminacion, clima o dominios fuera de COCO.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir falsos positivos en regiones que se parezcan al cielo (superficies brillantes, agua, nieve).
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion; el modelo base es copyright 2025 del Mobile Perception Systems Lab de TU/e.
- Caveat para produccion: el modelo fue verificado solo sobre seis fotografias; se recomienda una validacion mas amplia antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 1 like, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/larsrefs/prism-eomt-sky
- Modelo base: https://huggingface.co/tue-mps/coco_panoptic_eomt_base_640_2x
- Paper EoMT: "Your ViT is Secretly an Image Segmentation Model" (CVPR 2025), autores Kerssies, Cavagnero, Hermans, Norouzi, Averta, Leibe, Dubbelman y de Geus
- Repositorio del modelo base: no disponible en la informacion proporcionada
