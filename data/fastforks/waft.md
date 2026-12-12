# fastforks/waft

## Resumen

WAFT (Wang & Deng 2025) es un modelo de estimación de flujo óptico que prescinde del coste volumétrico (cost volume) típico de arquitecturas como RAFT o PWC-Net. Desarrollado por los autores originales en princeton-vl/WAFT, esta ficha corresponde al repositorio de portabilidad `fastforks/waft`, que distribuye la tarjeta del modelo y los enlaces a los pesos originales, verificados por SHA-256, junto con kernels optimizados para el backend `fastforks`. El modelo está pensado para estimar movimiento denso píxel a píxel entre dos fotogramas RGB consecutivos.

La arquitectura combina un codificador congelado Depth Anything V2 Small con un codificador ResNet18 que extraen características a media resolución. Durante cinco iteraciones, cada paso deforma (warp) las características del segundo fotograma según el flujo actual y un pequeño ViT-S (parche 8) refina el flujo resultante, que se reescala a resolución completa mediante upsampling convexo. Esta formulación evita el coste de memoria y cómputo del coste volumétrico y se apoya en un prior de profundidad monocular preentrenado.

El modelo se publica en tres variantes: `waft-a1` (checkpoint general recomendado para uso downstream, entrenado sobre TartanAir, FlyingChairs y FlyingThings3D), `waft-a1-kitti` y `waft-a1-sintel` (ajustes finos para los benchmarks KITTI y Sintel). Es relevante para tareas de vídeo, robótica y visión por computador donde se necesita flujo óptico denso con requisitos de memoria moderados y despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Depth Anything V2 Small congelado + ResNet18 (codificadores) + ViT-S patch 8 (refinador iterativo, 5 iteraciones) + upsampling convexo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16, fp32 (TensorRT fp16); no se documentan otras |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Código BSD-3-Clause; pesos sin licencia separada declarada (asumida BSD-3-Clause); uso comercial permitido según la tarjeta |
| Formato de pesos | `.pth` (PyTorch); exportable a ONNX y TensorRT |
| Entrada | Dos imágenes RGB consecutivas, cualquier H x W >= 112 |
| Salida | Flujo óptico por píxel (dx, dy en píxeles) |
| Backends | `portable`, `kernels` |
| Variantes | `waft-a1`, `waft-a1-kitti`, `waft-a1-sintel` |

## Arquitectura y entrenamiento

WAFT abandona el coste volumétrico presente en arquitecturas clásicas de flujo óptico. En su lugar, dos codificadores —Depth Anything V2 Small (congelado, aporta un prior de profundidad monocular) y ResNet18— generan características a media resolución. El refinamiento es iterativo: cinco pasos en los que se deforman las características del segundo fotograma con el flujo actual y un ViT-S con parches de tamaño 8 refina el flujo. Finalmente, un upsampling convexo lleva el flujo a resolución completa. Esta combinación reduce el uso de memoria frente a enfoques con coste volumétrico y aprovecha el conocimiento de profundidad de un modelo preentrenado de gran escala.

El entrenamiento sigue una secuencia curricular: pretraining en TartanAir, ajuste en FlyingChairs (Freiburg) y finalmente FlyingThings3D (parte de Freiburg SceneFlow, junto con Driving y Monkaa), tal como indica el nombre del checkpoint `tar-c-t`. El Depth Anything V2 Small interno fue entrenado por sus autores sobre imágenes sintéticas y reales pseudoetiquetadas. No se documenta en la información disponible el uso de RLHF/DPO (no aplica a esta tarea) ni el número exacto de tokens o muestras de entrenamiento.

## Capacidades

- Estimación de flujo óptico denso entre dos fotogramas RGB consecutivos, con salida por píxel (dx, dy).
- Manejo de resoluciones arbitrarias con H y W >= 112, con redimensionado o padding interno.
- Procesamiento probado hasta 1080x1920 en fp16 con 3,5 GiB de memoria pico asignada.
- Tres variantes especializadas: general (`waft-a1`), KITTI (`waft-a1-kitti`) y Sintel (`waft-a1-sintel`).
- Exportación a ONNX y TensorRT para despliegue optimizado.
- Backend `kernels` con aceleración de hasta 3,0x frente al código original y 1,4x frente al backend portable.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Estabilización de vídeo: el modelo calcula el flujo entre fotogramas consecutivos para compensar el movimiento de cámara y aplicar transformaciones de warping que reducen el temblor, aprovechando su resolución completa y bajo consumo de memoria en fp16.
- Interpolación de fotogramas: a partir del flujo directo e inverso entre dos fotogramas se pueden sintetizar fotogramas intermedios para aumentar la tasa de refresco en vídeo o animación.
- Odometría visual y robótica: el flujo denso alimenta estimadores de movimiento ego en robots y vehículos, donde la variante `waft-a1-kitti` está ajustada al dominio de conducción.
- Segmentación de objetos en movimiento: el flujo permite separar regiones con movimiento coherente del fondo estático en secuencias de vigilancia o análisis de tráfico.
- Postproducción y VFX: estimación de movimiento para rotoscopia, seguimiento de planos y composición, con exportación a TensorRT para reducir latencia en pipelines de render.
- Análisis de vídeo médico o biomecánico: seguimiento de deformaciones y movimiento de tejidos o articulaciones entre fotogramas, apoyándose en el prior de profundidad del codificador congelado.
- Detección de anomalías en vídeo: el flujo permite identificar movimientos inconsistentes en secuencias industriales o de seguridad con umbrales sobre la magnitud del error.

## Benchmarks y rendimiento

La información disponible recoge métricas de velocidad y memoria, no resultados de precisión (EPE, Fl-all) sobre KITTI o Sintel, aunque la tarjeta menciona el protocolo de evaluación. Se presentan a continuación los datos de rendimiento medidos en RTX 5060 Ti 16 GB (sm_120) a 1080x1920.

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB asignada/reservada) |
|---|---|---|---|---|---|
| `waft-a1` | 1533 | 741 | 519 | 3,0x | 1832 / 2196 |
| `waft-a1-kitti` | 1533 | 741 | 519 | 3,0x | 1832 / 2196 |

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `waft-a1` | 5,87 | 0,51 | 0,57 | 3,41 | 0,79 | 0,21 |
| `waft-a1-kitti` | 4,06 | 0,54 | 1,40 | 2,87 | 0,79 | 0,28 |
| `waft-a1-sintel` | 2,93 | 0,51 | 0,69 | 2,87 | 0,79 | 0,21 |

| Modelo | Entrada | Portable | torch.compile | TensorRT fp16 | Kernels | Compilación (s) | ONNX + engine (s) |
|---|---|---|---|---|---|---|---|
| `waft-a1` | 1080x1920 | 741 ms | 610 ms | 343 ms | 519 ms | 84,7 | 166 |
| `waft-a1-kitti` | 1080x1920 | 741 ms | 610 ms | 343 ms | 519 ms | 84,1 | 168 |
| `waft-a1-sintel` | 1080x1920 | 741 ms | 610 ms | 343 ms | 519 ms | 84,7 | 166 |

No se han publicado resultados de precisión (EPE, Fl-all) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,5 GiB pico asignada y 4,0-4,1 GiB reservada en fp16 a 1080x1920 con el backend portable; 1,8 GiB asignada con kernels; 1,6 GiB con TensorRT.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida de referencia), así como cualquier GPU con al menos 6-8 GB de VRAM para resolución completa en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para 1080x1920; resoluciones menores reducen el consumo proporcionalmente.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels optimizados de fastforks), `torch.compile`, TensorRT (fp16) y exportación ONNX.
- Latencia: 519 ms con kernels y 343 ms con TensorRT a 1080x1920; 741 ms con portable. Primera llamada entre 0,21 y 0,79 s según backend.
- Throughput: no disponible de forma explícita; puede derivarse de la latencia por par de fotogramas.
- Tiempo de compilación: 84-85 s con torch.compile y 166-168 s para construir ONNX y engine de TensorRT.

## Comparativa con modelos similares

| Modelo | Enfoque | Coste volumétrico | Memoria pico (1080x1920) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WAFT (`waft-a1`) | Depth Anything V2 Small + ResNet18 + ViT-S iterativo | No | 1,8-3,5 GiB | BSD-3-Clause (código) | Pesos vía enlaces del autor, tarjeta en HF |
| RAFT | Codificadores + coste volumétrico + GRU iterativo | Sí | no disponible | BSD-3-Clause | Ampliamente disponible |
| PWC-Net | Pirámide + coste volumétrico | Sí | no disponible | no disponible | Ampliamente disponible |
| FlowFormer | Transformer con coste volumétrico | Sí | no disponible | no disponible | Disponible en investigación |

No se dispone en la información proporcionada de métricas de precisión comparables (EPE, Fl-all) entre WAFT y estas alternativas, por lo que la comparación se limita a enfoque arquitectónico, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de visión: no procesa texto ni mantiene conversaciones; no aplica el concepto de sesgos lingüísticos ni alucinación textual.
- El repositorio es solo la tarjeta del modelo: no aloja pesos; el usuario debe descargarlos desde los enlaces del autor y verificar el SHA-256.
- La licencia de los pesos no está declarada de forma explícita por los autores; la tarjeta asume BSD-3-Clause a partir del código. Conviene verificar antes de uso comercial.
- El paquete se describe como de uso en investigación; revisar las cadenas de licencia antes de cualquier otro uso.
- Requiere GPU CUDA; no se documenta soporte CPU ni otros aceleradores.
- Resolución mínima de 112 px por dimensión; resoluciones muy altas incrementan linealmente el consumo de memoria.
- El prior de profundidad proviene de un modelo entrenado con datos sintéticos y pseudoetiquetados, lo que puede introducir sesgos en dominios visuales alejados del entrenamiento.
- No se documentan métricas de precisión pública (EPE, Fl-all) en la información disponible, lo que limita la evaluación objetiva frente a alternativas.
- Las variantes `-kitti` y `-sintel` están ajustadas a dominios específicos; su uso fuera de esos dominios puede degradar la calidad del flujo.

## Enlaces

- Tarjeta del modelo en Hugging Face: https://huggingface.co/fastforks/waft
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original WAFT: https://github.com/princeton-vl/WAFT (commit `b152ff1cad1a`)
- Evidencia de licencia (model zoo): https://github.com/princeton-vl/WAFT/blob/b152ff1cad1af8c185ee7b141997c48ff3334c87/README.md#model-zoo
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Hashes completos (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/flow/models/waft/card.toml
- Pesos `waft-a1`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1CxzBQx0iSg6AyIgt6MF0ROlF_cAeZLPC
- Pesos `waft-a1-kitti`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1hzpxBe80BmPCXjo9DvSszdCRsio5vLaB
- Pesos `waft-a1-sintel`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1pAsbH0Orb5mFo4CLCYi4dSm6FjxrOqO3
