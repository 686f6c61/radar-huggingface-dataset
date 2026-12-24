# litert-community/PE-Core-base-patch16-224

## Resumen
PE-Core-base-patch16-224 (LiteRT) es la conversión a `.tflite` del image encoder de Perception Encoder Core (PE-Core, Meta 2025), un ViT-B/16 de 94 millones de parámetros con codificación posicional rotatoria (RoPE) y pooling por atención. El modelo base es `timm/vit_pe_core_base_patch16_224.fb`, derivado de `facebook/PE-Core-B16-224`. Lo publica la comunidad `litert-community` en formato LiteRT y su objetivo es ejecutar extracción de características de imagen completamente en el acelerador GPU de dispositivos Android, sustituyendo el habitual fallback a CPU.

Una pasada forward convierte una imagen RGB de 224x224 en un embedding L2-normalizado de 1024 dimensiones, apto para clasificación zero-shot, recuperación y similitud. El interés actual reside en que la conversión es totalmente GPU-resident (1028 de 1028 operaciones mapeadas al delegado ML Drift, sin operaciones Flex ni fallback a CPU) y en las cuatro reescrituras de modelo necesarias para hacer correctamente el RoPE ViT en FP16 sobre GPU. La licencia Apache 2.0 facilita el uso comercial, y el repo ocupa aproximadamente 0,4 GB con un único archivo FP16 de 187 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (Perception Encoder Core), RoPE, pooling por atención |
| Parametros totales | 94 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (imagen de entrada fija de 224x224) |
| Tipos de cuantizacion | FP16 (unico artefacto publicado) |
| Idiomas soportados | no disponible (modelo de vision, sin torre de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`.tflite`), FP16 single-graph |

Entrada: tensor `[1, 3, 224, 224]` float32 en NCHW, RGB normalizado al rango `[-1, 1]` mediante `(pixel/255 - 0.5) / 0.5`; la normalización la aplica el llamante, no está embebida en el grafo. Salida: `[1, 1024]` float32, embedding ya L2-normalizado.

## Arquitectura y entrenamiento
Es un Vision Transformer base con patch size 16 sobre imágenes de 224x224, con codificación posicional rotatoria (RoPE) y una capa de pooling por atención de consulta única. El checkpoint original lo preentrenó Meta con un objetivo contrastivo estilo CLIP sobre miles de millones de pares imagen-texto obtenidos de la web; no se ha realizado ningún entrenamiento nuevo en esta conversión, que es un cambio de formato con pesos idénticos.

La conversión se hizo con `litert-torch` / `ai-edge-torch` y requirió cuatro reescrituras a nivel de modelo para conseguir residencia total en GPU y corrección numérica: (1) descomponer `qkv` fusionado en proyecciones q/k/v separadas con atención manual 4D, porque el split de cabezas en 5D era rechazado por el delegado; (2) cambiar el RoPE 2D intercalado por la forma rotate-half, absorbiendo la permutación de canales pares-impares en los pesos de q/k y usando cos/sin constantes; (3) sustituir la atención de pooling de consulta única por multiplicación broadcast más suma-reducción, evitando un matmul constante-no constante; (4) usar LayerNorm a prueba de desbordamiento, escalando por 1/32 antes de elevar al cuadrado porque el delegado reduce la varianza en FP16 y vi en FP32, y en ViTs profundos las activaciones masivas superan el máximo FP16 (65504). La correlación entre la salida en GPU y PyTorch se verificó en un Pixel 8a con valor 1.0.

## Capacidades
- Extracción de embeddings de imagen de 1024 dimensiones, L2-normalizados, listos para producto escalar.
- Clasificación zero-shot: precomputando embeddings de etiquetas de texto con la torre de texto de PE-Core offline y tomando el producto escalar en dispositivo.
- Recuperación y similitud imagen-imagen o imagen-texto (etiquetas o consultas precomputadas).
- Clasificación y recuperación en el dispositivo sin llamadas a red.
- Ejecución íntegra en GPU mediante LiteRT `CompiledModel` (accelerator GPU, ML Drift).
- No incluye torre de texto ni capacidades de generación, agentes, tool calling o razonamiento multi-paso.

## Casos de uso
- Etiquetado zero-shot en Android: precomprimir en la app embeddings de un conjunto fijo de etiquetas (por ejemplo, categorías de producto o escenas) y clasificar la imagen capturada en el dispositivo con un producto escalar sobre el embedding de 1024 dimensiones.
- Búsqueda visual local: indexar embeddings de una galería de fotos del dispositivo y recuperar la imagen más similar por distancia coseno, sin conectividad y con inferencia acelerada en GPU.
- Moderación o filtrado de contenido en el dispositivo: comparar el embedding de la imagen entrante contra prototipos precomputed de contenido permitido o prohibido antes de subirla a un servidor.
- Deduplicación y agrupación de imágenes: calcular embeddings de lotes de imágenes en el dispositivo y clusterizarlas por similitud para ahorrar transferencias y almacenamiento.
- Primer filtro en un pipeline híbrido: usar el modelo en el móvil para descartar o preordenar imágenes y enviar al servidor solo las ambiguas, reduciendo latencia y coste de red.
- Aplicaciones de accesibilidad: describir o etiquetar en tiempo real la escena captada por la cámara combinando los embeddings con un vocabulario de etiquetas precomputado y un módulo de texto local o remoto.
- Pruebas de regresión de pipelines de visón: incluir el grafo `.tflite` en CI con el script de conversión `convert_pecore.py` para verificar residencia GPU y correlación numérica frente a PyTorch.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precisión (ImageNet zero-shot, recall de recuperación, etc.) en la información disponible. Sí hay medidas de ejecución en un Pixel 8a (Tensor G3, Android 16) con la herramienta `benchmark_model` de TFLite:

| Runtime | Backend | Grafo en GPU | Resultado |
|---|---|---|---|
| TFLite `benchmark_model` (`TfLiteGpuDelegateV2`) | GPU (OpenCL) | 80 / 1102 | no se ejecuta |
| TFLite `benchmark_model` | CPU (XNNPACK, 4 hilos) | no aplica | se ejecuta |

Estas filas corresponden al delegado OpenCL clásico de TFLite, distinto del acelerador de LiteRT `CompiledModel` (logcat `LITERT_CL`), que es la ruta que usan la app Kotlin y la API de LiteRT. En esta última con FP16 la ejecución es GPU-residente (1028/1028 operaciones). En el NPU Hexagon de Snapdragon se indica que el NPU es 2,20 veces más rápido que la GPU (7,42 ms frente a 16,3 ms).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra oficial; el artefacto FP16 ocupa 187 MB, por lo que el peso del grafo cabe holgadamente en memoria compartida de móvil.
- GPU recomendadas: acelerador GPU de Android mediante LiteRT `CompiledModel` (probado en Pixel 8a, Mali-G615); NPU Hexagon de Snapdragon como alternativa más rápida.
- Cabe en GPU de consumo: no está orientado a escritorio; el objetivo son terminás Android. No se documenta despliegue en escritorio con este artefacto.
- Opciones de despliegue: LiteRT `CompiledModel` con opción `Accelerator.GPU` (ruta recomendada), TFLite `benchmark_model` (con delegado OpenCL no funciona para el grafo completo), y conversión reproducible con `litert-torch` / `ai-edge-torch` desde `timm`.
- Latencia y throughput: en GPU Mali-G615 de Pixel 8a se reporta aproximadamente 16,3 ms por imagen según la comparación con NPU; en NPU Hexagon de Snapdragon, 7,42 ms por imagen. La CPU con XNNPACK funcional no tiene cifra publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/PE-Core-base-patch16-224 | 94 M | fija 224x224 | GPU 16,3 ms; NPU 7,42 ms (Snapdragon) | Apache 2.0 | Hugging Face (`.tflite`) |
| timm/vit_pe_core_base_patch16_224.fb | 94 M | fija 224x224 | no disponible | Apache 2.0 | Hugging Face, formato PyTorch |
| facebook/PE-Core-B16-224 | 94 M | fija 224x224 | no disponible | Apache 2.0 | Hugging Face, checkpoint original |

Comparativa centrada en variantes del mismo modelo; no se dispone de datos de otros encoders comparables en la información proporcionada.

## Limitaciones y advertencias
- Sesgos de los datos: el preentrenamiento usó imágenes y textos rastreados de la web a gran escala; puede contener sesgos demográficos y culturales, además de PII incidental (personas, caras, texto).
- Riesgo de alucinación: no aplica generación de texto; el riesgo es de falsos positivos en clasificación zero-shot si las etiquetas no están bien alineadas con la torre de texto.
- Limitaciones de entrada: solo imágenes RGB de 224x224 en NCHW, normalizadas a `[-1, 1]` por el llamante; no soporta texto ni otras resoluciones sin reconversion.
- El modelo no incluye la torre de texto; los embeddings de etiquetas deben precomputarse con otra pieza (la torre de texto de PE-Core) y servirse junto a la app.
- Advertencia de producción: el delegado OpenCL clásico de TFLite no ejecuta el grafo completo (80/1102 nodos en GPU); usar LiteRT `CompiledModel` como ruta soportada.
- Corrección numérica: el LayerNorm a prueba de desbordamiento es imprescindible; sin él la correlación en GPU cae a ~0,28 en 12 bloques aunque se reporte residencia total.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe gestionar su propio filtrado de contenido y PII.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/litert-community/PE-Core-base-patch16-224
- Modelo base en timm: https://huggingface.co/timm/vit_pe_core_base_patch16_224.fb
- Checkpoint original: https://huggingface.co/facebook/PE-Core-B16-224
- Paper: https://arxiv.org/abs/2504.13181
- LiteRT: https://ai.google.dev/edge/litert
- Herramienta benchmark_model: https://ai.google.dev/edge/litert/models/measurement
- litert-torch / ai-edge-torch: https://github.com/google-ai-edge/ai-edge-torch
