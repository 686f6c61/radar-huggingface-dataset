# cloverx-id/ViLoo-Nano-Experimental

## Resumen

ViLoo Nano Experimental es un backbone de visión compacto y agnóstico a la resolución que combina capas convolucionales y bloques transformer (arquitectura híbrida CNN + Transformer). Lo desarrolla el usuario cloverx-id y se publica bajo licencia Apache 2.0 en Hugging Face. El modelo tiene 2,89 M de parámetros de backbone y 3,15 M en total al incluir la cabeza de clasificación para ImageNet-1k (1000 clases).

El modelo resuelve el problema de disponer de un backbone de visión muy ligero que acepte entradas de tamaño arbitrario sin necesidad de interpolar tablas de posiciones aprendidas, gracias a un módulo de embeddings sinusoidales 3D calculados en cada forward pass. Su relevancia actual radica en que sirve como línea base para tareas de clasificación y detección de objetos con requisitos de cómputo muy bajos, además de validar empíricamente los módulos de `luminamoon.nn` y el optimizador `LuminaV`.

Se trata de una versión experimental: el entrenamiento se detuvo en la época 22 de 50 por límites de presupuesto de cómputo, con la tasa de aprendizaje todavía alta (1,18e-03). El autor advierte de que la arquitectura, la receta de entrenamiento y los pesos pueden cambiar en una futura versión estable ViLoo 1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida CNN + Transformer (pyramid backbone con atención bidireccional en stages 3 y 4) |
| Parámetros totales | 3.146.040 (3,15 M) con cabeza de clasificación; 2.888.784 (2,89 M) de backbone |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen arbitraria H x W, mínimo 32 x 32, recomendado múltiplos de 32 |
| Tipos de cuantización | bfloat16, fp8, int8 |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (checkpoints de PyTorch: `checkpoints/last_checkpoint.pt`; tamaño del repo 0,1 GB) |

## Arquitectura y entrenamiento

El backbone organiza la extracción de características en una pirámide con cuatro escalas: s4 (32 canales), s8 (64), s16 (128) y s32 (256). El stem aplica dos convoluciones 3x3 con stride 2 seguidas de `RaBatchNorm2d` y `RaGELU`. El stage 1 usa dos ConvBlocks con convolución separable en profundidad (DWConv 3x3), convoluciones punto a punto (PWConv 1x1) y conexiones residuales. Los stages 2, 3 y 4 aplican un downsample con convolución stride 2 y, a partir del stage 3, bloques transformer con atención bidireccional `RaAttention` (con `qk_norm=True`), normalización `RaNorm` y `RaSwiGLU`. El stage 3 tiene 4 bloques con 4 cabezas y el stage 4 tiene 2 bloques con 8 cabezas. La cabeza de clasificación aplica global average pooling sobre s32, `RaNorm(256)` y una capa lineal de 256 a 1000.

La innovación principal es el `Sinusoidal3DEmbedding`, que calcula las codificaciones posicionales en cada forward pass usando la escala de la pirámide (`z = log2(stride)`) y coordenadas en espacio de imagen (`y * stride`, `x * stride`). Esto permite procesar entradas de cualquier resolución sin interpolar pesos. El entrenamiento se realizó sobre `timm/imagenet-1k-wds` a 224x224 con el optimizador `LuminaV` (lr=2e-3, min_lr=1e-5, weight_decay=0.05), precisión bfloat16 con estadísticas de `RaBatchNorm2d` y pérdida en float32, pérdida de entropía cruzada con label smoothing 0.1, warmup lineal de 1000 pasos y decaimiento coseno previsto para 50 épocas (5000 pasos por época, batch size 256). El entrenamiento se detuvo en la época 22. Se usó una NVIDIA L4 con ~3,09 GB de VRAM pico a batch size 256. La aumentación de datos es mínima: `RandomResizedCrop(224, scale=(0.08, 1.0))` y `RandomHorizontalFlip`.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características multiescala (s4, s8, s16, s32) apta para cabezas de detección de objetos.
- Procesamiento de imágenes de resolución arbitraria (mínimo 32 x 32) sin interpolar pesos, gracias a los embeddings sinusoidales 3D.
- Compatibilidad con cuantización en bfloat16, fp8 e int8.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Clasificación de imágenes en dispositivos con recursos limitados: con 2,89 M de parámetros de backbone, el modelo cabe en memoria de dispositivos edge y permite clasificación en tiempo real a baja latencia.
- Detección de objetos con cabezas FPN/BiFPN/PANet: sus salidas piramidales s4-s32 y su diseño agnóstico a resolución lo hacen adecuado como backbone para neck de detección a 640x640 (múltiplos de 32 recomendados).
- Validación de frameworks de entrenamiento: el modelo sirve como banco de pruebas para validar los módulos de `luminamoon.nn` y el optimizador `LuminaV` a escala ImageNet-1k.
- Prototipado rápido de pipelines de visión: el repositorio de 0,1 GB y la licencia Apache 2.0 permiten integrarlo fácilmente en experimentos de investigación sin restricciones de uso comercial.
- Clasificación de imágenes a resoluciones no estándar: la ausencia de tablas de posiciones fijas permite alimentar el modelo con recortes de tamaño variable sin redimensionar a 224x224.
- Fine-tuning para tareas downstream de visión: los checkpoints incluyen el estado completo de entrenamiento reanudable (`checkpoints/last_checkpoint.pt`), lo que facilita continuar el entrenamiento o adaptar el backbone a dominios específicos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Clasificación de imágenes | ImageNet-1k (Validation) | Top-1 Accuracy | 58,45% |
| Clasificación de imágenes | ImageNet-1k (Validation) | Top-5 Accuracy | 82,38% |

Los resultados corresponden a la época 22 de 50, con el entrenamiento incompleto y la tasa de aprendizaje aún en 1,18e-03. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; durante el entrenamiento con batch size 256 el pico fue de ~3,09 GB en una NVIDIA L4. Con 3,15 M de parámetros, la inferencia en una sola imagen requiere muy poca memoria (del orden de decenas de MB en bfloat16, aunque este dato no está publicado).
- GPU recomendadas: el autor entrenó en una NVIDIA L4 (24 GB). Por el tamaño del modelo, cabe en cualquier GPU consumer moderna (RTX 4090, RTX 3090, RTX 3060, etc.) y también en GPUs de datacenter (A100, H100).
- Cabe en consumer GPU: sí, con amplio margen.
- Opciones de despliegue: requiere la librería `luminamoon >= 2.1.4rc1` para aprovechar `torch.compile` y `channels_last` (NHWC); con versiones anteriores (`<= 2.1.3`) funciona pero con fallbacks en modo eager y graph breaks salvo que se configure `use_compile=False` y `use_channels_last=False`. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparación con modelos alternativos en la información proporcionada. El modelo es una línea base experimental sin resultados comparativos publicados frente a otros backbones de parámetros similares (como MobileNet, EfficientNet o ViT-tiny).

## Limitaciones y advertencias

- Estado experimental: el entrenamiento se detuvo en la época 22 de 50 con la tasa de aprendizaje aún alta (1,18e-03), por lo que el rendimiento (58,45% Top-1) está lejos del potencial de la arquitectura si se completase el entrenamiento.
- Posible cambio de arquitectura, receta y pesos en la futura versión estable ViLoo 1.0; no se garantiza compatibilidad.
- Entrada mínima de 32 x 32 píxeles; para necks de detección se recomiendan múltiplos de 32 para evitar desalineaciones de 1 píxel en el upsampling.
- El coste de la atención global bidireccional en el stage 3 crece de forma cuadrática (O(N^2)); es práctico hasta 640x640 pero se vuelve caro por encima de 1024x1024 sin atención por ventanas.
- Extrapolación de coordenadas: el preentrenamiento solo observó coordenadas de 224x224 (0..208); a 640x640 las formas del tensor coinciden directamente pero los pesos deben adaptarse durante el fine-tuning para detección.
- Riesgo de alucinación: no aplica en sentido textual, pero al ser un clasificador puede producir predicciones erróneas con alta confianza en clases fuera de su distribución de entrenamiento.
- Sesgos conocidos: no disponibles (no se documentan análisis de sesgo en la información proporcionada).
- Licencia Apache 2.0: permite uso comercial y modificación sin restricciones significativas, siempre que se mantengan los avisos de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cloverx-id/ViLoo-Nano-Experimental
