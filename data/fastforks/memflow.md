# fastforks/memflow

## Resumen

MemFlow es un modelo de estimación de flujo óptico (optical flow) basado en el trabajo de Dong y Fu presentado en CVPR 2024. El repositorio `fastforks/memflow` es una model card de portabilidad que no aloja pesos: distribuye los pesos originales de los autores desde sus enlaces de GitHub y los verifica mediante SHA-256. La arquitectura sigue el esquema RAFT a resolución 1/8, con redes BasicEncoder de características y contexto, una pirámide de correlación all-pairs, un encoder de movimiento y un bloque de actualización con convoluciones depthwise-separable de kernel grande (SKFlow) en lugar de GRU, más una lectura por atención de las características de movimiento de los fotogramas de memoria y un upsampling convexo 8x.

El modelo resuelve una tarea de image-to-image: recibe dos imágenes RGB consecutivas y devuelve el movimiento por píxel del primer fotograma al segundo (dx, dy en píxeles). Es relevante para pipelines de vídeo que necesitan flujo denso de alta calidad con memoria de movimiento, y el port de fastforks añade backends `portable` y `kernels` con aceleración significativa frente al código original.

El repositorio se marca como tier experimental y ofrece tres variantes de pesos (Things, KITTI y Sintel) con licencia Apache-2.0 y uso comercial permitido. El contexto de este modelo es de visión por computador, no de lenguaje: no procesa texto ni tiene ventana de contexto lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RAFT-style con BasicEncoder (features y contexto), pirámide de correlación all-pairs, motion encoder, update block con bloques depthwise-separable de kernel grande (SKFlow) y attention readout de memoria; upsampling convexo 8x |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de dos imágenes de cualquier H x W >= 128, padding a múltiplo de 8) |
| Tipos de cuantizacion | fp16 (portable y kernels); fp32 en el código original; exportación ONNX + TensorRT fp16/fp32 |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 (código y pesos de las tres variantes; uso comercial permitido) |
| Formato de pesos | `.pth` (PyTorch) descargados desde los releases del autor; no alojados en el repo |

## Arquitectura y entrenamiento

MemFlow extiende el diseño RAFT con un mecanismo de memoria de movimiento. La red opera a 1/8 de resolución: dos BasicEncoder extraen características de imagen y contexto, se construye una pirámide de correlación all-pairs, y un motion encoder junto con un update block basado en bloques depthwise-separable de kernel grande (SKFlow) sustituye al GRU clásico de RAFT. La novedad principal es una lectura por atención sobre las características de movimiento de fotogramas de memoria; cuando se procesa un par de imágenes aislado, la memoria está vacía y la atención opera sobre las características de movimiento del propio par, reproduciendo el comportamiento del primer fotograma de un vídeo en el código upstream.

El entrenamiento parte del checkpoint de SKFlow entrenado en FlyingChairs + FlyingThings3D, siguiendo el `train.sh` original. Los datos incluyen FlyingChairs (Freiburg) y Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa). No se documentan en la información disponible detalles sobre número total de tokens, composición exacta del dataset ni fases de RLHF/DPO (no aplicables a esta tarea). La innovación destacable es el uso de memoria de movimiento con attention readout y el bloque de actualización SKFlow, que sustituye la recurrencia GRU por convoluciones depthwise-separable de kernel grande.

## Capacidades

- Estimación de flujo óptico denso entre dos imágenes RGB consecutivas, con salida por píxel (dx, dy).
- Memoria de movimiento: la attention readout puede atender a características de fotogramas de memoria en secuencias de vídeo.
- Tres variantes especializadas: `memflow@1` (Things), `memflow-kitti@1` (KITTI) y `memflow-sintel@1` (Sintel).
- Entrada de tamaño arbitrario con H x W >= 128, con padding a múltiplo de 8; probado hasta 1024x2048 en fp16.
- Backends `portable` y `kernels` para inferencia acelerada.
- Exportación a ONNX y TensorRT para despliegue de forma fija.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Estabilización de vídeo: el flujo denso por píxel permite calcular transformaciones entre fotogramas consecutivos y aplicar warping para compensar movimiento de cámara; la memoria de movimiento ayuda en secuencias con oclusiones.
- Interpolación de fotogramas: con el flujo directo y el inverso entre dos fotogramas se pueden sintetizar fotogramas intermedios para aumentar la tasa de refresco en postproducción o vídeo de vigilancia.
- Seguimiento de objetos y segmentación guiada por movimiento: el flujo (dx, dy) alimenta algoritmos de tracking o de propagación de máscaras en vídeo, aprovechando la variante KITTI para escenas de conducción.
- Estimación de profundidad y odometría visual: el flujo denso entre pares de imágenes es una entrada habitual para pipelines de SLAM y estructura-por-movimiento en robótica y vehículos autónomos.
- Análisis de movimiento en vídeo médico o biomecánico: la variante Sintel, entrenada con escenas sintéticas diversas, puede medir desplazamientos finos entre fotogramas en secuencias controladas.
- Detección de movimiento anómalo en vigilancia: comparar el flujo estimado entre fotogramas con un modelo de movimiento esperado permite señalar eventos; el bajo uso de memoria del backend `kernels` (968 MiB frente a 15061 MiB del original a 1080x1920) facilita el despliegue en GPUs de consumo.
- Preprocesado para modelos generativos de vídeo: el flujo óptico sirve como condición de movimiento para difusión de vídeo o para control de consistencia temporal.

## Benchmarks y rendimiento

Resultados de precisión reportados en la model card (paper, vídeo con memoria, val_decoder_depth 15):

| Dataset | Métrica | Resultado |
|---|---|---|
| Sintel test (clean) | EPE | 1.05 |
| Sintel test (final) | EPE | 1.91 |
| KITTI 2015 test | Fl-all | 4.10 % |

Rendimiento medido en RTX 5060 Ti 16 GB (sm_120), entrada sintética 1080x1920:

| Variante | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico kernels (MiB, alloc/reserved) |
|---|---|---|---|---|---|
| `memflow` | 3116 | 965 | 865 | 3.6x | 968 / 1022 |
| `memflow-kitti` | 3247 | 964 | 865 | 3.8x | 968 / 1022 |
| `memflow-sintel` | 3214 | 964 | 865 | 3.7x | 968 / 1022 |

Memoria pico del código original a 1080x1920: 15061 MiB (allocated) / 15594 MiB (reserved). El backend `portable` reduce a unos 6001 MiB. En TensorRT a 384x1248, `memflow` alcanza 178 ms con motor fp32 y `memflow-kitti` 135 ms; a 1080x1920 el build de TensorRT 11 falla por requerir unos 20 GB de memoria. `torch.compile` no mejora el tiempo portable (1642 ms frente a 965 ms) y aumenta la memoria pico a 6813 MiB.

## Requisitos de hardware

- VRAM estimada: unos 968 MiB (allocated) / 1022 MiB (reserved) con backend `kernels` a 1080x1920; unos 6001 MiB con `portable`; 15061 MiB con el código original.
- Probado hasta 1024x2048 en fp16 con 8.2 GiB de pico asignado y 9.2 GiB reservado (RTX 5060 Ti 16 GB).
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks), RTX 4090, A100, H100. Cabe en GPUs de consumo con al menos 2 GB de VRAM usando `kernels`.
- Opciones de despliegue: PyTorch con backends `portable` o `kernels` de fastforks, exportación ONNX + TensorRT para formas fijas, y el código original de DQiaole/MemFlow.
- Latencia: 865 ms a 1080x1920 con `kernels`; 178 ms a 384x1248 con TensorRT fp32 (`memflow`); 135 ms con TensorRT (`memflow-kitti`).
- Arranque: carga de pesos entre 0.06 y 1.18 s según backend; primera llamada entre 0.88 y 3.82 s.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto/entrada | Precisión destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemFlow (este repo) | RAFT + memoria de movimiento + SKFlow | Dos imágenes, H x W >= 128 | Sintel EPE 1.05 (clean) / 1.91 (final); KITTI Fl-all 4.10 % | Apache-2.0 | Pesos en releases de GitHub del autor; port en fastforks |
| RAFT | RAFT con GRU | Dos imágenes | no disponible en la información proporcionada | BSD-3 (código original) | Ampliamente disponible |
| SKFlow | RAFT con bloques SK | Dos imágenes | no disponible en la información proporcionada | no disponible | Código en GitHub |
| FlowFormer | Transformer para flujo óptico | Dos imágenes | no disponible en la información proporcionada | no disponible | Pesos publicados |

No se dispone de datos comparativos de benchmarks de los modelos alternativos en la información proporcionada; la comparación se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio es solo una model card: no contiene pesos. La descarga depende de los enlaces de GitHub del autor y de la verificación SHA-256.
- Tier experimental: no se garantiza estabilidad de API ni de resultados en producción.
- Entrada mínima de 128 píxeles por dimensión y padding obligatorio a múltiplo de 8; los tamaños no múltiplos pueden degradar el flujo en los bordes.
- El build de TensorRT a 1080x1920 falla por requerir unos 20 GB de memoria; es necesario usar formas fijas menores o el backend `kernels`.
- `torch.compile` empeora el tiempo (1642 ms frente a 965 ms) y aumenta la memoria pico.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de flujo erróneo en regiones ocluidas, texturas repetitivas o movimiento muy rápido fuera del rango entrenado.
- Sesgos de dominio: los pesos están entrenados en FlyingChairs y SceneFlow (sintético); el rendimiento en dominios reales distintos (médico, satélite, microscopía) puede degradarse sin fine-tuning.
- La model card advierte que las cadenas de licencia del código original se registran tal cual y deben revisarse antes de cualquier uso; el paquete se describe como de uso de investigación.
- No procesa lenguaje, por lo que no admite prompts, tool calling ni agentes.
- El uso comercial está permitido por Apache-2.0 en las tres variantes, pero conviene verificar la licencia del código original de DQiaole/MemFlow antes de redistribuir.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/memflow
- Repositorio del port: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original: https://github.com/DQiaole/MemFlow (commit `5486fb88a55b`)
- Licencia del código original: https://github.com/DQiaole/MemFlow/blob/5486fb88a55b04c2e2b292b3abaa7641d9988831/LICENSE
- Pesos `MemFlowNet_things.pth`: https://github.com/DQiaole/MemFlow/releases/download/v1.0.0/MemFlowNet_things.pth
- Pesos `MemFlowNet_kitti.pth`: https://github.com/DQiaole/MemFlow/releases/download/v1.0.0/MemFlowNet_kitti.pth
- Pesos `MemFlowNet_sintel.pth`: https://github.com/DQiaole/MemFlow/releases/download/v1.0.0/MemFlowNet_sintel.pth
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/flow/models/memflow/card.toml
- Paper: Dong & Fu, "MemFlow: Optical Flow Estimation and Prediction with Memory", CVPR 2024 (no se proporciona URL directa en la información disponible).
