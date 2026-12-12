# fastforks/sea-raft

## Resumen

SEA-RAFT es un modelo de estimación de flujo óptico (optical flow) desarrollado originalmente por Wang, Lipson y Deng (2024) en Princeton-VL, y empaquetado en este repositorio por fastforks como adaptación para su librería de inferencia. Resuelve el problema de estimar el movimiento por píxel entre dos fotogramas RGB consecutivos, devolviendo un campo de flujo (dx, dy) por píxel. Es relevante porque combina la precisión de RAFT con un bloque de actualización ConvNeXt y un flujo inicial regresado directamente de las características de contexto, lo que permite converger con solo 4 iteraciones en lugar de las decenas que requieren los RAFT clásicos.

La arquitectura emplea codificadores ResNet, una pirámide de correlación a resolución 1/8 y upsampling convexo. Los checkpoints publicados se entrenan sobre TartanAir (pretraining) y posteriormente sobre la mezcla TSKH (FlyingThings3D, Sintel, KITTI 2015 y HD1K), con variantes específicas para KITTI y para vídeo 1080p (spring). El modelo está pensado para investigación y aplicaciones de visión por computador, no para generación de lenguaje ni tareas multimodales.

Este repositorio en concreto no aloja pesos: es una model card que referencia los pesos originales del autor en Hugging Face (MemorySlices) y verifica su integridad mediante SHA-256. La librería fastforks descarga esos pesos y ofrece dos backends de ejecución (`portable` y `kernels`), con aceleraciones significativas sobre la implementación original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RAFT con codificadores ResNet, flujo inicial regresado de features de contexto, bloque de actualización ConvNeXt, pirámide de correlación a 1/8 y upsampling convexo |
| Parámetros totales | no disponible (variantes M y S; no se especifica el recuento exacto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de dos imágenes RGB de cualquier H×W ≥ 128, múltiplo de 8) |
| Tipos de cuantización | fp16 (probado); fp32 en la implementación original; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause (código y pesos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SEA-RAFT es una evolución de RAFT que sustituye el bloque de actualización recurrente por uno basado en ConvNeXt y añade una regresión directa del flujo inicial a partir de las características de contexto. Con solo 4 iteraciones de refinamiento alcanza resultados competitivos, frente a las muchas iteraciones que necesita RAFT original. La pirámide de correlación opera a resolución 1/8 y el upsampling final es convexo, lo que reduce coste computacional y memoria.

El entrenamiento sigue un pipeline en dos fases: pretraining en TartanAir y ajuste sobre la mezcla TSKH (FlyingThings3D, Sintel, KITTI 2015 y HD1K). Las variantes `-kitti` están especializadas en escenas de conducción y las `-spring` en vídeo 1080p, que se procesa a media resolución (mitad bilineal, flujo reescalado y duplicado). No se documenta uso de RLHF ni DPO, al no tratarse de un modelo generativo de lenguaje. La innovación principal es la reducción del número de iteraciones necesarias manteniendo la precisión del estado del arte en benchmarks de flujo óptico.

## Capacidades

- Estimación de flujo óptico denso entre dos fotogramas RGB consecutivos, con salida por píxel (dx, dy).
- Variantes especializadas: general (TSKH), KITTI (conducción) y spring (vídeo 1080p a media resolución).
- Dos backends de inferencia: `portable` y `kernels` (kernels CUDA optimizados).
- Ejecución en fp16 con verificación de integridad de pesos por SHA-256.
- Entrada de tamaño flexible: cualquier H×W ≥ 128 (≥ 256 en variantes spring), múltiplo de 8.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Estimación de movimiento en vídeo: el modelo calcula el flujo denso entre fotogramas consecutivos, adecuado para estabilización, interpolación de frames y análisis de movimiento en pipelines de postproducción.
- Conducción autónoma y ADAS: las variantes `-kitti` están entrenadas sobre KITTI 2015 y ofrecen flujo preciso en escenas de carretera para detección de obstáculos en movimiento y odometría visual.
- Vídeo 1080p: las variantes `-spring` procesan footage a media resolución con reescalado de flujo, lo que las hace adecuadas para análisis de movimiento en contenido Full HD con memoria contenida (4,1 GiB en 1988×2880).
- Investigación en visión por computador: referencia reproducible con pesos verificados por SHA-256 y comparación directa con RAFT original para experimentos de flujo óptico.
- Segmentación y tracking por movimiento: el campo de flujo alimenta etapas posteriores de agrupación de píxeles o seguimiento de objetos en pipelines de vídeo.
- Despliegue en GPU de consumo: con 8,3 GiB de pico en 1024×2048 en fp16, cabe en tarjetas de 12-16 GB como la RTX 5060 Ti 16 GB citada por el autor.
- Prototipado rápido con backend `kernels`: la aceleración de 5,0× frente a la implementación original permite iterar sobre vídeo a 1080×1920 en ~73 ms por par de fotogramas.

## Benchmarks y rendimiento

Datos de precisión publicados en la model card (paper, zero-shot tras FlyingChairs + FlyingThings, pesos C-T):

| Benchmark | Variante | Métrica | Valor |
|---|---|---|---|
| KITTI 2015 train | M | EPE | 4,29 |
| KITTI 2015 train | M | Fl-all | 14,2 % |
| Sintel train (clean) | M | EPE | 1,21 |
| Sintel train (final) | M | EPE | 4,04 |
| Sintel train | M con iters=12 | equivalente al SEA-RAFT (L) del paper | — |

Rendimiento y memoria en flujo sintético 1080×1920 (RTX 5060 Ti 16 GB):

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `sea-raft-m` | 504 | 367 | 269 | 73,4 | 5,0× | 5847 / 6570 | 425 / 454 |
| `sea-raft-m-kitti` | 504 | 367 | 270 | 73,3 | 5,0× | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: 8,3 GiB de pico asignado (9,4 GiB reservado) en 1024×2048 con fp16 para variantes generales; 4,1 GiB (4,8 reservado) en 1988×2880 para variantes spring.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada por el autor), A100, H100, RTX 4090 para mayores resoluciones o lotes.
- Cabe en GPU de consumo: sí, en tarjetas con ≥ 12 GB para resoluciones hasta 1024×2048; ≥ 8 GB para variantes spring.
- Opciones de despliegue: librería fastforks (backends `portable` y `kernels`), PyTorch con los pesos safetensors originales; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a visión).
- Latencia: ~73 ms por par de fotogramas a 1080×1920 con backend `kernels`; ~269 ms con `portable`; ~367 ms con la implementación original en la misma GPU.
- Throughput: no disponible de forma explícita; implicado ~13,6 pares/s con `kernels` a 1080×1920.

## Comparativa con modelos similares

| Modelo | Tipo | Iteraciones | Precisión (Sintel clean EPE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEA-RAFT (M) | RAFT + ConvNeXt | 4 | 1,21 | BSD-3-Clause | Pesos en HF (MemorySlices) |
| RAFT original | RAFT con GRU | ~12-32 | no disponible en la información | BSD-3-Clause | Pesos en HF (princeton-vl) |
| FlowFormer | Transformer | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión: no genera texto ni mantiene conversaciones; no debe evaluarse con criterios de LLM.
- Este repositorio no contiene pesos: requiere descargar los ficheros originales de MemorySlices y verificar su SHA-256.
- El autor advierte que la licencia original está registrada como "research-use package"; aunque figura como BSD-3-Clause, conviene revisar los ficheros `LICENSE` antes de uso comercial.
- Riesgo de error en escenas con oclusiones, superficies sin textura o movimientos muy grandes; el flujo es denso pero no infalible.
- Las variantes `-spring` trabajan a media resolución, con posible pérdida de detalle en movimientos finos.
- Requiere padding a múltiplo de 8 y tamaños mínimos de 128 (o 256 en spring); entradas fuera de rango fallan.
- No hay información sobre sesgos (no aplica en el sentido lingüístico) ni sobre latencia en GPUs distintas de la RTX 5060 Ti.
- El backend `kernels` depende de kernels CUDA específicos; la portabilidad a otras GPUs no está documentada.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/fastforks/sea-raft
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original SEA-RAFT: https://github.com/princeton-vl/SEA-RAFT
- Pesos M general: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH432x960-M
- Pesos S general: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH432x960-S
- Pesos M KITTI: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-kitti432x960-M
- Pesos S KITTI: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-kitti432x960-S
- Pesos M spring: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-M
- Pesos S spring: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-S
- Pesos M things: https://huggingface.co/MemorySlices/Tartan-C-T432x960-M
- Paper (Wang, Lipson & Deng 2024): no disponible en la información proporcionada
