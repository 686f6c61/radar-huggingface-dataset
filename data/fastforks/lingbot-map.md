# fastforks/lingbot-map

## Resumen

LingBot-Map es un modelo de reconstrucción 3D en streaming desarrollado por Robbyant (2026). Dado un conjunto de imágenes de una misma escena, el modelo estima mapas de profundidad, confianza, intrínsecos de cámara y la transformación cámara-mundo de cada vista. A diferencia de los enfoques de reconstrucción multi-vista por lotes, LingBot-Map procesa las vistas de forma causal con una caché KV, lo que permite ir incorporando imágenes nuevas sin reprocesar todo el conjunto.

Arquitectura de tipo VGGT: un agregador con patch embedding basado en DINOv2 ViT-L, 24 bloques de atención de fotograma y atención global, y RoPE 3D. Sobre esa columna vertebral se montan una cabeza de cámara y una cabeza de profundidad DPT que producen las salidas por vista. El repositorio `fastforks/lingbot-map` no aloja pesos: es una model card de distribución que descarga los pesos originales de Robbyant y los verifica por SHA-256.

Es relevante para pipelines de fotogrametría y visión 3D que necesitan reconstrucción incremental con latencia controlada en GPU de consumo. La licencia declarada es Apache-2.0, aunque el código original arrastra además una cláusula `LicenseRef-VGGT` que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VGGT-style: DINOv2 ViT-L patch embed, 24 bloques de atencion de fotograma y global, RoPE 3D, cabeza de camara y cabeza de profundidad DPT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante sobre vistas; 24 bloques de atencion de fotograma) |
| Tipos de cuantizacion | fp32 y fp16 (los backends `portable` y `kernels` corren en fp16 por defecto); no se documentan GGUF ni int8 |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 en pesos; codigo Apache-2.0 AND LicenseRef-VGGT |
| Formato de pesos | `.pt` (PyTorch); variante `lingbot-map@1` |
| Tarea | multiview / multi-view-stereo / image-to-3d |
| Salidas | `depth`, `confidence`, `intrinsics`, `cam_to_world` |
| Backends | `portable`, `kernels` |
| Tamano de entrada | cualquier H x W >= 1, redimensionado o con padding interno; probado hasta 3000x4000 |
| SHA-256 (prefijo) | `ee665103348e` |

## Arquitectura y entrenamiento

El modelo sigue el esquema VGGT: cada vista se tokeniza con un patch embedding derivado de DINOv2 ViT-L y se procesa con 24 bloques que combinan atención intra-fotograma y atención global entre vistas, usando RoPE 3D para codificar la geometría. La inferencia es causal sobre las vistas, con una caché KV que mantiene los fotogramas de escala y una ventana deslizante, de modo que la reconstrucción se actualiza a medida que llegan imágenes nuevas.

Según la model card, el entrenamiento partió de un checkpoint bidireccional de etapa 1 (estilo VGGT) y continuó con entrenamiento en streaming. Los conjuntos de datos no se listan. No se documentan detalles de RLHF, DPO ni del volumen de tokens de entrenamiento. La innovación destacable es el procesamiento causal con caché KV, que evita el coste cuadrático de reprocesar todas las vistas en cada actualización.

## Capacidades

- Reconstrucción de profundidad multi-vista con mapas de confianza por píxel.
- Estimación de intrínsecos de cámara y de la transformación cámara-mundo (`cam_to_world`) cuando el modelo las predice.
- Funcionamiento en modo calibrado (MVS con poses y calibración) y en modo no posado.
- Procesamiento causal en streaming de secuencias de vistas con caché KV.
- Salida de nubes de puntos 3D a partir de profundidad y cámaras.
- Entrada de resolución arbitraria (H x W >= 1), con redimensionado o padding interno.
- No soporta tool calling, agentes, texto ni capacidades lingüísticas: es un modelo puramente visual-geométrico.

## Casos de uso

- Fotogrametría incremental: capturar imágenes de un objeto o escena en el móvil y reconstruir la geometría a medida que se añaden vistas, gracias al procesamiento causal con caché KV.
- Digitalización de patrimonio: escanear piezas arqueológicas o arquitectónicas con varias cámaras calibradas y obtener profundidad y poses para mallado posterior.
- Robótica de manipulación: usar los mapas de profundidad y la pose de cámara para estimar la geometría del entorno en tiempo de ejecución con latencia de centenas de milisegundos en GPU de consumo.
- Inspección industrial: reconstruir superficies de piezas con multi-view stereo calibrado (rango de trabajo típico de 425-935 mm en los experimentos DTU) para detectar deformaciones.
- Realidad aumentada: estimar intrínsecos y pose de cámara de un conjunto de fotos para anclar contenido 3D sobre la escena.
- Generación de activos 3D: alimentar pipelines image-to-3D con profundidad multi-vista y nubes de puntos como entrada intermedia.
- Preprocesado para NeRF o Gaussian Splatting: obtener poses e intrínsecos iniciales de forma automática antes del entrenamiento de la representación volumétrica.

## Benchmarks y rendimiento

Precisión en DTU (recortes 640x512, vista 24 más las 7 vistas más co-visibles, AbsRel / delta1 en %):

| Variante | Configuracion | AbsRel | delta1 (%) |
|---|---|---|---|
| `lingbot-map` | original fp32 | 0.0304 | 97.30 |
| `lingbot-map` | portable fp16 | 0.0305 | 97.28 |
| `lingbot-map` | portable fp32 | 0.0304 | 97.30 |
| `lingbot-map` | kernels | 0.0304 | 97.33 |
| `lingbot-map` | portable + torch.compile | 0.0293 | 97.81 |

Latencia y memoria en entrada 480x640 (RTX 5060 Ti 16 GB, sm_120):

| Configuracion | Tiempo (ms) | Memoria pico asignada / reservada (MiB) |
|---|---|---|
| original fp32 | 993 | 7141 / 7672 |
| portable fp16 | 733 | 3910 / 5734 |
| kernels | 520 | 3919 / 5932 |
| torch.compile | 657 | 3339 / 3468 |
| TensorRT fp16 | 489 | 6280 / 6338 |

Arranque y primera llamada (480x640): carga de 131,28 s en el original frente a 6,58 s en portable y 5,69 s en kernels; primera llamada de 4,64 s, 1,08 s y 0,84 s respectivamente. Preparación de torch.compile: 71,0 s en frío; construcción de ONNX y engine de TensorRT: 181 s. Paridad con el código original: en CPU fp32, diferencia máxima absoluta <= 0,002; en GPU fp16, error medio <= 0,02 y p99 <= 0,25 sobre `depth`.

## Requisitos de hardware

- VRAM estimada: unos 3,9 GiB asignados (5,7 GiB reservados) en fp16 a 480x640; hasta 5,5 GiB asignados (6,8 reservados) a 3000x4000 en fp16.
- GPU probada: NVIDIA RTX 5060 Ti 16 GB (sm_120). Cabe en GPU de consumo con 8 GB o más para resoluciones moderadas.
- GPU recomendadas: RTX 4090, RTX 5090, A100 o H100 para lotes grandes o resoluciones altas; RTX 5060 Ti o similar para desarrollo.
- Despliegue: backend `portable` (PyTorch puro), backend `kernels` (kernels CUDA propios), torch.compile y TensorRT fp16.
- Latencia: 520 ms con kernels y 489 ms con TensorRT a 480x640; 733 ms en portable fp16.
- Memoria en TensorRT: 6280 MiB (engine más torch), superior a portable por el coste del engine.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / vistas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingBot-Map | VGGT streaming | no disponible | causal con cache KV, ventana deslizante | Apache-2.0 (+ LicenseRef-VGGT en codigo) | Hugging Face (pesos en robbyant/lingbot-map) |
| VGGT (referencia de arquitectura) | VGGT bidireccional | no disponible | todas las vistas a la vez | no disponible | no disponible |
| PatchMatchNet | MVS clasico | no disponible | par estereo calibrado | no disponible | no disponible |
| MVSAnywhere | MVS aprendido | no disponible | multi-vista | no disponible | no disponible |

La model card cita PatchMatchNet y MVSAnywhere como referencias en el protocolo DTU, pero no ofrece una comparativa numérica directa frente a LingBot-Map. No se dispone de datos de parametros ni de contexto de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio `fastforks/lingbot-map` no contiene pesos: solo distribuye la model card y verifica los ficheros del autor. La disponibilidad depende de `robbyant/lingbot-map`.
- La licencia del código original combina Apache-2.0 con `LicenseRef-VGGT`; hay que revisar esa cláusula antes de un uso comercial, aunque los pesos se declaren Apache-2.0.
- La model card se describe como paquete de uso investigador; conviene validar el uso en producción.
- No se documentan los datos de entrenamiento, por lo que no se puede evaluar el sesgo de dominio (escenas, iluminación, materiales).
- Riesgo de alucinación geométrica: en regiones con poca textura o co-visibilidad limitada, la profundidad y las poses pueden ser inconsistentes; el mapa de confianza debe filtrarse.
- El rendimiento medido se limita a una RTX 5060 Ti; en otras GPU los tiempos y la memoria pueden variar.
- El modo no posado depende de que el modelo prediga las cámaras; en escenas con movimiento o calibración deficiente la calidad cae.
- No soporta texto, tool calling ni agentes; no es adecuado para tareas lingüísticas.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/lingbot-map
- Pesos del autor: https://huggingface.co/robbyant/lingbot-map
- Repositorio de código original: https://github.com/Robbyant/lingbot-map (commit `b9dd1b1`)
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Fichero de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/lingbot_map/card.toml
- Protocolo de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia original: https://github.com/Robbyant/lingbot-map/blob/b9dd1b1/LICENSE.txt
