# cogniflex/litmus-image

## Resumen

Litmus Image es un detector de imagenes generadas por IA publicado por Cogniflex (usuario `cogniflex/litmus-image` en Hugging Face), compuesto por dos clasificadores binarios independientes basados en ResNet-18 (`general.pth` y `faces.pth`). El modelo resuelve una tarea concreta: clasificar una imagen completa como real (clase 0) o generada por IA (clase 1), con un enrutado previo mediante la cascada Haar de caras frontales de OpenCV. Si no se detecta cara, se usa `general.pth`; si se detecta, se usa `faces.pth`, clasificando en ambos casos la imagen completa y no un recorte facial.

Se trata de un modelo pequeno (dos pesos de ~45 MB, repo de 0,1 GB) y muy ligero en computo, pensado para incrustarse en un servicio de inferencia (el propio backend de Cogniflex, alojado en GitHub). El repo contiene un `state_dict` de PyTorch por archivo, sin cartas de licencia declarada ni idiomas especificados. Es relevante ahora como ejemplo de detector ligero y desplegable en CPU para moderacion de contenido o verificacion de procedencia de imagenes, aunque su ambito de entrenamiento es acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (torchvision) con capa final `Linear(512, 2)` |
| Parametros totales | ~11,7 M por checkpoint (ResNet-18 ImageNet) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (vision) |
| Resolucion de entrada | 224x224, normalizacion ImageNet |
| Tipos de cuantizacion | no disponible (no se publican pesos cuantizados) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `state_dict` (`.pth`) |
| Pipeline | image-classification |
| Enrutado | cascada Haar de caras frontales (OpenCV) elige entre `general.pth` y `faces.pth` |

## Arquitectura y entrenamiento

Ambos checkpoints parten de un ResNet-18 preentrenado en ImageNet y sustituyen la capa fully-connected final por `Linear(512, 2)`, con salida binaria `0` = real, `1` = IA. El preprocesado es el estandar de ImageNet (redimensionado a 224x224 y normalizacion). Los dos pesos se entrenan de forma independiente sobre datasets distintos de Kaggle.

El modelo `general.pth` se entrena con `yangsangtai/tiny-genimage` (BigGAN, ADM, GLIDE), con 24.000 imagenes de entrenamiento y 6.000 de validacion, optimizador Adam a `1e-4`, primero head y luego todas las capas; mejor precision de validacion registrada: 93,1%. El modelo `faces.pth` usa `ayushmandatta1/deepdetect-2025`, con 90.409 imagenes de entrenamiento y 21.776 de validacion, Adam a `3e-5` con weight decay `1e-5`, todas las capas activas; mejor precision de validacion registrada: 88,1%. En ambos casos: batch 32, flip horizontal aleatorio y early stopping.

## Capacidades

- Clasificacion binaria de imagen: real frente a generada por IA.
- Deteccion de caras frontales con la cascada Haar de OpenCV para seleccionar el clasificador adecuado.
- Clasificacion sobre imagen completa (no recortes faciales) tras el enrutado.
- Salida de probabilidades/etiquetas por imagen (`0` real, `1` generada).
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales mas alla de la clasificacion.
- No hay soporte de idiomas (tarea puramente visual).

## Casos de uso

- Moderacion de contenido en plataformas UGC: filtrar imagenes generadas por IA antes o despues de subirlas, usando el enrutado caras/no-caras para una pasada unica y baja latencia.
- Verificacion de procedencia en medios: generar una senal probabilistica (no una prueba) para priorizar revision humana en redacciones o agencias.
- Deteccion de perfiles falsos/sinteticos: usar `faces.pth` sobre avatares y fotos de perfil para marcar cuentas potencialmente generadas con IA.
- Pipelines de curaduria de datos: filtrar imagenes sinteticas de conjuntos de datos o de scrapers antes de usarlos en entrenamiento de otros modelos.
- Integracion en backend de servicio de inferencia: desplegar junto al servicio Cogniflex existente o en un endpoint propio con OpenCV + PyTorch.
- Sistemas de alerta temprana en marketplaces: marcar imagenes de producto generadas por IA para revision de calidad o anti-fraude.
- Herramientas de investigacion sobre deteccion de deepfakes o imagenes sinteticas: linea base ligera para comparar con detectores mas modernos.

## Benchmarks y rendimiento

Datos declarados en la model card (precision de validacion, no benchmarks estandar):

| Submodelo | Mejor precision de validacion registrada |
|---|---|
| general.pth | 93,1% |
| faces.pth | 88,1% |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K o similares no aplican a este modelo; no hay evaluaciones adicionales).

## Requisitos de hardware

- VRAM estimada: ~45 MB por checkpoint en FP32 (ResNet-18 de ~11,7 M parametros); ambos ~90 MB si se cargan a la vez. Inferencia en CPU viable.
- GPU recomendadas: cualquier GPU NVIDIA o integrada; RTX 4090/A100/H100 sobredimensionadas para esta tarea. Tambien funciona en CPU.
- Cabe en cualquier consumer GPU (y en Raspberry Pi/cliente). Tiempo de inferencia tipicamente decenas de milisegundos en CPU para 224x224.
- Opciones de despliegue: PyTorch nativo (tal como se muestra en el codigo de la model card), exportacion a TorchScript/ONNX, o frameworks de serving genericos; no hay soporte oficial GGUF/llama.cpp/Ollama/vLLM/TGI.
- Latencia y throughput: no disponibles formalmente. Dado el tamano y el preprocesado Haar, la latencia por imagen se espera baja (orden de milisegundos a decenas en CPU), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Litmus Image (`cogniflex/litmus-image`) | ResNet-18 x2 | 224x224 | binaria (real/IA) | no disponible | Hugging Face |
| Detectores tipo CNN entrenados en GenImage | CNN/ResNet | variable | binaria | segun autor | varios en HF/Kaggle |
| Clasificadores basados en CLIP/ViT | ViT/CLIP | 224x224+ | binaria | segun autor | varios en HF |

No hay comparativa cuantitativa publicada con modelos equivalentes; los unicos numeros son la precision de validacion declarada por el autor (93,1% y 88,1%), obtenida sobre los propios datasets de entrenamiento.

## Limitaciones y advertencias

- El output es una senal probabilistica, no una prueba de que la imagen sea real o generada.
- Los conjuntos de validacion proceden de los mismos datasets que el entrenamiento y se usaron para early stopping: las metricas estan sesgadas al alza.
- El rendimiento sobre otras fuentes o generadores mas recientes no se ha medido y probablemente sea mucho menor.
- Los pesos publicados de `general.pth` pueden proceder de una ejecucion distinta a la registrada en los notebooks de entrenamiento.
- Licencia no declarada: no se puede asumir uso comercial sin contactar al autor.
- No se han publicado datos sobre sesgos de genero, etnia, edad o sesgos de los generadores.
- El rendimiento depende de la deteccion de caras con cascada Haar, que puede fallar en angulos, iluminacion o rostros parciales, llevando a usar el submodelo equivocado.
- No hay soporte de cuantizacion publicado ni pesos en formato GGUF/ONNX.
- En produccion, conviene usarlo como filtro de primera pasada con revision humana y, si la precision es critica, combinarlo con detectores mas robustos y con metadatos (C2PA, EXIF).

## Enlaces

- Hugging Face: https://huggingface.co/cogniflex/litmus-image
- Repositorio Cogniflex: https://github.com/duckysmacky/cogniflex
- Dataset general: https://www.kaggle.com/datasets/yangsangtai/tiny-genimage
- Dataset faces: https://www.kaggle.com/datasets/ayushmandatta1/deepdetect-2025
