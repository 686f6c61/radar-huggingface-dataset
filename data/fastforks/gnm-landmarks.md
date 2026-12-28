# fastforks/gnm-landmarks

## Resumen
GNM Landmarks es el conjunto de redes de predicción de puntos faciales de Google GNM (diciembre de 2026), publicadas en el repositorio `google/glr-v4`. Cada detección devuelve 729 puntos sobre cara, ojos, dientes y orejas por cada caja de persona, junto con una puntuación de confianza por punto; los puntos son vértices de la malla de cabeza GNM de Google.

El repositorio `fastforks/gnm-landmarks` no aloja pesos: es una model card que define cómo descargar los ficheros TFLite del autor, verificarlos con SHA-256 y ejecutarlos mediante la librería `fastforks` con dos backends (`portable` en PyTorch y `kernels` con núcleos CUDA propios). Se ofrecen dos variantes: una red grande basada en ViT-L/14 (`gnm-landmarks-l`) y una pequeña de 33 MB (`gnm-landmarks-s`).

Su relevancia radica en que combina estimación de landmarks faciales densa (729 puntos) con incertidumbre por punto y compatibilidad directa con modelos de cuerpo en cámara (`sam-3d-body-dinov3-h`, `gem-x-body`), lo que permite reconstrucción facial 3D sin necesidad de un paso de ajuste de malla adicional. Licencia Apache-2.0 y uso comercial permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de predicción de landmarks faciales; variante grande basada en ViT-L/14, variante pequeña de 33 MB (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen; H x W >= 32, rellenado a múltiplo de 32) |
| Tipos de cuantizacion | no disponible; se documenta ejecución en fp16 (por defecto en GPU) y fp32 (CPU) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | TFLite (ficheros originales del autor: `glr_head_large/model.tflite`, `glr_head_small/model.tflite`) |

Variantes y hashes (SHA-256 truncado a 12 dígitos hexadecimales según la model card):

| Variante | Fichero de pesos | SHA-256 | Licencia de pesos | Uso comercial |
|---|---|---|---|---|
| `gnm-landmarks-l@1` | `glr_head_large.tflite` | `78a9d416fa61` | Apache-2.0 | sí |
| `gnm-landmarks-s@1` | `glr_head_small.tflite` | `3bc19356b095` | Apache-2.0 | sí |

## Arquitectura y entrenamiento
La red grande emplea un backbone ViT-L/14; la pequeña ocupa 33 MB. No se detalla en la información disponible el número de capas, cabezas de atención, dimensión de los tokens ni si existe un decodificador específico para los 729 vértices. La salida por persona se compone de `keypoints` con forma `[P, K, 2]` en píxeles de la imagen de entrada y `keypoint_scores` con forma `[P, K]`, donde cada nombre de punto sigue el formato `vertex-<índice en la malla GNM>`. La puntuación se define como 1 / (1 + desviación estándar expresada como fracción del lado del recorte), el mismo criterio que usa el detector de Google: los valores permanecen cercanos a 1 y solo ordenan los puntos entre sí.

El recorte de entrada es un cuadrado de 1,2 veces el lado mayor de la caja. No se publican datos de entrenamiento (composición del dataset, número de tokens o imágenes, uso de RLHF/DPO), y la model card remite a la de Google. Fastforks aporta dos backends: `portable` en PyTorch y `kernels`, con núcleos CUDA propios (`flash_hacc`, `dpt_fused`, `torch_ln`, `cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `dw_conv`) que se descargan precompilados para la arquitectura de GPU en el primer uso. La paridad con el código original se verifica: en CPU fp32 la diferencia absoluta máxima es <= 0,002; en GPU fp16 la media es <= 0,035 y el p99 <= 0,25 sobre los `keypoints`.

## Capacidades
- Detección de puntos faciales densos: 729 puntos por caja de persona sobre cara, ojos, dientes y orejas, con confianza por punto.
- Integración con detección de personas: acepta una caja por persona o la salida de un detector de `fastforks`.
- Colocación en cámara: combinable con `sam-3d-body-dinov3-h` y `gem-x-body` mediante `model(image, boxes=..., intrinsics=K)`, con matriz intrínseca `[3, 3]` en píxeles o `[B, 3, 3]`; sin `intrinsics=` se asume una cámara por defecto.
- Predicción de puntos ocluidos: la oreja lejana, los ojos cerrados y los dientes detrás de los labios se predicen igualmente, con puntuación más baja.
- Gestión de resolución arbitraria: cualquier H x W >= 32, rellenado a múltiplo de 32; probado hasta 3000x4000.
- Ejecución en CPU y GPU; fp16 por defecto en GPU.
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Reconstrucción facial 3D en pipelines de captura: los 729 vértices son directamente índices de la malla GNM de cabeza, por lo que la salida alimenta un ajuste de malla sin correspondencia intermedia.
- Seguimiento de expresión y rigging facial en producción audiovisual: la puntuación por punto permite filtrar o ponderar vértices ocluidos antes de aplicar blendshapes.
- Estimación de pose de cabeza con cámara calibrada: pasando `intrinsics=K` se obtienen puntos coherentes con la escena y combinables con modelos de cuerpo en cámara para animación o análisis biomecánico.
- Análisis de mirada y apertura ocular en entornos de conducción o investigación de atención: los puntos de ojos y párpados con confianza permiten detectar cierres y orientación sin modelos adicionales.
- Procesado por lotes en CPU para archivística o control de calidad: el backend `portable` funciona en fp32 con error máximo <= 0,002 frente al original, adecuado para verificación reproducible.
- Servicio de alta resoluciones en GPU: la variante grande procesa 512x512 en 14,8 ms con `kernels` (24,0 ms en `portable`), apta para vídeo en tiempo real o series de fotos de 3000x4000 con 1,7 GiB de pico.
- Detección de caras múltiples en fotografía de grupo: combinando con `retinaface-...` o `yunet...` se pasa una caja por persona y se obtienen todos los puntos por sujeto.

## Benchmarks y rendimiento
No hay benchmarks de precisión (tipo MMLU, HumanEval o métricas de error en datasets públicos) en la información disponible. La model card sí publica tiempos y memoria en RTX 5060 Ti 16 GB (sm_120) con `camera.png` de scikit-image a 512x512:

| Modelo | Tiempo `portable` (ms) | Tiempo `kernels` (ms) | Aceleración `kernels` vs `portable` | Memoria pico `portable` (MiB, asignada/reservada) | Memoria pico `kernels` (MiB, asignada/reservada) |
|---|---|---|---|---|---|
| `gnm-landmarks-l` | 24,0 | 14,8 | 1,6x | 822 / 842 | 859 / 924 |
| `gnm-landmarks-s` | 6,69 | 2,08 | 3,2x | 102 / 120 | 95 / 122 |

Arranque y primera llamada (512x512):

| Modelo | Carga `portable` (s) | Carga `kernels` (s) | Primera llamada `portable` (s) | Primera llamada `kernels` (s) |
|---|---|---|---|---|
| `gnm-landmarks-l` | 1,57 | 1,63 | 0,10 | 0,10 |
| `gnm-landmarks-s` | 0,26 | 0,34 | 0,63 | 0,22 |

En entrada de 3000x4000 (fp16, RTX 5060 Ti 16 GB con `portable`): `gnm-landmarks-l` alcanza 1,7 GiB asignados y 2,2 GiB reservados; `gnm-landmarks-s`, 1,6 GiB asignados y 1,9 GiB reservados. La memoria pico corresponde al asignador de PyTorch. Los valores de la columna «original» aparecen como no disponibles en la model card para estas celdas.

## Requisitos de hardware
- VRAM: en 512x512, alrededor de 0,8-0,9 GiB para `gnm-landmarks-l` y 0,1 GiB para `gnm-landmarks-s` en los backends `portable` y `kernels`. En 3000x4000, 1,7-2,2 GiB para la grande y 1,6-1,9 GiB para la pequeña.
- GPU: documentado sobre RTX 5060 Ti 16 GB (sm_120); el backend `kernels` requiere un binario precompilado para la arquitectura de la GPU, descargado de `fastforks/kernel-libs`, y un driver NVIDIA reciente. Si no existe, lanza error.
- GPU de consumo: ambas variantes caben en tarjetas de consumo de 16 GB con entrada de 3000x4000, y cualquier GPU con ~1 GiB de VRAM basta a 512x512.
- Despliegue: librería `fastforks` (`pip install fastforks`) con backends `portable` y `kernels`; `mode="auto"` elige el backend preferido según las mediciones guardadas. Los pesos nativos son TFLite.
- Latencia y throughput: 14,8 ms por imagen de 512x512 con `gnm-landmarks-l` en `kernels` (24,0 ms en `portable`); 2,08 ms con `gnm-landmarks-s` en `kernels` (6,69 ms en `portable`). Carga del modelo: 1,57-1,63 s (grande) y 0,26-0,34 s (pequeña). Primera llamada: 0,10 s para la grande y 0,22-0,63 s para la pequeña.

## Comparativa con modelos similares
No se han encontrado en la información disponible cifras de precisión de alternativas de landmarks faciales; la comparativa se limita a lo que la model card documenta de sus propias variantes.

| Modelo | Tamaño | Puntos por cara | Memoria pico 512x512 | Latencia 512x512 (kernels) | Licencia |
|---|---|---|---|---|---|
| `gnm-landmarks-l` | red grande (ViT-L/14) | 729 | 859 / 924 MiB | 14,8 ms | Apache-2.0 |
| `gnm-landmarks-s` | 33 MB | 729 | 95 / 122 MiB | 2,08 ms | Apache-2.0 |
| `retinaface-...` (fastforks) | no disponible | no disponible (detector de caja) | no disponible | no disponible | no disponible |
| `yunet...` (fastforks) | no disponible | no disponible (detector de caja) | no disponible | no disponible | no disponible |

Las dos últimas filas no son alternativas de landmarks sino detectores que se usan para generar las cajas de entrada. Frente a modelos de landmarks clásicos de Google (como los de MediaPipe Face Mesh), no hay datos comparativos publicados en esta información; conviene tener presente que ambos comparten la formulación de confianza y la salida en píxeles.

## Limitaciones y advertencias
- Sin cajas, el modelo encuentra una sola cara, igual que el detector de Google; para varias personas hay que pasar una caja por sujeto. En una imagen sin cara, el modelo aun así devuelve una respuesta.
- El recorte siempre es cuadrado, de 1,2 veces el lado mayor de la caja, lo que puede recortar parte del sujeto en cajas muy rectangulares.
- Las puntuaciones se comportan como 1 / (1 + desviación estándar fraccional): permanecen cerca de 1 y solo son útiles para ordenar puntos entre sí, no como probabilidades calibradas.
- Los puntos ocluidos (oreja lejana, ojos cerrados, dientes detrás de los labios) se predicen con menor puntuación y fiabilidad reducida.
- No se publican datos de entrenamiento, por lo que no se pueden evaluar sesgos faciales ni cobertura por demografía, grupo de edad o tipo de piel.
- La información disponible no incluye métricas de alucinación ni de error sobre puntos ocultos más allá de la penalización en la puntuación.
- Licencia Apache-2.0 en código y pesos, con uso comercial permitido; la model card advierte de que las cadenas de licencia del código original se registran tal cual y remite a verificar la licencia del repositorio original antes de otros usos.
- No soporta texto ni idiomas: cualquier integración multimodal debe resolver esa parte en modelos separados.
- El uso de `kernels` exige binarios precompilados por arquitectura de GPU y un driver NVIDIA reciente; sin ellos, falla. La primera ejecución de `kernels` requiere red para descargar la librería.
- Las métricas de memoria y latencia provienen de una única GPU (RTX 5060 Ti 16 GB); el rendimiento en otros modelos de GPU puede variar.

## Enlaces
- Hugging Face, model card: https://huggingface.co/fastforks/gnm-landmarks
- Pesos originales (Google GLR v4): https://huggingface.co/google/glr-v4
- Red grande, TFLite: https://huggingface.co/google/glr-v4/resolve/e7139c988ea7c1c6f0fc481fc0a5d7198f0f217a/v4_0/tflite/glr_head_large/model.tflite
- Red pequeña, TFLite: https://huggingface.co/google/glr-v4/resolve/e7139c988ea7c1c6f0fc481fc0a5d7198f0f217a/v4_0/tflite/glr_head_small/model.tflite
- Repositorio de código `fastforks`: https://github.com/kleinicke/fastforks
- Núcleos (`kernels` backend): https://huggingface.co/fastforks/kernel-libs
- Código original de Google GNM (commit `69a73d4e70c0`): https://github.com/google/GNM
- Licencia del código original: https://github.com/google/GNM/blob/69a73d4e70c0daacdb2af9e71cc8e52260868781/LICENSE
- Definición del modelo (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/gnm_landmarks/card.toml
- Protocolo y caveats de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
