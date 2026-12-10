# fastforks/moge

## Resumen

MoGe (fastforks) es una ficha de modelo para la familia MoGe-2 y MoGe-3 de estimación de geometría métrica monocular, desarrollada originalmente por Wang et al. en Microsoft Research. El modelo resuelve el problema de recuperar profundidad, mapas de puntos 3D, normales de superficie, máscara de validez e intrínsecos de cámara a partir de una única imagen RGB, sin necesidad de calibración previa. La arquitectura se basa en un backbone DINOv2 ViT con cabezas convolucionales que predicen un mapa de puntos afín, una máscara de validez, normales y una escala métrica; la longitud focal y el desplazamiento se recuperan a partir de los propios puntos. MoGe-3 añade un refinador 3D disperso.

Este repositorio concreto, publicado por el usuario fastforks, no aloja pesos: es únicamente una model card que actúa como manifiesto de descarga. La librería fastforks descarga los pesos originales de los repositorios del autor (Ruicheng/moge-2-vitb-normal, moge-2-vitl-normal, moge-2-vits-normal y moge-3-vitl) y verifica su integridad mediante SHA-256. Está pensado para pipelines de estimación de profundidad que necesitan trazabilidad de pesos y verificación criptográfica.

La relevancia actual radica en que ofrece una capa de empaquetado reproducible sobre modelos de profundidad monocular de referencia, con dos backends de ejecución (portable y kernels CUDA optimizados) y mediciones explícitas de latencia y memoria. El modelo tiene 15 descargas y ninguna interacción social en Hugging Face, lo que indica un uso incipiente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT (patch 14) con cabezas convolucionales; MoGe-3 añade refinador 3D disperso |
| Parametros totales | no disponible (variantes ViT-s, ViT-b y ViT-l; cifras exactas no publicadas en la información) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT (código y pesos de las variantes, uso comercial permitido) |
| Formato de pesos | model.pt (PyTorch); no se distribuyen safetensors ni GGUF |
| Tarea | depth-estimation (profundidad monocular) |
| Salidas | depth, points, intrinsics, mask, normals |
| Backends | portable, kernels |
| Tamaño de entrada | ViT-b: cualquier H x W >= 1; ViT-l y ViT-s: cualquier H x W >= 8; redimensionado/relleno interno |

## Arquitectura y entrenamiento

MoGe emplea un backbone DINOv2 ViT con parche de tamaño 14, seguido de cabezas convolucionales que predicen un mapa de puntos afín, una máscara de validez, normales de superficie y una escala métrica. La innovación central es que la longitud focal y el desplazamiento se recuperan analíticamente a partir del mapa de puntos, lo que permite estimar intrínsecos de cámara sin calibración externa. MoGe-3 incorpora además un refinador 3D disperso que mejora la coherencia geométrica de los puntos.

El entrenamiento utiliza una mezcla de datasets RGB-D y multi-vista, tanto sintéticos como reales, según los papers de MoGe-2 y MoGe-3. La información disponible no detalla el número de tokens ni la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO (no aplicables en un modelo de visión). Las variantes se ofrecen en tamaños ViT-s, ViT-b y ViT-l, y el modelo base de referencia es Ruicheng/moge-2-vitb-normal.

## Capacidades

- Estimación de profundidad monocular métrica (en metros) y relativa (invariante a escala o afín).
- Predicción de mapa de puntos 3D por píxel.
- Estimación de normales de superficie en marco de cámara (x derecha, y abajo, z adelante).
- Recuperación de intrínsecos de cámara (longitud focal y desplazamiento) a partir de los puntos.
- Máscara de validez por píxel para descartar regiones no fiables.
- Soporte de entrada con intrínsecos conocidos (parámetro `intrinsics=K`), en cuyo caso se reemplaza `fx`.
- Procesamiento de imágenes de resolución arbitraria con redimensionado/relleno interno.
- Dos backends de inferencia: portable (fp16) y kernels (CUDA optimizados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje.

## Casos de uso

- Reconstrucción 3D de interiores: a partir de una sola foto de una habitación, el modelo devuelve mapa de puntos, normales e intrínsecos, lo que permite generar mallas o nubes de puntos sin calibración previa de la cámara.
- Realidad aumentada en móvil: la estimación métrica de profundidad y los intrínsecos recuperados permiten colocar objetos virtuales con escala correcta sobre una imagen capturada por un sensor desconocido.
- Robótica de bajo coste: un robot con una única cámara RGB puede obtener profundidad métrica para evitación de obstáculos, aprovechando que el modelo estima la focal sin calibración.
- Post-proceso de vídeo y fotografía computacional: generación de mapas de profundidad para desenfoque selectivo, relighting o segmentación por profundidad en pipelines offline.
- Digitalización de patrimonio y escenas: reconstrucción geométrica a partir de fotografías individuales con la variante ViT-l, que ofrece mayor calidad a cambio de más cómputo.
- Verificación de integridad en pipelines MLOps: el repositorio fastforks descarga los pesos del autor y los valida contra SHA-256, lo que encaja en flujos que exigen procedencia y reproducibilidad de artefactos.
- Prototipado rápido en GPU de consumo: las variantes ViT-s y ViT-b caben en GPUs consumer con fp16, lo que permite experimentar con estimación de profundidad en estaciones de trabajo modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (como MMLU, HumanEval o GSM8K, no aplicables) en la información disponible. Sí se ofrecen mediciones de latencia y memoria:

| Modelo | Entrada | Tiempo portable (ms) | Tiempo kernels (ms) | Aceleración kernels vs portable | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|
| moge-2-vitb-normal | 994x1482 | 79,1 | 40,7 | 1,9x | 681 / 772 | 1093 / 1208 |
| moge-2-vitl-normal | 518x770 | 145 | 73,9 | 2,0x | 1645 / 1836 | 1481 / 1610 |
| moge-2-vits-normal | 994x1482 | 58,1 | 33,3 | 1,7x | 530 / 612 | 932 / 1048 |
| moge-3-vitl | 994x1482 | 328 | 149 | 2,2x | 1493 / 1684 | 1626 / 1762 |

En Middlebury 2014 half a 994x1482, moge-2-vitl-normal tarda 140 ms en portable y 73,4 ms en kernels, con 1130/1272 MiB y 1498/1610 MiB de memoria pico respectivamente. moge-2-vitb-normal tarda 102 ms (original fp16) con 1469/1596 MiB; moge-3-vitl tarda 486 ms (original fp16) con 2505/2630 MiB.

## Requisitos de hardware

- VRAM estimada: entre 0,5 y 1,1 GiB en portable para ViT-s a 994x1482; hasta 2,6 GiB reservados para moge-3-vitl a 3000x4000 en portable.
- GPU probada en la información: RTX 5060 Ti 16 GB (portable, fp16), con entradas de hasta 3000x4000.
- Cabe en GPUs consumer: sí, las variantes ViT-s y ViT-b en fp16 caben en GPUs con 8 GB o menos; ViT-l requiere más margen, especialmente con entradas grandes.
- GPUs recomendadas: RTX 4090, RTX 5060 Ti, A100 o H100 para lotes grandes o entradas de alta resolución; no se especifican cifras para A100/H100.
- Opciones de despliegue: librería fastforks con backends portable y kernels; el código original está en github.com/microsoft/MoGe. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión).
- Latencia: desde 33,3 ms (ViT-s, kernels, 994x1482) hasta 486 ms (MoGe-3 ViT-l, original fp16, Middlebury 994x1482); el arranque oscila entre 0,49 s y 7,24 s según variante y backend.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoGe-2 / MoGe-3 (este repo) | Profundidad monocular métrica con intrínsecos | Imagen RGB de resolución arbitraria | MIT | Pesos en repos del autor, verificados por SHA-256 |
| metric3d-vit-large | Profundidad métrica que requiere intrínsecos | Imagen RGB con K [3,3] | no disponible | no disponible |
| da3metric-large | Profundidad métrica con factor focal/300 | Imagen RGB con K [3,3] | no disponible | no disponible |
| unidepth-v2-vitl14 | Profundidad que estima la cámara | Imagen RGB | no disponible | no disponible |
| depth-pro | Profundidad que estima la cámara | Imagen RGB | no disponible | no disponible |

La información proporcionada menciona estos modelos como alternativas en la propia card, pero no incluye sus parámetros, contexto ni rendimiento comparativo, por lo que no es posible una comparación cuantitativa completa.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card; requiere descargar los pesos de los repositorios del autor y verificar el SHA-256.
- Los modelos relativos (scale_invariant, affine_invariant) no devuelven metros; solo las variantes métricas ofrecen escala absoluta.
- Los modelos métricos que dependen de la focal (metric3d-vit-large, da3metric-large) requieren `intrinsics=K` para dar metros correctos; sin él se asume una focal de 300 px, incorrecta para cámaras reales.
- La licencia del código original se registra como MIT, pero la card advierte que es un paquete de uso de investigación y recomienda revisar las cadenas de licencia antes de otros usos.
- Riesgo de alucinación geométrica en regiones ocluidas, texturas repetitivas o superficies sin textura; la máscara de validez debe usarse para filtrar.
- No hay datos publicados sobre sesgos demográficos o geográficos del dataset de entrenamiento.
- No soporta lenguaje, tool calling ni agentes; su uso está limitado a visión.
- El rendimiento y la memoria varían notablemente entre backends; los kernels CUDA exigen hardware compatible y no se han validado en todas las GPUs.
- El modelo tiene muy poca tracción (15 descargas, 0 likes), lo que limita la validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/moge
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend kernels: https://huggingface.co/fastforks/kernels
- Código original de Microsoft MoGe (commit 74fbce0): https://github.com/microsoft/MoGe
- Pesos moge-2-vitb-normal: https://huggingface.co/Ruicheng/moge-2-vitb-normal
- Pesos moge-2-vitl-normal: https://huggingface.co/Ruicheng/moge-2-vitl-normal
- Pesos moge-2-vits-normal: https://huggingface.co/Ruicheng/moge-2-vits-normal
- Pesos moge-3-vitl: https://huggingface.co/Ruicheng/moge-3-vitl
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/moge/card.toml
- Evidencia de licencia: https://github.com/microsoft/MoGe/blob/main/README.md
