# mlboydaisuke/xfeat-litert

## Resumen

XFeat LiteRT es una reimplementación optimizada para GPU del extractor de características locales XFeat (Accelerated Features), un modelo CNN puro de aproximadamente 1,5 millones de parámetros orientado a la detección de puntos clave y el emparejamiento de imágenes. Lo publica el usuario mlboydaisuke en Hugging Face, partiendo de los pesos oficiales Apache-2.0 de XFeat y convirtiéndolos a un archivo LiteRT `.tflite` GPU-nativo mediante la herramienta `litert_torch`.

El objetivo del modelo es ejecutar extracción de features locales completamente en dispositivo (on-device) en móviles Android con aceleración GPU, manteniendo equivalencia numérica con la versión CPU/PyTorch (correlación 0,9999). El archivo pesa 1,4 MB en FP16 y procesa entradas fijas de 480×640 en escala de grises.

Su relevancia radica en que demuestra que un pipeline de matching de imágenes puede residir íntegramente en el delegado GPU de LiteRT (72/72 nodos, una sola partición en Pixel 8a), evitando caídas a CPU por operadores no soportados. Es útil en SLAM, AR y registro de imágenes en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pura, reimplementada como grafo LiteRT GPU-nativo |
| Parametros totales | ~1,5 M (peso del archivo FP16: 1,4 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (GPU) |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tflite` (LiteRT) |

## Arquitectura y entrenamiento

XFeat es un extractor de características locales de tipo CNN puro de ~1,5 M de parámetros. En esta versión, el grafo de operadores ha sido reescrito para ser compatible con el delegado GPU de LiteRT. Dos cambios principales: la normalización InstanceNorm por imagen se traslada al lado del host (`(g - mean)/sqrt(var+1e-5)`) porque su reducción espacial sobre H·W desbordaría en FP16 sobre el delegado; y el `_unfold2d(x, 8)` (space-to-depth mediante unfold, que generaría tensores de más de 4 dimensiones o GATHER_ND) se sustituye por una `Conv2d(1,64,k=8,s=8)` one-hot exacta, resultando en un único CONV_2D. El grafo final no contiene GATHER/SELECT/TopK/Cast ni tensores de más de 4 dimensiones, lo que permite residencia completa en GPU (72/72 nodos en Pixel 8a).

Los pesos son los oficiales de XFeat; solo se reescribió el grafo de operadores. XFeat se entrenó con datos públicos de correspondencias (MegaDepth y homografías sintéticas). La salida son únicamente keypoints y descriptores geométricos, sin rostros, identidades ni atributos personales. Las etapas de NMS de keypoints, muestreo bilineal de descriptores y emparejamiento por vecino más cercano mutuo se ejecutan en el host.

## Capacidades

- Detección de puntos clave (keypoint detection) sobre imágenes en escala de grises.
- Extracción de descriptores densos `[1,64,60,80]` y logits de keypoints `[1,65,60,80]` y heatmap de fiabilidad `[1,1,60,80]` a resolución H/8 × W/8 (60×80 para entrada 480×640).
- Emparejamiento de imágenes (image matching) mediante matching de vecino más cercano mutuo ejecutado en host.
- Inferencia on-device con aceleración GPU (delegado LiteRT GPU, FP16).
- Residencia completa en GPU verificada (72/72 nodos, 1 partición) en Pixel 8a.
- Equivalencia numérica con la versión CPU/PyTorch (correlación 0,9999).
- No soporta tool calling, agentes, texto ni visión generalista; es un modelo de visión geométrica para registro de imágenes, SLAM y AR.

## Casos de uso

- SLAM en móvil: extracción de puntos clave y descriptores por fotograma a 60×80 de resolución de mapa para localización visual y seguimiento de odometría sobre GPU Android de baja potencia.
- Realidad aumentada (AR): registro de plano y estimación de pose en tiempo real, ejecutando la parte CNN en el delegado GPU y el NMS/matching en el hilo host.
- Registro de imágenes médicas o satelitales en dispositivo: alineación de pares de imágenes mediante descriptores locales sin enviar datos a la nube.
- Escaneo de documentos y reconstrucción: detección de correspondencias entre múltiples capturas para compuestos ystitching sobre hardware edge.
- Navegación autónoma de bajo coste: matching visual entre frames consecutivos para cierre de bucle en robots o drones con cómputo limitado.
- Pruebas de pipelines LiteRT: modelo de referencia para validar `litert_torch` y la API `CompiledModel` en apps Android (`litert-samples`, matching de dos imágenes).
- Búsqueda visual por coincidencia de características: matching local sin modelo de embeddings global, útil para verificación de productos en dispositivos sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica reportada por el autor es la correlación numérica entre la salida GPU LiteRT y la CPU/PyTorch de 0,9999, junto con la residencia GPU de 72/72 nodos en un Pixel 8a. No se ofrece latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada: mínima; el archivo FP16 pesa 1,4 MB, por lo que la huella en memoria es muy pequeña (inferior a decenas de MB incluyendo activaciones de salida).
- GPU: está pensado para el delegado GPU de LiteRT en móviles Android; validado en Pixel 8a. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumidora con soporte LiteRT GPU; también puede ejecutarse en CPU (versión original).
- Despliegue: LiteRT / TFLite con delegado GPU (`CompiledModel` API). No hay formatos GGUF, vLLM ni llama.cpp (no es un LLM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XFeat LiteRT (este) | ~1,5 M | 480×640×1 grayscale | Corr. 0,9999 vs PyTorch; GPU 72/72 nodos | Apache-2.0 | HF (25 descargas) |
| XFeat original (PyTorch) | ~1,5 M | Variable, RGB/grayscale | Referencia oficial | Apache-2.0 | Repositorio oficial XFeat |
| SuperPoint | ~1,2 M | 320×240 grayscale | Benchmark estándar SLAM | Licencia propia (no comercial) | Disponibilidad pública limitada |
| ALIKED / DISK | ~2-4 M | Variable | Alternativas para matching | Apache-2.0 / BSD | Repositorios públicos |

Los datos de rendimiento de los comparables no están disponibles en la información proporcionada; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Entrada fija 480×640×1 en escala de grises: no admite entradas de tamaño variable ni RGB directo sin adaptación previa.
- Requiere preprocesado en host (conversión a gris e InstanceNorm) antes de la inferencia; no está integrado en el grafo.
- NMS, muestreo bilineal y matching se ejecutan en host, por lo que el pipeline completo no es íntegramente GPU.
- Pensado y validado únicamente en LiteRT/TFLite para Android con delegado GPU; no hay versión para otros runtimes en el repositorio.
- El autor declara solo reescritura del grafo; los pesos son los oficiales, por lo que hereda las limitaciones de XFeat en condiciones de iluminación extremas, texturas repetitivas y cambios de apariencia.
- Riesgo de desbordamiento FP16 en el delegado si se mueven al grafo reducciones espaciales; la solución (host-side) es específica de esta reescritura.
- Licencia Apache-2.0 permite uso comercial con atribución y avisos de cambios.
- Repositorio de tamaño 0.0 GB reportado y solo 25 descargas, 0 likes: muy bajo uso comunitario y poca validación externa.
- No incluye documentación de pruebas más allá de Pixel 8a; otros dispositivos pueden no soportar todos los operadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/xfeat-litert
- Aplicación de ejemplo LiteRT: https://github.com/google-ai-edge/litert-samples
- Repositorio de peticiones de modelos on-device: https://github.com/john-rocky/on-device-requests
