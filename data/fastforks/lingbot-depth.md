# fastforks/lingbot-depth

## Resumen

LingBot-Depth es un modelo de estimación de profundidad monocular orientado a la compleción de mapas de profundidad métrica (depth completion) a partir de una imagen RGB y un mapa de profundidad métrica incompleto o ruidoso (RGB-D). Lo desarrolla Robbyant y esta ficha corresponde al repositorio de terceros `fastforks/lingbot-depth`, que no aloja pesos propios: descarga los checkpoints originales de los repos de Robbyant y los verifica mediante SHA-256.

La arquitectura se basa en un DINOv2 ViT-L con atención conjunta sobre tokens de imagen y de profundidad, acompañado del cuello convolucional y las cabezas de profundidad y máscara de MoGe. El modelo predice dos salidas: un mapa de profundidad y una máscara de validez. Existe en dos variantes (`lingbot-depth` y `lingbot-depth-dc`, esta última post-entrenada para depth completion) con pesos bajo licencia Apache-2.0.

Es relevante porque cubre la tarea de depth completion métrica con un backbone ViT-L, soporta entradas de cualquier resolución (probado hasta 3000x4000) y ofrece backends optimizados (`portable` y `kernels`) con aceleraciones de hasta 1.9x frente al código original, además de rutas de despliegue con `torch.compile` y TensorRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L (DINOv2) con atención sobre tokens de imagen y profundidad, cuello convolucional y cabezas de profundidad/máscara de MoGe |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 1, parche ViT de 14, probado hasta 3000x4000) |
| Tipos de cuantizacion | no disponible (inferencia en fp16 y fp32 según el caso) |
| Idiomas soportados | no disponible (modelo de visión, no textual) |
| Licencia | Apache-2.0 (código y pesos de los repos originales) |
| Formato de pesos | `model.pt` (PyTorch); este repositorio no aloja pesos |

## Arquitectura y entrenamiento

El modelo es un transformer de visión tipo ViT-L basado en DINOv2 que atiende conjuntamente sobre tokens de la imagen RGB y tokens del mapa de profundidad de entrada. Sobre el backbone se añade el cuello convolucional y las cabezas de profundidad y máscara heredadas de MoGe, que producen el mapa de profundidad (métrica o relativa según el `kind` declarado en la tarjeta) y una máscara de validez. La entrada es una imagen RGB; la salida son tensores `depth` y `mask`.

El entrenamiento utiliza datos RGB-D reales y sintéticos a gran escala con modelado de profundidad enmascarado (masked depth modelling), según el informe técnico citado en la tarjeta. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplica habitualmente a modelos de profundidad). La variante `lingbot-depth-dc` se obtiene por post-entrenamiento sobre la base `robbyant/lingbot-depth-postrain-dc-vitl14` para la tarea de depth completion.

## Capacidades

- Estimación de profundidad monocular y compleción de profundidad métrica (depth completion) a partir de RGB + profundidad incompleta o ruidosa.
- Salida dual: mapa de profundidad y máscara de validez de píxeles.
- Soporte de distintos tipos de salida: `metric` (metros), `scale_invariant`, `affine_invariant`, `affine_invariant_log` y `affine_invariant_inverse` (relativas, sin escala absoluta).
- Entrada de resolución arbitraria (H x W >= 1) con redimensionado o padding interno (parche ViT de 14).
- Backends de inferencia `portable` y `kernels`, con rutas de optimización vía `torch.compile` y TensorRT.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Compleción de mapas de profundidad en robótica móvil: el modelo rellena huecos y reduce el ruido de sensores RGB-D (por ejemplo, LiDAR proyectado o cámaras de tiempo de vuelo) para obtener una nube de puntos densa en metros.
- Reconstrucción 3D y fotogrametría: a partir de pares RGB y profundidad dispersa, genera mapas métricos densos utilizables en pipelines de reconstrucción de escenas.
- Realidad aumentada y mixta: la profundidad métrica permite colocar objetos virtuales con oclusión coherente en escenas capturadas por una sola cámara más un sensor de profundidad de baja densidad.
- Navegación de drones y vehículos: el modelo procesa imágenes de alta resolución (probado hasta 3000x4000) para generar mapas de profundidad aptos para planificación de trayectorias.
- Automatización industrial y control de calidad: detección de distancias y volúmenes en líneas de producción combinando RGB y profundidad ruidosa de sensores económicos.
- Generación de datos sintéticos y aumento de datasets: el modelo puede completar mapas de profundidad parciales en conjuntos RGB-D para entrenar otros modelos de percepción.
- Segmentación asistida por profundidad: la máscara de validez y el mapa métrico sirven como entrada a pipelines de segmentación y detección 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (como métricas de error de profundidad) en la información disponible. Sí se proporcionan medidas de velocidad y memoria en una RTX 5060 Ti de 16 GB (sm_120) para la variante `lingbot-depth`:

| Modelo | Entrada | Tiempo original fp32 | Original (fp16) | Portable | Kernels | Aceleración kernels vs original |
|---|---|---|---|---|---|---|
| `lingbot-depth` | 994x1482 | no disponible | 297 ms | 279 ms | 159 ms | 1.9x |

| Modelo | Entrada | Portable | torch.compile | TensorRT (fp16) | Kernels |
|---|---|---|---|---|---|
| `lingbot-depth` | 994x1482 | 279 ms | 251 ms | 188 ms | 159 ms |

| Modelo | Modo | 480x640 | 1080x1920 |
|---|---|---|---|
| `lingbot-depth` | portable | 283.8 ms / 1502 / 1804 MiB | 284.2 ms / 1524 / 1766 MiB |
| `lingbot-depth` | kernels | 164.9 ms / 1231 / 1344 MiB | 165.3 ms / 1253 / 1364 MiB |

Las celdas de tamaño fijo indican tiempo (ms) / memoria pico asignada / reservada (MiB). La variante `lingbot-depth-dc` presenta cifras equivalentes (misma red y ajustes).

## Requisitos de hardware

- VRAM estimada: en fp16, alrededor de 1,5 GiB de memoria pico asignada (1,65 GiB reservada) con el backend `portable` a 994x1482; con `kernels` baja a unos 1,1 GiB asignados (1,17 GiB reservados). Probado con éxito a 3000x4000 con 1,7 GiB asignados y 2,1 GiB reservados.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; las mediciones se realizaron en una RTX 5060 Ti de 16 GB (sm_120).
- Cabe holgadamente en GPU de consumo: una RTX 3060 de 12 GB o incluso GPUs de 8 GB son suficientes para resoluciones habituales en fp16.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels`, `torch.compile` y exportación a ONNX + TensorRT (construcción del engine en torno a 65-67 s).
- Latencia y throughput: 279 ms por imagen a 994x1482 con `portable`, 159 ms con `kernels` y 188 ms con TensorRT fp16. El arranque (carga) es de 0,40-0,43 s en los backends de fastforks frente a 4,81-7,54 s en el código original; la primera llamada tarda 0,20-0,53 s frente a 1,36-1,38 s del original.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lingbot-depth` (Robbyant / fastforks) | Depth completion métrica, monocular | ViT-L (cifra exacta no disponible) | Cualquier H x W, probado hasta 3000x4000 | Apache-2.0 | Pesos en repos de Robbyant; tarjeta en fastforks |
| `metric3d-vit-large` | Profundidad métrica monocular | no disponible | Requiere intrínsecos `K` | no disponible | no disponible |
| `da3metric-large` | Profundidad métrica monocular | no disponible | Requiere intrínsecos `K` (metros = salida x focal / 300) | no disponible | no disponible |
| `unidepth-v2-vitl14` | Profundidad monocular | no disponible | Estima cámara propia | no disponible | no disponible |

Los modelos comparables citados en la tarjeta pertenecen al mismo ecosistema de estimación de profundidad de fastforks; no se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es solo una tarjeta de modelo: no contiene pesos. La inferencia depende de descargar los checkpoints originales de Robbyant y verificar su SHA-256.
- La tarjeta del autor original indica que el paquete es de uso de investigación ("research-use package"): conviene revisar las cadenas de licencia originales antes de cualquier uso comercial, pese a que la licencia declarada sea Apache-2.0.
- El modelo solo produce profundidad y máscara; no genera texto ni razonamiento, por lo que no debe usarse en tareas de lenguaje.
- Los modelos métricos que requieren intrínsecos (`metric3d-vit-large`, `da3metric-large`) asumen una focal de 300 px si no se pasa `intrinsics=`, lo que produce metros incorrectos en cámaras reales.
- Riesgo de alucinación de profundidad en regiones ocluidas o sin información en el mapa de entrada; la máscara de salida debe usarse para filtrar píxeles no fiables.
- No se han publicado métricas de precisión (error absoluto/relativo, RMSE) en la información disponible, lo que dificulta evaluar su exactitud frente a alternativas.
- El modelo está marcado como "experimental" en la tarjeta; no se garantiza estabilidad para producción sin validación propia.
- El rendimiento medido corresponde a una RTX 5060 Ti (sm_120); en otras GPU los tiempos pueden variar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/lingbot-depth
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de Robbyant: https://github.com/robbyant/lingbot-depth (commit `f3a237e`)
- Pesos variante dc: https://huggingface.co/robbyant/lingbot-depth-postrain-dc-vitl14
- Pesos variante pretrain: https://huggingface.co/robbyant/lingbot-depth-pretrain-vitl-14-v0.5
- Licencia original: https://github.com/robbyant/lingbot-depth/blob/main/LICENSE
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Tarjeta `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/lingbot_depth/card.toml
