# fastforks/recover

## Resumen
ReCoVEr es un modelo de estimación de flujo óptico (optical flow) desarrollado por Kiefhaber, Roth y Schaub-Meyer y presentado en ICCV 2025. A diferencia de las arquitecturas dominantes basadas en cost volume y correlación de features, ReCoVEr elimina por completo el volume de correlación en inferencia: un context encoder procesa ambos fotogramas (6 canales, stride 8), regresiona un flujo inicial y un update block de tipo SEA-RAFT lo refina en 4 iteraciones con convex upsampling.

El repositorio `fastforks/recover` es únicamente una model card: no aloja pesos, sino que documenta variantes, enlaces de descarga de los pesos originales, hashes SHA-256 y benchmarks reproducidos con el framework `fastforks`. Incluye tres encoders de contexto según el compromiso precisión/velocidad: `recover-cx` (ConvNeXt-T, el más preciso), `recover-rn` (ResNet34) y `recover-mn` (MobileNetV3-Large, el más rápido).

Su relevancia actual radica en la eficiencia: según el paper, la variante CX alcanza precisión estado del arte con 1,2x la velocidad y 1/6 de la memoria de modelos comparables, y MN procesa Full HD a 20 FPS en 500 MB. La licencia BSD-3-Clause permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de flujo óptico sin cost volume: context encoder (6 canales, stride 8) + update block tipo SEA-RAFT (4 iteraciones, convex upsampling) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de cualquier H x W >= 64, con padding a múltiplo de 8 |
| Tipos de cuantizacion | fp16 (portable), fp32; exportación a ONNX y TensorRT fp16 |
| Idiomas soportados | no aplica (modelo image-to-image; sin uso lingüístico) |
| Licencia | BSD-3-Clause (código y pesos, uso comercial permitido) |
| Formato de pesos | `.pth` (PyTorch), descargados desde releases del repositorio original |

Variantes disponibles:

| Variante | Encoder | SHA-256 (12 primeros hex) | Uso comercial |
|---|---|---|---|
| `recover-cx@1` | ConvNeXt-T | `623319aa23ad` | Sí |
| `recover-rn@1` | ResNet34 | `3c24e9c62f31` | Sí |
| `recover-mn@1` | MobileNetV3-Large | `b187dc6f4de8` | Sí |

## Arquitectura y entrenamiento
ReCoVEr prescinde del feature encoder y de la pirámide de correlación típicas de RAFT/SEA-RAFT. En su lugar, un encoder de contexto procesa la concatenación de los dos fotogramas RGB (6 canales, stride 8) y regresiona un flujo inicial; después, un update block estilo SEA-RAFT refina ese flujo durante 4 iteraciones mediante convex upsampling. La salida es un campo de flujo por píxel (dx, dy) entre el primer y el segundo fotograma.

El entrenamiento sigue un currículum en etapas: TartanAir, FlyingChairs, FlyingThings3D (parte de Freiburg SceneFlow), y finalmente una mezcla TSKH (FlyingThings3D, Sintel, KITTI 2015 y HD1K), según las configuraciones `config/recover_*/Tartan*.json` del proyecto original. No se indica en la información disponible si hubo RLHF o DPO (no aplica a este tipo de modelo). Los pesos son los publicados por los autores y la red es un port de `visinf/ReCoVEr` en el commit `503a27e38bad`.

## Capacidades
- Estimación de flujo óptico denso entre dos fotogramas RGB consecutivos; salida por píxel en píxeles.
- Tres variantes con distinto compromiso precisión/velocidad: CX (más precisa), RN (intermedio) y MN (más rápida).
- Resolución de entrada flexible: cualquier H x W >= 64, con padding a múltiplo de 8; probado hasta 1080x1920.
- Ejecución en fp16 y fp32; backends `portable` (PyTorch) y `kernels` (kernels CUDA de fastforks).
- Exportación a ONNX y TensorRT fp16 para despliegue acelerado.
- Integración opcional con `torch.compile` para reducir latencia.
- No es un modelo de generación de texto; no dispone de tool calling, agentes ni capacidades lingüísticas.

## Casos de uso
- **Seguimiento de movimiento en vídeo**: calcular el desplazamiento por píxel entre fotogramas consecutivos para tareas de tracking, estabilización o análisis de escena; la ausencia de cost volume reduce el coste a 1/6 de la memoria de modelos comparables.
- **Componente de pipelines de SLAM y odometría visual**: emitir flujo denso a 1080x1920 en 47-179 ms según variante y backend permite alimentar estimación de pose o vSLAM en tiempo real con poca VRAM.
- **Edición de vídeo asistida (retiming, interpolación)**: el campo de flujo por píxel alimenta warping para interpolación de fotogramas o efectos de movimiento; la variante `recover-mn` a 18 ms por fotograma Full HD permite procesamiento casi en tiempo real.
- **Procesamiento embarcado o periférico**: `recover-mn` en 282 MiB (allocated, backend `kernels`) permite desplegar en GPUs consumer modestas o sistemas con memoria limitada para tareas de movimiento.
- **Detección de movimiento anómalo en vigilancia**: análisis del campo de flujo para detectar cambios frente a patrones esperados en cámaras fijas; resolución 1080x1920 directa sin recortes.
- **Herramientas de robótica y drones**: estimación de desplazamiento visual como señal auxiliar en navegación; los modelos sin feature encoder y sin correlación simplifican la integración en el backend `kernels` o TensorRT.
- **Investigación de flujo óptico**: base reproducible para comparar variantes y backends, con hashes SHA-256 documentados para verificar los pesos originales.

## Benchmarks y rendimiento

### Conjuntos de datos públicos (precisión)
Protocolo: fotogramas `_10 -> _11` a tamaño completo contra ground truth `flow_occ`. EPE = media del end-point error por pareja; Fl-all = porcentaje de píxeles válidos con error > 3 px y > 5% de la magnitud GT.

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| `recover-cx` | KITTI 2015 train, EPE / Fl-all % | 1,044 / 2,86 | 1,045 / 2, (dato truncado en la fuente) | no disponible | no disponible | no disponible |

Solo se dispone de la fila parcial de `recover-cx` sobre KITTI 2015; el resto de combinaciones no aparece en la información disponible.

### Velocidad y memoria (flujo, sintético, 1080x1920)
| Modelo | Original fp16 (ms) | Portable (ms) | Kernels (ms) | Speed-up kernels vs original | Peak mem kernels (MiB, alloc/reserved) |
|---|---|---|---|---|---|
| `recover-cx` | 179 | 103 | 47,4 | 3,8x | 560 / 612 |
| `recover-mn` | 103 | 44,6 | 18,2 | 5,7x | 282 / 316 |
| `recover-rn` | 130 | 63,0 | 27,6 | 4,7x | 394 / 452 |

### torch.compile y TensorRT (1080x1920)
| Modelo | Portable | Compile | TensorRT fp16 | Kernels |
|---|---|---|---|---|
| `recover-cx` | 103 ms | 89,9 ms | 47,5 ms | 47,4 ms |
| `recover-mn` | 44,6 ms | 32,2 ms | 21,2 ms | 18,2 ms |
| `recover-rn` | 63,0 ms | 48,8 ms | 28,9 ms | 27,6 ms |

Hardware de referencia: RTX 5060 Ti 16 GB (sm_120). Memoria medida con el allocator de PyTorch.

## Requisitos de hardware
- **VRAM estimada**: `recover-cx` 733 MiB allocated / 892 MiB reserved en portable; 560/612 MiB en `kernels`. `recover-rn`: 554/592 MiB portable, 394/452 MiB kernels. `recover-mn`: 545/616 MiB portable, 282/316 MiB kernels (1080x1920).
- **GPU recomendadas**: cualquier GPU NVIDIA con soporte CUDA y sm_120 probado en RTX 5060 Ti 16 GB. El consumo de memoria (~0,3-0,9 GiB) permite ejecución en GPUs consumer de gama baja y media (RTX 3050, RTX 4060, RTX 4070, RTX 4090); en H100/A100 el rendimiento será mayor pero no se han publicado datos.
- **¿Cabe en GPU consumer?** Sí, con amplio margen en cualquier GPU consumer con al menos ~1 GiB libre.
- **Opciones de despliegue**: `fastforks` (backends `portable` y `kernels`), PyTorch con `torch.compile`, exportación ONNX y TensorRT fp16. No se menciona soporte para llama.cpp, Ollama, vLLM ni TGI (no son aplicables a un modelo de visión).
- **Latencia y throughput**: `recover-cx` 47,4 ms por pareja 1080x1920 con `kernels` (~21 FPS); `recover-mn` 18,2 ms (~55 FPS); `recover-rn` 27,6 ms (~36 FPS). El paper reporta MN a 20 FPS en Full HD dentro de 500 MB en hardware original.
- **Arranque**: carga de pesos entre 0,16 s y 0,45 s en portable/kernels; primera llamada entre 0,04 y 1,06 s según backend y variante (375x1242).

## Comparativa con modelos similares

| Aspecto | ReCoVEr (CX) | SEA-RAFT | RAFT |
|---|---|---|---|
| Uso de cost volume | No | Sí (correlación) | Sí (correlación) |
| Encoder de features | No en inferencia | Sí | Sí |
| Memoria relativa (paper) | 1x (referencia) | ~6x según el paper | no disponible |
| Velocidad relativa (paper) | 1,2x frente a comparables según el paper | no disponible | no disponible |
| Licencia | BSD-3-Clause | no disponible en esta fuente | no disponible en esta fuente |
| Disponibilidad de pesos | Release oficial de visinf/ReCoVEr, enlazados desde esta card | no disponible | no disponible |

Los datos concretos de SEA-RAFT y RAFT no aparecen en la información proporcionada; las cifras relativas provienen únicamente de la afirmación del paper de ReCoVEr.

## Limitaciones y advertencias
- Este repositorio **no contiene pesos**; solo la card, los enlaces de descarga y los hashes. La descarga se hace desde los releases de `visinf/ReCoVEr` y la integridad se verifica con SHA-256.
- El modelo es de flujo óptico puro: no genera texto, no entiende instrucciones en lenguaje natural y no tiene capacidades de visión general (clasificación, VQA, detección).
- Tier marcado como **experimental** en la propia card; el proyecto es un port de código de investigación y las licencias originales están "recorded as they are" (revisar antes de usos distintos de la investigación).
- La entrada debe cumplir H x W >= 64 y padding a múltiplo de 8; resoluciones muy pequeñas o inferiores al mínimo no son válidas.
- Las métricas de precisión publicadas en la card están truncadas (la fila de KITTI se corta) y no se dispone de resultados de benchmarks completos para las tres variantes ni para datasets como Sintel o Doing Things.
- No se han publicado datos de benchmarks exhaustivos en la información disponible sobre sesgos, robustez ante dominios fuera de distribución (cámaras no calibradas, iluminación extrema, oclusiones severas) o rendimiento en idioma/escena no cubiertos por los datasets de entrenamiento (TartanAir, Chairs, Things3D, Sintel, KITTI, HD1K).
- Los benchmarks de velocidad se han medido en una única GPU (RTX 5060 Ti 16 GB, sm_120); el rendimiento en otras arquitecturas puede diferir.
- Aunque la licencia BSD-3-Clause permite uso comercial, la card advierte explícitamente de revisar las cadenas de licencia originales antes de cualquier uso distinto de la investigación.

## Enlaces
- Hugging Face (esta card): https://huggingface.co/fastforks/recover
- Paper ICCV 2025 (referencia bibliográfica; no se aporta URL directa en la información disponible)
- Código del framework: https://github.com/kleinicke/fastforks
- Kernels de backend: https://huggingface.co/fastforks/kernel-libs
- Código original ReCoVEr: https://github.com/visinf/ReCoVEr (commit `503a27e38bad`)
- Pesos originales (release): https://github.com/visinf/ReCoVEr/releases/download/0.1/ckpt.tar.gz
- `card.toml` con hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/flow/models/recover/card.toml
- Licencia original: https://github.com/visinf/ReCoVEr/blob/503a27e38bad1080bd29da91df74c5523e11f8d8/LICENSE
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
