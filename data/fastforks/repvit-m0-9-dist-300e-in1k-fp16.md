# fastforks/repvit-m0-9-dist-300e-in1k-fp16

## Resumen

repvit-m0-9-dist-300e-in1k-fp16 es una conversión a float16 del modelo de clasificación de imágenes RepViT-M0.9, originalmente publicado por el equipo de timm como `timm/repvit_m0_9.dist_300e_in1k`. El autor de esta versión, fastforks, aplica un plegado de las 83 capas BatchNorm sobre las convoluciones o capas lineales precedentes y convierte a float16 los tensores que toleran la pérdida de precisión, sin reentrenamiento alguno. El resultado es un fichero safetensors de 17,4 MB frente a los 22,2 MB del original en float32.

RepViT (Re-parameterized Vision Transformer) es una arquitectura híbrida de visión que combina bloques de atención ligera con convoluciones, diseñada para ofrecer una relación calidad/latencia competitiva en clasificación de imágenes. La variante M0.9 es la más pequeña de la familia y se entrenó con destilación desde un modelo mayor durante 300 épocas sobre ImageNet-1k, lo que le permite alcanzar una precisión notable para su reducido tamaño.

La relevancia de esta ficha radica en que documenta un artefacto de despliegue optimizado: un clasificador de imágenes de apenas 17 MB, en float16, con pesos verificados byte a byte frente al original. No es un modelo generativo ni de lenguaje, sino un backbone de visión pensado para inferencia en entornos con recursos limitados (dispositivos móviles, edge, CPU). El repositorio no incluye pipeline declarado ni datos de rendimiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT (vision transformer híbrido con bloques re-parameterizables y convoluciones) |
| Parametros totales | no disponible (el fichero pesa 17,4 MB en float16; el original float32, 22,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float16 (con 32 de 356 tensores de coma flotante retenidos en float32) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base, `timm/repvit_m0_9.dist_300e_in1k`, es un RepViT-M0.9 entrenado con destilación desde un modelo profesor de mayor capacidad durante 300 épocas sobre ImageNet-1k (el sufijo `dist_300e_in1k` lo indica). RepViT combina mecanismos de atención con operaciones convolucionales en un diseño re-parameterizable: durante el entrenamiento se emplean ramas múltiples que después se fusionan en una sola convolución para la inferencia, lo que reduce la latencia sin perder precisión.

Esta versión concreta no reentrena el modelo. fastforks aplica dos transformaciones sobre los pesos originales en float32: (1) pliega 83 capas BatchNorm en la convolución o capa lineal inmediatamente anterior, con la fórmula w' = w · gamma / sqrt(var + eps) y b' = (b − mean) · gamma / sqrt(var + eps) + beta, eliminando los tensores BatchNorm del fichero; y (2) convierte a float16 un subconjunto de tensores. De los 356 tensores de coma flotante, solo 32 pasan a float16; se mantienen en float32 las estadísticas de normalización, los embeddings de posición y token, los tensores 0-d y 1-d, cualquier matriz que float16 alteraría de forma apreciable (|x| > 65504 o error relativo > 1e-3) y los tensores bajo prefijos como `head.` o los bloques iniciales de cada stage. La verificación se realizó cargando el fichero en CUDA en modo portable y kernels, comprobando que todos los tensores que el runner mantiene son byte-idénticos a los que produciría la conversión directa del original.

## Capacidades

- Clasificación de imágenes: predicción de una clase ImageNet-1k (1000 categorías) a partir de una imagen de entrada.
- Extracción de características visuales: al ser un backbone de visión, puede emplearse como extractor de embeddings para tareas aguas abajo (detección, segmentación, recuperación visual) mediante transferencia.
- Inferencia de baja latencia: el plegado de BatchNorm y la conversión a float16 reducen el tamaño del fichero y el coste de cómputo, adecuado para despliegue en CPU y edge.
- Sin tool calling, sin function calling, sin capacidades de agente ni multi-step reasoning.
- Sin capacidades multilingües ni de generación de texto: no es un modelo de lenguaje.
- Sin modo thinking, sin visión generativa, sin audio.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles: con 17,4 MB en float16, el modelo cabe holgadamente en la memoria de un teléfono y permite etiquetar fotos en local sin conexión, usando el backbone RepViT como clasificador de 1000 clases.
- Filtrado previo en pipelines de datos: clasificar grandes lotes de imágenes (por ejemplo, para descartar contenido no relevante o agrupar por categoría) antes de pasarlas a modelos más costosos, aprovechando su bajo coste por inferencia.
- Extracción de features para búsqueda visual: usar las activaciones intermedias como embeddings para un índice de similitud, con el modelo en float16 para reducir el uso de VRAM en el servidor de indexación.
- Prototipado rápido en edge con CPU: al no requerir GPU dedicada, sirve para demos y pruebas de concepto en Raspberry Pi o portátiles sin acelerador, cargando el safetensors con el runner de fastforks.
- Control de calidad en líneas de producción: clasificación de defectos o categorías de producto en tiempo real sobre imágenes de cámara, donde la latencia importa más que la precisión máxima de un modelo grande.
- Base para fine-tuning ligero: partir de los pesos ya plegados y en float16 para adaptar el clasificador a un dominio concreto (por ejemplo, tipos de cultivo o especies), reduciendo el coste de almacenamiento y carga respecto al original float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (top-1, top-5) ni de latencia para esta conversión; solo documenta el proceso de plegado, conversión y verificación de equivalencia numérica frente al original.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float16 para el modelo en sí; el pico real depende del tamaño de lote y de las activaciones intermedias, pero es muy reducido.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada moderna puede ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (GTX 1050 en adelante) y también en CPU.
- Opciones de despliegue: el runner de fastforks (modo portable y modo kernels), así como frameworks de inferencia estándar que carguen safetensors (PyTorch, ONNX tras conversión). No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| repvit-m0-9-dist-300e-in1k-fp16 (este) | no disponible (17,4 MB fp16) | no aplica | no disponible | Apache-2.0 | Hugging Face |
| timm/repvit_m0_9.dist_300e_in1k (original) | no disponible (22,2 MB fp32) | no aplica | no disponible | Apache-2.0 | Hugging Face |
| MobileNetV3-Small | ~2,5 M | no aplica | referencia clásica en clasificación móvil | Apache-2.0 | timm / torchvision |
| EfficientViT (variantes pequeñas) | variable | no aplica | no disponible | Apache-2.0 | Hugging Face |

La comparación con MobileNetV3-Small y EfficientViT se ofrece como referencia de categoría (clasificadores de visión ligeros), pero no se dispone de cifras de rendimiento comparables en la información proporcionada. El dato diferencial de esta ficha es el tamaño del artefacto y la verificación de equivalencia numérica, no una mejora de precisión.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es un error de categoría.
- Solo clasifica en las 1000 clases de ImageNet-1k; fuera de ese vocabulario su utilidad es limitada sin fine-tuning.
- La conversión a float16 introduce una pérdida de precisión controlada, pero no nula: 32 tensores se mantienen en float32 precisamente porque float16 los alteraría. La verificación garantiza equivalencia byte a byte con la conversión directa del original, no con el original float32 en todos los casos.
- El plegado de BatchNorm elimina esas capas del fichero; cargar los pesos con un runner que espere la estructura original fallará o dará resultados incorrectos.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre ImageNet-1k, hereda los sesgos de ese dataset (representación desigual de categorías, sesgos culturales en las anotaciones).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación, con atribución; el autor de la conversión no está afiliado a los autores originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline; conviene validar el artefacto en el propio entorno antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/repvit-m0-9-dist-300e-in1k-fp16
- Modelo base: https://huggingface.co/timm/repvit_m0_9.dist_300e_in1k
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversión a float16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Script de plegado y conversión (convert_fp16.py): https://github.com/kleinicke/fastforks/blob/2d336cac4/tools/convert_fp16.py
