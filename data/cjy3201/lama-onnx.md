# cjy3201/LaMa-ONNX

## Resumen

LaMa-ONNX es una conversión a formato ONNX del modelo LaMa (Large Mask Inpainting), desarrollado originalmente por Samsung AI Center Moscow y publicado en el repositorio advimman/lama. El modelo resuelve tareas de inpainting de imágenes, es decir, la reconstrucción de regiones faltantes o enmascaradas en una imagen a partir del contexto visual circundante, con especial énfasis en máscaras de gran tamaño. Esta versión concreta ha sido portada por el usuario cjy3201, tomando como base el trabajo de exportación de Carve-Photos.

El modelo original se basa en una arquitectura generativa con bloques de convolución de dominio de Fourier (FFC, Fast Fourier Convolution), lo que le permite capturar contexto global de la imagen de forma eficiente sin necesidad de atención cuadrática. La portada a ONNX mantiene un único fichero de pesos en fp32 con una forma de entrada fija de 512x512 píxeles, lo que simplifica el despliegue en runtimes de inferencia como ONNX Runtime o TensorRT.

La relevancia de esta ficha radica en que LaMa-ONNX ofrece una vía práctica para integrar inpainting de calidad en pipelines de producción sin dependencias de PyTorch, aunque con la limitación de una resolución fija y una única variante de precisión. El repositorio ocupa 0,4 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generativa con Fast Fourier Convolutions (FFC), basada en LaMa (big-lama) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 512x512 px) |
| Tipos de cuantizacion | fp32 (única variante publicada) |
| Idiomas soportados | en (etiqueta declarada; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17 para lama_fp32.onnx; opset 18 para lama.onnx) |

## Arquitectura y entrenamiento

LaMa emplea una arquitectura de red generativa diseñada específicamente para inpainting de máscaras grandes. Su componente distintivo son las Fast Fourier Convolutions, que operan en el dominio espectral para capturar dependencias globales de la imagen con un coste computacional menor que la atención completa. El modelo original fue entrenado por Samsung AI Center Moscow y publicado junto con el artículo "Resolution-robust Large Mask Inpainting with Fourier Convolutions".

La portada a ONNX introduce dos variantes. La primera, `lama_fp32.onnx`, se exportó con `torch.onnx.export` e incorpora una implementación personalizada de `FourierUnitJIT` para evitar sobrecoste en la conversión, con resultado idéntico al modelo original. La segunda, `lama.onnx`, se exportó con `torch.onnx.dynamo_export` e incluye lógica DFT `irfftn` parcheada, pero presenta un rendimiento notablemente más lento. Ambas variantes tienen forma de entrada fija de 512x512 píxeles; el autor indica que las formas dinámicas requerirían resolver problemas de padding dinámico en `irfft` y `rfftn` dentro de `ffc.py`. No se dispone de información sobre el número de tokens, composición del dataset ni procesos de RLHF o DPO en la información proporcionada.

## Capacidades

- Inpainting de imágenes: reconstrucción de regiones enmascaradas o ausentes a partir del contexto visual.
- Manejo de máscaras de gran tamaño, que es el objetivo de diseño del modelo original.
- Entrada de imagen y máscara binaria; salida de imagen reconstruida a 512x512 píxeles.
- Exportable a TensorRT según indica el autor de la portada.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de procesamiento de texto.
- No incluye modo thinking, visión general, audio ni otras capacidades multimodales más allá del inpainting.

## Casos de uso

- Restauración de fotografías antiguas: el modelo puede rellenar zonas dañadas, arañazos o regiones perdidas en imágenes escaneadas, aprovechando su capacidad para inferir textura y estructura a partir del contexto circundante.
- Eliminación de objetos no deseados: se enmascara el objeto a eliminar y el modelo reconstruye el fondo de forma coherente, útil en edición fotográfica y retoque.
- Limpieza de marcas de agua o logotipos: en flujos de preprocesado de imágenes para datasets de entrenamiento, el modelo permite eliminar marcas superpuestas antes de reutilizar las imágenes.
- Relleno de regiones ocluidas en imágenes satelitales o médicas: cuando parte de la imagen queda cubierta por artefactos o anotaciones, el inpainting permite recuperar una versión utilizable para análisis posterior.
- Preprocesado en pipelines de visión por computador: integrado vía ONNX Runtime, el modelo puede ejecutarse como paso de limpieza antes de tareas de detección o segmentación.
- Prototipado de herramientas de edición interactiva: al estar en ONNX, se puede desplegar en aplicaciones web o de escritorio sin dependencia de PyTorch, con entrada fija de 512x512 que simplifica la integración.
- Generación de datos sintéticos: rellenar regiones enmascaradas de forma controlada para aumentar datasets de entrenamiento en tareas de reconstrucción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,4 GB y la variante publicada es fp32, por lo que se espera un consumo moderado en GPU, aunque no se especifica la cifra exacta.
- GPU recomendadas: no disponible. El autor indica compatibilidad con TensorRT, lo que sugiere GPUs NVIDIA como opción preferente.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio (0,4 GB), pero no se confirma en la información proporcionada.
- Opciones de despliegue: ONNX Runtime, TensorRT y cualquier runtime compatible con ONNX (opset 17 o 18 según variante).
- Latencia y throughput estimados: no disponibles. El autor señala que `lama.onnx` funciona lentamente debido a problemas con `torch.onnx.dynamo_export` y a la optimización del modelo ONNX, mientras que `lama_fp32.onnx` es la variante recomendada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaMa-ONNX (esta ficha) | no disponible | 512x512 px fijo | no disponible | Apache 2.0 | ONNX en HF |
| LaMa original (advimman/lama) | no disponible | resolución variable | no disponible | Apache 2.0 | PyTorch en GitHub |
| Portada Carve-Photos/lama | no disponible | 512x512 px (exportable a otras) | no disponible | Apache 2.0 | PyTorch + notebook de exportación |
| Otros modelos de inpainting (p. ej. Stable Diffusion Inpainting) | no disponible | variable | no disponible | variable según versión | múltiples formatos |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable entre estas alternativas.

## Limitaciones y advertencias

- Resolución de entrada fija de 512x512 píxeles; para otras resoluciones es necesario reexportar el modelo con el notebook proporcionado por Carve-Photos.
- Solo se publica la variante fp32; no hay versiones cuantizadas a fp16, int8 o GGUF.
- La variante `lama.onnx` presenta un rendimiento lento según el autor y no se recomienda para producción.
- El modelo está etiquetado con idioma "en", aunque no procesa texto; esta etiqueta es heredada y no refleja una capacidad lingüística real.
- Riesgo de artefactos o resultados inconsistentes en regiones con estructuras complejas o texturas repetitivas, inherente a los modelos de inpainting.
- No se han publicado evaluaciones de sesgo ni de robustez para esta portada concreta.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo original y de los pesos de los que deriva esta portada.
- El repositorio no registra descargas ni validación por parte de la comunidad en el momento de la consulta, por lo que conviene validar su comportamiento en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/cjy3201/LaMa-ONNX
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Carve/LaMa-Demo-ONNX
- Repositorio original: https://github.com/advimman/lama
- Repositorio con implementación exportable: https://github.com/Carve-Photos/lama
- Notebook de exportación a ONNX: https://colab.research.google.com/github/Carve-Photos/lama/blob/main/export_LaMa_to_onnx.ipynb
- Fichero FFC con FourierUnitJIT: https://github.com/Carve-Photos/lama/blob/main/saicinpainting/training/modules/ffc.py
