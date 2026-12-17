# fastforks/convnext-large-fb-in1k-fp16

## Resumen

`fastforks/convnext-large-fb-in1k-fp16` es una conversión a precisión mixta (FP16) del checkpoint `timm/convnext_large.fb_in1k`, un ConvNeXt-Large preentrenado en ImageNet-1k por los autores de ConvNeXt y distribuido a través de la librería `timm`. No es un modelo nuevo ni ha sido reentrenado: se trata de un artefacto derivado que reduce el peso del checkpoint de 791,10 MB a 587,60 MB manteniendo en FP32 los tensores sensibles a la precisión (vectores y pesos de salida de los bloques MLP, además de la cabeza de clasificación cuando está presente).

El modelo resuelve tareas de visión por computador, fundamentalmente clasificación de imágenes, y sirve como backbone para extracción de características, detección y segmentación. Su relevancia práctica es de infraestructura: al ocupar un 25,7 % menos de disco y memoria, facilita el despliegue en GPUs de consumo con inferencia en FP16 en CUDA sin pérdida de fidelidad numérica respecto al original, según la validación publicada por el autor.

La ficha describe el artefacto tal como se publica: un checkpoint de visión en formato `safetensors`, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseño tipo transformer: kernels 7x7, LayerNorm, GELU, LayerScale, inverted bottleneck) |
| Parametros totales | no disponible en la informacion proporcionada (checkpoint FP16 de 587,60 MB; el original ocupa 791,10 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | FP16 con tensores seleccionados retenidos en FP32 (precision mixta); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (el aviso MIT del proyecto ConvNeXt original se conserva en NOTICE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es ConvNeXt-Large en su variante `fb_in1k`, es decir, la versión preentrenada por Meta (Facebook) sobre ImageNet-1k. ConvNeXt es una red convolucional moderna que adopta decisiones de diseño propias de los transformers de visión: parches con convoluciones de 7x7, normalización LayerNorm en lugar de BatchNorm, activación GELU, LayerScale por bloque y un bloque MLP invertido con factor de expansión 4. El modelo se organiza en cuatro stages con resolución decreciente y número creciente de canales, y termina en una cabeza de clasificación lineal sobre 1.000 clases de ImageNet.

El proceso de conversión aplicado por `fastforks` no implica reentrenamiento ni ajuste fino: parte del `model.safetensors` original de `timm/convnext_large.fb_in1k` y convierte a FP16 los tensores que toleran la reducción de precisión. Los pesos de salida de los bloques MLP (`mlp.fc2`) se mantienen en FP32 porque el tronco CUDA los multiplica por LayerScale antes del redondeo, y la cabeza de clasificación (`head.fc`) también se preserva cuando existe. El autor documenta la reproducibilidad mediante el script `convert_fp16.py` y el SHA-256 esperado del archivo resultante (`9d94c908feadd58eb55c1c366ec7e3004d166a3f9b79db5e4223a1f1143d3f56`).

La validación publicada se realizó en una RTX 5060 Ti: tanto el checkpoint original cargado en CUDA FP16 como esta copia produjeron tensores de runner y salidas golden idénticas en los modos `portable` (344 tensores, 1 llamada golden) y `kernels` (381 tensores, 1 llamada golden). No se han publicado datos sobre el dataset de entrenamiento original (número de tokens, composición o técnicas de aumento) en la información disponible.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k mediante la cabeza de clasificación incluida.
- Extracción de características visuales como backbone para tareas downstream (detección de objetos, segmentación semántica, recuperación por similitud).
- Inferencia en FP16 sobre CUDA con fidelidad numérica equivalente al checkpoint original en el mismo modo, según la validación del autor.
- Compatibilidad con el ecosistema `timm` para carga de pesos y uso como backbone.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de visión.
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni ninguna capacidad multimodal.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en 1.000 categorías de ImageNet con una cabeza lineal ya entrenada, y su tamaño reducido (587,60 MB) facilita el despliegue en servidores con GPUs de gama media.
- Backbone para detección de objetos: al ser un ConvNeXt-Large preentrenado en ImageNet-1k, se puede usar como extractor de características congelado o ajustado en frameworks como Detectron2 o MMDetection para tareas de detección en dominios específicos.
- Segmentación semántica: las características multi-escala de los cuatro stages sirven como entrada a cabezas de segmentación (por ejemplo, UPerNet) en pipelines de análisis de imágenes médicas o industriales.
- Recuperación de imágenes por similitud: los embeddings extraídos del penúltimo bloque permiten construir índices vectoriales para búsqueda visual en catálogos de producto o archivos fotográficos.
- Control de calidad industrial: clasificación de defectos en líneas de fabricación con inferencia en FP16 sobre GPUs de consumo, aprovechando la reducción de memoria del checkpoint.
- Filtrado y moderación de contenido visual: clasificación previa de imágenes en categorías amplias antes de pasar a modelos más costosos, usando el modelo como primera etapa de un pipeline.
- Investigación y benchmarking: como referencia reproducible de ConvNeXt-Large en FP16 para comparar latencia y precisión frente a otras variantes de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación documentada es la equivalencia numérica frente al checkpoint original en una RTX 5060 Ti (tensores de runner y salidas golden idénticos en los modos `portable` y `kernels`), sin métricas de precisión (top-1/top-5), latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint en disco ocupa 587,60 MB en FP16, por lo que la huella en memoria es del orden de esa cifra más las activaciones, que dependen de la resolución de entrada y del tamaño de batch.
- GPU recomendadas: el autor validó en una RTX 5060 Ti; por tamaño, el modelo cabe en GPUs de consumo con al menos 4-6 GB de VRAM para inferencia con batch pequeño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 o RTX 5060 Ti, siempre que se use FP16 en CUDA.
- Opciones de despliegue: el checkpoint está pensado para el runner de FastForks con inferencia CUDA FP16; también puede cargarse con `timm` en PyTorch. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/convnext-large-fb-in1k-fp16` | no disponible (checkpoint FP16 de 587,60 MB) | no aplica | equivalencia numérica con el original en FP16; sin métricas publicadas | Apache-2.0 | Hugging Face (fastforks) |
| `timm/convnext_large.fb_in1k` (modelo base) | no disponible (checkpoint de 791,10 MB) | no aplica | referencia original; sin métricas en la información disponible | Apache-2.0 | Hugging Face (timm) |
| Otras variantes ConvNeXt-Large (por ejemplo, `convnext_large.fb_in22k`) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

La comparación se limita al modelo base y a variantes del mismo family; no se dispone de datos de benchmarks para contrastar con alternativas como Swin-Large o ViT-Large.

## Limitaciones y advertencias

- Es un artefacto derivado, no un modelo nuevo: cualquier limitación de `timm/convnext_large.fb_in1k` (sesgos del dataset ImageNet-1k, clases fijas, resolución de entrada esperada) se hereda íntegramente.
- Riesgo de alucinación en el sentido de clasificaciones erróneas: como todo clasificador, puede asignar etiquetas con alta confianza a imágenes fuera de distribución; no se han publicado curvas de calibración ni métricas de robustez.
- La conversión a FP16 retiene tensores en FP32 por sensibilidad numérica; usar el checkpoint en modos distintos a los validados (`portable` y `kernels` en CUDA FP16) puede degradar la fidelidad respecto al original.
- La licencia Apache-2.0 permite uso comercial, pero el aviso MIT del proyecto ConvNeXt original debe conservarse según indica el autor en NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería `fastforks` es específica del autor: la integración con herramientas estándar puede requerir cargar los pesos manualmente con `timm` o PyTorch.
- No se documentan idiomas ni capacidades textuales; no debe usarse para tareas de lenguaje.
- El pipeline no está declarado en Hugging Face, por lo que la carga automática con `transformers` no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/convnext-large-fb-in1k-fp16
- Modelo base: https://huggingface.co/timm/convnext_large.fb_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/convnext_large.fb_in1k/resolve/ee59ee399377a9c7d0fa318e3fc969de6ca2b380/model.safetensors
- Herramientas de conversión de FastForks: https://github.com/kleinicke/fastforks/tree/0432b01e2f2acfe6705d1c9f8a892da156bfe70f/tools
- Repositorio FastForks: https://github.com/kleinicke/fastforks
