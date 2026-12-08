# EIDORA/AlexNet_IN1k

## Resumen

AlexNet_IN1k es un paquete de extraccion de caracteristicas visuales publicado por EIDORA que empaqueta los pesos `IMAGENET1K_V1` del clasico AlexNet de TorchVision en formato ONNX (opset 17). No es un modelo de lenguaje ni un transformer: es una red neuronal convolucional de 2012, entrenada originalmente para clasificar imagenes de ImageNet-1K en 1.000 categorias, reutilizada aqui como extractor de embeddings de imagen. En lugar de devolver la prediccion de clase final, el paquete expone la activacion de la segunda capa totalmente conectada tras ReLU, produciendo un vector denso de 4.096 dimensiones por imagen.

El modelo resuelve un problema concreto: proporcionar una linea base historica y reproducible para comparar representaciones visuales. Permite contrastar como un CNN temprano se comporta frente a arquitecturas modernas (ResNet, ViT, CLIP) en tareas de similitud y agrupamiento de imagenes. Es relevante para investigadores que necesitan una referencia de "modelo antiguo" en estudios de representacion, y para desarrolladores que quieren un extractor de caracteristicas ligero y sin dependencias de Python, ejecutable via ONNX Runtime con proveedores CUDA, CoreML o CPU.

El paquete tiene un tamano de repositorio de 0,2 GB, acepta imagenes de 224x224 pixeles y se distribuye bajo la etiqueta `license: other`, sin que el autor confirme una licencia concreta para los pesos preentrenados. La ficha tecnica del modelo no documenta idiomas (es un modelo de vision) ni un pipeline distinto de la extraccion de caracteristicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) con capas totalmente conectadas (AlexNet clasico) |
| Parametros totales | no disponible (AlexNet original: aproximadamente 60 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 pixeles) |
| Tipos de cuantizacion | no disponible (el paquete se distribuye en ONNX float32) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | `other` (TorchVision es BSD-3-Clause; los pesos preentrenados no tienen licencia confirmada por el autor) |
| Formato de pesos | ONNX (opset 17); tensor de entrada `pixel_values` float32 `[batch, 3, 224, 224]`; tensor de salida `embedding` float32 `[batch, 4096]` |

## Arquitectura y entrenamiento

La arquitectura es el AlexNet original descrito por Krizhevsky, Sutskever y Hinton (NeurIPS 2012): cinco capas convolucionales seguidas de tres capas totalmente conectadas, con ReLU como activacion. EIDORA no reentrena ni ajusta el modelo; toma los pesos preentrenados `AlexNet_Weights.IMAGENET1K_V1` de TorchVision y extrae la activacion de la segunda capa fully connected tras ReLU, que corresponde a 4.096 caracteristicas por imagen. La capa final de 1.000 clases se descarta.

El entrenamiento original fue supervisado sobre ImageNet-1K (1.000 categorias), con la receta simplificada documentada por TorchVision para clasificacion. No se documenta el numero exacto de tokens (no aplica) ni la composicion del dataset mas alla de ImageNet-1K. La model card indica explicitamente que el paquete no declara fine-tuning adicional. El preprocesado es parte del paquete: redimensionar el lado corto a 256 pixeles, recorte central a 224x224, interpolacion bilineal, formato NCHW, normalizacion con media `[0.485, 0.456, 0.406]` y desviacion `[0.229, 0.224, 0.225]`, y reescalado por 0,00392156862745098. La comparacion entre embeddings se hace con normalizacion L2 y similitud coseno.

## Capacidades

- Extraccion de embeddings de imagen: un vector de 4.096 dimensiones por imagen, a partir de la segunda capa fully connected tras ReLU.
- Comparacion de similitud visual mediante similitud coseno sobre vectores normalizados L2.
- Agrupamiento y proyeccion de colecciones de imagenes para exploracion visual.
- Procesamiento de formatos JPEG, PNG, BMP, GIF, TIFF y WebP; solo se lee el primer fotograma de imagenes animadas y la primera pagina de documentos multipagina.
- Conversion a RGB, aplicacion de orientacion EXIF y composicion de transparencias sobre fondo negro.
- Ejecucion en ONNX Runtime con proveedores declarados CUDA, CoreML y CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni generacion de lenguaje. No dispone de modo thinking ni de capacidades multilingues.

## Casos de uso

- Linea base en estudios de representacion visual: usar los embeddings de AlexNet como referencia historica frente a ResNet, ViT o CLIP para medir cuanto ha mejorado la calidad de las representaciones en tareas de recuperacion y agrupamiento.
- Busqueda de imagenes similares en catalogos pequenos: indexar un conjunto de fotografias de objetos y recuperar las mas parecidas por similitud coseno, aprovechando que el modelo funciona sin GPU dedicada.
- Deduplicacion y control de calidad de colecciones: detectar imagenes casi identicas o variantes de un mismo objeto en un archivo digital, con la advertencia de que las caracteristicas orientadas a ImageNet pueden agrupar por apariencia de objeto mas que por procedencia.
- Prototipado rapido de pipelines de vision: al ser un ONNX ligero (0,2 GB) con entrada y salida bien definidas, sirve para validar infraestructura de inferencia (ONNX Runtime, CUDA, CoreML) antes de migrar a modelos mayores.
- Docencia y divulgacion: ilustrar el funcionamiento de un CNN clasico y la diferencia entre clasificacion y extraccion de caracteristicas con un modelo ampliamente citado.
- Comparacion de preparaciones de imagen: los controles ajustables (modo de redimensionado, interpolacion, posicion del recorte, tamano del lado corto, fondo de transparencia) permiten estudiar como afecta el preprocesado a los embeddings resultantes.
- Analisis de ilustraciones digitalizadas: agrupar dibujos y grabados escaneados por similitud visual, aceptando que el sesgo hacia apariencias de objetos de ImageNet puede limitar la coherencia con categorias historicas o culturales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB y el modelo es un CNN de aproximadamente 60 millones de parametros en float32, por lo que la huella de memoria es reducida en comparacion con transformers.
- GPU recomendadas: no especificadas por el autor; los proveedores declarados son CUDA, CoreML y CPU, sujetos al runtime, sistema operativo y hardware instalados.
- Cabe en GPU de consumo: si, por el tamano reducido del modelo y la entrada de 224x224; no se documentan modelos concretos de tarjeta.
- Opciones de despliegue: ONNX Runtime (proveedores CUDA, CoreML, CPU) y la aplicacion EIDORA (version minima 0.1.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Embedding | Licencia | Formato |
|---|---|---|---|---|---|
| AlexNet_IN1k (EIDORA) | no disponible (AlexNet clasico, ~60 M) | 224x224 | 4.096 | `other` (no confirmada) | ONNX |
| ResNet-50 (TorchVision) | ~25,6 M | 224x224 | 2.048 | BSD-3-Clause (software); pesos sujetos a terminos de ImageNet | PyTorch / ONNX |
| ViT-B/16 (TorchVision) | ~86 M | 224x224 | 768 | BSD-3-Clause (software); pesos sujetos a terminos de ImageNet | PyTorch / ONNX |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 224x224 | 512 | MIT (pesos y codigo) | PyTorch / ONNX |

La comparativa se limita a arquitecturas de extraccion de caracteristicas visuales ampliamente disponibles; los datos de licencia de los pesos de ImageNet en TorchVision deben verificarse en la fuente antes de su reutilizacion, igual que advierte la model card de este paquete.

## Limitaciones y advertencias

- Sesgo hacia apariencias de objetos de ImageNet: las caracteristicas pueden favorecer apariencias familiares de objetos frente a categorias historicas o culturales de interes, tal como advierte el autor.
- Calidad de imagen sensible: bordes, fondos, danos y calidad de reproduccion pueden alterar las similitudes; conviene recortar detalles individuales antes de compararlos.
- El recorte central a 224x224 puede excluir la parte relevante de la imagen; los controles avanzados permiten cambiarlo, pero alteran los embeddings.
- Solo se procesa el primer fotograma de imagenes animadas y la primera pagina de documentos multipagina.
- Riesgo de interpretacion erronea: los grupos en una proyeccion no establecen por si mismos sujeto, autoria, fecha o procedencia compartidos.
- Licencia no confirmada para los pesos preentrenados: la licencia BSD-3-Clause de TorchVision cubre el software, no necesariamente cada archivo de pesos; hay que consultar la fuente del checkpoint y los terminos de ImageNet antes de redistribuir o reutilizar comercialmente.
- No es un modelo generativo ni de lenguaje: no admite tool calling, agentes ni razonamiento multi-paso.
- No se documentan pruebas de todos los proveedores de ejecucion declarados; la disponibilidad depende del runtime, sistema operativo y hardware.
- Ausencia de benchmarks publicados en la informacion disponible, lo que impide cuantificar su rendimiento frente a alternativas modernas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/AlexNet_IN1k
- Configuracion del paquete: https://huggingface.co/EIDORA/AlexNet_IN1k/blob/main/config.yaml
- Checkpoint de origen (TorchVision AlexNet): https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.alexnet.html
- Pesos preentrenados IMAGENET1K_V1: https://download.pytorch.org/models/alexnet-owt-7be5be79.pth
- Receta de entrenamiento de TorchVision: https://github.com/pytorch/vision/tree/main/references/classification#alexnet-and-vgg
- Paper original (NeurIPS 2012): https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html
- Sitio web de EIDORA: https://www.eidora.org/
