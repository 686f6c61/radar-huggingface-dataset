# fastforks/mmseg

## Resumen

fastforks/mmseg es un contenedor de variantes de segmentación semántica basadas en los checkpoints clásicos de mmsegmentation sobre el dataset ADE20K. No se trata de un modelo único, sino de un paquete que agrupa cinco arquitecturas convolucionales de referencia: FCN, PSPNet, DeepLabV3 y DeepLabV3+ sobre ResNet-101 dilatado con output stride 8, y HRNetV2-W48 con cabeza FCN. El autor del repositorio es el usuario fastforks, que publica la model card y el código de integración, mientras que los pesos originales pertenecen al proyecto open-mmlab/mmsegmentation.

El repositorio no aloja pesos: fastforks descarga los ficheros `.pth` originales desde los enlaces de OpenMMLab y verifica su integridad mediante SHA-256. Esto lo convierte en una capa de empaquetado reproducible con dos backends de ejecución (`portable` y `kernels`) que eliminan la dependencia de mmseg y mmcv, facilitando el despliegue en entornos PyTorch modernos.

La relevancia actual reside en ofrecer segmentación semántica densa con redes convolucionales clásicas, bien conocidas y estables, sin el coste de dependencias heredadas. Cada variante segmenta una imagen RGB en 150 clases de ADE20K, devolviendo logits por píxel, y acepta entradas de cualquier tamaño H x W mayor o igual a 1, con pruebas documentadas hasta 3000x4000 píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: FCN, PSPNet, DeepLabV3, DeepLabV3+ (ResNet-101 dilatado, output stride 8) y HRNetV2-W48 con cabeza FCN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de cualquier H x W >= 1 |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); no se documentan otras |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (código y pesos de las variantes) |
| Formato de pesos | `.pth` (PyTorch, descargados desde OpenMMLab); el repo no aloja pesos |

## Arquitectura y entrenamiento

Las cinco variantes son redes convolucionales de segmentación semántica. FCN, PSPNet, DeepLabV3 y DeepLabV3+ emplean un backbone ResNet-101 con convoluciones dilatadas y output stride 8, mientras que HRNetV2-W48 usa una arquitectura de resolución múltiple en paralelo con cabeza FCN. Todas producen logits por píxel sobre las 150 clases de ADE20K.

El entrenamiento se realizó sobre ADE20K (SceneParsing, 150 clases) con el backbone preentrenado en ImageNet-1k (ILSVRC 2012). Los checkpoints corresponden a la configuración 512x512 con 160k iteraciones de mmsegmentation v0.5. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en modelos de visión puros. La innovación técnica del empaquetado fastforks es la eliminación de las dependencias mmseg/mmcv mediante kernels propios y un backend portable, con verificación SHA-256 de los pesos originales.

## Capacidades

- Segmentación semántica densa: asigna una clase de ADE20K a cada píxel de una imagen RGB.
- Salida configurable: etiquetas por píxel o logits crudos con `logits=True`.
- Cinco arquitecturas alternativas para distintos compromisos de velocidad y precisión.
- Entrada de tamaño arbitrario: cualquier H x W mayor o igual a 1, con redimensionado o padding interno.
- Ejecución en fp32 y fp16, con backend `portable` y backend `kernels` optimizado.
- Compatibilidad con torch.compile y TensorRT (fp16) documentada.
- Sin soporte de tool calling, agentes, texto ni multilingüismo: es un modelo exclusivamente visual.

## Casos de uso

- Segmentación de escenas urbanas y paisajes: las cinco variantes están entrenadas en ADE20K, que cubre clases como carretera, edificio, vegetación o cielo, adecuadas para análisis de imágenes de exterior.
- Preprocesado para pipelines de visión artificial: generar máscaras semánticas que alimenten etapas posteriores de detección, seguimiento o reconstrucción 3D.
- Automoción y robótica: HRNetV2-W48 destaca por su bajo tiempo de inferencia (11,2 ms con kernels a 1024x2048) y sería la opción preferente en sistemas con requisitos de latencia estrictos.
- Análisis de imágenes de alta resolución: las variantes soportan entradas de 3000x4000 píxeles con un pico de memoria de unos 7,3 GiB en fp16, útil en teledetección o inspección industrial.
- Investigación y reproducción de baselines: al verificar los pesos originales por SHA-256, sirve para reproducir resultados de mmsegmentation sin instalar mmcv.
- Despliegue en producción con TensorRT: la documentación incluye tiempos de compilación y latencias con TensorRT fp16 (por ejemplo, 30,6 ms para DeepLabV3 a 1024x2048), lo que facilita la integración en servicios de inferencia.
- Prototipado rápido en GPU de consumo: el backend portable en fp16 cabe en una RTX 5060 Ti de 16 GB para imágenes grandes.

## Benchmarks y rendimiento

La información disponible incluye tiempos de inferencia y memoria, pero no métricas de calidad de segmentación (mIoU). Se presentan los datos de velocidad y memoria documentados:

| Modelo | Entrada | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| deeplabv3-r101-d8-ade20k | 1024x2048 | 108 | 54,8 | 20,5 | 2,7x | 450 / 492 | 356 / 414 |
| deeplabv3plus-r101-d8-ade20k | 1024x2048 | 104 | 53,4 | 17,9 | 3,0x | 410 / 452 | 355 / 436 |
| fcn-r101-d8-ade20k | 1024x2048 | 94,2 | 47,0 | 16,5 | 2,8x | 414 / 472 | 288 / 374 |
| hrnet-w48-fcn-ade20k | 1024x2048 | 48,1 | 54,8 | 11,2 | 4,3x | 421 / 470 | 265 / 344 |
| pspnet-r101-d8-ade20k | 1024x2048 | 92,5 | 47,2 | 24,9 | 1,9x | 414 / 472 | 335 / 394 |

No se han publicado resultados de benchmarks de calidad (mIoU) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en fp16 con backend portable, entre 410 y 450 MiB asignados a 1024x2048 según variante; con backend kernels, entre 265 y 356 MiB.
- Entradas grandes: hasta 3000x4000 probado con un pico de 7,2-7,3 GiB asignados (7,5 GiB reservados) en una RTX 5060 Ti de 16 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 8 GB para imágenes grandes; una RTX 5060 Ti de 16 GB es suficiente para las pruebas documentadas. Para TensorRT se requiere GPU NVIDIA compatible.
- Cabe en GPU de consumo: sí, incluidas RTX 3060, RTX 4060, RTX 4090 y RTX 5060 Ti, en fp16.
- Opciones de despliegue: PyTorch nativo con los backends `portable` y `kernels` de fastforks, torch.compile y TensorRT (fp16). No se documenta soporte de vLLM, llama.cpp u Ollama (no aplicables a un modelo de visión).
- Latencia: a 1024x2048, entre 11,2 y 24,9 ms con kernels; entre 27,4 y 30,9 ms con TensorRT fp16; entre 35,6 y 44,6 ms con torch.compile. La primera llamada tarda entre 0,02 y 0,30 s según backend.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dataset | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/mmseg (este paquete) | FCN, PSPNet, DeepLabV3/V3+, HRNetV2-W48 | ADE20K (150 clases) | cualquier H x W >= 1 | Apache-2.0 | Hugging Face (model card), pesos en OpenMMLab |
| mmsegmentation (OpenMMLab) | mismas arquitecturas y checkpoints | ADE20K | configurable | Apache-2.0 | GitHub y download.openmmlab.com |
| Segment Anything (SAM) | transformer ViT | SA-1B | prompt-based | Apache-2.0 (según versión) | Meta AI |
| Mask2Former | transformer con consultas de máscara | múltiples (ADE20K, COCO) | configurable | Attribution-NonCommercial (algunas variantes) | Hugging Face |

No se dispone de datos de mIoU en la información proporcionada para establecer una comparación cuantitativa de calidad frente a estas alternativas.

## Limitaciones y advertencias

- No es un modelo generativo ni de lenguaje: no procesa texto, no soporta tool calling y no tiene capacidades multilingües.
- Solo segmenta las 150 clases de ADE20K; las clases fuera de ese vocabulario se asignarán a la categoría más próxima, con posible degradación.
- No se han publicado métricas de calidad (mIoU) en la información disponible, por lo que la precisión real debe validarse en el caso de uso concreto.
- El repositorio no aloja pesos: la disponibilidad depende de los enlaces de OpenMMLab y de la verificación SHA-256; si los enlaces cambian, el flujo de descarga puede fallar.
- El backend `kernels` y las optimizaciones requieren compilación y pueden no estar disponibles en todas las plataformas.
- TensorRT implica un coste de preparación elevado (entre 23,3 y 25,7 s de compilación de ONNX y engine) y mayor uso de memoria (hasta 1764 MiB en el ejemplo de DeepLabV3).
- La model card advierte de que las cadenas de licencia originales deben revisarse antes de cualquier uso distinto de la investigación, aunque la licencia declarada es Apache-2.0 y el uso comercial se marca como permitido.
- No se documentan sesgos específicos; al ser un modelo de visión entrenado en ADE20K, puede tener un rendimiento desigual en dominios visuales alejados de escenas interiores y exteriores comunes.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/mmseg
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original mmsegmentation: https://github.com/open-mmlab/mmsegmentation (commit c685fe6767c4)
- Evidencia de licencia: https://github.com/open-mmlab/mmsegmentation/blob/c685fe6767c4cadf6b051983ca6208f1b9d1ccb8/README.md#license
- Pesos DeepLabV3: https://download.openmmlab.com/mmsegmentation/v0.5/deeplabv3/deeplabv3_r101-d8_512x512_160k_ade20k/deeplabv3_r101-d8_512x512_160k_ade20k_20200615_105816-b1f72b3b.pth
- Pesos DeepLabV3+: https://download.openmmlab.com/mmsegmentation/v0.5/deeplabv3plus/deeplabv3plus_r101-d8_512x512_160k_ade20k/deeplabv3plus_r101-d8_512x512_160k_ade20k_20200615_123232-38ed86bb.pth
- Pesos FCN: https://download.openmmlab.com/mmsegmentation/v0.5/fcn/fcn_r101-d8_512x512_160k_ade20k/fcn_r101-d8_512x512_160k_ade20k_20200615_105816-fd192bd5.pth
- Pesos HRNetV2-W48: https://download.openmmlab.com/mmsegmentation/v0.5/hrnet/fcn_hr48_512x512_160k_ade20k/fcn_hr48_512x512_160k_ade20k_20200614_214407-a52fc02c.pth
- Pesos PSPNet: https://download.openmmlab.com/mmsegmentation/v0.5/pspnet/pspnet_r101-d8_512x512_160k_ade20k/pspnet_r101-d8_512x512_160k_ade20k_20200615_100650-967c316f.pth
