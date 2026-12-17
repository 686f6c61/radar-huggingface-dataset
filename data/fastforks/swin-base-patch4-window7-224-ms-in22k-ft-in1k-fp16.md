# fastforks/swin-base-patch4-window7-224-ms-in22k-ft-in1k-fp16

## Resumen

`fastforks/swin-base-patch4-window7-224-ms-in22k-ft-in1k-fp16` es una conversion a precision mixta (FP16) del checkpoint original `timm/swin_base_patch4_window7_224.ms_in22k_ft_in1k` de Microsoft, publicado por el usuario `fastforks` el 17 de diciembre de 2026. No se trata de un modelo nuevo ni reentrenado: es el mismo Swin Transformer Base con ventana de 7 y parche de 4 sobre imagenes de 224x224, preentrenado en ImageNet-22k y afinado en ImageNet-1k, pero con los pesos convertidos de FP32 a FP16 para reducir el tamano del repositorio.

El modelo original es una arquitectura de vision transformer jerarquica (Swin) desarrollada por Microsoft Research Asia, publicada en 2021 en el paper "Swin Transformer: Hierarchical Vision Transformer using Shifted Windows". El checkpoint de `timm` corresponde a la variante Base (aproximadamente 88 millones de parametros) con preentrenamiento en ImageNet-22k y fine-tuning en ImageNet-1k, pensada para tareas de clasificacion de imagenes y como backbone para deteccion, segmentacion y otras tareas de vision.

La relevancia de esta ficha concreta es limitada: se trata de un artefacto de redistribucion que reduce el peso de 352,69 MB a 177,05 MB sin cambiar la funcionalidad. El autor declara que los tensores sensibles a la precision y los vectores permanecen en FP32, y que la validacion en una RTX 5060 Ti produjo tensores y salidas identicas al checkpoint original en modo CUDA FP16. Su interes practico es el ahorro de almacenamiento y ancho de banda de descarga para inferencia en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (vision transformer jerarquico con shifted windows), variante Base |
| Parametros totales | no disponible en la model card (aproximadamente 88 M segun la variante Base de Swin) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224 con parche 4 y ventana 7) |
| Tipos de cuantizacion | FP16 con vectores y tensores sensibles a la precision en FP32 (precision mixta) |
| Idiomas soportados | no disponible (modelo de vision, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,2 GB; checkpoint de 177,05 MB) |

## Arquitectura y entrenamiento

La arquitectura es Swin Transformer en su variante Base (`swin_base_patch4_window7_224`), un vision transformer jerarquico que construye representaciones por etapas con resolucion decreciente, usando atencion local por ventanas de 7x7 y desplazamiento de ventanas entre bloques para permitir comunicacion entre regiones. El parche de entrada es de 4x4 sobre imagenes de 224x224. El checkpoint de `timm` fue preentrenado en ImageNet-22k y afinado posteriormente en ImageNet-1k (`ms_in22k_ft_in1k`).

La conversion realizada por `fastforks` no implica reentrenamiento: se parte del `model.safetensors` original de `timm`, se verifica su SHA-256 contra `base_model_sha256` en `config.json` y se ejecuta `convert_fp16.py` (herramienta del repositorio `kleinicke/fastforks`, bajo Apache-2.0). Los vectores y ciertos tensores sensibles a la precision se mantienen en FP32. Segun la model card, la validacion en una RTX 5060 Ti comparo el checkpoint original cargado en CUDA FP16 y esta copia, obteniendo tensores y salidas golden identicas en ambos modos (364 tensores y 1 llamada golden en modo portable; 632 tensores y 2 llamadas golden en modo kernels). El SHA-256 esperado del archivo convertido es `1d130bdd8ec5d7419d594148eaa5191c0fd01d1ede72af1509f0ea3ace386607`.

## Capacidades

- Clasificacion de imagenes: el checkpoint esta afinado en ImageNet-1k, por lo que la tarea principal es clasificacion de imagen a 224x224.
- Extraccion de caracteristicas: al ser un backbone jerarquico de Swin, puede usarse como extractor de features para tareas posteriores (deteccion, segmentacion, recuperacion de imagenes).
- Procesamiento de vision por computador en general: el modelo base `timm` es un backbone habitual en pipelines de vision.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni matematicas: es un modelo puramente de vision.
- No dispone de tool calling ni soporte de agentes.
- No dispone de capacidades multilingues (no procesa lenguaje).
- No dispone de modo de razonamiento ni de capacidades de audio.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo esta afinado en ImageNet-1k y puede usarse directamente para clasificar imagenes en 224x224 en aplicaciones de etiquetado automatico, moderacion de contenido o control de calidad visual, con un coste de inferencia bajo gracias a la version FP16.
- Backbone para deteccion de objetos: al ser un Swin Base jerarquico, puede integrarse como columna vertebral en frameworks como MMDetection o Detectron2 para tareas de deteccion, aprovechando sus representaciones multi-escala.
- Segmentacion semantica: las features por etapa del Swin Base sirven como entrada a cabezas de segmentacion (por ejemplo, en arquitecturas tipo UperNet), adecuadas para segmentacion de escenas o imagenes medicas.
- Recuperacion de imagenes por similitud: extrayendo el embedding de la capa final o de etapas intermedias se pueden construir indices vectoriales para busqueda de imagenes similares en catalogos, archivos o bases de datos visuales.
- Fine-tuning en dominios especificos: el checkpoint preentrenado en ImageNet-22k y afinado en ImageNet-1k es un punto de partida habitual para reentrenar en datasets propios (inspeccion industrial, imagenes medicas, teledeteccion) con menos datos y menos epocas.
- Despliegue en entornos con memoria limitada: al ocupar 177,05 MB en FP16 frente a 352,69 MB en FP32, es adecuado para servicios de inferencia en GPU de gama media o incluso CPU, donde el ahorro de memoria y de ancho de banda de descarga es relevante.
- Pipelines de preprocesado en lotes: la reduccion de tamano facilita distribuir el checkpoint en contenedores o nodos de un cluster para procesar grandes volumenes de imagenes sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validacion de equivalencia funcional frente al checkpoint original (tensores y salidas golden identicas en modo CUDA FP16 en una RTX 5060 Ti), sin metricas de precision como top-1 o top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 177,05 MB en FP16; con activaciones y overhead de runtime, la inferencia cabe holgadamente en menos de 1 GB de VRAM para lotes pequenos.
- GPU recomendadas: cualquier GPU con soporte CUDA FP16, desde GTX 16xx/RTX 20xx en adelante; el autor valido en una RTX 5060 Ti. En entornos de servidor, A100, H100, L4 o T4 son sobradas para este tamano de modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con al menos 2 GB de VRAM; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al estar en formato safetensors y derivar de `timm`, se carga con la libreria `timm` en PyTorch; tambien puede exportarse a ONNX o TensorRT para despliegue optimizado. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/swin-base-patch4-window7-224-ms-in22k-ft-in1k-fp16 | no disponible en la card (aprox. 88 M, variante Base) | Imagen 224x224, parche 4, ventana 7 | MIT | Hugging Face (repo de 0,2 GB) |
| timm/swin_base_patch4_window7_224.ms_in22k_ft_in1k | aprox. 88 M | Imagen 224x224, parche 4, ventana 7 | MIT | Hugging Face / timm (checkpoint FP32 de 352,69 MB) |
| Swin Transformer Small (swin_small_patch4_window7_224) | aprox. 50 M | Imagen 224x224 | MIT | timm / Hugging Face |
| ViT-Base/16 (google/vit-base-patch16-224-in21k) | aprox. 86 M | Imagen 224x224, parche 16 | Apache-2.0 | Hugging Face |

La comparativa mas directa es con el checkpoint original de `timm`: misma arquitectura, mismos pesos y misma licencia MIT, diferenciandose solo en la precision (FP16 con tensores sensibles en FP32 frente a FP32 completo) y en el tamano del archivo (177,05 MB frente a 352,69 MB). Frente a Swin Small, este modelo es mas grande y preentrenado en ImageNet-22k, lo que suele traducirse en mejor precision a cambio de mayor coste computacional. Frente a ViT-Base/16, Swin Base ofrece una jerarquia multi-escala y atencion local por ventanas, lo que lo hace mas adecuado como backbone para deteccion y segmentacion, mientras que ViT-Base/16 es mas simple y con atencion global.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado en ImageNet-22k e ImageNet-1k, hereda los sesgos de esas bases de datos (clases desbalanceadas, sesgos geograficos y culturales en las imagenes). No se documentan analisis de sesgo en la model card.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en el sentido de clasificaciones erroneas con alta confianza cuando la imagen de entrada se aleja de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: es un modelo de vision; no procesa texto ni lenguaje. La entrada esta fijada a imagenes de 224x224 con parche 4 y ventana 7; resoluciones distintas requieren redimensionado o adaptacion.
- Restricciones de licencia para uso comercial: la licencia MIT permite uso comercial, modificacion y redistribucion con atribucion; el aviso de copyright del publicador original (Microsoft) se incluye en el archivo LICENSE. Las herramientas de conversion del repositorio `kleinicke/fastforks` estan bajo Apache-2.0.
- Caveats para produccion: la conversion FP16 puede introducir diferencias numericas minimas frente a FP32 en algunos tensores no protegidos; el autor solo valido la equivalencia en una RTX 5060 Ti en modo CUDA FP16. Para usos que requieran maxima precision numerica se recomienda el checkpoint original en FP32. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la libreria declarada es `fastforks`, no `timm`, por lo que puede requerir pasos adicionales para cargarlo con las herramientas estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/swin-base-patch4-window7-224-ms-in22k-ft-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/swin_base_patch4_window7_224.ms_in22k_ft_in1k
- Model card del modelo base: https://huggingface.co/timm/swin_base_patch4_window7_224.ms_in22k_ft_in1k/blob/a6a1eb2321b4f556fa0fa243fb777d47679f13c9/README.md
- Checkpoint original: https://huggingface.co/timm/swin_base_patch4_window7_224.ms_in22k_ft_in1k/resolve/a6a1eb2321b4f556fa0fa243fb777d47679f13c9/model.safetensors
- Repositorio Swin Transformer de Microsoft: https://github.com/microsoft/Swin-Transformer
- Licencia original de Microsoft: https://raw.githubusercontent.com/microsoft/Swin-Transformer/f82860bfb5225915aca09c3227159ee9e1df874d/LICENSE
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools
