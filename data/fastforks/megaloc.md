# fastforks/megaloc

## Resumen

MegaLoc es un modelo de recuperación de imágenes (image retrieval) orientado a reconocimiento visual de lugares (visual place recognition), recuperación de puntos de referencia (landmark retrieval) y selección de pares para structure-from-motion. Lo desarrollan Berton y Masone y se presentó en los talleres de CVPR 2025. Esta ficha corresponde al paquete de integración `fastforks/megaloc`, que no aloja los pesos sino que documenta y verifica el checkpoint original de los autores mediante SHA-256.

Arquitectónicamente es un DINOv2 ViT-B/14 afinado sobre una mezcla de conjuntos de reconocimiento de lugares, landmarks y SfM. Sus características de parche se asignan a 64 clústeres mediante transporte óptimo (agregación estilo SALAD) y se proyectan a un descriptor global unitario de 8448 dimensiones, que se compara por similitud coseno.

Su relevancia actual radica en que ofrece un descriptor global único para tres tareas distintas de recuperación visual, con una licencia de pesos MIT y un rendimiento medido en GPU de consumo (RTX 5060 Ti 16 GB) de 3,11 ms por imagen con el backend `kernels` a 480x640, con 100 % de recall@1 en el protocolo de St Lucia. El repositorio es de tier experimental y solo contiene la model card, no los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/14 (DINOv2) con agregación estilo SALAD: 64 clústeres por transporte óptimo y proyección a descriptor global |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen H x W >= 32, rellenada a múltiplo de 32) |
| Tipos de cuantizacion | fp16 y fp32 (soportados en los backends medidos); no se documentan cuantizaciones de menor precisión |
| Idiomas soportados | no disponible (modelo de imagen, sin texto) |
| Licencia | MIT (pesos y código); el código original se registra como paquete de uso en investigación, conviene revisarlo antes de otros usos |
| Formato de pesos | safetensors (`megaloc.safetensors`, alojado en `gberton/MegaLoc`) |
| Dimension del descriptor | 8448-d, norma L2 unitaria |
| Backends | `portable`, `kernels` |
| Pipeline | image-feature-extraction |
| Tier | experimental |

## Arquitectura y entrenamiento

El modelo parte de DINOv2 ViT-B/14 preentrenado sobre LVD-142M (conjunto curado de imágenes web de DINOv2, no publicado) y se afina sobre una mezcla de GSV-Cities (imágenes de Google Street View de 62 000 lugares en 40 ciudades), Mapillary Street-Level Sequences (MSLS), MegaScenes (colecciones de fotos de Wikimedia Commons), ScanNet (escaneos RGB-D de interiores) y San Francisco eXtra Large (SF-XL). Según la sección 2 del paper (arXiv 2502.17237), MSLS y ScanNet conllevan términos no comerciales; para el indicador de uso comercial solo cuenta la licencia de los pesos (MIT).

Sobre las características de parche, la agregación asigna cada parche a uno de 64 clústeres mediante transporte óptimo (enfoque tipo SALAD) y proyecta el resultado a un descriptor global de 8448 dimensiones con norma L2 unitaria. La salida es un descriptor `[D]` por imagen; las utilidades `fastforks.retrieval.top_k` y `pairs` calculan vecinos más cercanos por similitud coseno en GPU. No se documenta en la información disponible el uso de RLHF/DPO, decodificación especulativa ni attention linear, que no aplican a este tipo de modelo.

## Capacidades

- Extracción de un descriptor global de imagen de 8448 dimensiones con norma L2 unitaria, pensado para recuperación por similitud coseno.
- Recuperación de imágenes (image retrieval) mediante comparación exacta de descriptores y top-k en GPU.
- Reconocimiento visual de lugares (visual place recognition) con protocolo estándar de umbral de 25 m en coordenadas UTM.
- Recuperación de puntos de referencia (landmark retrieval).
- Selección de pares de imágenes para structure-from-motion (SfM).
- Entrada RGB flexible: cualquier imagen de H x W >= 32, rellenada a múltiplo de 32; probado hasta 3000x4000 en fp16 en RTX 5060 Ti 16 GB con 0,9 GiB de pico asignado.
- Backends `portable` (PyTorch) y `kernels` (kernels en `fastforks/kernel-libs`), además de soporte medido con `torch.compile` y TensorRT.
- Sin capacidades de texto, lenguaje natural, tool calling, agentes, visión generativa ni audio: es un modelo puramente de representación de imagen.

## Casos de uso

- Localización visual de vehículos o robots: el modelo genera un descriptor global por fotograma y permite recuperar la imagen de referencia más similar mediante `top_k` con similitud coseno; su recall@1 del 100 % en St Lucia bajo el protocolo de 25 m lo hace adecuado para pipelines de relocalización.
- Triangulación de mapas a gran escala: se indexan descriptores de bases de imágenes de ciudades (por ejemplo, GSV-Cities o SF-XL) y se recuperan los candidatos más cercanos para cada consulta antes de una etapa de verificación geométrica.
- Selección de pares para structure-from-motion: se calculan los pares de imágenes con mayor similitud coseno mediante `pairs` para alimentar un pipeline SfM (por ejemplo, COLMAP) y reducir el número de emparejamientos exhaustivos.
- Recuperación de puntos de referencia en aplicaciones de turismo: indexación de fotografías de monumentos y devolución de las imágenes visualmente más próximas a una consulta del usuario.
- Búsqueda visual en catálogos de gran tamaño: agregación de descriptores a 8448 dimensiones y comparación exacta en GPU; útil en búsqueda de imágenes similares o detección de duplicados visuales.
- Detección de reaparición en vídeo o fotogramas duplicados: aprovechando la baja latencia (3,11 ms por imagen a 480x640 con `kernels`), se puede procesar por encima de 300 imágenes por segundo en una GPU de consumo.
- Selección de candidatos para reconstrucción de escenas en interiores a partir de escaneos tipo ScanNet, usando el descriptor como primera etapa de filtrado.

## Benchmarks y rendimiento

### Precisión en conjuntos públicos (protocolo VPR, umbral 25 m)

| Variante | Dataset | Original fp32 | Original fp16 | portable | portable fp32 | kernels | portable + torch.compile | TensorRT |
|---|---|---|---|---|---|---|---|---|
| `megaloc` | St Lucia, 1464 consultas contra 1549 imágenes de base, recall@1 / @5 (%) | 100,00 / 100,00 | no disponible | 100,00 / 100,00 | no disponible | 100,00 / 100,00 | no disponible | no disponible |
| `megaloc` | St Lucia, cada 5ª consulta (293) contra 1549 imágenes de base, recall@1 / @5 (%) | 100,00 / 100,00 | 100,00 / 100,00 | 100,00 / 100,00 | 100,00 / 100,00 | 100,00 / 100,00 | 100,00 / 100,00 | 100,00 / 100,00 |

### Velocidad y memoria (recuperación, sintético, 480x640, RTX 5060 Ti 16 GB, sm_120)

| Modelo | Original (ms) | portable (ms) | kernels (ms) | Aceleración kernels vs original | vs portable | Pico memoria (MiB, asignada / reservada) original | portable | kernels |
|---|---|---|---|---|---|---|---|---|
| `megaloc` | 9,68 | 5,39 | 3,11 | 3,1x | 1,7x | 1347 / 1368 | 483 / 488 | 514 / 550 |

### Arranque y primera llamada

| Modelo | Carga (s): original / portable / kernels | Primera llamada (s): original / portable / kernels |
|---|---|---|
| `megaloc` | 2,49 / 0,48 / 0,56 | 0,56 / 0,42 / 0,29 |

### torch.compile y TensorRT (480x640)

| Modelo | portable | compile | TensorRT (fp16) | kernels | Preparación compile (frío) | ONNX + engine build | Pico MiB portable / compile / kernels / TensorRT |
|---|---|---|---|---|---|---|---|
| `megaloc` | 5,39 ms | 4,27 ms | 3,21 ms | 3,11 ms | 13,2 s | 51,1 s | 483/488, 518/530, 514/550, 937/964 |

Nota: los benchmarks se midieron en NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130 y versiones concretas de fastforks (84333525 y c45a2130). No hay benchmarks de tareas estándar de lenguaje (MMLU, HumanEval, GSM8K), que no aplican a este modelo.

## Requisitos de hardware

- Memoria: pico de 483 MiB asignados con `portable` y 514 MiB con `kernels` a 480x640 en fp16; 1347 MiB con el código original fp32.
- Entradas grandes: probado hasta 3000x4000 en fp16 en RTX 5060 Ti 16 GB con 0,9 GiB de pico.
- GPU recomendadas: cualquier GPU moderna con soporte CUDA; los datos medidos son de RTX 5060 Ti 16 GB (sm_120). No hay mediciones publicadas en A100, H100 ni RTX 4090 en la información disponible.
- Cabe holgadamente en GPU de consumo: con menos de 1 GiB de pico en cargas normales y 16 GB de VRAM solo es necesario para imágenes muy grandes.
- Despliegue: backends `portable` (PyTorch) y `kernels` de fastforks; medido también con `torch.compile` y TensorRT (ONNX + engine build de 51,1 s).
- Latencia y throughput: 3,11 ms por imagen a 480x640 con `kernels`, es decir, aproximadamente 320 imágenes por segundo en una RTX 5060 Ti 16 GB; primera llamada de 0,29 s con `kernels`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Descriptor | Contexto / entrada | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| MegaLoc (`gberton/MegaLoc`) | DINOv2 ViT-B/14 + agregación SALAD | 8448-d L2 | cualquier H x W >= 32 (múltiplo de 32) | MIT | recall@1 100 % en St Lucia (25 m) | pesos en Hugging Face |
| SALAD (referencia citada en la arquitectura) | DINOv2 + agregación SALAD | no disponible | no disponible | no disponible | no disponible | no disponible |
| DINOv2 ViT-B/14 base | ViT-B/14 | no disponible | no disponible | no disponible | no disponible | disponible en Hugging Face |
| paneles de recuperación VPR alternativos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo cita SALAD como referencia arquitectónica y DINOv2 ViT-B/14 como modelo base; no incluye resultados de benchmarks de esos modelos para comparar directamente. Cualquier comparación cuantitativa adicional queda como no disponible.

## Limitaciones y advertencias

- El repositorio `fastforks/megaloc` no contiene pesos: solo la model card y la verificación SHA-256; los pesos hay que descargarlos de `gberton/MegaLoc`.
- Tier experimental: la integración puede cambiar y no hay garantías de estabilidad de API.
- Los datos de entrenamiento incluyen MSLS y ScanNet, con términos no comerciales; la licencia de los pesos es MIT, pero conviene revisar el uso en producción frente a las condiciones de esos conjuntos.
- El código original se registra como paquete de uso en investigación: verificar sus condiciones antes de otros usos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el descriptor puede confundir lugares visualmente parecidos; el protocolo de precisión presentado se limita a un único conjunto (St Lucia) con umbral de 25 m.
- No se documentan sesgos por idioma (no procesa texto); sesgos visuales no disponibles.
- Entrada mínima de 32x32 píxeles con rellenado a múltiplo de 32: las imágenes más pequeñas o con aspect ratio extremo requieren preprocesado.
- Los benchmarks de velocidad son de una sola GPU (RTX 5060 Ti 16 GB, sm_120) y versiones concretas de torch y fastforks; el rendimiento puede variar en otro hardware.
- TensorRT consume más memoria que `portable` o `kernels` (937/964 MiB frente a 483/488 y 514/550) a cambio de una mejora pequeña de velocidad (3,21 ms frente a 3,11 ms con `kernels`).

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/megaloc
- Repositorio de pesos originales: https://huggingface.co/gberton/MegaLoc
- Pesos safetensors: https://huggingface.co/gberton/MegaLoc/resolve/a0f34722c4297ff787e022433799250180860af7/model.safetensors
- Código de integración fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de MegaLoc: https://github.com/gmberton/MegaLoc (commit `5fe0dd697c4a`)
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Card TOML con hashes SHA-256: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/retrieval/models/megaloc/card.toml
- Paper: arXiv 2502.17237
- Licencia original: https://github.com/gmberton/MegaLoc/blob/5fe0dd697c4a70ba3e23607f6716ab3c606b16db/LICENSE
