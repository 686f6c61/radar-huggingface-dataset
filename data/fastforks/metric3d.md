# fastforks/metric3d

## Resumen

Metric3D v2 es un modelo de estimación de profundidad monocular y normales de superficie que, a partir de una única imagen RGB, predice un mapa de profundidad métrica (en metros) o inversa. Lo desarrollan Hu et al. (2024) y el repositorio Hugging Face analizado (`fastforks/metric3d`) es una tarjeta de modelo de la librería `fastforks` que no aloja pesos: descarga los pesos originales de `JUGGHM/Metric3D` y los verifica con SHA-256.

La arquitectura combina un codificador ViT-L de DINOv2-reg con un decodificador iterativo de profundidad y normales de estilo RAFT, operando en un espacio de cámara canónico con focal de 1000 píxeles que luego se reescala según la longitud focal real proporcionada. Está entrenado con 16 millones de imágenes procedentes de 18 conjuntos de datos públicos de profundidad métrica (interior, exterior y conducción).

Es relevante porque ofrece profundidad métrica calibrada con intrínsecos de cámara, algo poco común en modelos monocular-depth, y porque la integración `fastforks` incluye backends optimizados (`portable` y `kernels`) con aceleraciones de hasta 1,9x y soporte de TensorRT, con requisitos de VRAM moderados (unos 1,1-2,4 GiB en FP16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L (DINOv2-reg) como codificador + decodificador iterativo estilo RAFT para profundidad y normales |
| Parametros totales | no disponible (variante `metric3d-vit-large`, codificador ViT-L) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 8, probado hasta 3000x4000) |
| Tipos de cuantizacion | no disponible (benchmarks en fp16 y fp32; soporte TensorRT fp16) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Código: BSD-2-Clause; pesos: LicenseRef-none (sin licencia de pesos declarada; uso comercial no permitido según la tabla de variantes) |
| Formato de pesos | `.pth` (PyTorch), alojados en `JUGGHM/Metric3D`; esta tarjeta no contiene pesos |

## Arquitectura y entrenamiento

Metric3D v2 emplea un codificador ViT-L preentrenado con DINOv2-reg y un decodificador iterativo de refinamiento estilo RAFT que produce simultáneamente profundidad e inversa de profundidad, además de normales de superficie y un mapa de confianza. El modelo trabaja en un espacio de cámara canónico con focal fija de 1000 píxeles; para obtener metros reales con una cámara concreta se debe pasar la matriz de intrínsecos `K` (3x3, en píxeles de la imagen) mediante `model(image, intrinsics=K)`, que reescala la predicción según la focal real.

Según el artículo de Metric3D v2 (arXiv 2404.15506), el entrenamiento utiliza 16 millones de imágenes procedentes de 18 conjuntos de datos públicos de profundidad métrica que cubren escenas de interior, exterior y conducción. La tarjeta no detalla si hubo fases de RLHF/DPO (no aplica a un modelo de visión) ni la composición exacta por dataset. La salida `result.kind` indica si el mapa es métrico (metros) o relativo (`scale_invariant`, `affine_invariant`, `affine_invariant_log`, `affine_invariant_inverse`).

## Capacidades

- Estimación de profundidad monocular métrica a partir de una imagen RGB, con reescalado por focal mediante intrínsecos.
- Predicción de normales de superficie (vectores unitarios en marco de cámara: x derecha, y abajo, z adelante).
- Salida de mapa de confianza junto a profundidad y normales.
- Entrada de tamaño arbitrario H x W >= 8, redimensionada o rellenada internamente; probado hasta 3000x4000.
- Backends `portable` y `kernels`, con soporte de `torch.compile` y exportación a ONNX/TensorRT.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión para depth-estimation.

## Casos de uso

- Reconstrucción 3D y fotogrametría monocular: obtener mapas de profundidad métrica de una sola imagen para generar nubes de puntos o mallas, usando los intrínsecos de la cámara para escala correcta.
- Robótica y navegación: estimar distancias a obstáculos en metros a partir de la cámara RGB de un robot, con latencias de ~87-165 ms por imagen en una RTX 5060 Ti y picos de memoria de ~1,1-1,2 GiB.
- Realidad aumentada: insertar objetos virtuales con oclusión coherente usando el mapa de profundidad y las normales de superficie del modelo.
- Automoción y conducción autónoma (percepción auxiliar): estimar profundidad métrica de escenas de carretera, dado que el entrenamiento incluye datasets de conducción.
- Procesamiento de imágenes de alta resolución: el modelo admite entradas de hasta 12 MP (3000x4000) con ~2,4 GiB de memoria asignada en modo `portable`, útil para inspección industrial o cartografía.
- Generación de mapas de normales para pipelines de renderizado o retopología: usar `result.normals` en formato `[B, H, W, 3]` como entrada a shaders o herramientas de modelado.
- Despliegue optimizado en producción: con el backend `kernels` (~87 ms a 994x1482) o TensorRT fp16 (~91 ms) se puede integrar en servicios de inferencia con latencia contenida; el arranque baja de ~10 s (original) a ~0,7 s en `portable`/`kernels`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (absRel, RMSE, delta) completos en la información disponible; la sección "Accuracy" de la tarjeta aparece truncada. Sí se dispone de métricas de velocidad y memoria en una RTX 5060 Ti 16 GB (sm_120):

| Entrada | Modo | Tiempo (ms) | Memoria pico asignada / reservada (MiB) |
|---|---|---|---|
| 994x1482 (sintético) | portable (fp16) | 165 | 1135 / 1190 |
| 994x1482 (sintético) | kernels | 87,1 | 1107 / 1162 |
| 994x1482 (sintético) | torch.compile | 149 | 1126 / 1148 |
| 994x1482 (sintético) | TensorRT fp16 | 91,4 | 1867 / 1952 (motor + torch) |
| 994x1482 (Middlebury 2014 half) | original fp32 | 629 | 3275 / 3350 |
| 994x1482 (Middlebury 2014 half) | original fp16 | 438 | no disponible |
| 480x640 | portable | 207,0 | 2219 / 2422 |
| 480x640 | kernels | 158,4 | 1471 / 1796 |
| 12 MP (3000x4000) | portable | 211,9 | 2401 / 2926 |
| 12 MP (3000x4000) | kernels | 162,9 | 1616 / 2022 |

Tiempos de carga: 9,96 s (original) frente a 0,73 s (`portable`) y 0,71 s (`kernels`) a 518x770. Primera llamada: 0,88 s (original), 0,39 s (`portable`) y 0,26 s (`kernels`). Preparación de TensorRT: ONNX + construcción del motor en 96,6 s. Aceleración del backend `kernels` frente a `portable`: 1,9x.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1-1,2 GiB de pico en fp16 con `kernels` a 994x1482; ~2,2-2,4 GiB en `portable`; hasta ~2,9 GiB reservados con entrada de 12 MP; ~3,3 GiB en la implementación original en fp32.
- GPU recomendadas: RTX 5060 Ti 16 GB es el hardware de referencia de los benchmarks; cualquier GPU con >= 4 GiB de VRAM debería ejecutar la inferencia en fp16. No hay datos publicados para A100/H100.
- Cabe en GPU de consumo: sí, incluso en tarjetas de gama media con 4-8 GiB; las cifras medidas provienen de una RTX 5060 Ti 16 GB.
- Opciones de despliegue: librería `fastforks` con backends `portable` y `kernels`; `torch.compile`; exportación ONNX y TensorRT (fp16); el código original de Metric3D (PyTorch/CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: 87,1 ms por imagen a 994x1482 con `kernels` (≈11,5 img/s); ~207 ms con `portable` en resoluciones fijas de 480x640 a 1080x1920 (≈4,8 img/s). No hay吞吐 publicado para GPUs de centro de datos.

## Comparativa con modelos similares

La tarjeta menciona otros modelos de la misma librería `fastforks` para depth-estimation, pero no publica sus parámetros ni rendimiento:

| Modelo | Tipo de salida | Escala | Intrínsecos | Licencia / uso comercial | Disponibilidad |
|---|---|---|---|---|---|
| `metric3d-vit-large` | Profundidad + normales + confianza | Métrica (metros) | Requeridos | Sin licencia de pesos; comercial no | `fastforks` + pesos en `JUGGHM/Metric3D` |
| `da3metric-large` | Profundidad métrica | Métrica (metros = salida x focal / 300) | Requeridos | no disponible | `fastforks` |
| `unidepth-v2-vitl14` | Profundidad | Relativa (autocalibra cámara) | Opcionales (reemplaza fx) | no disponible | `fastforks` |
| `zoedepth-nk` | Profundidad | Relativa | No usa | no disponible | `fastforks` |
| `da3mono-large` | Profundidad | Relativa | No usa | no disponible | `fastforks` |

No hay datos de precisión comparativa publicados en la información disponible para establecer diferencias de rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- Riesgo de alucinación estructural: en regiones con poca textura, oclusiones o superficies reflectantes, los mapas de profundidad y normales pueden presentar artefactos; la tarjeta expone un mapa de confianza para mitigarlo.
- La predicción métrica en metros exige pasar `intrinsics=K`; sin intrínsecos se asume una focal de 300 px (en el caso de `da3metric-large`, según la tarjeta), lo que da metros incorrectos para cámaras reales.
- Licencia ambigua y restrictiva: los pesos no tienen licencia declarada ("LicenseRef-none") y el README original pide contactar con los autores para uso comercial; la tabla de variantes marca "commercial use: no". El código original es BSD-2-Clause, pero eso no cubre los pesos.
- Entrada truncada en el README: la sección de precisión ("Accuracy - On public datasets") aparece cortada, por lo que no se pueden verificar métricas cuantitativas de calidad.
- Requisito de CUDA/PyTorch: los backends optimizados dependen de kernels CUDA; no se documenta ejecución en CPU.
- Las cifras de rendimiento proceden de una única GPU (RTX 5060 Ti 16 GB, sm_120) y un protocolo de benchmark concreto; trasladarlas a otro hardware debe hacerse con cautela.
- Sesgos: no disponibles (modelo de visión entrenado con datasets públicos de profundidad; la tarjeta no documenta sesgos específicos).

## Enlaces

- Hugging Face (tarjeta `fastforks`): https://huggingface.co/fastforks/metric3d
- Pesos originales: https://huggingface.co/JUGGHM/Metric3D
- Repositorio `fastforks`: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original Metric3D (commit `eb5b6fa`): https://github.com/YvanYin/Metric3D
- Licencia y contacto (README original): https://github.com/YvanYin/Metric3D/blob/eb5b6fac0dc155e4e52f576e304fbf11655ff339/README.md#license-and-contact
- Benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/metric3d/card.toml
- Artículo Metric3D v2: arXiv 2404.15506
