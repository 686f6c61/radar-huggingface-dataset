# 22f3003138/dlp-w10-mosquito

## Resumen

dlp-w10-mosquito es un sistema de visión artificial en dos etapas publicado en Hugging Face por el usuario 22f3003138, aparentemente como proyecto de un curso (la nomenclatura "DLP Week 10" sugiere un módulo semanal de un programa de deep learning). El sistema combina un detector de objetos YOLO26 de una sola clase (mosquito) con dos clasificadores de especie basados en timm, cuyas probabilidades se promedian para producir la predicción final.

El modelo resuelve un problema concreto de entomología aplicada y salud pública: localizar mosquitos en imágenes y determinar su especie, lo que resulta relevante para programas de vigilancia de vectores de enfermedades como malaria, dengue o fiebre amarilla. La aproximación en dos etapas (detección y recorte, seguida de clasificación) es habitual cuando el objeto de interés ocupa una fracción pequeña de la imagen y el clasificador necesita un encuadre limpio para funcionar bien.

Se trata de un artefacto de tamaño reducido (repositorio de 1,8 GB, 55 descargas, sin likes) y con documentación mínima: la model card solo describe la estructura de ficheros y el procedimiento de inferencia, sin detallar datos de entrenamiento, métricas ni procedencia del dataset. La licencia AGPL-3.0 impone obligaciones copyleft relevantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en dos etapas: detector YOLO26 (Ultralytics) + dos clasificadores timm (EVA-02 y ConvNeXt V2) con promedio de probabilidades |
| Parametros totales | no disponible (depende de los checkpoints; EVA-02 base ronda 86 M y ConvNeXt V2 base ronda 89 M, aunque no se confirma en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en .pt y .safetensors sin indicar variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | detector.pt (PyTorch/Ultralytics); classifier_eva02b.safetensors y classifier_cnxv2b.safetensors; pipeline_config.json |

## Arquitectura y entrenamiento

La arquitectura es un pipeline secuencial de visión. La primera etapa es un detector YOLO26 de una clase entrenado para localizar mosquitos; se ejecuta sobre la imagen redimensionada con lado largo 1024 e imgsz 640. La segunda etapa toma la caja de mayor confianza, recorta un cuadrado de la imagen original con un margen del 0,15 y lo pasa por dos clasificadores de 6 clases: un EVA-02 base patch14 a 448 px (eva02_base_patch14_448.mim_in22k_ft_in22k_in1k) y un ConvNeXt V2 base a 384 px (convnextv2_base.fcmae_ft_in22k_in1k_384). Ambos clasificadores aplican flip TTA y sus probabilidades se promedian.

No se especifica en la información disponible el número de imágenes de entrenamiento, la composición del dataset, la procedencia de las etiquetas de especie ni si hubo aumento de datos más allá del flip TTA en inferencia. Tampoco se documenta ningún proceso de ajuste fino con RLHF ni técnicas de decodificación, al no tratarse de un modelo generativo. La innovación técnica destacable es el uso de dos clasificadores de familias distintas (atención global en EVA-02 frente a convoluciones puras en ConvNeXt V2) y su ensemble por promedio, que suele mejorar la robustez frente a variaciones de iluminación y encuadre.

## Capacidades

- Detección de mosquitos en imágenes mediante YOLO26 de una clase, con salida de cajas delimitadoras y confianza.
- Clasificación de especie entre 6 clases, definidas en pipeline_config.json (los nombres concretos no se detallan en la información disponible).
- Ensemble de dos clasificadores con flip TTA para mayor estabilidad de la predicción.
- Procesamiento de imágenes RGB estáticas; no se documenta soporte de vídeo, aunque podría aplicarse fotograma a fotograma.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la detección y clasificación descritas.

## Casos de uso

- Vigilancia entomológica en salud pública: procesar trampas de luz o imágenes de campo para identificar qué especies de mosquito circulan en una zona y priorizar intervenciones de control vectorial.
- Monitorización automatizada de trampas con cámara: integrar el pipeline en estaciones de captura que envíen imágenes periódicas y generar alertas cuando se detecte una especie de interés sanitario.
- Investigación académica en ecología de vectores: clasificar grandes volúmenes de imágenes recogidas en estudios de campo, reduciendo el trabajo manual de identificación taxonómica.
- Validación de campañas de fumigación: comparar la presencia y composición de especies antes y después de una intervención para evaluar su eficacia.
- Aplicaciones ciudadanas de ciencia participativa: permitir que usuarios envíen fotos de mosquitos y obtener una identificación preliminar de especie como apoyo, no como sustituto de un entomólogo.
- Control de calidad en criaderos o laboratorios: verificar automáticamente que las imágenes de insectos capturados corresponden a la especie esperada en un experimento.
- Docencia y formación: usar el pipeline como ejemplo práctico de detección en dos etapas y ensembles de clasificadores en cursos de visión artificial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño de los checkpoints (EVA-02 base y ConvNeXt V2 base a resoluciones 448 y 384 px) se estima un consumo moderado, del orden de 2 a 4 GB en FP16, aunque esta cifra es una estimación y no un dato del autor.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para ejecutar detector y clasificadores en FP16; una RTX 3060, RTX 4060 o superior sería suficiente en la práctica.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 6 GB o más, dado el tamaño de los componentes.
- Opciones de despliegue: Ultralytics para el detector (Python), timm o safetensors para los clasificadores; exportación a ONNX o TensorRT posible para el detector, no documentada para los clasificadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dlp-w10-mosquito | Detección + clasificación de especies | no disponible | no aplica | AGPL-3.0 | Hugging Face (55 descargas) |
| YOLOv8/YOLO11 (Ultralytics) | Detección de objetos genérica | 3-68 M según variante | no aplica | AGPL-3.0 | Amplia, muy documentada |
| DINOv2 (Meta) | Backbone de visión autosupervisado | 22-1100 M | no aplica | Apache 2.0 (mayoría de variantes) | Hugging Face, amplia adopción |
| Modelos especializados de insectos (p. ej. IP102 baselines) | Clasificación de insectos | variable | no aplica | variable | Repositorios académicos |

La comparación directa es limitada: no existen muchos pipelines públicos específicos de detección y clasificación de mosquitos con esta estructura exacta, y la información disponible no permite comparar métricas de precisión con alternativas.

## Limitaciones y advertencias

- Documentación muy escasa: no se detallan datos de entrenamiento, métricas, ni la procedencia del dataset, lo que dificulta evaluar su fiabilidad.
- Riesgo de falsos positivos y negativos: el detector es de una sola clase y puede confundir otros insectos pequeños con mosquitos.
- Clasificación de especie limitada a 6 clases, sin información sobre el desbalanceo del dataset ni el rendimiento por clase.
- Sensible a la calidad de imagen, iluminación y resolución: el recorte con margen 0,15 y el redimensionado a 640 px pueden degradar la clasificación en imágenes de baja calidad.
- Licencia AGPL-3.0: el uso en servicios en red puede obligar a liberar el código fuente derivado; revisar implicaciones antes de un despliegue comercial.
- Sin garantías de validez científica: no sustituye la identificación por un entomólogo en contextos sanitarios críticos.
- No hay información sobre sesgos geográficos o de especie; el modelo podría no generalizar a especies o regiones no representadas en el entrenamiento.
- Proyecto aparentemente académico y sin mantenimiento declarado; la fecha de actualización es de 2026 y no hay historial de versiones.

## Enlaces

- Hugging Face: https://huggingface.co/22f3003138/dlp-w10-mosquito
- Ultralytics (framework del detector): https://github.com/ultralytics/ultralytics
- timm (framework de los clasificadores): https://github.com/huggingface/pytorch-image-models
- EVA-02 (paper): https://arxiv.org/abs/2303.11331
- ConvNeXt V2 (paper): https://arxiv.org/abs/2301.00808
