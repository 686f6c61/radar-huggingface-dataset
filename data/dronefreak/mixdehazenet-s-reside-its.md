# dronefreak/mixdehazenet-s-reside-its

## Resumen

MixDehazeNet-S es una red neuronal convolucional para la eliminación de niebla en imágenes individuales (single image dehazing), desarrollada originalmente por los autores del artículo MixDehazeNet (IJCNN 2024). Este repositorio concreto es un espejo no oficial creado por dronefreak que reproduce fielmente los pesos oficiales del modelo, los empaqueta en formato safetensors y añade una evaluación independiente. El modelo resuelve el problema de recuperar una imagen limpia a partir de una entrada con dispersión atmosférica, y resulta relevante como referencia compacta y reproducible para tareas de restauración de imagen.

La arquitectura es una U-Net convolucional de cinco etapas construida sobre el marco DehazeFormer, donde cada bloque Transformer se sustituye por un bloque Mix Structure. Con solo 3,16 millones de parámetros, la variante S es la más ligera de la familia (frente a B con 6,25M y L con 12,42M). Fue entrenada sobre el conjunto ITS de RESIDE-Standard, compuesto por 13.990 pares de imágenes con y sin niebla provenientes de 1.399 escenas interiores sintéticas.

El checkpoint se publica bajo licencia MIT y se distribuye como pesos de solo inferencia. No es un modelo generativo de propósito general ni un modelo de lenguaje: es un operador de image-to-image especializado. Su interés práctico radica en que ofrece un rendimiento verificado (PSNR 39,47 dB, SSIM 0,995 en SOTS indoor) con un coste computacional mínimo, lo que lo hace adecuado para pipelines de visión embebidos y restauración en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixDehazeNet-S (CNN tipo U-Net de 5 etapas, basada en DehazeFormer con bloques Mix Structure) |
| Parametros totales | 3.167.632 (3,16M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y PyTorch .pth (MixDehazeNet-s.pth) |
| Tarea | single image dehazing (image-to-image) |
| Resolucion de entrada | cualquier tamano (el modelo rellena internamente) |
| Rango de entrada/salida | [-1, 1] |
| Dataset de entrenamiento | RESIDE-ITS (13.990 pares, 1.399 escenas interiores) |
| Epoca de entrenamiento | 445 (best_psnr registrado en el checkpoint) |

## Arquitectura y entrenamiento

MixDehazeNet-S es una red convolucional de cinco etapas con estructura de U-Net. Hereda de DehazeFormer el patch embedding, la fusión de skip connections con selective kernel y la cabeza de salida con la formulación `K * I - B + I`. La innovación principal es la sustitución de cada bloque Transformer por un Mix Structure block, que combina dos mitades. La primera es un módulo paralelo multiescala de kernels grandes: tres convoluciones depthwise dilatadas con campos receptivos de 7, 13 y 19 píxeles se ejecutan en paralelo y se mezclan mediante un MLP. La segunda es un módulo de atención paralela mejorado, donde atención por píxel simple, atención por canal y atención por píxel se ejecutan en paralelo en lugar de en serie, lo que según los autores se adapta mejor a la niebla distribuida de forma irregular.

Las variantes S, B y L difieren únicamente en profundidad: 2-2-4-2-2 bloques para S, 4-4-8-4-4 para B y 8-8-16-8-8 para L. El modelo se entrenó sobre RESIDE-ITS, un conjunto sintético generado con el modelo de dispersión atmosférica estándar. No se documentan en la información disponible detalles sobre el número de tokens, composición exacta del dataset más allá del recuento de pares, ni sobre el uso de RLHF/DPO (no aplicable a esta tarea). El checkpoint original fue entrenado con DataParallel, de ahí el prefijo `module.` en las claves, que el espejo elimina en la versión safetensors.

## Capacidades

- Eliminación de niebla en imágenes individuales (single image dehazing): recupera la imagen limpia a partir de una entrada con dispersión atmosférica.
- Procesamiento de imágenes de cualquier resolución, ya que la red rellena internamente los bordes.
- Restauración de imagen en el dominio de escenas interiores sintéticas (RESIDE-ITS).
- Inferencia determinista de image-to-image, sin generación de texto ni razonamiento simbólico.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües (no procesa texto).
- No incluye modo thinking, visión general, audio ni otras modalidades más allá de imagen a imagen.

## Casos de uso

- Restauración de imágenes de vigilancia: el modelo puede limpiar fotogramas con niebla en cámaras de interior, donde su bajo coste (3,16M de parámetros) permite procesar secuencias a alta frecuencia sin GPU dedicada.
- Preprocesado en pipelines de visión artificial: aplicar dehazing antes de detección de objetos o segmentación mejora la calidad de la entrada en condiciones de baja visibilidad, y el modelo cabe en memoria de dispositivos embebidos.
- Fotografía computacional en dispositivos móviles: al ser un modelo de 3,16M de parámetros, puede integrarse en aplicaciones de cámara para corregir escenas con niebla o bruma en tiempo real.
- Restauración de imágenes de drones: el nombre del autor y el contexto de RESIDE sugieren aplicaciones aéreas; el modelo puede limpiar imágenes capturadas en exteriores con bruma antes de tareas de mapeo o inspección.
- Dataset augmentation y generación de pares sintéticos: el modelo puede usarse para generar versiones limpias de imágenes con niebla sintética en la creación de datasets de entrenamiento para otras tareas de visión.
- Evaluación y benchmarking de métodos de dehazing: al ser un checkpoint reproducible con métricas verificadas, sirve como línea base en comparativas de restauración de imagen.
- Investigación en arquitecturas híbridas CNN-Transformer: el bloque Mix Structure es un objeto de estudio para quienes investigan alternativas ligeras a los Transformers en visión.

## Benchmarks y rendimiento

Resultados en SOTS indoor (500 pares), según la model card:

| Metrica | Reportado en README oficial | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 39,47 | 39,47 |
| SSIM | 0,995 | 0,995 |

Comparativa entre variantes de la familia, medida por el autor del espejo con el código de evaluación oficial:

| Repositorio | Variante | Entrenado en | Parametros | Test set | Medido | Reportado |
|---|---|---|---|---|---|---|
| mixdehazenet-s-reside-its (este) | S | RESIDE-ITS | 3,16M | SOTS indoor | 39,47 / 0,995 | 39,47 / 0,995 |
| mixdehazenet-b-reside-its | B | RESIDE-ITS | 6,25M | SOTS indoor | 40,90 / 0,996 | 40,90 / 0,996 |
| mixdehazenet-l-reside-its | L | RESIDE-ITS | 12,42M | SOTS indoor | 42,63 / 0,997 | 42,62 / 0,99 |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, en SOTS outdoor u otros conjuntos).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para imágenes de resolución moderada; el modelo tiene 3,16M de parámetros (aproximadamente 12,7 MB en fp32), por lo que la memoria dominante es la de las activaciones intermedias.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 queda sobredimensionada para este modelo. Una GPU integrada o una Jetson Nano puede ejecutarlo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (GTX 1050 en adelante), e incluso en CPU para imágenes de tamaño moderado.
- Opciones de despliegue: PyTorch nativo (código oficial en el repositorio de GitHub), exportación a ONNX o TorchScript no documentada pero viable por la simplicidad de la arquitectura. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dado el reducido número de parámetros, se espera latencia de milisegundos por imagen en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | PSNR SOTS indoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MixDehazeNet-S (este) | 3,16M | cualquier resolucion | 39,47 dB | MIT | Hugging Face (espejo) |
| MixDehazeNet-B | 6,25M | cualquier resolucion | 40,90 dB | MIT | Hugging Face (espejo) |
| MixDehazeNet-L | 12,42M | cualquier resolucion | 42,63 dB | MIT | Hugging Face (espejo) |
| DehazeFormer (familia base) | no disponible en la informacion | cualquier resolucion | no disponible en la informacion | no disponible | repositorio oficial |

La comparativa se limita a la propia familia MixDehazeNet, ya que la información proporcionada no incluye datos de otros modelos de dehazing como FFA-Net, AECR-Net o DehazeFormer en sus variantes concretas. No se dispone de cifras verificables para establecer una comparación cruzada fiable.

## Limitaciones y advertencias

- Entrenado exclusivamente con niebla sintética (RESIDE-ITS): los autores advierten que los modelos entrenados con niebla sintética pueden no transferir bien a fotografías reales con niebla.
- Dominio restringido a escenas interiores: el conjunto ITS contiene escenas de interior; el rendimiento en exteriores no está verificado en la información disponible.
- Riesgo de artefactos y alucinación visual: como todo modelo de restauración, puede inventar texturas o colores no presentes en la escena original, especialmente en regiones muy degradadas.
- Sin datos sobre sesgos: no se documentan sesgos conocidos, pero el dataset sintético puede introducir un sesgo hacia condiciones de iluminación y tipos de niebla específicos.
- Licencia MIT: permite uso comercial, pero el espejo es no oficial; conviene verificar la procedencia de los pesos originales en el repositorio de GitHub de los autores.
- Sin soporte documentado para cuantización: no se ofrecen variantes GGUF, ONNX ni cuantizadas, lo que limita el despliegue en entornos que no dispongan de PyTorch.
- Requiere clonar el repositorio oficial para obtener el código del modelo: el espejo solo contiene pesos y configuración, no la definición de la arquitectura.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa más allá de la del propio autor del espejo.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/mixdehazenet-s-reside-its
- Repositorio oficial de código: https://github.com/AmeryXiong/MixDehazeNet
- Articulo (arXiv): https://arxiv.org/abs/2305.17654
- Dataset RESIDE-ITS en el Hub: https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Espejo MixDehazeNet-B: https://huggingface.co/dronefreak/mixdehazenet-b-reside-its
- Espejo MixDehazeNet-L: https://huggingface.co/dronefreak/mixdehazenet-l-reside-its
- Demo (video): https://huggingface.co/dronefreak/mixdehazenet-s-reside-its/resolve/main/assets/demo_banner.mp4
- Ejemplos (imagen): https://huggingface.co/dronefreak/mixdehazenet-s-reside-its/resolve/main/assets/examples.jpg
- Libreria de evaluacion SSIM: https://github.com/VainF/pytorch-msssim
