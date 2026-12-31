# fastforks/dinov3-convnext

## Resumen

DINOv3 ConvNeXt (fastforks) es un paquete de integración, publicado por el usuario fastforks, que permite ejecutar en PyTorch las cuatro variantes ConvNeXt de DINOv3 (tiny, small, base y large) desarrolladas por Meta en 2025. Estas variantes son redes convolucionales destiladas del profesor DINOv3 ViT-7B y están pensadas para extracción de características de imagen: devuelven mapas densos de características a rejilla (stride 32) y un vector global poolado a partir de una única imagen RGB.

El repositorio no aloja pesos: es únicamente una model card con metadatos, hashes SHA-256 y enlaces a los checkpoints originales de Meta en Hugging Face, que están sujetos a acceso restringido (gated). El valor de fastforks es de ingeniería: ofrece backends `portable` y `kernels` con implementaciones optimizadas, mediciones de latencia y memoria, y verificación de integridad de los pesos descargados.

Es relevante para desarrolladores que necesitan un backbone convolucional moderno de DINOv3 —con buena relación calidad/coste frente a ViT— en pipelines de visión por computador, y que quieran medir y controlar el rendimiento en GPU de consumo (los datos publicados se obtuvieron en una RTX 5060 Ti de 16 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura), destilada de DINOv3 ViT-7B |
| Parametros totales | No disponible de forma explícita; variantes tiny, small, base y large |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de cualquier H x W >= 1 (redimensionada o con padding dentro del modelo); probado hasta 3000x4000 |
| Tipos de cuantizacion | No disponible (las mediciones publicadas usan fp16) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | DINOv3 License (LicenseRef-DINOv3-License), con atribución y condiciones; acceso restringido en Hugging Face |
| Formato de pesos | safetensors (`model.safetensors`), en los repositorios originales de Meta |

## Arquitectura y entrenamiento

Las cuatro variantes (tiny, small, base, large) son arquitecturas ConvNeXt, es decir, redes convolucionales con bloques residuales invertidos y normalización tipo LayerNorm, sin atención. Se obtuvieron por destilación del modelo profesor DINOv3 ViT-7B de Meta sobre el conjunto LVD-1689M (1.689 millones de imágenes curadas a partir de imágenes públicas de Instagram), en régimen auto-supervisado. No se publican datos de RLHF ni DPO, al no tratarse de un modelo generativo.

La salida consta de dos componentes: `last_hidden_state`, que es un mapa denso de características con stride 32, y `pooler_output`, un vector global de imagen. El modelo acepta imágenes de cualquier tamaño (H y W mayores o iguales que 1) y aplica el redimensionado o padding internamente. El paquete de fastforks añade dos backends de ejecución, `portable` y `kernels`, este último con kernels propios; el código original de referencia es el de Hugging Face Transformers v5.19.0.

## Capacidades

- Extracción de características densas de imagen (mapas a rejilla con stride 32).
- Generación de un embedding global de imagen mediante pooling.
- Procesamiento de imágenes RGB de entrada única, con cualquier resolución desde 1x1 hasta al menos 3000x4000 píxeles.
- Uso como backbone congelado o para fine-tuning en tareas downstream de visión.
- Ejecución acelerada en CUDA (PyTorch) con backends `portable` y `kernels`, además de compatibilidad con `torch.compile` y TensorRT según las mediciones de la card.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales de lenguaje.

## Casos de uso

- Búsqueda y recuperación de imágenes por similitud: el `pooler_output` actúa como embedding global para indexar un catálogo vectorial y recuperar imágenes visualmente cercanas con baja latencia (entre 0,9 y 2,5 ms por imagen a 224x224 con el backend `kernels`).
- Clasificación de imágenes con backbone congelado: se extraen características y se entrena una cabeza lineal ligera, aprovechando que las variantes small y tiny caben en 100-200 MiB de memoria en inferencia.
- Segmentación semántica densa: `last_hidden_state` proporciona características por parche a stride 32 que alimentan una cabeza de segmentación o un decodificador tipo U-Net.
- Detección de objetos y seguimiento: las características ConvNeXt destiladas de DINOv3 sirven como backbone para detectores en pipelines de visión industrial o videovigilancia.
- Análisis de imágenes de alta resolución (hasta 3000x4000): útil en inspección de documentos, imágenes médicas o satelitales donde los ViT estándar serían costosos; la variante base consume 2,5 GiB de pico en fp16 a esa resolución.
- Integración en servicios de visión en producción con TensorRT o `torch.compile`: la card incluye mediciones de preparación (compilado y build de motor ONNX/TensorRT) para planificar el arranque en frío.
- Clustering y análisis de conjuntos de imágenes no etiquetados: los embeddings permiten agrupar y deduplicar millones de imágenes sin etiquetas.

## Benchmarks y rendimiento

La card no publica resultados de benchmarks de tareas (exactitud en ImageNet, ADE20K, mAP, etc.). Sí incluye mediciones de inferencia en una RTX 5060 Ti de 16 GB, imagen sintética de 224x224 en fp16:

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs. original | Memoria pico kernels (MiB asignada / reservada) |
|---|---|---|---|---|---|
| dinov3-convnext-tiny | 2,96 (fp32) / 3,60 | 3,15 | 0,878 | – | 59 / 110 |
| dinov3-convnext-small | 5,97 (fp32) / 6,62 | 5,50 | 1,35 | – | 101 / 152 |
| dinov3-convnext-base | 7,38 (fp32) / 6,62 | 5,54 | 1,55 | 4,3x | 175 / 214 |
| dinov3-convnext-large | 10,5 (fp32) / 6,72 | 5,63 | 2,52 | 2,7x | 385 / 432 |

Consumo a resolución 3000x4000 (backend `portable`, fp16): base 2,5 GiB asignada (3,5 reservada); large 3,7 GiB (5,1 reservada); small y tiny 1,9 GiB (2,6 reservada). Tiempos de carga (backend `kernels`): entre 0,15 y 0,30 s; primera llamada: 0,06 s.

## Requisitos de hardware

- VRAM estimada: entre 59 y 110 MiB pico para tiny, hasta 385/432 MiB pico para large a 224x224 en fp16; a 3000x4000, de 1,9 GiB (tiny/small) a 3,7 GiB (large) asignados, con picos reservados de hasta 5,1 GiB.
- Cabe holgadamente en GPU de consumo; las mediciones se hicieron en una RTX 5060 Ti de 16 GB y las cifras a 224x224 serían compatibles con GPU de 4-8 GB.
- GPU de datacenter (A100, H100) no se han documentado en la información disponible, pero son sobradamente suficientes.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` con librerías de kernels de fastforks, `torch.compile` y exportación a ONNX/TensorRT. No se menciona soporte para llama.cpp, Ollama, vLLM ni TGI, al no ser un modelo de lenguaje.
- Latencia: 0,88 ms (tiny) a 2,52 ms (large) por imagen a 224x224 con `kernels`, frente a 3,6-6,7 ms en la implementación original.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/dinov3-convnext (tiny/small/base/large) | ConvNeXt destilado de DINOv3 ViT-7B | Cualquier H x W; probado a 3000x4000 | 0,88-2,52 ms por imagen 224x224 (RTX 5060 Ti, kernels) | DINOv3 License (acceso restringido) | Repo card sin pesos; pesos en Meta HF |
| facebook/dinov3-convnext-*-pretrain-lvd1689m (originales) | ConvNeXt | Igual | Referencia (6,6-6,7 ms a 224x224 en fp16) | DINOv3 License | Hugging Face, gated |
| DINOv3 ViT (e.g. ViT-7B, profesor) | Vision Transformer | Igual | No disponible en esta información | DINOv3 License | Hugging Face, gated |
| Otros backbones convolucionales (ResNet, ConvNeXt-V2 de terceros) | CNN | Habitualmente hasta ~1024 px | No disponible comparativo | Variables | Amplia |

## Limitaciones y advertencias

- El repositorio de fastforks no contiene pesos: solo metadatos y enlaces. La descarga debe hacerse manualmente tras aceptar la licencia en Hugging Face y colocar el fichero en la ruta `FASTFORKS_WEIGHTS_PATH`; los errores de carga indican ruta y SHA-256 esperados.
- La licencia DINOv3 es de tipo "other" con condiciones de atribución; aunque la card indica uso comercial permitido por variante, es imprescindible revisar el texto de la licencia de Meta antes de producción, y el uso de esta integración podría estar marcado como paquete de investigación.
- El acceso a los pesos originales está restringido (gated) en Hugging Face: sin aceptar la licencia en cada página no es posible descargarlos.
- Al ser un extractor de características, no genera texto ni responde instrucciones; no debe confundirse con un modelo de lenguaje.
- Los datos de entrenamiento (LVD-1689M, basado en imágenes públicas de Instagram) no se liberan, lo que impide auditar sesgos del dataset; los sesgos de visión y representación heredados del profesor ViT-7B no se han documentado en esta información.
- Los benchmarks de exactitud en tareas estándar (ImageNet, ADE20K, detección) no están publicados en la card; las cifras disponibles son solo de latencia y memoria en una GPU concreta (RTX 5060 Ti 16 GB).
- Las mediciones a resoluciones muy altas (3000x4000) escalan la memoria de forma notable (hasta ~5 GiB reservados en large); no se han documentado pruebas por encima de esa resolución.
- El backend `portable` tiene un coste de primera llamada mayor (0,32-0,33 s) que `kernels` (0,06 s) y original (0,01-0,02 s), relevante para servicios sensibles al arranque en frío.

## Enlaces

- Repo fastforks: https://huggingface.co/fastforks/dinov3-convnext
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernel-libs
- Pesos originales base: https://huggingface.co/facebook/dinov3-convnext-base-pretrain-lvd1689m
- Pesos originales large: https://huggingface.co/facebook/dinov3-convnext-large-pretrain-lvd1689m
- Pesos originales small: https://huggingface.co/facebook/dinov3-convnext-small-pretrain-lvd1689m
- Pesos originales tiny: https://huggingface.co/facebook/dinov3-convnext-tiny-pretrain-lvd1689m
- Licencia DINOv3: https://huggingface.co/facebook/dinov3-convnext-tiny-pretrain-lvd1689m/blob/10d30274b4d445111e2d5bf75ac93bbd94db274b/LICENSE.md
- Código original Transformers v5.19.0: https://github.com/huggingface/transformers
- Hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/features/models/dinov3_convnext/card.toml
