# fastforks/lightglue

## Resumen

LightGlue es un modelo de emparejamiento de características dispersas (sparse feature matching) presentado por Philipp Lindenberger, Paul-Edinir Sarlin y Marc Pollefeys en 2023. Dado un par de imágenes de una misma escena, detecta hasta 2048 puntos clave por imagen mediante un detector-descriptor (ALIKED o DISK) y los empareja con un transformer dotado de auto-atención y atención cruzada, profundidad adaptativa y poda de puntos. La salida son los conjuntos de puntos clave de ambas imágenes, los pares de índices emparejados y su confianza.

El repositorio `fastforks/lightglue` no contiene pesos: es únicamente una model card que describe cómo el paquete `fastforks` descarga los pesos originales de los autores y los verifica contra hashes SHA-256. Ofrece dos variantes (`aliked-lightglue@1` y `disk-lightglue@1`) con dos backends (`portable` y `kernels`), y está orientado a tareas de reconstrucción 3D, estructura desde el movimiento (SfM) y registro de imágenes.

Su relevancia actual radica en que proporciona una integración verificable y reproducible de LightGlue dentro del ecosistema `fastforks`, con medidas de latencia y memoria sobre GPU consumer (RTX 5060 Ti 16 GB), lo que facilita su uso en pipelines de visión por computador sin depender de la instalación manual del código original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con auto-atención y atención cruzada, profundidad adaptativa y poda de puntos, sobre detectores-descriptores ALIKED o DISK |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de cualquier H x W >= 32, rellenada a múltiplo de 32) |
| Tipos de cuantización | fp16 y fp32 (según la model card); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Código: Apache-2.0 AND BSD-3-Clause; pesos: Apache-2.0 AND BSD-3-Clause; uso comercial permitido en ambas variantes |
| Formato de pesos | `.pth` (PyTorch); los pesos no se alojan en este repositorio, se descargan desde los enlaces de los autores |

## Arquitectura y entrenamiento

LightGlue combina un detector-descriptor de puntos clave (ALIKED o DISK) que extrae hasta 2048 keypoints por imagen a un lado largo de 1024 píxeles, con un transformer que realiza auto-atención y atención cruzada entre ambos conjuntos de puntos. El transformer emplea profundidad adaptativa (detiene el cómputo cuando las predicciones convergen) y poda de puntos (descarta puntos no emparejables), lo que reduce el coste computacional en escenas con solapamiento parcial.

En cuanto al entrenamiento, LightGlue se preentrena con homografías sintéticas sobre las imágenes distractoras de Oxford-Paris 1M (Flickr) y se afina sobre MegaDepth. Los detectores ALIKED y DISK se entrenan también sobre MegaDepth. No se documenta en la información disponible el número de tokens ni la composición exacta del dataset, ni si hubo RLHF/DPO (no aplica a un modelo de visión).

## Capacidades

- Emparejamiento disperso de características entre pares de imágenes de una misma escena.
- Detección y descripción de hasta 2048 puntos clave por imagen con ALIKED o DISK.
- Salida de puntos clave de ambas imágenes, pares de índices emparejados y puntuaciones de confianza.
- Soporte de imágenes de cualquier tamaño H x W >= 32 (rellenadas a múltiplo de 32); probado hasta 3000x4000.
- Backends `portable` y `kernels` con aceleración CUDA.
- Integración con estructura desde el movimiento (SfM) para reconstruir poses de cámara a partir de una carpeta de imágenes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Reconstrucción 3D y estructura desde el movimiento (SfM): el modelo proporciona los emparejamientos entre imágenes de una escena que alimentan el pipeline de SfM para estimar poses de cámara y nubes de puntos.
- Registro de imágenes médicas o satelitales: al emparejar puntos clave entre pares de imágenes de la misma escena, permite alinear modalidades o capturas tomadas en momentos distintos.
- Odometría visual y SLAM: los emparejamientos con confianza sirven para estimar el movimiento relativo entre fotogramas consecutivos en robótica y vehículos autónomos.
- Creación de panorámicas y mosaicos: el emparejamiento de keypoints entre imágenes solapadas permite calcular homografías y unir las tomas en una sola imagen.
- Realidad aumentada: el seguimiento de puntos clave entre fotogramas permite anclar objetos virtuales sobre la escena real con bajo coste computacional (40-50 ms por par en GPU consumer).
- Indexación y búsqueda de imágenes por similitud geométrica: los pares de puntos y sus confianzas permiten verificar correspondencias geométricas entre consultas y candidatas en bases de datos de imágenes.
- Control de calidad en inspección industrial: el emparejamiento entre una imagen de referencia y una captura de producción detecta desplazamientos o defectos mediante la comparación de puntos clave.

## Benchmarks y rendimiento

Rendimiento de emparejamiento sobre imagen sintética de 768x1024 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB, alloc/reserved) | Memoria pico kernels (MiB, alloc/reserved) |
|---|---|---|---|---|---|---|
| `aliked-lightglue` | 41.8 | 40.6 | 35.1 | 1.2x | 1300 / 1404 | 1238 / 1324 |
| `disk-lightglue` | 117 | 116 | 49.2 | 2.4x | 1950 / 2400 | 736 / 778 |

Carga y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `aliked-lightglue` | 1.49 | 0.17 | 1.46 | 0.73 | 0.79 | 0.90 |
| `disk-lightglue` | 1.43 | 0.20 | 0.57 | 0.64 | 0.63 | 0.30 |

torch.compile y TensorRT (768x1024):

| Modelo | Portable (ms) | Compile (ms) | TensorRT (ms) | Kernels (ms) | Compile en frío (s) | Construcción ONNX + engine (s) |
|---|---|---|---|---|---|---|
| `aliked-lightglue` | 40.6 | 29.5 | 65.2 (fp32) | 35.1 | 30.8 | 26.4 |
| `disk-lightglue` | 116 | 113 | no disponible | 49.2 | 21.4 | no disponible |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje. La model card menciona una sección de precisión sobre datasets públicos (MegaDepth-1500, RANSAC con umbral de 0,5 px y AUC de la matriz esencial) pero los valores numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 1,3-2,0 GiB de memoria pico asignada para imágenes de 768x1024 en fp16; hasta 1,5 GiB (`aliked-lightglue`) y 2,2 GiB (`disk-lightglue`) para imágenes de 3000x4000.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks); cualquier GPU CUDA con al menos 4 GB de VRAM debería ser suficiente para resoluciones moderadas.
- Cabe en GPU consumer: sí, con holgura; los benchmarks se realizaron en una RTX 5060 Ti de 16 GB.
- Opciones de despliegue: paquete `fastforks` (backends `portable` y `kernels`), PyTorch con `torch.compile`, exportación a ONNX y TensorRT (solo `aliked-lightglue` documentado para TensorRT).
- Latencia: 35-42 ms por par de imágenes de 768x1024 con `aliked-lightglue`; 49-117 ms con `disk-lightglue` según backend. Throughput no documentado explícitamente.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightGlue (fastforks) | Emparejamiento disperso | no disponible | Imagen H x W >= 32 | Apache-2.0 AND BSD-3-Clause | Hugging Face (model card) + GitHub |
| LoFTR | Emparejamiento denso | no disponible | Imagen | no disponible en esta información | Referenciado en la model card |
| DeDoDe | Emparejamiento denso | no disponible | Imagen | no disponible en esta información | Referenciado en la model card |
| XFeat | Emparejamiento disperso | no disponible | Imagen | no disponible en esta información | Referenciado en la model card |

La model card menciona que los matchers densos (LoFTR, DeDoDe) se evalúan con 5000 emparejamientos por par y los dispersos (LightGlue, XFeat) con todos sus emparejamientos en una llamada, pero no se incluyen los valores numéricos de precisión en la información disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card; la descarga y verificación de pesos depende del paquete `fastforks` y de los enlaces de los autores.
- Modelo especializado en emparejamiento de imágenes: no genera texto, no razona, no soporta tool calling ni agentes.
- Rendimiento dependiente de la calidad del detector-descriptor subyacente (ALIKED o DISK); escenas con poca textura o cambios extremos de iluminación pueden degradar los emparejamientos.
- La licencia se registra como Apache-2.0 AND BSD-3-Clause para código y pesos, con uso comercial permitido, pero la model card advierte que es un paquete de uso de investigación y recomienda revisar las cadenas de licencia originales antes de cualquier otro uso.
- Los benchmarks de latencia y memoria se realizaron en una única GPU (RTX 5060 Ti 16 GB, sm_120); el rendimiento en otros hardware puede diferir.
- TensorRT solo está documentado para `aliked-lightglue`; para `disk-lightglue` la API pública no está disponible.
- No se documentan sesgos ni riesgos de alucinación (no aplica a un modelo de visión), pero el emparejamiento puede producir correspondencias erróneas que deben filtrarse con RANSAC u otro método robusto en producción.
- El tamaño de entrada está limitado a múltiplos de 32 y probado hasta 3000x4000; resoluciones mayores no están verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/lightglue
- Repositorio del paquete fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de LightGlue: https://github.com/cvg/LightGlue (commit `5a650c444718`)
- Licencia de LightGlue: https://github.com/cvg/LightGlue/blob/5a650c444718caffc2669dc0094cde908f42dd73/README.md#license
- Pesos `aliked_lightglue.pth`: https://github.com/cvg/LightGlue/releases/download/v0.1_arxiv/aliked_lightglue.pth
- Pesos `aliked-n16.pth`: https://raw.githubusercontent.com/Shiaoming/ALIKED/683d7c65197395c0b3f01ebe76e1084a27e73a65/models/aliked-n16.pth
- Pesos `disk_lightglue.pth`: https://github.com/cvg/LightGlue/releases/download/v0.1_arxiv/disk_lightglue.pth
- Pesos `depth-save.pth`: https://raw.githubusercontent.com/cvlab-epfl/disk/8dc6d4d65b47210f629e21ad1fbfb56944b11696/depth-save.pth
- Licencia de ALIKED: https://github.com/Shiaoming/ALIKED/blob/683d7c65197395c0b3f01ebe76e1084a27e73a65/LICENSE
- Licencia de DISK: https://github.com/cvlab-epfl/disk/blob/8dc6d4d65b47210f629e21ad1fbfb56944b11696/LICENSE.txt
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Estructura desde el movimiento (SfM): ../sfm.md
