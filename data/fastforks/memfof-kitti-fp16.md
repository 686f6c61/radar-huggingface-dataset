# fastforks/memfof-kitti-fp16

## Resumen

memfof-kitti-fp16 es una conversión a float16 de los pesos del modelo MEMFOF (Memory-Efficient Multi-Frame Optical Flow), un estimador de flujo óptico de alta resolución desarrollado por el MSU Graphics & Media Lab (Bargatin, Chistov, Yakovenko y Vatolin) y presentado en ICCV 2025. El modelo original, publicado por egorchistov, resuelve la estimación de flujo óptico denso entre pares o secuencias de imágenes, una tarea fundamental en visión por computador para vídeo, conducción autónoma y reconstrucción 3D. Esta versión concreta ha sido generada por el proyecto fastforks mediante conversión determinista de float32 a float16, sin reentrenamiento.

La relevancia de esta ficha no reside en un modelo de lenguaje, sino en un modelo de visión especializado: el repositorio pesa 0,2 GB y contiene un único archivo safetensors de 188,6 MB (frente a los 303,2 MB del original en float32). La conversión reduce el peso aproximadamente un 38 % manteniendo la salida numéricamente idéntica al original en las pruebas de verificación del proyecto fastforks.

La variante "kitti" indica que el modelo ha sido ajustado (fine-tune) para el dominio de KITTI, un benchmark de conducción autónoma. No se dispone de información sobre arquitectura interna detallada, número de parámetros ni longitud de contexto en el sentido de los modelos de lenguaje, ya que se trata de una red convolucional/transformer de estimación de flujo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de estimación de flujo óptico multi-frame (MEMFOF); detalles internos no disponibles |
| Parámetros totales | no disponible (el archivo pesa 188,6 MB en float16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | float16 (conversión desde float32); 20 de 339 tensores en float16, el resto en float32 |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`MEMFOF-Tartan-T-TSKH-kitti-fp16.safetensors`) |

## Arquitectura y entrenamiento

MEMFOF es un estimador de flujo óptico multi-frame diseñado para alta resolución con bajo consumo de memoria, según el paper "MEMFOF: High-Resolution Training for Memory-Efficient Multi-Frame Optical Flow Estimation" (ICCV 2025). El modelo base fue entrenado sobre los datasets TartanAir, FlyingThings3D y el conjunto TSKH (Sintel, KITTI, HD1K y Spring), y esta variante incorpora un fine-tune específico para KITTI. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF/DPO, ya que no es un modelo de lenguaje y esa información no está en la model card.

La conversión a float16 realizada por fastforks es determinista y no implica reentrenamiento: cada valor float16 es el redondeo del float32 original. Se mantienen en float32 los 294 tensores de los encoders `cnet` y `fnet` (porque los kernels de fastforks los ejecutan en float32 y en float16 la salida superaba el umbral de error), los tensores 0-d/1-d (sesgos, afines de normalización, escalas) y cualquier matriz que float16 alteraría de forma apreciable. Los nombres de claves, formas y tensores enteros no cambian.

## Capacidades

- Estimación de flujo óptico denso entre imágenes, orientada a secuencias de vídeo y escenas de conducción (dominio KITTI).
- Procesamiento multi-frame, lo que permite aprovechar información temporal de varios fotogramas.
- Entrenamiento específico para alta resolución con eficiencia de memoria.
- Salida numérica verificada idéntica al modelo original float32 en los modos `portable` y `kernels` de fastforks.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni modo thinking.
- Integración con la librería `fastforks.flow` mediante `fastforks.flow.load("memfof-kitti", weights=<archivo>)`.

## Casos de uso

- Conducción autónoma y ADAS: estimación de movimiento entre fotogramas de cámara para detección de obstáculos, odometría visual y análisis de escena viaria, aprovechando el fine-tune específico sobre KITTI.
- Estabilización y postproceso de vídeo: cálculo de flujo óptico denso para interpolación de fotogramas, eliminación de movimiento de cámara o corrección de rolling shutter en pipelines de edición.
- Reconstrucción 3D y SLAM: el flujo óptico multi-frame alimenta módulos de estructura a partir del movimiento (structure from motion) y odometría visual-inercial en robótica.
- Vigilancia y análisis de tráfico: seguimiento de vehículos y peatones en secuencias de vídeo mediante campos de flujo densos, con menor peso de modelo que facilita el despliegue en el borde.
- Investigación en visión por computador: reproducción de resultados de MEMFOF en KITTI con un archivo un 38 % más ligero que el original, útil para experimentos con restricciones de memoria.
- Despliegue en GPU de gama media: el tamaño reducido (188,6 MB) permite cargar el modelo junto a otros componentes en GPUs con poca VRAM, como la RTX 5060 Ti usada en la verificación.
- Integración en pipelines de fastforks: sustitución del archivo float32 por esta versión sin cambios en el código, pasando la ruta como `weights`.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar de flujo óptico (como EPE en KITTI o Sintel). Sí incluye una verificación numérica frente al original float32:

| Modo | Este archivo (media / máx. error, px) | Original (media / máx.) | Umbral | Resultado |
|---|---|---|---|---|
| portable | 0,000355 / 0,00157 | 0,000355 / 0,00157 | 0,00099 / 0,0068 | PASS |
| kernels | 0,000512 / 0,00233 | 0,000512 / 0,00233 | 0,00099 / 0,0068 | PASS |

La salida es idéntica al original en ambos modos. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el archivo de pesos (188,6 MB); el consumo real depende del tamaño de las imágenes de entrada y de los buffers intermedios.
- GPU recomendadas: cualquier GPU con soporte CUDA; la verificación se realizó en una RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe holgadamente en GPU de consumo (RTX 3060, 4060, 4090, etc.).
- Opciones de despliegue: librería `fastforks` (modos `portable` y `kernels`); sin fastforks, el archivo es safetensors estándar y `load_state_dict` castea los tensores float16 al dtype del modelo original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| memfof-kitti-fp16 (este) | no disponible | safetensors float16 | 188,6 MB | BSD-3-Clause | Hugging Face |
| optical-flow-MEMFOF-Tartan-T-TSKH-kitti (original) | no disponible | safetensors float32 | 303,2 MB | BSD-3-Clause | Hugging Face |
| Otros estimadores de flujo (RAFT, FlowFormer, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con otros estimadores de flujo óptico en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en flujo óptico: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- El fine-tune está orientado a KITTI; el rendimiento en otros dominios (interiores, médicos, aéreos) puede degradarse.
- La conversión a float16 mantiene 294 tensores en float32 por requisitos de los kernels; el ahorro de memoria es parcial, no total.
- fastforks no usa este repositorio por defecto: hay que pasar la ruta de los pesos manualmente y la librería emite un aviso de "user-supplied weights".
- Riesgo de alucinación no aplica; el riesgo es de error numérico en el flujo, aunque la verificación lo descarta frente al original.
- Licencia BSD-3-Clause permite uso comercial con atribución; el copyright permanece con los autores originales (Princeton Vision & Learning Lab y MSU Graphics & Media Lab).
- El proyecto fastforks no está afiliado a los autores del modelo.
- No hay información sobre sesgos,ya que no es un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/memfof-kitti-fp16
- Modelo base: https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH-kitti
- Paper MEMFOF (ICCV 2025): no disponible como enlace directo en la información proporcionada
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificación: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
- Código MEMFOF: https://github.com/msu-video-group/memfof
- Licencia MEMFOF: https://github.com/msu-video-group/memfof/blob/dev/LICENSE
