# ExclusiveMoviesOfficial/resnet-50

## Resumen

`ExclusiveMoviesOfficial/resnet-50` es una réplica en el Hub de Hugging Face de los pesos de `microsoft/resnet-50` (revisión `34c2154c194f829b11125337b98c8f5f9965ff19`), republicada por EXCLUSIVE MOVIES LTD el 9 de diciembre de 2026. Según la propia model card, ninguno de los ficheros compartidos con el origen difiere (6 ficheros comparados por sha256 y por object id de LFS), y la organización republicadora no ha entrenado, ajustado ni evaluado el modelo. Es, por tanto, un espejo de un artefacto ya existente, no un modelo nuevo.

El modelo subyacente es ResNet-50 v1.5, una red neuronal convolucional de 25.610.152 parámetros preentrenada sobre ImageNet-1k a resolución 224x224, introducida en el artículo "Deep Residual Learning for Image Recognition" (He et al., 2016). Su relevancia es histórica y práctica: popularizó el aprendizaje residual y las conexiones de salto, que permiten entrenar redes mucho más profundas, y sigue siendo una línea base estándar de clasificación de imágenes en 1.000 clases con un coste computacional bajo.

La ficha se redacta a partir de la model card del repositorio y de los metadatos del Hub; no se dispone de resultados de benchmarks medidos en esta copia ni de datos de entrenamiento, idiomas o cuantizaciones declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (ResNet-50 v1.5, bloques bottleneck con conexiones de salto) |
| Parametros totales | 25.610.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors en precisión de entrenamiento; no se declaran variantes cuantizadas) |
| Idiomas soportados | no disponibles (tarea de clasificación de imágenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`); el repositorio declara soporte de PyTorch, TensorFlow y JAX |

## Arquitectura y entrenamiento

ResNet-50 v1.5 es una red convolucional con 50 capas y bloques bottleneck (convoluciones 1x1, 3x3 y 1x1) conectados mediante conexiones residuales de salto. La diferencia respecto a la v1 original está en los bloques que requieren reducción de resolución: la v1 aplica stride 2 en la primera convolución 1x1, mientras que la v1.5 lo aplica en la convolución 3x3. Según NVIDIA, esta variante es aproximadamente un 0,5 % más precisa en top-1 a costa de una pérdida de rendimiento de en torno al 5 % en imágenes por segundo.

El preentrenamiento se realizó sobre ImageNet-1k a 224x224 según la documentación de origen. La model card no especifica el número de tokens ni de épocas, la composición del dataset, ni si hubo etapas de ajuste con RLHF o DPO (no aplicables a un clasificador de imágenes). Tampoco se registra en esta copia la procedencia del backbone ni el modo de medición (`eval()` frente a `train()`) de las cifras publicadas, lo que impide reproducir cualquier métrica a partir de la propia card.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k a 224x224 mediante `ResNetForImageClassification`.
- Extracción de características visuales: la red puede usarse como backbone para tareas posteriores (detección, segmentación, búsqueda por similitud, clasificación con etiquetas propias tras ajuste fino).
- Inferencia en tres ecosistemas declarados: PyTorch, TensorFlow y JAX, con pesos en safetensors.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo ni de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión generativa, audio): no disponibles; sólo visión de entrada para clasificación.

## Casos de uso

- Clasificación automática de imágenes en pipelines de medios: etiquetar un lote de fotografías con una de las 1.000 clases de ImageNet antes de pasar a un sistema de búsqueda o de moderación, aprovechando los 25,6 M de parámetros y la baja latencia en GPU.
- Línea base de evaluación de preprocesado: usar el modelo sin ajuste para comprobar que la normalización, el redimensionado a 224x224 y el cambio de formato de color del pipeline de datos producen logits coherentes antes de entrenar un modelo propio.
- Filtrado rápido en cámaras o dispositivos con presupuesto de cómputo reducido: el tamaño del modelo (0,4 GB de repositorio) y su naturaleza convolucional permiten ejecutarlo en CPU o en GPUs de gama de consumo para descartar clases irrelevantes en tiempo casi real.
- Extracción de características para búsqueda visual: congelar el backbone y usar las activaciones de la última capa convolucional como vector para indexación por similitud en catálogos de productos o archivos de imágenes.
- Ajuste fino para dominios concretos con pocos datos: sustituir la cabeza de 1.000 clases por una capa de salida adaptada a un problema específico (control de calidad industrial, clasificación de cultivos, radiografía simple) reutilizando el preentrenamiento en ImageNet-1k.
- Docencia y reproducción de investigación: servir como referencia reproducible de una CNN residual clásica para prácticas de transferencia de aprendizaje y comparaciones con arquitecturas más recientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de precisión top-1 ni top-5 para esta copia, y la sección de procedencia indica que no se ha ejecutado ninguna verificación de descarga y carga del artefacto ni se conserva registro de métricas asociado a los pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 100 MB en FP32 para 25,6 M de parámetros (0,1 GB), más el sobrecoste de activaciones por lote; en un lote pequeño cabe holgadamente en 1 GB de memoria.
- GPU recomendadas: no es necesario hardware de centro de datos; cualquier GPU CUDA reciente (RTX 3090, RTX 4090, A100, H100) ejecuta la inferencia con margen sobrado. En CPU moderna la clasificación de una sola imagen es viable con latencias de decenas de milisegundos, aunque este dato no está medido en la información disponible.
- Caben en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM, y también en gráficas integradas mediante ejecución en CPU.
- Opciones de despliegue: `transformers` con PyTorch, TensorFlow o JAX (formatos declarados); exportación a ONNX o TorchScript no está documentada en la card; vLLM, llama.cpp o Ollama no son aplicables a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles. La única referencia publicada es que la variante v1.5 pierde en torno al 5 % de imágenes por segundo respecto a la v1 según NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/resnet-50 (copia) | 25,6 M | Imagen 224x224 | No disponible en esta copia | Apache-2.0 | Hugging Face, 167 descargas, 0 likes |
| microsoft/resnet-50 (origen) | 25,6 M | Imagen 224x224 | El de la model card de origen; no reproducido aquí | Apache-2.0 | Hugging Face, repositorio activo |
| Otras variantes ResNet en el Hub | no disponible | no disponible | no disponible | no disponible | Búsqueda en el Hub por "resnet" |

La comparación se limita al parrón-replica del mismo artefacto, ya que no se han proporcionado datos de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Esta copia no añade nada a `microsoft/resnet-50`: es un espejo byte a byte, por lo que cualquier limitación del original se mantiene intacta.
- Riesgo de suplantación de origen: el repositorio lo publica una organización ajena al autor original (EXCLUSIVE MOVIES LTD), que declara explícitamente no haber entrenado ni evaluado el modelo. Para producción conviene fijar la referencia `microsoft/resnet-50` y su revisión, no esta copia.
- Sesgos conocidos: ImageNet-1k presenta desequilibrios de clase y sesgos geográficos y culturales que se trasladan a las predicciones; la card no documenta análisis de sesgo.
- Riesgo de clasificación errónea fuera de dominio: al ser un clasificador cerrado de 1.000 clases, cualquier imagen fuera de esas categorías se fuerza a la clase más probable, sin señal de "ninguna de las anteriores".
- Limitaciones de idioma y contexto: sin componente textual ni ventana de contexto; no admite prompts ni etiquetas personalizadas sin ajuste fino.
- Restricciones de licencia: los pesos se declaran Apache-2.0, pero el dataset citado, `imagenet-1k` (resolve a `ILSVRC/imagenet-1k`), aparece como "other" y con acceso restringido (gated), con términos de uso aplicables; esto afecta al uso comercial y a la redistribución de los datos, no necesariamente a los pesos.
- La procedencia del backbone y del exportador de tokenizador figuran como "no registradas", y la verificación de carga del artefacto como "no realizada".
- No se documenta el modo de evaluación (`eval()` o `train()`) de las cifras publicadas; con capas de normalización por lotes, la diferencia entre modos puede alterar las métricas de forma significativa.
- No hay registro de ejecución (comando, kernel, fichero de métricas) que respalde las cifras citadas en la card de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/resnet-50
- Modelo de origen: https://huggingface.co/microsoft/resnet-50
- Revisión de origen: `34c2154c194f829b11125337b98c8f5f9965ff19`
- Paper ResNet: https://arxiv.org/abs/1512.03385
- Documentación de ResNet en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/resnet
- Ficha de NVIDIA para ResNet-50 v1.5: https://catalog.ngc.nvidia.com/orgs/nvidia/resources/resnet_50_v1_5_for_pytorch
- Dataset citado: https://huggingface.co/datasets/ILSVRC/imagenet-1k
- Imagen de arquitectura: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/resnet_architecture.png
