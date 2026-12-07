# fastforks/sea-raft-m-spring-fp16

## Resumen

sea-raft-m-spring-fp16 es una conversión a float16 de los pesos del modelo SEA-RAFT (Simple, Efficient, Accurate RAFT for Optical Flow), desarrollado por Wang, Lipson y Deng en el Princeton Vision & Learning Lab y presentado en ECCV 2024. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una red neuronal especializada en estimación de flujo óptico denso entre pares de imágenes, es decir, el cálculo del movimiento aparente píxel a píxel entre dos fotogramas consecutivos.

El modelo original, publicado bajo el identificador MemorySlices/Tartan-C-T-TSKH-spring540x960-M, se distribuye en float32 con un tamaño de 78,8 MB. La versión que nos ocupa, publicada por el proyecto fastforks, reduce ese peso a 39,5 MB mediante una conversión determinista a float16 sin reentrenamiento, manteniendo en float32 los tensores sensibles (estadísticas de normalización, embeddings y tensores de 0 y 1 dimensiones) para preservar la precisión numérica.

La relevancia de esta ficha radica en que documenta un artefacto de inferencia listo para producción en pipelines de visión por computador con requisitos de memoria reducidos, y en que aclara que no debe confundirse con un modelo fundacional de texto. La licencia BSD-3-Clause permite uso comercial con atribución, lo que facilita su integración en productos de vídeo, robótica o conducción autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RAFT (Recurrent All-Pairs Field Transforms) con backbone ResNet, variante SEA-RAFT |
| Parametros totales | no disponible (pesos float16 de 39,5 MB; original float32 de 78,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada por pares de imágenes) |
| Tipos de cuantizacion | float16 (conversión desde float32; 78 de 394 tensores flotantes en float16, resto en float32) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades linguisticas) |
| Licencia | BSD-3-Clause (Copyright (c) 2024, Princeton Vision & Learning Lab) |
| Formato de pesos | safetensors (float16 y float32 mixtos) |
| Tamano del repositorio | 0,0 GB (archivo unico de 39,5 MB) |
| Modelo base | MemorySlices/Tartan-C-T-TSKH-spring540x960-M (revision eb97ef34) |
| SHA-256 del archivo | f6887d5014b90f1ad0601e9ba6eec8555c059e63d056d523010563b3cb23a8f0 |

## Arquitectura y entrenamiento

SEA-RAFT es una evolución de la arquitectura RAFT para flujo óptico. Emplea un backbone ResNet (inicializado con pesos ImageNet de torchvision) para extraer características de ambos fotogramas, construye un volumen de correlación 4D y refina iterativamente el campo de flujo mediante un módulo recurrente. La variante "M" corresponde a un tamaño medio del modelo, y el sufijo "spring540x960" indica la resolución de entrenamiento y el conjunto de datos de ajuste fino (Spring). El checkpoint concreto combina entrenamiento sobre TartanAir, FlyingChairs, FlyingThings3D (C+T) y ajuste sobre Sintel, KITTI, HD1K (TSKH) y Spring/KITTI.

La conversión a float16 realizada por fastforks es puramente numérica: cada valor float16 es el redondeo del float32 original, sin reentrenamiento ni destilación. Se mantienen en float32 116 tensores por nombre (estadísticas de normalización y embeddings de posición/token) y 200 tensores de 0 y 1 dimensiones (sesgos, afines de normalización, escalas), además de cualquier matriz que float16 alteraría de forma apreciable (|x| > 65504 o error relativo > 1e-3); en este archivo no hay ninguna de estas últimas. Los nombres de claves, las formas y los tensores enteros permanecen inalterados.

## Capacidades

- Estimación de flujo óptico denso entre pares de imágenes de resolución 540x960 (entrada típica del checkpoint).
- Cálculo de movimiento aparente píxel a píxel, útil para seguimiento, estabilización y análisis de vídeo.
- Inferencia en dos modos del runtime fastforks: "portable" (compatible con cualquier backend) y "kernels" (optimizado para GPU).
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión semántica, audio ni otras capacidades generativas.
- Verificado numéricamente contra la salida de referencia del modelo original con tolerancias de GPU (ver sección de benchmarks).

## Casos de uso

- Estabilización de vídeo: el modelo calcula el flujo entre fotogramas consecutivos para estimar el movimiento global de cámara y compensarlo, reduciendo el temblor en grabaciones handheld. Su tamaño reducido (39,5 MB) permite ejecutarlo en tiempo real sobre secuencias 540x960.
- Interpolación de fotogramas: a partir del flujo denso entre dos fotogramas se pueden sintetizar fotogramas intermedios para aumentar la tasa de refresco en reproducción o slow-motion, un caso clásico de RAFT.
- Seguimiento de objetos y puntos: el flujo óptico alimenta algoritmos de tracking (por ejemplo, Lucas-Kanade o correlación) para propagar regiones de interés entre fotogramas en pipelines de vigilancia o análisis deportivo.
- Odometría visual para robótica y drones: el flujo entre imágenes de una cámara monocular permite estimar el movimiento relativo de la plataforma, integrándose en sistemas de navegación con recursos limitados.
- Conducción autónoma y ADAS: el flujo óptico complementa la detección de obstáculos y la estimación de profundidad en módulos de percepción que necesitan movimiento denso a bajo coste computacional.
- Análisis de movimiento en vídeo médico o biomecánico: cuantificación del desplazamiento de tejidos o articulaciones entre fotogramas, donde la precisión subpíxel del flujo es relevante.
- Preprocesado para modelos generativos de vídeo: el flujo sirve como condición de control para difusión de vídeo o para tareas de edición que requieren coherencia temporal.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de verificación numérica de la conversión, medidos como error absoluto medio y máximo (px) del flujo óptico frente a la salida de referencia almacenada, ejecutados en una RTX 5060 Ti con torch 2.14.1+cu130 el 2026-12-07.

| Modo | Este archivo (media / max) | Original float32 (media / max) | Cota | Este archivo vs original | Resultado |
|---|---|---|---|---|---|
| portable | 0,000725 / 0,00269 | 0,000725 / 0,00269 | 0,002 / 0,014 | idéntico | PASS |
| kernels | 0,00145 / 0,00691 | 0,00146 / 0,00681 | 0,0041 / 0,024 | 0,000648 / 0,00722 | PASS |

No se han publicado resultados de benchmarks estándar de flujo óptico (Sintel, KITTI, Spring) en la información disponible para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16 para resolución 540x960; el archivo de pesos ocupa 39,5 MB y el consumo dominante es el de las activaciones y el volumen de correlación.
- GPU recomendadas: cualquier GPU con soporte float16, incluidas RTX 3060, RTX 4060, RTX 4090, RTX 5060 Ti, A100 y H100. La verificación se realizó en una RTX 5060 Ti.
- Cabe holgadamente en GPU de consumo e incluso en iGPU modernas con soporte float16.
- Opciones de despliegue: runtime fastforks (`fastforks.flow.load`), o carga directa con `safetensors` y `load_state_dict` sobre el modelo de los autores (que castea los tensores float16 al dtype original).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| sea-raft-m-spring-fp16 (este) | 39,5 MB float16 | pares de imágenes 540x960 | BSD-3-Clause | Hugging Face (fastforks) |
| SEA-RAFT original (MemorySlices/Tartan-C-T-TSKH-spring540x960-M) | 78,8 MB float32 | pares de imágenes 540x960 | BSD-3-Clause | Hugging Face |
| RAFT original (princeton-vl) | no disponible | pares de imágenes variable | BSD-3-Clause | GitHub / Hugging Face |
| FlowFormer / GMFlow | no disponible | pares de imágenes variable | no disponible | repositorios académicos |

La comparativa se limita a variantes de la misma familia porque la información disponible no incluye métricas de otros modelos de flujo óptico. La diferencia principal frente al original es el tamaño (mitad) y el dtype (float16), con precisión numérica prácticamente idéntica en modo portable.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso en esos contextos es un error de categoría.
- La conversión a float16 puede introducir desviaciones numéricas en casos límite; la verificación cubre solo la entrada de test almacenada del modelo, no un conjunto amplio de imágenes.
- El modo "kernels" muestra un error ligeramente superior al original (0,00145 vs 0,00146 de media, dentro de la cota), por lo que en aplicaciones de alta precisión conviene validar con datos propios.
- Resolución de entrenamiento fija en 540x960; usos a otras resoluciones requieren reescalado y pueden degradar la precisión.
- Entrenado principalmente con datos sintéticos (TartanAir, FlyingChairs, FlyingThings3D) y ajustado con Sintel/KITTI/HD1K/Spring; puede generalizar peor en dominios muy distintos (vídeo médico, imágenes térmicas, etc.).
- La licencia BSD-3-Clause permite uso comercial con atribución al Princeton Vision & Learning Lab; el copyright de los pesos originales permanece con los autores y la conversión es de los mantenedores de fastforks.
- fastforks no usa este repositorio por defecto: su model card de `sea-raft-m-spring` sigue apuntando al archivo float32 original, por lo que hay que descargar y cargar el archivo explícitamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad de validación independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/fastforks/sea-raft-m-spring-fp16
- Modelo base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-M/tree/eb97ef34ba5d856c3fa2cdcd073150c057ac8b69
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificación: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
- Código y paper de SEA-RAFT: https://github.com/princeton-vl/SEA-RAFT
- Licencia upstream: https://github.com/princeton-vl/SEA-RAFT/blob/main/LICENSE
