# fastforks/gnm-head

## Resumen

GNM Head es el modelo de predicción de cabezas de GNM (Google, diciembre de 2026), empaquetado por el proyecto fastforks. A partir de una imagen RGB y una caja por persona, estima los parámetros del modelo de cabeza GNM v4.0 (253 coeficientes de identidad, 383 de expresión, y rotaciones de cuello, cabeza y ojos) y devuelve la malla resultante de 17.821 vértices en metros, con ojos, dientes y lengua incluidos.

El repositorio de Hugging Face es únicamente una model card: no aloja pesos. fastforks descarga los pesos de los autores desde los repositorios de Google y los verifica contra el hash SHA-256 registrado en la card. La tarea declarada es `keypoint-detection` (su etiqueta de pipeline), con salidas de keypoints 2D/3D, cajas, puntuaciones, traslación, focal, vértices, parámetros de forma y expresión, coordenadas de articulaciones y rotaciones locales.

Es relevante porque expone un modelo de reconstrucción facial 3D densa de Google mediante una API de Python unificada, con dos backends (portable y kernels CUDA) y tiempos de inferencia medidos en GPU de consumo (12,3 ms en portable y 8,01 ms con kernels sobre una RTX 5060 Ti a 512x512).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de predicción de cabezas; detalles de capas no publicados en la card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32 en CPU; fp16 en GPU como precisión por defecto (portable y kernels) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (código y pesos; evidencia en google/gmr-v4 y LICENSE de google/GNM) |
| Formato de pesos | tflite (gmr_head.tflite) y npz (gnm_head.npz); alojados por Google, no en este repo |
| Entrada | imagen RGB + una caja por persona; tamaño H x W >= 32, relleno a múltiplo de 32 |
| Salidas | keypoints, keypoint_scores, boxes, scores, keypoints_3d, translation, focal, vertices, shape_params, expression_params, joint_coords, local_rotations |
| Puntos clave | 729 puntos (gnm-landmarks) proyectados desde la malla |
| Malla | 17.821 vértices, en metros, con ojos, dientes y lengua |
| Coeficientes del modelo de cabeza | 253 de identidad, 383 de expresión; rotaciones de cuello, cabeza y ojos |
| Backends | portable y kernels (CUDA: flash_hacc, dpt_fused, torch_ln, cudnn_hacc, fvm_conv) |
| Tier | experimental |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, bloques, attention o diseño convolutional): solo indica que es una red de predicción de cabezas que, dada una caja facial, estima los parámetros del modelo paramétrico GNM head v4.0 y produce la malla densa de 17.821 vértices. Los parámetros predichos son 253 coeficientes de identidad, 383 de expresión y rotaciones de cuello, cabeza y ojos.

El entrenamiento no está documentado en este repositorio: la card remite a la model card de Google y señala explícitamente que los datos de entrenamiento no se publican. La implementación de referencia está en el repositorio google/GNM, fijado al commit `69a73d4e70c0` (hash completo `69a73d4e70c0daacdb2af9e71cc8e52260868781`). fastforks no reentrena ni modifica los pesos: los descarga y verifica por SHA-256, y ofrece dos backends de ejecución, uno portable (PyTorch) y otro con kernels CUDA propios.

## Capacidades

- Predicción de pose de cabeza y reconstrucción facial 3D densa a partir de una imagen RGB y una caja facial.
- Estimación de parámetros del modelo de cabeza GNM v4.0: identidad (253), expresión (383), rotaciones de cuello, cabeza y ojos.
- Generación de malla de 17.821 vértices en metros, con ojos, dientes y lengua.
- Salida de 729 puntos clave proyectados desde la malla, con puntuaciones de confianza.
- Estimación de cámara: traslación y focal; acepta intrínsecos `K` en píxeles (`[3, 3]` o `[B, 3, 3]`).
- Salidas adicionales: cajas, puntuaciones, coordenadas 3D de keypoints, coordenadas de articulaciones y rotaciones locales.
- Procesamiento de múltiples personas por imagen (una caja por persona).
- Ejecución en CPU (fp32) y GPU NVIDIA (fp16), con backend portable o kernels CUDA.
- Integración con detectores de fastforks: `gnm-landmarks-s` (una cara), `retinaface-...` o `yunet...` (varias caras).

## Casos de uso

- Animación facial en tiempo real: con 8,01 ms por inferencia en kernels a 512x512 sobre RTX 5060 Ti, el modelo puede alimentar avatares o filtros que traducen expresión y rotación de cabeza en parámetros de animación, con 383 coeficientes de expresión y rotaciones de cuello, cabeza y ojos.
- Reconstrucción 3D de cabezas para contenido digital: la malla de 17.821 vértices en metros, con ojos, dientes y lengua, permite generar geometría utilizable en motores de render o pipelines de creación de personajes a partir de una sola foto.
- Captura de movimiento de cabeza para videojuegos o telepresencia: las salidas de rotaciones locales y traslación permiten seguir la orientación de la cabeza y la posición relativa, útil en pipelines de captura con una cámara.
- Análisis de atención o mirada: las rotaciones de ojos y la focal estimada permiten aproximar la dirección de la mirada y la pose de la cabeza en estudios de comportamiento o en sistemas de interacción.
- Edición y retoque de foto con controles paramétricos: los 253 coeficientes de identidad y 383 de expresión se pueden manipular para modificar rasgos o expresiones en un espacio paramétrico, en lugar de editar píxeles.
- Re-indexado o etiquetado de datasets de caras: dada una imagen y cajas de un detector (`retinaface`, `yunet`), generar keypoints 3D, vértices y parámetros faciales para entrenar o validar otros modelos.
- Integración en pipelines de visión con requisitos de rendimiento: el backend `kernels` (con los kernels `flash_hacc`, `dpt_fused`, `torch_ln`, `cudnn_hacc`, `fvm_conv`) ofrece un speed-up de 1,5x frente al backend portable en las condiciones medidas; si no hay kernel precompilado para la GPU, lanza `BackendUnavailableError` y no hace fallback silencioso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (tipo MMLU, HumanEval, GSM8K u otros) porque no es un modelo de lenguaje. La card sí publica medidas de latencia, memoria y paridad numérica frente al código original. Se reproducen a continuación.

### Latencia y memoria (pose, camera.png, 512x512, RTX 5060 Ti 16 GB, sm_120)

| Backend | Tiempo (ms) | Memoria pico asignada / reservada (MiB) |
|---|---|---|
| Original fp32 | no disponible | no disponible |
| Original (fp16) | no disponible | no disponible |
| Portable (fp16) | 12,3 | 1009 / 1032 |
| Kernels (fp16) | 8,01 | 1040 / 1074 |
| Speed-up kernels vs portable | 1,5x | no aplica |

### Arranque y primera llamada (512x512)

| Backend | Carga (s) | Primera llamada (s) |
|---|---|---|
| Original | no disponible | no disponible |
| Portable | 1,79 | 0,11 |
| Kernels | 1,68 | 0,12 |

### Paridad con el código original

| Entorno | Métrica | Resultado |
|---|---|---|
| CPU, float32 | max \|diff\| | <= 0,002 frente al original |
| GPU, float16 (portable y kernels) | mean \|diff\| | <= 0,035 |
| GPU, float16 (portable y kernels) | p99 | <= 0,25 (error absoluto de `keypoints`) |

### Tamaño de entrada soportado

- Cualquier H x W >= 32, con relleno a múltiplo de 32.
- Probado hasta 3000x4000 en portable, fp16, RTX 5060 Ti 16 GB: 1,4 GiB de pico asignado y 1,4 GiB reservado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GiB de pico asignado para 512x512 (1009 MiB en portable, 1040 MiB en kernels) y 1,4 GiB de pico para 3000x4000 en portable fp16; reservado hasta 1074 MiB a 512x512.
- GPU recomendadas: no hay lista oficial en la card; las medidas se tomaron en una RTX 5060 Ti 16 GB (sm_120). El backend kernels requiere un kernel precompilado para la arquitectura de la GPU, descargado de fastforks/kernel-libs en el primer uso, y un driver NVIDIA reciente.
- Cabe en GPU de consumo: sí, con las cifras anteriores (consumo de memoria del orden de 1 GiB en resolución 512x512).
- CPU: soportado en float32 (con paridad max |diff| <= 0,002 frente al original).
- Opciones de despliegue: librería `fastforks` en Python (`pip install fastforks`), con `pose.load("gnm-head")`, modo `auto`, `portable` o `kernels`. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia: 12,3 ms (portable) y 8,01 ms (kernels) a 512x512; primera llamada de 0,11 s (portable) y 0,12 s (kernels); carga del modelo de 1,79 s (portable) y 1,68 s (kernels).
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

La card menciona dos modelos de cuerpo 3D que sitúan a las personas en cámara (`sam-3d-body-dinov3-h` y `gem-x-body`), pero no son comparables en tarea: son modelos de cuerpo, no de cabeza. No se proporcionan datos de rendimiento ni especificaciones de esos modelos en la información disponible.

| Modelo | Tarea | Tamaño / complejidad | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GNM Head (`gnm-head@1`) | Pose de cabeza y malla facial 3D | no disponible (malla de 17.821 vértices; 253 + 383 coeficientes) | imagen RGB + caja por persona, HxW >= 32 | Apache-2.0 | Repo de model card (sin pesos); pesos en google/gmr-v4 y google/gnm-v4 |
| `sam-3d-body-dinov3-h` | Reconstrucción 3D de cuerpo | no disponible | imagen + cajas (+ intrínsecos) | no disponible | repo de Google (enlace indirecto en la card) |
| `gem-x-body` | Reconstrucción 3D de cuerpo | no disponible | imagen + cajas (+ intrínsecos) | no disponible | repo de Google (enlace indirecto en la card) |
| Alternativas comparables de reconstrucción facial 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tarea muy específica: es un modelo de pose/reconstrucción de cabeza, no un modelo de lenguaje ni multimodal general. No genera texto, código ni respuestas.
- Requiere una caja por cara: sin caja no hay predicción. Se sugiere `pose.load('gnm-landmarks-s')(image).boxes` para una cara y `retinaface-...` o `yunet...` para varias. El recorte es cuadrado, con lado 1,2 veces el lado mayor.
- Sin `intrinsics=`, se asume un campo de visión de 60 grados sobre la diagonal de la imagen (valor por defecto de Google). La distancia estimada de la cabeza escala con esa suposición.
- Puntuaciones constantes: todas las puntuaciones valen 1; la red no predice confianza. Los keypoints son los 729 puntos de `gnm-landmarks` proyectados desde la malla.
- Un recorte facial a la vez: no hay suavizado entre fotogramas de vídeo, y el recorte contiene solo la cara, de modo que el cuello y la parte posterior de la cabeza son una estimación del modelo.
- Resolución: entrada H x W >= 32, con relleno a múltiplo de 32. El resultado sobre recortes muy pequeños puede degradarse (no cuantificado en la card).
- Licencia: Apache-2.0 para código y pesos, con uso comercial permitido; primero se registran literalmente los strings del código original («research-use package») y se recomienda revisarlos antes de cualquier otro uso. Los datos de entrenamiento no se publican.
- Tier experimental: el propio autor clasifica el modelo como `experimental`; el backend `kernels` depende de un kernel precompilado para la arquitectura de tu GPU y falla con `BackendUnavailableError` si no existe, sin fallback automático.
- Sesgos y degradación demográfica: no disponible en la información proporcionada (la card no documenta evaluación por grupos demográficos).
- Paridad numérica: en GPU fp16 el error medio absoluto de `keypoints` puede llegar a 0,035 y el p99 a 0,25 frente al código original; en CPU fp32 el error máximo es de 0,002.
- No aloja pesos: el repositorio fastforks/gnm-head es solo una model card; hay que descargar los pesos de los repositorios de Google y verificar los SHA-256 (`6ad55f8ce040...` y `89bfb586614c...`), cuyos hashes completos están en `card.toml`.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/gnm-head
- Código de fastforks: https://github.com/kleinicke/fastforks
- Librería de kernels CUDA: https://huggingface.co/fastforks/kernel-libs
- Código original de Google (GNM): https://github.com/google/GNM (commit `69a73d4e70c0daacdb2af9e71cc8e52260868781`)
- Licencia original: https://github.com/google/GNM/blob/69a73d4e70c0daacdb2af9e71cc8e52260868781/LICENSE
- Pesos GMR v4: https://huggingface.co/google/gmr-v4
- Pesos GNM v4: https://huggingface.co/google/gnm-v4
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/gnm_head/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
