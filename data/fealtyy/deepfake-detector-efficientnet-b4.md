# Fealtyy/deepfake-detector-efficientnet-b4

## Resumen

Deepfake detector (EfficientNet-B4) es un clasificador de imagenes binario desarrollado por Madhav Bhanushali (usuario Fealtyy en Hugging Face) que distingue entre caras reales y caras manipuladas (face swaps y caras sinteticas generadas por GAN). El modelo parte de una red convolucional EfficientNet-B4 implementada en `timm`, con 17,7 millones de parametros, y anade una cabeza de clasificacion de dos clases sobre la que aplica softmax para producir las probabilidades `[real, fake]`.

El flujo de inferencia no es puramente end-to-end: el modelo espera una cara ya recortada, de modo que el pipeline completo combina un detector de caras (OpenCV DNN ResNet-10 SSD, incluido en el repositorio) que localiza y recorta el rostro, seguido del clasificador EfficientNet-B4 que puntua el recorte redimensionado a 224 × 224 con normalizacion ImageNet.

Su relevancia es practica y limitada: es un detector ligero (0,2 GB de repositorio, licencia MIT) util para experimentacion, demos y filtrado preliminar, pero el propio autor advierte que los resultados publicados (99,24 % de accuracy y AUC-ROC 0,9968 en validacion) son in-distribution y que el rendimiento frente a generadores de difusion modernos es desconocido y probablemente inferior. No esta pensado para decisiones de alto impacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B4 (CNN, `timm` `efficientnet_b4`) con cabeza de 2 clases |
| Parametros totales | 17.677.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y state dict PyTorch; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (recomendado) y `best_model_v4.pth` (state dict PyTorch, mismos pesos) |

## Arquitectura y entrenamiento

La arquitectura es una EfficientNet-B4, resultado del metodo de escalado compuesto de Tan y Le (ICML 2019), que equilibra profundidad, anchura y resolucion de entrada mediante busqueda arquitectonica. Sobre el backbone se anade una cabeza lineal de dos salidas para clasificacion binaria real/fake. La entrada es un recorte facial RGB de 224 × 224 normalizado con las medias y desviaciones de ImageNet. El modelo se carga con `timm.create_model("efficientnet_b4", pretrained=False, num_classes=2)`.

El entrenamiento es multi-dataset: combina FaceForensics++ (videos originales y manipulados, con face swaps y reenactment), caras sinteticas StyleGAN2 y el conjunto de 140k Real and Fake Faces de Kaggle. El autor no publica el numero de tokens ni de imagenes exactas, ni detalla el split de validacion ni el script de evaluacion. El pipeline de entrenamiento parte del proyecto DeepfakeDetector de T Rahul Singh, Mallikarjun Macherla y Sainath (licencia MIT), sustituyendo la EfficientNet-B0 original por una EfficientNet-B4. No se documenta uso de RLHF, DPO ni tecnicas de aumento especificas mas alla del recorte facial previo.

## Capacidades

- Clasificacion binaria de imagenes de caras: devuelve probabilidad de `real` y de `fake` sobre un recorte facial.
- Deteccion de face swaps y caras sinteticas generadas por GAN (estilo StyleGAN2).
- Integracion con detector de caras OpenCV DNN ResNet-10 SSD incluido en el repositorio para fotos completas.
- Procesamiento frame a frame de video (sin modelo temporal).
- Libreria `timm` y pesos en `safetensors` para carga rapida y segura.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador de vision puro.
- No tiene capacidades multilingues, de audio ni de generacion de texto.

## Casos de uso

- Filtrado preliminar de imagenes en plataformas de moderacion: el modelo puede puntuar recortes faciales subidos por usuarios y marcar como sospechosos aquellos con probabilidad `fake` alta, derivando los casos dudosos a revision humana. Es adecuado por su bajo coste computacional (17,7 M de parametros) y su licencia MIT.
- Demo educativa y experimentacion: el Space de demostracion y el codigo de `app.py` permiten ilustrar como funciona un detector de deepfakes basado en CNN, util en docencia o talleres de seguridad.
- Analisis forense asistido: como primera senal en un pipeline de verificacion de autenticidad de imagenes periodisticas, siempre acompanado de otras tecnicas y de revision humana, dado el riesgo de falsos positivos.
- Deteccion de caras sinteticas en datasets: filtrar imagenes generadas por StyleGAN2 al construir conjuntos de datos de caras reales, reduciendo contaminacion.
- Investigacion en robustez de detectores: servir como baseline reproducible (pesos publicos, licencia permisiva) para comparar con detectores mas modernos frente a difusion.
- Procesamiento por lotes de videos: al puntuar frame a frame, puede integrarse en un pipeline que agregue las probabilidades por fotograma (media, maximo o votacion) para senalar videos sospechosos, con la cautela de que no hay modelo temporal.
- Integracion en herramientas de codigo abierto: al ser MIT y cargarse via `timm`, puede embeberse en aplicaciones Python existentes sin dependencias propietarias.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy de validacion | 99,24 % |
| AUC-ROC de validacion | 0,9968 |

Estos resultados proceden del entrenamiento del autor sobre un split held-out de las fuentes de entrenamiento. El script de evaluacion y el split no estan publicados, por lo que deben interpretarse como resultados in-distribution y no como medida del rendimiento frente a metodos de deepfake nuevos. No se han publicado comparaciones con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo solo (17,7 M de parametros); en la practica, unos 1-2 GB contando el detector de caras OpenCV y el framework.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100, H100, RTX 4090, RTX 3090, RTX 3060 o incluso T4 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas; tambien puede ejecutarse en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch + `timm` (via recomendada), `safetensors` para carga, OpenCV (`opencv-python-headless` 4.x) para el detector de caras. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos por imagen en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Notas |
|---|---|---|---|---|
| Deepfake detector EfficientNet-B4 (este) | 17,7 M | 224 × 224 RGB | MIT | Entrenado con FaceForensics++, StyleGAN2 y 140k Real/Fake |
| TRahulsingh/DeepfakeDetector (base) | EfficientNet-B0 | 224 × 224 RGB | MIT | Pipeline original del que deriva; backbone mas pequeno |
| Detectores basados en FaceForensics++ (p. ej. Xception) | variable | variable | depende del dataset | Referencia academica habitual; no disponible como modelo publicado comparable en la informacion |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y procedencia.

## Limitaciones y advertencias

- Nuevos generadores: entrenado con face swaps y caras GAN de la era StyleGAN2; la precision frente a imagenes de difusion y herramientas de face swap recientes es desconocida y probablemente menor.
- Procesamiento frame a frame: no hay modelo temporal, por lo que la coherencia entre fotogramas de un video no se explota.
- Dependencia del recorte facial: si no se detecta cara, se puntua la imagen completa, lo que reduce la fiabilidad; compresion fuerte, baja resolucion, oclusiones y poses extremas tambien degradan la precision.
- Riesgo de falsos positivos sobre personas reales: el autor advierte explicitamente de este riesgo.
- No apto para decisiones de alto impacto: no debe usarse como unica evidencia en contextos forenses, legales, periodisticos o de moderacion.
- Datos de entrenamiento no redistribuidos: FaceForensics++ requiere solicitud de acceso y restringe su uso; los terminos de los datasets originales siguen aplicando aunque el modelo sea MIT.
- Licencia MIT: permite uso comercial, pero no exime de las obligaciones de los datasets de entrenamiento ni de las advertencias anteriores.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fealtyy/deepfake-detector-efficientnet-b4
- Demo Space: https://huggingface.co/spaces/Fealtyy/deepfake-detector
- Codigo del demo (`app.py`): https://huggingface.co/spaces/Fealtyy/deepfake-detector/blob/main/app.py
- Proyecto base DeepfakeDetector: https://github.com/TRahulsingh/DeepfakeDetector
- FaceForensics++: https://github.com/ondyari/FaceForensics
- Paper EfficientNet (Tan & Le, ICML 2019): https://arxiv.org/abs/1905.11946
- Implementacion `timm`: https://github.com/huggingface/pytorch-image-models
