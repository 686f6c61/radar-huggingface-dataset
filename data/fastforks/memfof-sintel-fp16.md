# fastforks/memfof-sintel-fp16

## Resumen

memfof-sintel-fp16 es una conversión a float16 del modelo MEMFOF-Tartan-T-TSKH-sintel, un estimador de flujo óptico multi-fotograma desarrollado por el MSU Graphics & Media Lab (Bargatin, Chistov, Yakovenko y Vatolin) y presentado en el paper "MEMFOF: High-Resolution Training for Memory-Efficient Multi-Frame Optical Flow Estimation" (ICCV 2025). El modelo original estima el flujo óptico denso entre fotogramas consecutivos de vídeo con un diseño orientado a la eficiencia de memoria, lo que permite procesar resoluciones altas con un consumo de VRAM contenido.

Esta variante concreta no aporta cambios arquitectónicos ni reentrenamiento: es una conversión de pesos de float32 a float16 realizada por el proyecto fastforks, que reduce el tamaño del fichero de 303,2 MB a 188,6 MB. La conversión preserva en float32 los tensores sensibles (estadísticas de normalización, embeddings, sesgos, afines de normalización y los codificadores `cnet`/`fnet`) y solo convierte a float16 los 20 tensores que toleran la pérdida de precisión sin degradar la salida.

Su relevancia es práctica: ofrece una versión más ligera del checkpoint para despliegues con memoria limitada, verificada contra la salida de referencia con un error medio de flujo de 0,000436 px en modo portable y 0,000629 px en modo kernels, idéntico al del modelo original. Está pensado para integrarse en la librería fastforks, aunque de momento no se usa por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para estimación de flujo óptico multi-fotograma (MEMFOF), con codificadores `cnet`/`fnet` y módulos de coste; detalles internos no disponibles |
| Parametros totales | no disponible (pesos en float16: 188,6 MB; original float32: 303,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float16 (conversión parcial desde float32); sin otras cuantizaciones publicadas |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`MEMFOF-Tartan-T-TSKH-sintel-fp16.safetensors`) |

## Arquitectura y entrenamiento

MEMFOF es un estimador de flujo óptico multi-fotograma diseñado para reducir el consumo de memoria en resoluciones altas, según el paper de ICCV 2025. El checkpoint del que deriva esta conversión se entrenó con los datasets TartanAir y FlyingThings3D, seguido de un ajuste fino con Sintel, KITTI, HD1K y Spring (conjunto TSKH), de ahí el sufijo "Tartan-T-TSKH-sintel" del nombre. Los detalles concretos de capas, número de parámetros y esquema de entrenamiento no están disponibles en la información proporcionada.

La conversión realizada por fastforks es determinista y no altera nombres de claves, formas ni tensores enteros. De los 339 tensores con coma flotante, solo 20 pasan a float16; los 294 tensores de los codificadores `cnet`/`fnet` se mantienen en float32 porque, con copias en float16, el modo kernels incumplía el umbral de tolerancia (error medio de flujo 0,00101 frente al límite de 0,00099). Tampoco se convierten tensores 0-d/1-d (sesgos, afines de normalización, escalas) ni matrices cuya conversión introduciría un error relativo superior a 1e-3 o valores fuera del rango de float16.

## Capacidades

- Estimación de flujo óptico denso entre fotogramas de vídeo, incluyendo estimación multi-fotograma.
- Diseño eficiente en memoria orientado a vídeo de alta resolución.
- Dos rutas de ejecución en fastforks: modo portable y modo kernels, ambas verificadas contra la salida de referencia.
- Carga directa como safetensors estándar con los nombres de clave originales del autor (compatible con `load_state_dict`).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo thinking, visión semántica, audio ni otras capacidades generativas.

## Casos de uso

- Estabilización de vídeo: el flujo óptico denso entre fotogramas permite estimar el movimiento de cámara y compensarlo; la versión float16 reduce la huella de memoria en pipelines de postproducción.
- Interpolación de fotogramas: el campo de flujo sirve para sintetizar fotogramas intermedios en conversión de tasa de refresco (por ejemplo, de 24 a 60 fps) con menor consumo de VRAM.
- Análisis de movimiento en vídeo de vigilancia: el modelo estima desplazamientos por píxel para detectar objetos en movimiento en resoluciones altas, aprovechando el diseño memory-efficient de MEMFOF.
- Visión por computador en robótica y vehículos autónomos: estimación de movimiento entre fotogramas como entrada para odometría visual o detección de obstáculos, con un checkpoint de menos de 200 MB apto para hardware embebido con GPU.
- Procesamiento de vídeo a gran escala: al ocupar menos memoria que el original en float32, permite procesar lotes mayores o resoluciones superiores en el mismo hardware.
- Investigación en flujo óptico: sirve como referencia reproducible para comparar implementaciones, ya que la conversión es determinista y la verificación está documentada con errores medios y máximos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (Sintel, KITTI) en la información disponible. La model card solo incluye la verificación de equivalencia numérica frente al modelo original:

| Modo | Error medio / máximo (px) | Original float32 | Cota | Resultado |
|---|---|---|---|---|
| portable | 0,000436 / 0,00212 | 0,000436 / 0,00212 | 0,00099 / 0,0068 | PASS |
| kernels | 0,000629 / 0,00276 | 0,000629 / 0,00276 | 0,00099 / 0,0068 | PASS |

Verificación ejecutada en una RTX 5060 Ti con torch 2.14.1+cu130 el 2026-12-07. La salida de esta versión float16 es idéntica a la del original float32 en ambos modos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero de pesos ocupa 188,6 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 2-4 GB de VRAM, dependiendo de la resolución de entrada y del tamaño de lote.
- GPU recomendadas: la verificación se realizó en una RTX 5060 Ti; cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente por tamaño de modelo.
- Cabe en GPU consumer: sí, con amplio margen; el cuello de botella será la resolución del vídeo y el lote, no los pesos.
- Opciones de despliegue: librería fastforks (`fastforks.flow.load`) en modo portable o kernels; también como safetensors estándar cargado con `load_state_dict` en el código del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros estimadores de flujo óptico (como RAFT, FlowFormer o GMFlow) que permitan una comparación rigurosa de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier uso conversacional es inválido.
- La conversión a float16 mantiene 294 tensores de los codificadores en float32; no es una cuantización completa y el ahorro de memoria es moderado (de 303,2 MB a 188,6 MB).
- fastforks no usa este repositorio por defecto: la model card de `memfof-sintel` sigue apuntando al fichero float32 original, por lo que hay que indicar las pesos manualmente.
- Al cargar pesos suministrados por el usuario, fastforks emite una advertencia; conviene validar la ruta y el hash SHA-256 (`0f8bdd4a...`) antes de usarlo en producción.
- Sesgos y alucinaciones: no aplica en el sentido de modelos generativos, pero el rendimiento del flujo óptico depende de la distribución de los datos de entrenamiento (TartanAir, FlyingThings3D, Sintel, KITTI, HD1K, Spring) y puede degradarse en dominios no representados.
- Licencia BSD-3-Clause: permite uso comercial con atribución; el copyright permanece en los autores (Princeton Vision & Learning Lab y MSU Graphics & Media Lab). La conversión float16 es de los mantenedores de fastforks, no afiliados a los autores.
- No hay garantía de soporte ni mantenimiento por parte de los autores originales para esta variante convertida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/memfof-sintel-fp16
- Modelo base: https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH-sintel
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificación: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
- Código de MEMFOF: https://github.com/msu-video-group/memfof
- Paper: MEMFOF: High-Resolution Training for Memory-Efficient Multi-Frame Optical Flow Estimation (ICCV 2025); enlace directo no disponible en la información proporcionada.
