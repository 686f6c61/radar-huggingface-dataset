# AkhilSehgal/film-scan-crop

## Resumen

film-scan-crop es un modelo de segmentacion de imagenes en formato ONNX desarrollado por AkhilSehgal, disenado para localizar el fotograma principal dentro de escaneos de pelicula analogica. A diferencia de los enfoques basados en deteccion de bordes o plantillas por formato, el modelo realiza una segmentacion semantica en cuatro clases (fondo, borde de pelicula, fotogramas vecinos y fotografia principal) sin necesidad de indicar el formato ni calibrar el portafotogramas.

El modelo esta pensado para escaneos tanto de camara como de escaner plano, y cubre formatos como 35 mm, 120 (645, 6x6, 6x7, 6x9, 6x12), medio formato, XPan, 4x5 y diapositivas montadas. Su uso principal es el recorte por lotes de negativos, y fue creado originalmente para CutNegs, una aplicacion gratuita de macOS para preparar escaneos de pelicula.

Con un unico archivo ONNX de 25,3 MiB y una latencia de unos 35 ms por escaneo en CPU, el modelo es ligero y facil de integrar en herramientas locales de procesamiento de imagen. La licencia MIT y la disponibilidad del codigo de inferencia y entrenamiento en GitHub facilitan su reutilizacion en proyectos de fotografia analogica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con backbone MobileNetV2 (segmentation-models-pytorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tamano de entrada | float32[1, 3, 512, 512] |
| Tamano de salida | float32[1, 4, 512, 512] (logits por clase) |
| Clases de segmentacion | 0: fondo/portafotogramas/mesa de luz; 1: borde de pelicula y perforaciones; 2: fotogramas vecinos; 3: fotografia principal |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), archivo de 26.497.069 bytes (~25,3 MiB) |
| Tamano del repositorio | 0,0 GB |
| Libreria | onnx (onnxruntime o OpenCV cv2.dnn) |

## Arquitectura y entrenamiento

El modelo es una U-Net con backbone MobileNetV2, implementada con la libreria segmentation-models-pytorch y exportada a ONNX en el opset 17. La entrada es una imagen RGB redimensionada manteniendo la relacion de aspecto hasta 512x512, con relleno negro (valor 0) y normalizacion ImageNet: `(x / 255.0 - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]`. La salida son logits de cuatro canales que, tras aplicar softmax, permiten segmentar el fondo, el rebate y las perforaciones de la pelicula, los fotogramas vecinos de la misma tira y el fotograma principal.

No se han publicado en la informacion disponible detalles sobre el conjunto de datos de entrenamiento, el numero de imagenes, la composicion del dataset ni si se empleo tecnicas de ajuste fino como RLHF o DPO (que, por otra parte, no son relevantes para un modelo de segmentacion). El codigo de inferencia, ajuste de bordes y entrenamiento esta disponible en el repositorio de GitHub del autor, junto a un archivo `model_config.json` con los detalles de entrada y salida y un archivo `SHA256SUMS` con la suma de verificacion.

## Capacidades

- Segmentacion semantica en cuatro clases de imagen: fondo, borde de pelicula, fotogramas vecinos y fotograma principal.
- Deteccion automatica del fotograma sin necesidad de indicar el formato ni calibrar el portafotogramas.
- Soporte para multiples formatos de pelicula: 35 mm, 120 (645, 6x6, 6x7, 6x9, 6x12), medio formato, XPan, 4x5 y diapositivas montadas.
- Funciona con escaneos de camara y de escaner plano.
- Inferencia local en CPU con onnxruntime u OpenCV cv2.dnn, sin dependencias de GPU.
- Latencia aproximada de 35 ms por escaneo en CPU.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision generativa, audio ni modo de razonamiento extendido.

## Casos de uso

- Recorte por lotes de negativos en aplicaciones de escritorio: el modelo segmenta cada fotograma de una tira escaneada, lo que permite recortar cientos de imagenes de forma automatica con un simple postprocesado del canal de clase 3.
- Integracion en herramientas tipo CutNegs: al estar en ONNX y con 25,3 MiB de tamano, el modelo se puede incrustar en una aplicacion de macOS o Windows sin infraestructura de servidor ni GPU.
- Pipelines de digitalizacion de archivos fotograficos: un conservador de archivos puede procesar lotes heterogeneos de 35 mm, 120 y 4x5 en una misma ejecucion sin seleccionar el formato manualmente.
- Limpieza de escaneos de pelicula usada en investigacion: la clase 1 de borde y perforaciones permite estimar el margen de pelicula para normalizar el color o eliminar artefactos de escaneo antes del analisis.
- Automatizacion en escaneres de pelicula con alimentacion por tiras: el modelo puede localizar el fotograma principal para controlar el avance de la tira en tiempo casi real, dado su coste de unos 35 ms en CPU.
- Prototipado y experimentacion en vision por computador: el repositorio incluye codigo de entrenamiento, lo que permite reentrenar o adaptar el modelo a nuevos formatos o condiciones de escaneo con un conjunto de datos propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado por el autor es la latencia estimada de aproximadamente 35 ms por escaneo en CPU, sin especificar el procesador ni el runtime exacto empleado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU (el modelo corre con onnxruntime o OpenCV cv2.dnn). En GPU, el consumo seria inferior a 1 GB, dado el tamano del archivo (25,3 MiB) y la entrada fija de 512x512.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (CUDA, DirectML o Core ML) es suficiente por la baja huella de memoria del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo, aunque el caso de uso principal es CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), OpenCV `cv2.dnn`, aplicaciones de escritorio macOS/Windows y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput estimados: ~35 ms por escaneo en CPU; el throughput en GPU o con batching no esta documentado en la informacion disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables dentro de la informacion proporcionada. En el espacio de segmentacion generica de imagenes existen alternativas mas grandes (por ejemplo, modelos de segmentacion de proposito general con backbones tipo ResNet o ViT), pero no se han aportado datos que permitan comparar parametros, rendimiento o licencia con film-scan-crop. La comparativa queda, por tanto, como no disponible.

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| film-scan-crop (U-Net MobileNetV2) | no disponible | 512x512 | MIT | ONNX en Hugging Face y GitHub |
| Alternativas de segmentacion generica | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion y errores de segmentacion: al ser un modelo de segmentacion, puede confundir fotogramas vecinos con el principal en tiras muy densas, con bajo contraste entre el borde de pelicula y el fondo, o con rebates poco visibles.
- Resolucion fija de entrada: la imagen se redimensiona a 512x512 con relleno negro, lo que puede degradar la precision en bordes finos en escaneos de alta resolucion.
- Formatos no cubiertos: la documentacion enumera formatos concretos (35 mm, 120, medio formato, XPan, 4x5 y diapositivas montadas); otros formatos o peliculas muy danadas no estan garantizados.
- Idiomas: no aplica, pero el modelo no procesa texto ni metadatos; no lee codigos DX, marcas de fotograma ni anotaciones escritas en el rebate.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de copyright y la licencia. No se documentan restricciones adicionales.
- Caveat de produccion: el repositorio muestra 0 descargas y 0 likes en el momento de la consulta y fue creado el 30 de diciembre de 2026, por lo que se trata de un modelo muy reciente y sin validacion externa publicada; conviene validar su precision con un conjunto propio antes de usarlo en un flujo de produccion.
- El rendimiento de ~35 ms en CPU depende del procesador y del runtime; no se ha publicado una medicion reproducible con hardware concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AkhilSehgal/film-scan-crop
- Codigo de inferencia, ajuste de bordes y entrenamiento: https://github.com/akhil-sehgal/film-scan-crop
- Aplicacion CutNegs: https://www.cutnegs.com
- Licencia MIT del modelo: https://huggingface.co/AkhilSehgal/film-scan-crop/blob/main/LICENSE
