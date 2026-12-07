# fastforks/sea-raft-m-kitti-fp16

## Resumen

sea-raft-m-kitti-fp16 es una conversión a float16 de los pesos del modelo SEA-RAFT-M (Simple, Efficient, Accurate RAFT for Optical Flow), una red neuronal para estimación de flujo óptico desarrollada por el Princeton Vision & Learning Lab (Wang, Lipson y Deng, ECCV 2024). No se trata de un modelo de lenguaje, sino de un modelo de visión por computador especializado en calcular el movimiento denso entre pares de imágenes, una tarea fundamental en vídeo, robótica, conducción autónoma y reconstrucción 3D.

La conversión la realiza el proyecto fastforks, que toma los pesos originales en float32 (78,8 MB) y los reduce a float16 (39,5 MB) sin reentrenamiento, preservando la precisión numérica en las capas críticas. El modelo parte del checkpoint base MemorySlices/Tartan-C-T-TSKH-kitti432x960-M, entrenado sobre TartanAir, FlyingChairs, FlyingThings3D, Sintel, KITTI y HD1K, y ajustado finamente para KITTI.

Su relevancia radica en que ofrece una versión de mitad de tamaño con verificación numérica explícita frente al original, lo que facilita el despliegue en GPUs con menos VRAM o en pipelines donde el ancho de banda de pesos importa. La licencia BSD-3-Clause permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEA-RAFT (RAFT mejorado) con backbone ResNet, para flujo óptico |
| Parametros totales | no disponible (pesos float32 originales: 78,8 MB; float16: 39,5 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | float16 (conversión desde float32); 78 de 394 tensores flotantes en float16, resto en float32 |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`Tartan-C-T-TSKH-kitti432x960-M-fp16.safetensors`) |

## Arquitectura y entrenamiento

SEA-RAFT es una evolución del paradigma RAFT para flujo óptico: extrae características con un backbone ResNet (inicializado con pesos ImageNet de torchvision) y refina iterativamente el campo de flujo mediante correlaciones y un módulo recurrente. La variante "M" corresponde al tamaño medio de la familia SEA-RAFT. El checkpoint concreto se entrenó con la composición TartanAir, FlyingChairs, FlyingThings3D, más Sintel, KITTI y HD1K (TSKH), con ajustes finos sobre Spring y KITTI.

La conversión a float16 realizada por fastforks es determinista y selectiva: mantiene en float32 los tensores de normalización, embeddings de posición/token, biases, afines de normalización y escalas, así como cualquier matriz que float16 alteraría de forma notable (|x| > 65504 o error relativo > 1e-3). No hay reentrenamiento ni cambio en nombres de claves, formas o tensores enteros.

## Capacidades

- Estimación densa de flujo óptico entre pares de imágenes.
- Cálculo de correspondencias píxel a píxel y movimiento aparente.
- Funcionamiento en dos modos de ejecución: `portable` y `kernels` (este último con kernels optimizados).
- Integración con la librería fastforks mediante `fastforks.flow.load`.
- Compatibilidad con `load_state_dict` estándar de PyTorch (los tensores float16 se castean al dtype del modelo original).
- No soporta tool calling, agentes, texto, visión semántica ni audio: es un modelo puramente geométrico de flujo.

## Casos de uso

- Conducción autónoma y ADAS: estimar el movimiento de la escena entre fotogramas consecutivos para odometría visual y detección de obstáculos en movimiento, aprovechando el ajuste fino sobre KITTI.
- Estabilización de vídeo: calcular el flujo entre fotogramas para compensar movimiento de cámara y aplicar warp temporal con precisión subpíxel.
- Interpolación de fotogramas: generar fotogramas intermedios en postproducción o en pipelines de vídeo a alta tasa de refresco usando el flujo denso como guía.
- Robótica móvil y SLAM visual: alimentar módulos de odometría y seguimiento de características con campos de flujo densos en tiempo real.
- Reconstrucción 3D y fotogrametría: derivar correspondencias densas entre vistas para estimación de profundidad y estructura a partir del movimiento.
- Análisis de movimiento en vídeo científico o deportivo: cuantificar desplazamientos de objetos o tejidos entre imágenes con flujo denso.
- Despliegue en GPUs de gama media: la versión float16 reduce el peso a la mitad, lo que permite cargar el modelo en entornos con VRAM limitada manteniendo la precisión verificada.

## Benchmarks y rendimiento

La model card proporciona una verificación numérica del error de flujo (px) frente a la salida de referencia, ejecutada en una RTX 5060 Ti con torch 2.14.1+cu130:

| Modo | Este fichero (media / máx) | Original (media / máx) | Cota | Este fichero vs original | Resultado |
|---|---|---|---|---|---|
| portable | 0,000599 / 0,00267 | 0,000599 / 0,00267 | 0,002 / 0,014 | idéntico | PASS |
| kernels | 0,000842 / 0,00368 | 0,000861 / 0,00399 | 0,0041 / 0,024 | 0,000602 / 0,0137 | PASS |

No se han publicado resultados de benchmarks estándar (como KITTI EPE o Sintel) en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; los pesos float16 ocupan unos 39,5 MB, por lo que la inferencia cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: RTX 5060 Ti (usada en la verificación), RTX 4090, A100, H100; cualquier GPU con soporte CUDA y suficiente memoria para el par de imágenes de entrada.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con CUDA.
- Opciones de despliegue: librería fastforks (`fastforks.flow.load`), o PyTorch estándar con `load_state_dict`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de flujo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|
| sea-raft-m-kitti-fp16 (este) | Flujo óptico | 39,5 MB (float16) | BSD-3-Clause | Hugging Face |
| MemorySlices/Tartan-C-T-TSKH-kitti432x960-M | Flujo óptico | 78,8 MB (float32) | BSD-3-Clause | Hugging Face |
| RAFT original (princeton-vl) | Flujo óptico | no disponible | BSD-3-Clause | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo (EPE en KITTI/Sintel) en la información proporcionada para establecer una comparación cuantitativa con RAFT u otras variantes.

## Limitaciones y advertencias

- Modelo de visión especializado: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Dependencia del dominio: el checkpoint está ajustado para KITTI (escenas de conducción); su rendimiento puede degradarse en otros dominios sin ajuste fino.
- La conversión a float16 puede introducir diferencias numéricas mínimas; la verificación reportada es favorable, pero conviene validar en el caso de uso concreto.
- fastforks no usa este repositorio por defecto: la model card de `sea-raft-m-kitti` sigue apuntando al fichero float32 original, por lo que hay que cargar los pesos explícitamente.
- La licencia BSD-3-Clause permite uso comercial con atribución; el copyright permanece en Princeton Vision & Learning Lab.
- Riesgo de alucinación no aplica; el riesgo es de error geométrico en regiones oclusivas, texturas repetitivas o movimientos grandes.
- No se documentan sesgos demográficos ni limitaciones idiomáticas por no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sea-raft-m-kitti-fp16
- Modelo base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-kitti432x960-M
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificación: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
- Código SEA-RAFT: https://github.com/princeton-vl/SEA-RAFT
- Licencia SEA-RAFT: https://github.com/princeton-vl/SEA-RAFT/blob/main/LICENSE
