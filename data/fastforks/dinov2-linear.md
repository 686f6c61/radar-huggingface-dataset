# fastforks/dinov2-linear

## Resumen

DINOv2 linear es un modelo de segmentación semántica construido sobre el backbone auto-supervisado DINOv2 de Meta AI (Oquab et al., 2023). El repositorio `fastforks/dinov2-linear` no aloja pesos propios: es una model card que describe y verifica los checkpoints originales de los autores de DINOv2, descargándolos desde los servidores de Facebook AI y validándolos mediante SHA-256. La arquitectura combina un Vision Transformer congelado (ViT-S/14, ViT-B/14 o ViT-L/14), una capa de normalización por lotes y un clasificador lineal 1x1 aplicado sobre los tokens de parche del último bloque, siguiendo el esquema de sonda lineal (linear probe) del paper original.

El modelo resuelve segmentación semántica densa sobre 150 clases del dataset ADE20K (SceneParsing) mediante inferencia con ventana deslizante. Su relevancia práctica radica en que expone tres variantes de distinto coste computacional con licencia Apache-2.0 y uso comercial permitido, además de ofrecer un backend `kernels` optimizado que acelera la inferencia entre 1,6x y 2,1x respecto a la implementación portable. Está pensado para pipelines de visión por computador en producción donde se requiere segmentación por píxel sin reentrenamiento del backbone.

La ficha corresponde a un paquete de investigación (`fastforks`) con 11 descargas y sin likes en el momento de la consulta, actualizado en diciembre de 2026. No es un modelo generativo de lenguaje: es un modelo de visión puro, por lo que las secciones de contexto, idiomas y tool calling no aplican y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/14, ViT-B/14, ViT-L/14) congelado + BatchNorm + clasificador lineal 1x1 sobre tokens de parche |
| Parametros totales | no disponible (depende de la variante: ViT-S, ViT-B o ViT-L) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de cualquier H x W >= 1) |
| Tipos de cuantizacion | fp32 (original) y fp16 (portable y kernels); TensorRT en fp16 |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (código y pesos; uso comercial permitido) |
| Formato de pesos | `.pth` (PyTorch), descargados desde enlaces de los autores; no alojados en el repo |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer auto-supervisado DINOv2 preentrenado sobre LVD-142M, el conjunto curado de imágenes web de DINOv2 que no se ha publicado. Sobre ese backbone congelado se aplica una sonda lineal: una capa de normalización por lotes seguida de un clasificador 1x1 que opera sobre los tokens de parche del último bloque, generando logits por píxel. Las cabezas lineales provienen del entrenamiento de los autores sobre ADE20K (SceneParsing, 150 clases). La inferencia se realiza con ventana deslizante para cubrir imágenes de cualquier resolución.

La innovación técnica principal del paquete `fastforks` no está en el modelo sino en la implementación: ofrece dos backends (`portable` y `kernels`), verificación de integridad por SHA-256 de los checkpoints originales, y soporte para `torch.compile` y TensorRT. El backend `kernels` reduce el tiempo de inferencia entre 1,6x y 2,1x frente al portable y entre 1,8x y 2,1x frente a la implementación original en fp32, con un consumo de memoria pico significativamente menor (por ejemplo, 771 MiB frente a 2063 MiB en ViT-B a 1024x2048). No se documenta RLHF, DPO ni ajuste fino adicional más allá de las cabezas lineales.

## Capacidades

- Segmentación semántica densa por píxel sobre 150 clases de ADE20K.
- Tres variantes de tamaño (S, B, L) para ajustar coste computacional y precisión.
- Entrada de imagen de cualquier resolución H x W >= 1, con redimensionado o padding interno.
- Salida de logits por píxel (modo `logits=True`) o etiquetas de clase.
- Backend `portable` (PyTorch estándar) y backend `kernels` (optimizado).
- Compatibilidad con `torch.compile` y exportación a ONNX + TensorRT.
- Inferencia en fp32 y fp16.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión puro).

## Casos de uso

- Segmentación de imágenes aéreas o satelitales: el modelo acepta entradas de hasta 3000x4000 píxeles con un pico de memoria de 7,2-7,7 GiB en fp16, lo que permite procesar ortomosaicos de alta resolución con ventana deslizante para cartografía de cobertura del suelo.
- Automoción y robótica: segmentación semántica de escenas para percepción de entorno, usando la variante ViT-S con backend `kernels` (11,5 ms a 480x640) para cumplir requisitos de tiempo real en GPUs de gama media.
- Edición de imagen y vídeo: generación de máscaras por clase (cielo, vegetación, personas) para pipelines de postproducción, aprovechando la salida de logits para refinar bordes.
- Análisis médico o microscopía: segmentación de regiones de interés en imágenes de alta resolución, donde la ventana deslizante y la entrada de tamaño arbitrario evitan reescalados que degradan el detalle.
- Control de calidad industrial: inspección visual de defectos o segmentación de componentes en líneas de fabricación, con despliegue en TensorRT fp16 para latencia baja y estable.
- Investigación en visión auto-supervisada: evaluación de representaciones DINOv2 mediante sonda lineal sobre ADE20K como línea base reproducible, con verificación de integridad de pesos por SHA-256.
- Preprocesado para otros modelos: generación de mapas de segmentación que alimentan etapas posteriores de detección o generación, usando la variante ViT-L cuando prima la calidad sobre la latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mIoU) en la información disponible. Sí se documentan métricas de velocidad y memoria medidas por el autor del paquete en una RTX 5060 Ti de 16 GB:

| Modelo | Entrada | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB alloc/reserved) |
|---|---|---|---|---|---|---|
| dinov2-b-linear-ade20k | 1024x2048 | 115 | 40,1 | 33,3 | 2,0x | 765 / 884 |
| dinov2-l-linear-ade20k | 1024x2048 | 332 | 95,7 | 83,9 | 1,8x | 1181 / 1244 |
| dinov2-s-linear-ade20k | 1024x2048 | 55,8 | 24,7 | 18,3 | 2,1x | 642 / 696 |

Rendimiento a tamaño fijo con backend `kernels`:

| Modelo | 480x640 | 720x1280 | 1080x1920 | 12 MP (3000x4000) |
|---|---|---|---|---|
| dinov2-b-linear-ade20k | 18,3 ms | 28,4 ms | 34,1 ms | 147,9 ms |
| dinov2-l-linear-ade20k | 39,6 ms | 62,8 ms | 67,7 ms | 168,5 ms |
| dinov2-s-linear-ade20k | 11,5 ms | 18,5 ms | 23,5 ms | 140,4 ms |

Tiempos de carga y primera llamada (512x512): la variante portable carga en 0,12-0,81 s frente a 4,02-12,01 s del original; la primera llamada tarda 0,06-0,16 s con `kernels`. TensorRT no mejora al backend `kernels` en estos tests (por ejemplo, 49,5 ms frente a 20,1 ms en ViT-B a 1024x2048) y consume más memoria (3367 MiB frente a 771 MiB).

## Requisitos de hardware

- VRAM estimada: 642-1181 MiB en fp16 con backend portable a 1024x2048; hasta 7,2-7,7 GiB de pico para imágenes de 12 MP (3000x4000) en fp16.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 8 GB de VRAM para resoluciones altas; RTX 4090, RTX 5060 Ti 16 GB, A100 o H100 para lotes grandes o 12 MP.
- Cabe en GPU de consumo: sí, la variante ViT-S en fp16 ocupa 642 MiB a 1024x2048 y 7,2 GiB a 12 MP; una RTX 3060 de 12 GB es suficiente para la mayoría de resoluciones.
- Opciones de despliegue: PyTorch nativo (backend `portable`), backend `kernels` del paquete `fastforks`, `torch.compile`, exportación ONNX + TensorRT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: 11,5-18,3 ms por imagen a 480x640 con `kernels` según variante; 140-148 ms a 12 MP. La carga del modelo es de 0,12-0,81 s en portable.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Clases | Contexto de entrada | Licencia | Uso comercial |
|---|---|---|---|---|---|---|
| fastforks/dinov2-linear | Sonda lineal DINOv2 | ViT-S/B/L/14 | 150 (ADE20K) | Cualquier H x W >= 1 | Apache-2.0 | Sí |
| DINOv2 original (facebookresearch) | Backbone auto-supervisado | ViT-S/B/L/g/14 | N/A (representaciones) | Cualquier resolución | Apache-2.0 (código); pesos con términos propios | Verificar |
| Segment Anything (SAM) | Segmentación promptable | ViT | N/A (máscaras genéricas) | 1024x1024 fijo | Apache-2.0 | Sí |
| DeepLabv3+ | Segmentación semántica supervisada | ResNet / MobileNet | Configurable | Variable | BSD-3 / MIT | Sí |

No se dispone de datos de mIoU comparativos en la información proporcionada para establecer una comparación de precisión con estas alternativas.

## Limitaciones y advertencias

- No se han publicado métricas de precisión (mIoU) en la información disponible; no es posible evaluar la calidad de segmentación sin ejecutar el modelo.
- El modelo solo segmenta las 150 clases de ADE20K; no generaliza a clases no presentes en ese dataset sin reentrenamiento de la cabeza.
- El backbone está congelado: no se adapta a dominios muy distintos (médico, satelital, industrial) sin una nueva sonda o ajuste fino.
- Los pesos no se alojan en el repositorio; dependen de la disponibilidad de los servidores de Facebook AI y de la verificación SHA-256.
- El paquete se describe como "research-use package"; aunque la licencia es Apache-2.0 y el uso comercial está marcado como permitido, conviene revisar las cadenas de licencia originales antes de producción.
- El dataset de preentrenamiento LVD-142M no se ha publicado, lo que limita la reproducibilidad y el análisis de sesgos.
- No hay información sobre sesgos demográficos o geográficos del backbone; DINOv2 se entrenó con imágenes web y puede heredar sesgos de esa fuente.
- TensorRT no aporta ventajas frente al backend `kernels` en los tests documentados y consume más memoria.
- No soporta procesamiento de lenguaje, audio ni vídeo de forma nativa; es exclusivamente un modelo de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/dinov2-linear
- Código del paquete fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original DINOv2: https://github.com/facebookresearch/dinov2 (commit `7764ea0f912e`)
- Pesos ViT-S/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vits14/dinov2_vits14_pretrain.pth
- Cabeza lineal ADE20K ViT-S/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vits14/dinov2_vits14_ade20k_linear_head.pth
- Pesos ViT-B/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitb14/dinov2_vitb14_pretrain.pth
- Cabeza lineal ADE20K ViT-B/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitb14/dinov2_vitb14_ade20k_linear_head.pth
- Pesos ViT-L/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_pretrain.pth
- Cabeza lineal ADE20K ViT-L/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_ade20k_linear_head.pth
- Evidencia de licencia: https://github.com/facebookresearch/dinov2/blob/7764ea0f912e53c92e82eb78a2a1631e92725fc8/README.md#L660
- Paper DINOv2 (Oquab et al., 2023): no disponible en la información proporcionada
