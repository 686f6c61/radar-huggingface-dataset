# LibreYOLO/LibreYOLO26n-cls

## Resumen

LibreYOLO26n-cls es el modelo «nano» de la familia LibreYOLO26 para clasificación de imágenes, desarrollado por LibreYOLO y entrenado para reconocer las 1.000 clases de ImageNet. Su entrada es de 224 x 224 píxeles y está pensado para inferencia en tiempo real en entornos con recursos muy limitados: apenas 2,87 millones de parámetros, 0,6 GFLOPs y 0,34 ms por imagen en una NVIDIA T4.

Se trata de un modelo especializado exclusivamente en clasificación de imagen (no de detección ni de segmentación), con un backbone HGNetv2 inicializado desde los pesos `hgnetv2_b0.ssld_stage2_ft_in1k` de timm y afinado sobre ImageNet-1K. Alcanza un 73,4 % de Top-1 en la validación de ImageNet-1K con un peso de solo 11,6 MB, lo que lo hace adecuado para despliegue en dispositivos perimetrales, clasificadores de alto rendimiento o como primera etapa de pipelines de visión.

Su relevancia actual radica en la combinación de licencia Apache 2.0, tamaño mínimo y latencia sub-milisegundo, junto con una familia escalonada (n, s, m, l, xl) que permite ajustar el compromiso precisión/latencia sin cambiar de biblioteca ni de formato de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con backbone HGNetv2 (familia YOLO/LibreYOLO26, tarea classify) |
| Parametros totales | 2,87 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada fija de 224 x 224 píxeles) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en `.pt`; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible (modelo de visión con 1.000 clases de ImageNet) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`LibreYOLO26n-cls.pt`, 11,6 MB, SHA-256 `b8f0e817321e6a21cc9d246ce4efc71a5a13778daf3720e132a5bc6bc4c23958`) |

Datos adicionales de la model card: FLOPs 0,6 G, latencia 0,34 ms en T4, precisión Top-1 73,4 %, entrada 224 x 224, librería `libreyolo` (disponible desde LibreYOLO 1.10.0).

## Arquitectura y entrenamiento

El modelo emplea un backbone HGNetv2 de escala B0 (variante nano del bloque de la familia HGNet), con las primeras capas propias del proyecto. La clasificación se obtiene mediante una cabeza de clasificación sobre ese extractor de características, con entrada de 224 x 224 píxeles y salida de 1.000 clases correspondientes a ImageNet-1K.

El entrenamiento parte de los pesos `hgnetv2_b0.ssld_stage2_ft_in1k` publicados por timm (procedentes de PaddleClas, con preentrenamiento en formato SSLD y afinado en ImageNet-1K), que se vuelven a afinar sobre ImageNet-1K para producir este modelo. La documentación del proyecto indica que la metodología completa está en el repositorio del paper (`github.com/LibreYOLO/libreyolo26`). No se detallan en la información disponible el número exacto de tokens o épocas, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (en un modelo de clasificación de imagen estas técnicas no son de aplicación directa).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet con Top-1 de 73,4 %.
- Inferencia en tiempo real: 0,34 ms por imagen en NVIDIA T4, 0,6 GFLOPs.
- Modelo extremadamente compacto: 2,87 M de parámetros y 11,6 MB de peso.
- Integración sencilla con la librería `libreyolo` mediante la clase `LibreYOLO` y guardado de resultados con `save=True`.
- Encaja como extractor/clasificador dentro de pipelines de visión más amplios (pre-filtrado, etiquetado, clasificación de recortes).
- No dispone de tool calling, capacidades de agente, generación de texto, razonamiento, matemáticas, audio ni visión generativa: es un clasificador discriminativo.
- Capacidades multilingües: no aplica, no procesa texto.

## Casos de uso

- Clasificación de imágenes en dispositivos embebidos: con 2,87 M de parámetros y 11,6 MB de peso, se puede ejecutar en Raspberry Pi, Jetson Nano o similares para etiquetar cámaras de bajo coste.
- Pre-filtrado en pipelines de detección: usar el clasificador como primera etapa para descartar rapidamente fotogramas sin contenido relevante antes de un detector más pesado, reduciendo el coste computacional total.
- Clasificación de recortes de objetos: los recortes generados por un detector se pasan a LibreYOLO26n-cls para asignar una de las 1.000 clases de ImageNet a cada región.
- Procesamiento de vídeo en tiempo real: a 0,34 ms en T4, se pueden procesar miles de imágenes por segundo en una sola GPU, lo que permite monitorización de cámaras, análisis de flujo de producto en cadenas de montaje o inspección visual de alta cadencia.
- Etiquetado semi-automático de datasets: el modelo genera etiquetas preliminares sobre lotes de imágenes de un corpus nuevo, que luego se revisan de forma humana, acelerando la construcción de datasets propios.
- Clasificación de imágenes médicas o de calidad industrial como baseline rápido: aunque la salida se limita a las clases de ImageNet, se puede afinar el modelo (fine-tuning) sobre un dataset específico, manteniendo la velocidad y el tamaño reducido.
- Servicio de clasificación de bajo latencia en API REST: con 11,6 MB de peso se puede desplegar en contenedores ligeros, sin necesidad de GPU de gama alta, para peticiones individuales.

## Benchmarks y rendimiento

| Modelo | Top-1 (%) | Parametros (M) | FLOPs (G) | Latencia T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-cls | 73,36 | 2,87 | 0,6 | 0,34 |
| LibreYOLO26s-cls | 75,4 | 3,21 | 1,0 | 0,39 |
| LibreYOLO26m-cls | 79,9 | 7,55 | 2,3 | 0,63 |
| LibreYOLO26l-cls | 82,4 | 15,58 | 5,5 | 1,02 |
| LibreYOLO26xl-cls | 84,3 | 35,33 | 13,1 | 2,00 |

Datos declarados por el autor del modelo en la model card (resultados en validación de ImageNet-1K; el valor de Top-1 de 73,36 % aparece marcado como `verified: false`). La model card muestra además 73,4 % en la tabla de resultados y 73,36 % en el model-index. No se han publicado en la información disponible resultados de benchmarks adicionales frente a otros modelos de la literatura (por ejemplo, ResNet o MobileNet), por lo que no se ofrece comparativa numérica con familiares externos.

## Requisitos de hardware

- VRAM estimada para inferencia: entorno a decenas de megabytes en FP32 (peso de 11,6 MB más activaciones de una imagen 224 x 224); con batch grande puede mantenerse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU NVIDIA moderna funciona; la latencia declarada (0,34 ms) se midió en una T4. En A100 o H100 el throughput escalaría proporcionalmente al ancho de banda y a los tensor cores.
- Cabe en GPU de consumo: sí, en cualquier GTX/RTX con al menos 1 GB de VRAM; también es viable en CPU con latencias mayores y en aceleradores integrados con soporte para operadores de PyTorch/ONNX.
- Opciones de despliegue: librería `libreyolo` (vía `pip install -U libreyolo`); al ser un `.pt` de PyTorch, se puede exportar y servir con TorchServe, ONNX Runtime o TensorRT si se realiza conversión previa. No se documenta soporte nativo para llama.cpp, Ollama, vLLM ni TGI (no son herramientas pensadas para este tipo de modelo).
- Latencia y throughput estimados: 0,34 ms por imagen en T4 declarado por el autor; con batching se puede alcanzar throughput de miles de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Top-1 ImageNet (%) | Parametros (M) | Latencia T4 (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LibreYOLO26n-cls | 73,36 | 2,87 | 0,34 | Apache 2.0 | Hugging Face, librería `libreyolo` |
| LibreYOLO26s-cls | 75,4 | 3,21 | 0,39 | Apache 2.0 | Hugging Face, librería `libreyolo` |
| LibreYOLO26m-cls | 79,9 | 7,55 | 0,63 | Apache 2.0 | Hugging Face, librería `libreyolo` |
| LibreYOLO26l-cls | 82,4 | 15,58 | 1,02 | Apache 2.0 | Hugging Face, librería `libreyolo` |
| LibreYOLO26xl-cls | 84,3 | 35,33 | 2,00 | Apache 2.0 | Hugging Face, librería `libreyolo` |

La comparativa natural es dentro de la propia familia LibreYOLO26, que ofrece un gradiente claro de precisión frente a latencia y tamaño. No se dispone en la información proporcionada de comparativas numéricas frente a otros clasificadores de la literatura (MobileNet, EfficientNet, ResNet), por lo que estos datos se marcan como no disponibles.

## Limitaciones y advertencias

- Sesgos y dominio: el modelo está entrenado sobre ImageNet-1K, por lo que hereda los sesgos de ese dataset (clases sesgadas hacia categorías de objetos y animales, escasa representación de contextos no occidentales). No es apto para clasificación de dominios fuera de su distribución sin afinado.
- Salida cerrada: no puede detectar «desconocido» ni abstenerse; siempre asigna una de las 1.000 clases, lo que produce falsos positivos confiados en entradas fuera de distribución.
- Resolución fija: la entrada está pensada para 224 x 224 píxeles; imágenes con objetos pequeños o detalles finos pierden información al redimensionarse.
- No soporta texto, audio ni generación: no es un modelo multimodal generativo.
- Licencia Apache 2.0: permite uso comercial y modificación, siempre que se mantengan los avisos de copyright y se respete el fichero NOTICE con las atribuciones de los componentes base (HGNetv2 y pesos de timm/PaddleClas).
- Verificación de resultados: el Top-1 de 73,36 % aparece con `verified: false` en el model-index; conviene validar la precisión en el dataset propio antes de producción.
- Fecha de publicación: los pesos se publicaron el 24 de diciembre de 2026, por lo que el ecosistema de herramientas y documentación asociado puede estar en evolución y la comunidad aún es muy pequeña (81 descargas, 1 like en el momento de la ficha).
- Tamaño del repositorio en Hugging Face: 0,0 GB (solo se distribuye el fichero `.pt` de 11,6 MB); no se incluyen configuraciones de despliegue ni versiones cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26n-cls
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper: https://github.com/LibreYOLO/libreyolo26
- Documentación: https://www.libreyolo.com/docs/models/libreyolo26
- Cuaderno de inicio rápido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección completa de modelos: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Pesos base HGNetv2 (timm): https://huggingface.co/timm/hgnetv2_b0.ssld_stage2_ft_in1k
- Dataset ImageNet-1K: https://huggingface.co/datasets/ILSVRC/imagenet-1k
- Cita del proyecto (Zenodo): https://doi.org/10.5281/zenodo.25725781
