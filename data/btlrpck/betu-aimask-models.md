# btlrpck/betu-aimask-models

## Resumen

`btlrpck/betu-aimask-models` no es un modelo de lenguaje ni una red neuronal entrenada por su autor, sino un repositorio de distribucion de pesos convertidos a ONNX para la funcion "AI Mask Studio" del editor de video BETU. Reune cuatro modelos de vision por computador especializados en segmentacion de personas y matting de retrato: dos variantes de BiRefNet-portrait (fp16 y fp32), MODNet, SAM 2.1 Hiera Tiny y YOLOX-S como detector de personas.

El repositorio resuelve un problema de ingenieria de despliegue: empaquetar en un unico paquete descargable los pesos ya exportados a ONNX, con entrada de forma fija y compatibles con DirectML, para que la aplicacion de escritorio pueda ejecutar segmentacion local sin enviar datos a la nube. La relevancia aqui no esta en la innovacion algorítmica, sino en la conversion tecnica: el autor sustituye `torchvision.ops.deform_conv2d` por una combinacion numericamente equivalente de `grid_sample` y convolucion 1x1 para que BiRefNet funcione con buen rendimiento sobre DirectML.

El tamano total del repositorio es de 1,6 GB y la licencia es mixta (MIT para BiRefNet, Apache-2.0 para MODNet, SAM 2.1 y YOLOX). No se trata de un modelo generativo ni conversacional: no procesa texto ni tiene ventana de contexto en el sentido de los LLM. Su ambito es exclusivamente la imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de modelos: BiRefNet (segmentacion dicotomica de alta resolucion), MODNet (matting sin trimap), SAM 2.1 Hiera Tiny (segmentacion con prompt), YOLOX-S (deteccion) |
| Parametros totales | no disponible (no se publican recuentos por modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision; entrada fija de imagen 1024x1024 en BiRefNet, 640x640 en YOLOX-S) |
| Tipos de cuantizacion | fp16 (BiRefNet-portrait-fp16) y fp32 (BiRefNet-portrait-fp32); MODNet, SAM 2.1 y YOLOX-S en el formato exportado por sus autores |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | mixed-mit-apache-2.0 (MIT para BiRefNet; Apache-2.0 para MODNet, SAM 2.1 y YOLOX) |
| Formato de pesos | ONNX (opset 17 en BiRefNet), con archivo `SHA256SUMS` para verificacion de integridad |

## Arquitectura y entrenamiento

El repositorio agrupa pesos ya entrenados por terceros y solo realiza la conversion a ONNX. BiRefNet (Zheng et al., CAAI AIR 2024) es una red de segmentacion dicotomica de alta resolucion que produce una mascara alfa de 1024x1024; la variante portrait esta especializada en retratos. La conversion sustituye la deformable convolution por `grid_sample` mas una convolucion 1x1, con una diferencia maxima de salida de aproximadamente 7e-9 respecto al modelo original, lo que permite ejecutarla sobre DirectML. La entrada es `input_image` [1,3,1024,1024] con normalizacion ImageNet y la salida `alpha` [1,1,1024,1024] con sigmoide aplicada.

MODNet (Ke et al., AAAI 2022) es un modelo de matting de retrato en tiempo real sin necesidad de trimap. SAM 2.1 Hiera Tiny (Meta AI, 2024) aporta segmentacion guiada por caja o punto, y YOLOX-S (Megvii) actua como detector de personas sobre COCO a 640x640. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO, ya que son modelos de vision preentrenados por sus autores originales y no se aportan esos detalles en la model card.

## Capacidades

- Matting de retrato de alta calidad a 1024x1024 con BiRefNet-portrait (fp16 para velocidad, fp32 para maxima fidelidad).
- Matting rapido de retrato con MODNet, pensado para previsualizacion o flujos en tiempo real.
- Segmentacion de personas con prompt de caja mediante SAM 2.1 Hiera Tiny.
- Deteccion de personas sobre imagenes COCO con YOLOX-S a 640x640.
- Ejecucion local sin envio de datos a internet (privacidad por diseno).
- Compatibilidad con DirectML para aceleracion en GPU sobre Windows.
- Verificacion de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente vision por computador.

## Casos de uso

- Edicion de video con recorte de personas: el editor BETU usa BiRefNet-portrait para generar mascaras alfa de alta resolucion que permiten aislar al sujeto del fondo en cada fotograma.
- Sustitucion de fondos en produccion audiovisual: la mascara alfa de 1024x1024 con bordes suaves facilita la composicion sobre nuevos fondos sin halos visibles.
- Previsualizacion en tiempo real en la interfaz: MODNet, mas ligero, permite mostrar un matting aproximado mientras el usuario ajusta la seleccion antes de aplicar BiRefNet.
- Seleccion asistida por caja: SAM 2.1 Hiera Tiny permite al usuario dibujar un rectangulo alrededor de una persona y obtener una mascara precisa sin anotacion manual.
- Deteccion automatica de sujetos: YOLOX-S localiza personas en el fotograma para inicializar las cajas que alimentan a SAM 2.1 o a BiRefNet.
- Procesado por lotes en estaciones de trabajo sin conexion: al ejecutarse en local con ONNX y DirectML, el flujo completo puede correr en equipos de edicion sin depender de servicios en la nube.
- Integracion en pipelines de postproduccion: los pesos ONNX pueden invocarse desde scripts o herramientas propias para automatizar el rotoscoping de secuencias largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como IoU, SAD o MSE para los modelos convertidos, ni comparaciones cuantitativas con las versiones originales mas alla de la diferencia numerica de 7e-9 en la conversion de BiRefNet.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 1,6 GB, por lo que la inferencia de BiRefNet fp16 requiere del orden de 2 a 4 GB de VRAM en funcion del backend y del lote.
- GPU recomendadas: cualquier GPU compatible con DirectML en Windows; para BiRefNet fp32 se recomienda una GPU con al menos 6-8 GB de VRAM.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas para fp16; no se detalla una lista concreta.
- Opciones de despliegue: ONNX Runtime con el proveedor de ejecucion DirectML; tambien es posible usar otros proveedores de ONNX Runtime, aunque la conversion esta optimizada para DirectML.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| BiRefNet-portrait (este repo) | Matting de retrato | 1024x1024 | MIT | ONNX en este repo; pesos originales en ZhengPeng7/BiRefNet-portrait |
| MODNet (este repo) | Matting de retrato sin trimap | no especificada | Apache-2.0 | ONNX en este repo; original en ZHKKKe/MODNet |
| SAM 2.1 Hiera Tiny (este repo) | Segmentacion con prompt | no especificada | Apache-2.0 | ONNX en este repo; original en onnx-community/sam2.1-hiera-tiny-ONNX |
| YOLOX-S (este repo) | Deteccion de personas | 640x640 | Apache-2.0 | ONNX en este repo; original en Megvii-BaseDetection/YOLOX |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no tiene contexto conversacional y no admite tool calling ni razonamiento multi-paso.
- La model card esta redactada en turco y no documenta sesgos, tasas de error ni limitaciones especificas de los modelos convertidos.
- Riesgo de artefactos en bordes y en el pelo en condiciones de iluminacion dificil, propio de los modelos de matting; no se cuantifica en la informacion disponible.
- La licencia es mixta: BiRefNet es MIT y el resto Apache-2.0; para uso comercial debe revisarse cada licencia en su repositorio de origen, ya que este repositorio solo aloja copias convertidas.
- La conversion a ONNX fija la entrada de BiRefNet a 1024x1024, lo que impide variar la resolucion sin reexportar el modelo.
- La optimizacion esta orientada a DirectML; el rendimiento en otros backends (CUDA, CPU) no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su correcto funcionamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/btlrpck/betu-aimask-models
- BiRefNet-portrait (origen): https://huggingface.co/ZhengPeng7/BiRefNet-portrait
- MODNet via Xenova (origen de la conversion): https://huggingface.co/Xenova/modnet
- MODNet original (ZHKKKe): https://github.com/ZHKKKe/MODNet
- SAM 2.1 Hiera Tiny ONNX: https://huggingface.co/onnx-community/sam2.1-hiera-tiny-ONNX
- YOLOX (Megvii): https://github.com/Megvii-BaseDetection/YOLOX
- Paper de BiRefNet: Zheng P. et al., *Bilateral Reference for High-Resolution Dichotomous Image Segmentation*, CAAI AIR 2024
- Paper de MODNet: Ke Z. et al., *MODNet: Real-Time Trimap-Free Portrait Matting via Objective Decomposition*, AAAI 2022
- Paper de SAM 2: Ravi N. et al., *SAM 2: Segment Anything in Images and Videos*, Meta AI 2024
- Paper de YOLOX: Ge Z. et al., *YOLOX: Exceeding YOLO Series in 2021*, Megvii
