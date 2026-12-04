# fastforks/sapiens2-pose

## Resumen

Sapiens2 pose es un modelo de estimación de pose humana 2D de tipo top-down desarrollado por Meta (publicado en 2026) y redistribuido por fastforks como contenedor de referencia. Dado un recorte RGB de una persona y su caja delimitadora, predice 308 keypoints que cubren cuerpo, pies, 42 articulaciones de las manos (2 x 21) y 238 puntos faciales, incluyendo ojos, labios y dientes. La arquitectura es un Vision Transformer con RoPE, atención de consultas agrupadas (GQA) y SwiGLU, preentrenado sobre 1.000 millones de imágenes humanas y afinado con una cabeza de heatmaps basada en deconvolución.

El modelo se distribuye en dos variantes, de 0,4B y 1B parámetros, y trabaja sobre recortes de persona de 1024 x 768 píxeles, generando heatmaps de 256 x 192 que se decodifican mediante DARK-UDP. Está pensado para integrarse en pipelines de análisis de vídeo e imagen donde ya existe un detector de personas que aporta las cajas, como el propio módulo de detección de fastforks.

Su relevancia actual radica en la densidad de keypoints (308 frente a los 17 o 133 habituales en otros modelos de pose) y en la ligereza de la variante de 0,4B, que permite inferencia en tiempo casi interactivo sobre GPU de consumo. El repositorio de fastforks no aloja pesos: actúa como tarjeta de modelo y capa de verificación criptográfica de los ficheros originales de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con RoPE, grouped-query attention y SwiGLU; cabeza de heatmaps por deconvolución |
| Parametros totales | 0,4B (variante `sapiens2-pose-0.4b`) y 1B (variante `sapiens2-pose-1b`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 32, rellenada a múltiplo de 32) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); no se documentan otras |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Sapiens2 License (custom de Meta); uso comercial permitido con restricciones |
| Formato de pesos | safetensors (`sapiens2_0.4b_pose.safetensors`, `sapiens2_1b_pose.safetensors`), alojados en los repos de Meta |

## Arquitectura y entrenamiento

El modelo sigue un esquema top-down: primero se recorta cada persona a partir de una caja externa y después se procesa el recorte con un ViT que incorpora RoPE para la codificación posicional, atención de consultas agrupadas para reducir coste de memoria y SwiGLU como activación en el bloque feed-forward. La salida se genera mediante una cabeza de deconvolución que produce heatmaps de 256 x 192 sobre recortes de 1024 x 768, decodificados con el algoritmo DARK-UDP para obtener coordenadas subpíxel.

El preentrenamiento se realizó sobre Humans-1B, un corpus interno de Meta con 1.000 millones de imágenes humanas que no se ha liberado públicamente. El ajuste fino para pose utilizó anotaciones de keypoints de Shutterstock, Goliath y 3PO, también de carácter interno y no redistribuidas. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo puramente perceptivo. La innovación principal es la granularidad de la anotación (308 keypoints con detalle facial y manual) y la separación en dos escalas de parámetros para equilibrar precisión y coste.

## Capacidades

- Detección de pose humana 2D con 308 keypoints: cuerpo, pies, manos (2 x 21 articulaciones) y rostro (238 puntos con ojos, labios y dientes).
- Estimación de confianza por keypoint (`keypoint_scores`) además de las coordenadas.
- Procesamiento por lotes de múltiples personas en una misma imagen, una caja por persona.
- Entrada de resolución variable: cualquier imagen con H y W >= 32, rellenada a múltiplo de 32; probado hasta 3000 x 4000.
- Dos backends de ejecución: `portable` (PyTorch puro) y `kernels` (kernels optimizados publicados en `fastforks/kernels`).
- Compatibilidad con `torch.compile` y exportación a TensorRT vía ONNX.
- Integración con el módulo de detección de fastforks para obtener las cajas de persona.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Análisis de movimiento deportivo: el modelo extrae 308 keypoints por fotograma y permite calcular ángulos articulares, simetrías y trayectorias de manos y pies en vídeo de entrenamiento, gracias a la densidad de puntos en manos y pies.
- Captura de movimiento para animación y VFX: la variante de 1B, con mayor precisión, sirve para reconstruir esqueletos detallados y expresiones faciales a partir de metraje convencional, alimentando pipelines de rigging.
- Evaluación ergonómica en puestos de trabajo: con una cámara fija y un detector de personas, se estiman posturas y se detectan ángulos de riesgo (flexión de tronco, elevación de brazos) en tiempo casi real con la variante de 0,4B.
- Análisis de lenguaje corporal en investigación conductual: la salida incluye puntos faciales finos (labios, ojos, dientes) que permiten estudiar microexpresiones junto con la postura corporal en un único pase.
- Teleoperación y robótica: el modelo proporciona keypoints de manos con 21 articulaciones por mano, útiles para retargeting de gestos hacia manos robóticas o avatares en entornos de captura con GPU de consumo.
- Indexación y búsqueda en archivos audiovisuales: procesado por lotes de fotogramas clave para etiquetar posturas y gestos, permitiendo búsquedas del tipo "personas con los brazos en alto" sobre catálogos grandes.
- Control de calidad en fabricación o logística: verificación de posturas de operarios en líneas de montaje mediante la variante ligera, con despliegue en GPU de gama media y latencias de centenares de milisegundos.

## Benchmarks y rendimiento

Rendimiento de inferencia sobre una imagen de COCO val2017 (000000013291.jpg, 335x500) en una RTX 5060 Ti de 16 GB (sm_120):

| Modelo | Tiempo original fp32 (ms) | Original fp16 (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB, alloc/reserved) | Memoria pico kernels (MiB, alloc/reserved) |
|---|---|---|---|---|---|---|---|
| `sapiens2-pose-0.4b` | 690 | 294 | 127 | 107 | 2,8x | 1093 / 1324 | 1029 / 1160 |
| `sapiens2-pose-1b` | 1749 | 556 | 350 | 302 | 1,8x | 3228 / 3508 | 3123 / 3206 |

Tiempos de carga y primera llamada (335x500):

| Modelo | Carga portable (s) | Carga kernels (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|
| `sapiens2-pose-0.4b` | 0,36 | 0,47 | 0,47 | 0,44 |
| `sapiens2-pose-1b` | 1,31 | 1,07 | 0,56 | 0,30 |

`torch.compile` y TensorRT (335x500):

| Modelo | Portable (ms) | torch.compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Compilación en frío (s) | Build ONNX + engine (s) |
|---|---|---|---|---|---|---|
| `sapiens2-pose-0.4b` | 127 | 314 | 197 | 107 | 34,1 | 65,3 |
| `sapiens2-pose-1b` | 350 | 915 | 565 | 302 | 50,2 | 128 |

Memoria pico con 3000x4000 (portable, fp16): 2,6 GiB asignados / 4,5 reservados para 0,4B; 5,2 GiB / 7,3 GiB para 1B. La model card menciona evaluación de precisión con OKS AP sobre COCO body joints y subconjunto cada diez imágenes, pero los valores numéricos no están incluidos en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante de 0,4B cabe holgadamente en 8 GB (pico reservado de 1,3 GiB a 335x500 y 4,5 GiB a 3000x4000); la de 1B requiere al menos 8 GB y recomienda 12-16 GB para resoluciones altas (pico reservado de 3,5 GiB a 335x500 y 7,3 GiB a 3000x4000).
- GPU recomendadas: RTX 5060 Ti 16 GB es la referencia medida; cualquier GPU Ampere o superior con 8-16 GB funciona. Para lotes grandes o vídeo en tiempo real, A100 o H100 aportan margen.
- Cabe en GPU de consumo: sí, ambas variantes en tarjetas de 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 5060 Ti 16 GB).
- Opciones de despliegue: PyTorch con backend `portable`, backend `kernels` de fastforks, `torch.compile`, exportación a ONNX y TensorRT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje, no aplicables aquí).
- Latencia y throughput: 107 ms por recorte de 335x500 con kernels en la variante de 0,4B y 302 ms con la de 1B; el procesamiento es por persona, por lo que el coste escala linealmente con el número de cajas.

## Comparativa con modelos similares

| Modelo | Parametros | Keypoints | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sapiens2 pose 0,4B | 0,4B | 308 | Top-down, ViT | Sapiens2 License (comercial con restricciones) | Pesos en HF (Meta) |
| Sapiens2 pose 1B | 1B | 308 | Top-down, ViT | Sapiens2 License (comercial con restricciones) | Pesos en HF (Meta) |
| Sapiens (primera generación) | 0,3B / 0,6B / 1B | 17 o 133 (según cabeza) | Top-down, ViT | Licencia custom de Meta | Pesos en HF |
| RTMPose / RTMO | 0,02-0,1B | 17-133 | Top-down / one-stage CNN | Apache 2.0 | MMPose |
| ViTPose | 0,09-1B | 17-133 | Top-down, ViT | Apache 2.0 (según variante) | HF / GitHub |

La comparación cuantitativa de precisión (OKS AP) frente a estos modelos no está disponible en la información proporcionada. Sapiens2 destaca por el número de keypoints y por el detalle facial y manual, mientras que RTMPose y ViTPose ofrecen licencias más permisivas y menor coste computacional con menos puntos.

## Limitaciones y advertencias

- Modelo experimental: la propia tarjeta lo clasifica como tier "experimental", por lo que no debería asumirse estabilidad de API ni de resultados en producción sin validación propia.
- Dependencia de un detector externo: requiere cajas de persona correctas; errores del detector degradan directamente la estimación de pose.
- Licencia ambigua para uso comercial: la tarjeta de fastforks marca el uso comercial como "unclear (treat as no)", aunque la licencia de Meta permite uso comercial con restricciones (prohibición de vigilancia, identificación biométrica, deepfakes, inferencia de atributos sensibles y uso militar). Conviene revisar la licencia original antes de cualquier despliegue.
- Restricciones éticas explícitas: la Sapiens2 License prohíbe aplicaciones de vigilancia y reconocimiento biométrico, lo que limita varios usos habituales de la estimación de pose.
- Riesgo de sesgo: el preentrenamiento usó Humans-1B, un corpus interno no auditado públicamente; la precisión puede degradarse en cuerpos, vestimentas, oclusiones o condiciones de iluminación poco representadas.
- Alucinación de keypoints: en oclusiones severas o recortes de baja resolución el modelo puede asignar confianza alta a puntos inexistentes; es recomendable filtrar por `keypoint_scores`.
- Resolución de entrada: aunque acepta cualquier tamaño >= 32, el rendimiento óptimo está calibrado para recortes de 1024 x 768; recortes muy pequeños o muy grandes pueden requerir ajuste.
- Sin capacidades de lenguaje ni agentes: no es un modelo multimodal generativo; su salida se limita a keypoints, puntuaciones y cajas.
- Pesos no alojados en el repositorio de fastforks: la descarga se realiza desde los repos de Meta y se verifica por SHA-256, por lo que la disponibilidad depende de esos repositorios.

## Enlaces

- Repositorio de la tarjeta en Hugging Face: https://huggingface.co/fastforks/sapiens2-pose
- Pesos originales 0,4B: https://huggingface.co/facebook/sapiens2-pose-0.4b
- Pesos originales 1B: https://huggingface.co/facebook/sapiens2-pose-1b
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels de fastforks: https://huggingface.co/fastforks/kernels
- Código original de Meta: https://github.com/facebookresearch/sapiens2
- Licencia Sapiens2: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
