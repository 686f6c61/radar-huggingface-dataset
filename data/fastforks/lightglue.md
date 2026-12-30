# fastforks/lightglue

## Resumen

LightGlue es un emparejador de características dispersas (sparse feature matching) presentado por Lindenberger, Sarlin y Pollefeys en 2023. Este repositorio de `fastforks` no aloja pesos propios: es una ficha de modelo y un conjunto de utilidades que descargan los pesos originales de los autores (ALIKED y DISK como detectores-descriptores, más el transformer LightGlue) y los verifican mediante SHA-256. El pipeline declarado es `image-to-image`.

El flujo de trabajo detecta hasta 2048 puntos clave por imagen con lado largo de 1024 píxeles mediante ALIKED o DISK, y un transformer con auto-atención y atención cruzada, profundidad adaptativa y poda de puntos los empareja entre las dos imágenes. Devuelve ambos conjuntos de puntos clave, los pares de índices emparejados y su confianza.

Es relevante porque ofrece dos variantes de pesos (Apache-2.0 y BSD-3-Clause, ambas con uso comercial permitido según la ficha) y dos backends de ejecución, `portable` y `kernels`, con aceleraciones de entre 4,2 y 6,1 veces y reducciones de memoria pico de hasta ~5,6 veces respecto al código original. La etiqueta de calidad declarada por el autor es "experimental".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector-descriptor de puntos clave (ALIKED o DISK) + transformer de emparejamiento con auto-atención, atención cruzada, profundidad adaptativa y poda de puntos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de cualquier H x W >= 32, rellenada a múltiplo de 32; probado hasta 3000x4000 |
| Tipos de cuantizacion | no disponible (se reportan fp32, fp16 y motores TensorRT; el protocolo indica fp16 salvo indicación `(fp32)`) |
| Idiomas soportados | no disponible (entrada de imagen, no texto) |
| Licencia | "other" / "see-model-card"; código y pesos: Apache-2.0 AND BSD-3-Clause |
| Formato de pesos | `.pth` (PyTorch), descargados desde enlaces de los autores, no alojados en el repositorio |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas. Primero, un detector-descriptor (ALIKED-n16 o DISK) localiza hasta 2048 puntos clave por imagen con lado largo de 1024 píxeles. Segundo, un transformer LightGlue los empareja combinando auto-atención y atención cruzada entre ambos conjuntos, con profundidad adaptativa (reduce capas según la dificultad del par) y poda de puntos (descarta puntos no informativos). Las salidas son `keypoints1`, `keypoints2`, `pairs` y `scores`, es decir, coordenadas y una medida de certeza de que el punto es visible en ambas imágenes.

Datos de entrenamiento: LightGlue se preentrenó con homografías sintéticas sobre las imágenes distractor de Oxford-Paris 1M (Flickr) y se afinó en MegaDepth (colecciones de fotos de Internet con profundidad SfM/MVS). ALIKED y DISK se entrenaron en MegaDepth. La ficha no indica el número de tokens, muestras ni pasos, ni si se empleó ajuste por preferencias.

## Capacidades

- Emparejamiento disperso de características entre dos imágenes RGB de una misma escena.
- Detección y descripción de hasta 2048 puntos clave por imagen.
- Profundidad adaptativa y poda de puntos para descartar correspondencias no informativas.
- Devuelve pares de índices emparejados junto con su puntuación de confianza.
- Soporte de dos backends: `portable` y `kernels` (kernels CUDA en `fastforks/kernel-libs`).
- Compatible con `torch.compile` y exportación a ONNX/TensorRT (TensorRT disponible en `aliked-lightglue`; en `disk-lightglue` la API pública no está disponible).
- Integración con reconstrucción de poses mediante structure from motion.
- Tarea etiquetada como `image-to-image`; no ofrece generación de texto, razonamiento ni tool calling.

## Casos de uso

- Reconstrucción 3D y SfM: emparejar pares de imágenes de una carpeta con `aliked-lightglue` o `disk-lightglue` y pasar los pares y scores al pipeline de structure from motion para estimar poses de cámara.
- Detección de duplicados y verificación de copias de una imagen: la salida por píxel de un matcher denso o los pares de puntos clave permiten comprobar si dos imágenes corresponden a la misma escena. La ficha reporta altas tasas de emparejamiento.
- Fotogrametría aérea o de dron a alta resolución: el modelo admite entradas de hasta 3000x4000 con un pico de 1,5 GiB (aliked) o 2,2 GiB (disk), lo que permite procesar recortes de 12 MP sin reducir la imagen.
- Localización y registro de imágenes: alinear una imagen de consulta con una base de referencia para relocalización visual, usando los scores de confianza como filtro de pares válidos.
- Canonicalización y rectificación: usar los pares de puntos para estimar homografías o matrices fundamentales en pipelines de aumento de datos y estabilización.
- Servicio interactivo de emparejamiento: con el backend `kernels`, 768x1024 se procesa en 6,82 ms (aliked) o 27,6 ms (disk) con ~233 MiB y ~542 MiB de pico, lo que permite atender peticiones de imagen-a-imagen en tiempo real sobre una GPU consumer.
- Búsqueda visual de productos: emparejar la foto subida con el catálogo mediante puntos clave locales, más robusto ante cambios de recorte y perspectiva que un hash global.

## Benchmarks y rendimiento

La ficha no reporta resultados de benchmarks de emparejamiento tipo HPatches o MegaDepth. Sin embargo, el autor publica tablas de velocidad y memoria en RTX 5060 Ti 16 GB (sm_120) a 768x1024 sintéticos:

| Modelo | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico kernels (MiB, alloc/reserved) | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| `aliked-lightglue` | 41,8 | 39,6 | 6,82 | 6,1x | 233 / 260 | 1300 / 1406 |
| `disk-lightglue` | 117 | 116 | 27,6 | 4,2x | 542 / 596 | 1950 / 2400 |

Carga y primera llamada:

| Modelo | Carga portable (s) | Carga kernels (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|
| `aliked-lightglue` | 0,15 | 0,36 | 0,78 | 0,40 |
| `disk-lightglue` | 0,16 | 0,33 | 0,69 | 0,30 |

`torch.compile` y TensorRT (768x1024): para `aliked-lightglue`, portable 39,6 ms, compile 29,5 ms, TensorRT fp32 65,2 ms (motor independiente con encoder ALIKED eager y selección de puntos) y kernels 6,82 ms; preparación 30,8 s (compile) y 26,4 s (ONNX + motor). Para `disk-lightglue`, portable 116 ms, compile 113 ms, TensorRT no disponible por API pública.

## Requisitos de hardware

- Pico de memoria en 768x1024 (fp16): 1300 MiB con `aliked-lightglue` portable y 233 MiB con kernels; 1950 MiB y 542 MiB respectivamente para `disk-lightglue`.
- Tamaños fijos medidos en RTX 5060 Ti 16 GB: 480x640 portable 47,5 ms / 1291 MiB (aliked) y 116,2 ms / 1942 MiB (disk); con kernels 29,7 ms / 401 MiB y 45,0 ms / 726 MiB. A 1080x1920: portable 34,7 ms / 1030 MiB (aliked) y 90,4 ms / 1518 MiB (disk); kernels 23,4 ms / 351 MiB y 37,2 ms / 608 MiB.
- Entradas extremas de 12 MP (3000x4000) probadas hasta 1,5 GiB pico asignado (aliked) y 2,2 GiB (disk) en fp32.
- Cabe en GPU consumer: todo el rango medido cabe en una RTX 5060 Ti de 16 GB, y la variante con kernels cabe también en GPU de menor memoria (por debajo de 600 MiB pico en 768x1024).
- Despliegue: `fastforks` como librería (backends `portable` y `kernels`), `torch.compile`, ONNX y TensorRT. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- No se proporcionan cifras de latencia en tiempo real por segundo ni de rendimiento en GPU de datacenter (A100/H100).

## Comparativa con modelos similares

| Aspecto | `aliked-lightglue` | `disk-lightglue` | SuperGlue (referencia de la misma línea) | LoFTR (matching denso) |
|---|---|---|---|---|
| Detector-descriptor | ALIKED-n16 | DISK | SuperPoint | — |
| Tipo de emparejamiento | Disperso | Disperso | Disperso | Denso |
| Puntos clave por imagen | hasta 2048 | hasta 2048 | habitual ≤1024 (no verificado en la fuente) | por píxel |
| Tiempo 768x1024 (kernels) | 6,82 ms | 27,6 ms | no disponible | no disponible |
| Memoria pico portable | 1300 MiB | 1950 MiB | no disponible | no disponible |
| Licencia | Apache-2.0 AND BSD-3-Clause | Apache-2.0 AND BSD-3-Clause | see-model-card | see-model-card |
| Uso comercial | Sí (según ficha) | Sí (según ficha) | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de enlaces externos de los autores y de la comprobación de hash SHA-256. Si esos enlaces cambian o desaparecen, el funcionamiento puede degradarse.
- La ficha marca el paquete como "experimental" y la licencia como "other / see-model-card". Aunque las licencias de código y pesos indicadas son Apache-2.0 y BSD-3-Clause (uso comercial permitido), se recomienda verificar los archivos `LICENSE` y `LICENSE-ALIKED` antes de usar en producción.
- Los benchmark de velocidad se han medido en una única GPU (RTX 5060 Ti 16 GB, sm_120). No hay datos para A100, H100 u otras arquitecturas.
- En `disk-lightglue` la API pública de TensorRT no está disponible.
- No es un modelo de texto: no hay capacidades ni evaluación en idiomas, ni tool calling ni agentes.
- No se publican métricas de precisión de emparejamiento (por ejemplo, AUC en HPatches ni tasas de acierto en MegaDepth), por lo que la calidad del emparejamiento debe evaluarse en el conjunto de datos propio.
- Las imágenes con cambios extremos de punto de vista, iluminación o vegetación pueden generar emparejamientos erróneos; el filtrado por `scores` y la validación geométrica (homografía o matriz fundamental) son recomendables.
- No se especifican sesgos ni datos adicionales más allá de MegaDepth y Oxford-Paris 1M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/lightglue
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernel-libs
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha `card.toml`: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matching/models/lightglue/card.toml
- Código original de LightGlue: https://github.com/cvg/LightGlue (commit `5a650c444718`)
- Licencia original de LightGlue: https://github.com/cvg/LightGlue/blob/5a650c444718caffc2669dc0094cde908f42dd73/README.md#license
- Pesos `aliked_lightglue.pth`: https://github.com/cvg/LightGlue/releases/download/v0.1_arxiv/aliked_lightglue.pth
- Pesos `aliked-n16.pth`: https://raw.githubusercontent.com/Shiaoming/ALIKED/683d7c65197395c0b3f01ebe76e1084a27e73a65/models/aliked-n16.pth
- Licencia de ALIKED: https://github.com/Shiaoming/ALIKED/blob/683d7c65197395c0b3f01ebe76e1084a27e73a65/LICENSE
- Pesos `disk_lightglue.pth`: https://github.com/cvg/LightGlue/releases/download/v0.1_arxiv/disk_lightglue.pth
- Pesos `depth-save.pth`: https://raw.githubusercontent.com/cvlab-epfl/disk/8dc6d4d65b47210f629e21ad1fbfb56944b11696/depth-save.pth
- Licencia de DISK: https://github.com/cvlab-epfl/disk/blob/8dc6d4d65b47210f629e21ad1fbfb56944b11696/LICENSE.txt
