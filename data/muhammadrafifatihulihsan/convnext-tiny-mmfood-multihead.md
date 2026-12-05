# muhammadrafifatihulihsan/convnext-tiny-mmfood-multihead

## Resumen

ConvNeXt-Tiny MMFood Multihead es un modelo de visión por computador desarrollado por muhammadrafifatihulihsan que reutiliza el backbone facebook/convnext-tiny-224 para una tarea de comprensión alimentaria multitarea. A partir de una única imagen RGB de 224 x 224 píxeles, el modelo predice simultáneamente el tipo de alimento (5 clases), el nombre del plato (50 clases), el método de cocción (11 clases) y cuatro valores nutricionales: calorías, proteínas, grasas y carbohidratos. Se trata de un experimento de investigación, no de un servicio de nutrición en producción.

El modelo se entrena sobre un subconjunto del dataset Humanbased-AI/MM-Food-100K, con 28.798 imágenes de entrenamiento, 3.600 de validación y 3.600 de test. La arquitectura es un transformer convolucional puro (ConvNeXt) con múltiples cabezas de clasificación y regresión, sin componentes multimodales ni texto. Su relevancia radica en que demuestra que un backbone compacto de 28 millones de parámetros puede abordar varias tareas de reconocimiento alimentario a la vez, aunque con limitaciones claras de precisión y cobertura.

La licencia es restrictiva (mmfood-personal-evaluation-only), lo que limita su uso a evaluación personal no comercial de las contribuciones del autor. El repositorio incluye pesos en safetensors, código custom para la carga y exportaciones a TFLite, CoreML y ONNX, lo que facilita pruebas en CPU y dispositivos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (transformer convolucional), backbone facebook/convnext-tiny-224 con cabezas multitarea |
| Parametros totales | 28.068.774 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224 x 224) |
| Tipos de cuantizacion | no disponible (se mencionan exportaciones TFLite, CoreML y ONNX, pero sin detalle de cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | mmfood-personal-evaluation-only (licencia "other", no open source) |
| Formato de pesos | safetensors (model.safetensors, 112,3 MB), con exportaciones TFLite, CoreML y ONNX |

## Arquitectura y entrenamiento

El modelo parte del backbone ConvNeXt-Tiny de 224 x 224, un transformer convolucional que sustituye las capas de atención por convoluciones depthwise y bloques invertidos, con normalización LayerNorm y activación GELU. Sobre la representación global del backbone se añaden cuatro cabezas: una de clasificación de tipo de alimento (5 clases), una de nombre de plato (50 clases), una de método de cocción (11 clases) y una de regresión para cuatro valores nutricionales (calorías, proteínas, grasas y carbohidratos). La salida nutricional se decodifica desde un espacio log1p estandarizado, se recorta a valores no negativos y se redondea a un decimal.

El entrenamiento se realizó sobre 28.798 imágenes de entrenamiento del dataset MM-Food-100K, con 3.600 de validación y 3.600 de test, durante 6 épocas registradas. No se documenta el uso de RLHF, DPO ni técnicas de alineación, al tratarse de un modelo de visión supervisado. El preprocesado histórico emplea Resize(255) bilineal, CenterCrop(224) y normalización ImageNet; el procesador exportado retenido usa muestreo bicúbico y crop_pct=0.875, una discrepancia que el autor advierte explícitamente. No se especifica el número total de tokens ni la composición detallada del dataset más allá del subconjunto empleado.

## Capacidades

- Clasificación de tipo de alimento en 5 categorías a partir de una imagen RGB.
- Identificación de nombre de plato entre 50 clases de un vocabulario fijo.
- Clasificación de método de cocción entre 11 etiquetas normalizadas.
- Regresión de cuatro valores nutricionales: calorías (kcal), proteínas (g), grasas (g) y carbohidratos (g).
- Predicción multitarea en una sola pasada de inferencia, devolviendo un diccionario por imagen con top-k para cada cabeza de clasificación.
- Soporte de top-k configurable (normalmente 1-3) en las cabezas de clasificación.
- Inferencia en CPU sin necesidad de GPU, con pesos de 112,3 MB.
- Exportación a TFLite, CoreML y ONNX para despliegue en dispositivos edge.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso

- Registro dietético asistido: el usuario fotografía un plato y el modelo devuelve tipo de alimento, nombre del plato y una estimación de calorías y macronutrientes, útil como punto de partida para aplicaciones de seguimiento nutricional personal.
- Etiquetado automático de imágenes en bases de datos gastronómicas: el modelo puede preclasificar imágenes de recetas por tipo de alimento y método de cocción para organizar catálogos o datasets de investigación.
- Investigación en visión aplicada a alimentación: sirve como baseline reproducible para experimentos de clasificación multitarea con backbone ConvNeXt, dado que el autor publica notebooks con salidas ejecutadas.
- Pruebas de concepto en dispositivos edge: gracias a las exportaciones TFLite y CoreML y a sus 28 millones de parámetros, puede integrarse en prototipos móviles de reconocimiento de alimentos sin conexión.
- Educación y demos interactivas: aplicaciones didácticas que muestran cómo un modelo visual estima nutrientes a partir de una foto, con la advertencia de que no es un dispositivo médico.
- Filtrado y moderación de contenido culinario: clasificación rápida de imágenes de comida en plataformas de recetas para enrutar contenido por categoría o método de cocción.
- Análisis exploratorio de menús: procesar fotos de platos de un restaurante para estimar la distribución de tipos de alimento y métodos de cocción, con fines de investigación operativa.

## Benchmarks y rendimiento

| Tarea | Resultado en test | Cobertura / baseline |
|---|---:|---|
| Tipo de alimento | 77,92% accuracy | 3.600 imágenes |
| Nombre de plato | 79,21% accuracy | 856 imágenes con etiqueta top-50 (23,78% del test) |
| Método de cocción | 65,50% accuracy | 3.600 imágenes |
| Calorías | 95,68 kcal MAE | Baseline 190,06 kcal |
| Proteínas | 6,28 g MAE | Baseline 14,08 g |
| Grasas | 5,23 g MAE | Baseline 10,56 g |
| Carbohidratos | 13,26 g MAE | Baseline 23,47 g |

Los resultados son métricas guardadas de una evaluación previa, no una reevaluación nueva. La accuracy de plato solo cubre el 23,78% de los ejemplos de test, por lo que no es directamente comparable con las demás tareas. El baseline nutricional corresponde a expm1 de la media en espacio log1p.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para los 28 millones de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU; el autor probó inferencia en CPU con Python 3.10 en Windows. Cualquier GPU moderna (RTX 3060 o superior, A100, H100) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con AutoModel y trust_remote_code, exportaciones TFLite, CoreML y ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; el autor declara explícitamente que no reclama ningún benchmark de latencia o memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt-Tiny MMFood Multihead | 28,07 M | Imagen 224 x 224 | Multitarea alimentaria (clasificación + nutrición) | mmfood-personal-evaluation-only | Hugging Face, 113 descargas |
| facebook/convnext-tiny-224 | 28,59 M | Imagen 224 x 224 | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face, ampliamente usado |
| ConvNeXt-Base | 88,59 M | Imagen 224 x 224 | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face |
| Food recognition específicos (p. ej., Food-101 baselines) | variable | Imagen variable | Clasificación de platos | variable | no disponible |

La comparación directa con modelos de reconocimiento alimentario específicos no está disponible en la información proporcionada. Frente a su modelo base, este modelo añade tres cabezas adicionales y una de regresión, a costa de una licencia restrictiva y de una precisión limitada en método de cocción y nutrición.

## Limitaciones y advertencias

- Modelo experimental: no es un servicio de nutrición en producción, ni un dispositivo médico, ni un sistema calibrado de medición de porciones.
- La licencia mmfood-personal-evaluation-only restringe el uso a evaluación personal no comercial de las contribuciones del autor; no es open source y no permite uso comercial.
- Las puntuaciones softmax no están calibradas como certeza; el modelo no rechaza platos desconocidos y siempre asigna una etiqueta del vocabulario fijo.
- La accuracy de nombre de plato solo cubre el 23,78% de los ejemplos de test, lo que limita su fiabilidad en esa tarea.
- La estimación nutricional no es explícitamente por 100 g y depende de la porción visible en la imagen; el error absoluto medio en calorías es de 95,68 kcal.
- Discrepancia de preprocesado: el ejemplo histórico usa Resize(255) bilineal y CenterCrop(224), mientras que el procesador exportado usa muestreo bicúbico y crop_pct=0,875; las métricas históricas no pueden asumirse iguales en ambas rutas.
- Requiere trust_remote_code para cargar el modelo custom (modeling_mmfood.py), lo que implica revisar el código antes de habilitarlo; no se garantiza compatibilidad con el pipeline genérico de image-classification.
- No se documentan sesgos conocidos ni composición detallada del dataset más allá del subconjunto empleado; el riesgo de alucinación se manifiesta como asignación forzada de etiquetas a imágenes fuera de distribución.
- No hay benchmarks de latencia ni memoria publicados, por lo que el rendimiento en producción debe medirse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhammadrafifatihulihsan/convnext-tiny-mmfood-multihead
- Repositorio GitHub con código y notebooks: https://github.com/muhammadrafifatihulihsan/convnext-tiny-mmfood-multihead
- Dataset MM-Food-100K: https://huggingface.co/datasets/Humanbased-AI/MM-Food-100K
- Modelo base ConvNeXt-Tiny: https://huggingface.co/facebook/convnext-tiny-224
- Paper ConvNeXt (arXiv:2201.03545): https://arxiv.org/abs/2201.03545
- Paper MM-Food-100K (arXiv:2508.10429): https://arxiv.org/abs/2508.10429
- Guía de uso del autor: docs/usage.md dentro del repositorio
