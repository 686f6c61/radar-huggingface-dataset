# BitesBytesLab/SAM2.1-Hiera-Small-CoreML

## Resumen

SAM 2.1 Hiera-Small CoreML es una conversión a CoreML del modelo de segmentación de imágenes facebook/sam2.1-hiera-small, publicada por BitesBytesLab. El paquete incluye dos variantes de precisión (FP16 puro y mixta FP16 + LUT8) y dos grafos estáticos: un ImageEncoder que procesa entradas RGB de 1024×1024 y un PromptMaskDecoder que combina el PromptEncoder y el MaskDecoder en un único modelo. El objetivo es ofrecer segmentación interactiva de alta fidelidad en dispositivos Apple (iOS 18+ y macOS 15+) con aceleración en Neural Engine y GPU, sin excepciones de formas dinámicas en E5RT.

La conversión se realizó directamente desde los pesos originales en `model.safetensors` y se verificó en un iPhone 17 Pro (A19 Pro) frente a la referencia PyTorch FP32 con cuatro modos de prompt (punto, multipunto, caja y refinamiento de máscara). El repositorio ocupa 0,2 GB e incluye tanto bundles `.mlmodelc` listos para Xcode como archivos fuente `.mlpackage`.

La relevancia actual radica en que permite ejecutar un modelo de segmentación tipo SAM 2 en el dispositivo, sin depender de servidores ni de conexión a internet, con un tamaño de bundle inferior a 100 MB en la variante FP16 y de unos 72 MB en la variante mixta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (image encoder) + PromptEncoder + MaskDecoder, convertida a CoreML MLProgram |
| Parametros totales | no disponible (el repo indica 4,22 M en MaskDecoder y unos 6 K en PromptEncoder; el total del encoder no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1024×1024 RGB) |
| Tipos de cuantizacion | FP16 puro; mixta FP16 + LUT8 (group_size=32, per_grouped_channel) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlmodelc` y `.mlpackage` (MLProgram, iOS 18+) |

## Arquitectura y entrenamiento

El modelo base es facebook/sam2.1-hiera-small, un segmentador de imágenes y vídeo de la familia SAM 2.1 con backbone Hiera. La conversión a CoreML mantiene una arquitectura de dos modelos con formas 100 % estáticas: el ImageEncoder acepta una imagen RGB de 1024×1024 con normalización ImageNet integrada en el grafo y emite tres tensores FLOAT16 (`image_embedding` de forma [1, 256, 64, 64], `feats_s0` de [1, 32, 256, 256] y `feats_s1` de [1, 64, 128, 128], en total 8,39 MB). El PromptMaskDecoder fusiona PromptEncoder y MaskDecoder en un único grafo con `MAX_PROMPTS = 16` y una máscara de tokens `token_key_mask` de 44 bytes en FLOAT16, y devuelve las cuatro máscaras de SAM 2 (`low_res_masks` [1, 4, 256, 256], `iou_scores` [1, 4] y `object_score_logits` [1, 1]).

Las optimizaciones técnicas documentadas incluyen: rango estricto ≤ 4 en todas las operaciones para evitar límites del ANE; sustitución de las 18 módulos GELU por una implementación `ane_gelu` sin operaciones `gelu` en el MIL; reemplazo de las dos convoluciones transpuestas 2×2 stride 2 por `Conv2d 1×1 + pixel_shuffle(2)`; atención enmascarada explícita con matmul 4D y máscara estática (0,0 / -10000,0) para evitar bugs de SDPA enmascarada en ANE; y protección frente a subnormales FP16 en `mask_embed` mediante escalado de pesos y epsilon (16× y 256× respectivamente), matemáticamente exacto en FP32. En la variante mixta, solo las 26 capas lineales MLP de las etapas 2-3 del Hiera (blk 3..15, 44,83 MB) se comprimen con LUT8 (group_size=32), mientras que el decoder y las capas con alto rango dinámico se mantienen en FP16 puro.

No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Segmentación de imágenes con prompts interactivos: punto único, multipunto (primer plano y fondo), caja delimitadora y refinamiento iterativo de máscara de 256×256.
- Generación de cuatro máscaras por prompt (una máscara única y tres multimáscara) con puntuaciones IoU y logits de puntuación de objeto.
- Ejecución en dispositivo en iOS 18+ y macOS 15+ con aceleración en Neural Engine y GPU Metal.
- Arquitectura de dos modelos con formas estáticas que evita excepciones de forma dinámica en E5RT.
- Dos niveles de precisión seleccionables según el compromiso entre tamaño de bundle y fidelidad.
- No incluye capacidades de texto, código, matemáticas, tool calling, agentes ni audio.

## Casos de uso

- Edición de fotos en apps iOS: el modelo permite seleccionar objetos con un toque o una caja y refinar la máscara iterativamente, todo en el dispositivo y sin conexión, gracias al decoder estático con hasta 16 prompts.
- Recorte automático en apps de diseño y creación de contenido: la variante FP16 puro ofrece paridad con PyTorch FP32 en cajas ajustadas y refinamiento de máscara, adecuada para flujos de recorte de precisión.
- Segmentación en tiempo real en macOS: el ImageEncoder de 81,51 MB y el decoder de 12,72 MB se ejecutan en Neural Engine y GPU, permitiendo procesar imágenes de 1024×1024 en local.
- Apps de accesibilidad: segmentación de objetos señalados por el usuario para describir o resaltar elementos en pantalla, con un bundle inferior a 100 MB que cabe en la app.
- Análisis de imágenes médicas o científicas en dispositivo: el modelo base SAM 2.1 permite segmentar regiones de interés con prompts de punto o caja, manteniendo los datos en el dispositivo por privacidad.
- Reducción de tamaño de app: la variante mixta FP16 + LUT8 reduce el bundle a 72,28 MB (23,3 % menos) manteniendo las características de alta resolución `s0/s1` sin pérdida, útil para apps con restricciones de tamaño.
- Prototipado en Xcode: los bundles `.mlmodelc` y los `.mlpackage` permiten integrar el modelo directamente en proyectos iOS 18+ y macOS 15+ sin conversión adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona verificaciones end-to-end en iPhone 17 Pro (A19 Pro) con auditoría de residencia `MLComputePlan`, verificación de `outputBackings` sin copia, análisis de deriva en 16 bloques y escenas de estrés frente a PyTorch FP32, pero no se incluyen cifras concretas de latencia, throughput ni métricas de calidad en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo está pensado para memoria unificada de Apple Silicon. El bundle FP16 puro ocupa 94,23 MB y el mixto 72,28 MB en disco.
- GPU recomendadas: Apple Silicon con Neural Engine y GPU Metal (iPhone 17 Pro con A19 Pro verificado; se requiere iOS 18+ o macOS 15+).
- Cabe en dispositivos consumer Apple: sí, en iPhone y Mac con iOS 18+ / macOS 15+; no está pensado para GPU NVIDIA ni CUDA.
- Opciones de despliegue: CoreML en Xcode, con bundles `.mlmodelc` listos para usar y `.mlpackage` para recompilar; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAM 2.1 Hiera-Small CoreML (este) | no disponible (decoder 4,22 M) | Imagen 1024×1024 RGB | Apache 2.0 | CoreML, iOS 18+ / macOS 15+ |
| facebook/sam2.1-hiera-small | no disponible | Imagen/vídeo | Apache 2.0 | PyTorch, Hugging Face |
| SAM 2.1 Hiera-Tiny (referencia citada en la model card) | no disponible | Imagen/vídeo | Apache 2.0 | PyTorch / CoreML no confirmado |

La model card menciona que la variante mixta queda por debajo del tamaño de "Tiny FP16", pero no se proporcionan parámetros ni métricas de los modelos comparables en la información disponible.

## Limitaciones y advertencias

- Modelo de visión: no procesa texto ni lenguaje natural; los prompts son puntos, cajas o máscaras.
- Requiere iOS 18+ o macOS 15+; no es compatible con versiones anteriores ni con plataformas no Apple.
- La variante LUT8 comprime solo las capas MLP de las etapas 2-3 del Hiera; el resto se mantiene en FP16, por lo que el ahorro de tamaño es del 23,3 % y no mayor.
- La model card advierte de riesgos numéricos específicos en ANE (subnormales FP16, GELU aproximado, SDPA enmascarada) que se mitigaron en la conversión; cualquier recompilación o cambio de pesos debe repetir esas verificaciones.
- No se han publicado métricas de calidad ni de latencia en la información disponible, por lo que el rendimiento en producción debe validarse en el dispositivo objetivo.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el modelo base es de Meta y se rige por la misma licencia.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero la segmentación puede producir máscaras incorrectas en escenas ambiguas; se recomienda validar con los modos de prompt y el refinamiento iterativo.

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/SAM2.1-Hiera-Small-CoreML
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-small
