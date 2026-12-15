# kinkyrvn/latex

## Resumen

Latex v1 es un modelo de segmentación de imagen especializado en detectar y enmascarar piel humana en tiempo real. Lo desarrolla KinkyRaven y forma parte de su producto Sub Control, una herramienta de control parental y moderación de contenido en directo para juegos, vídeo y uso del ordenador. El modelo no es un LLM: es un segmentador semántico binario (piel / no piel) basado en backbones MobileNetV4 de la librería `timm`, exportado a ONNX para inferencia de baja latencia.

El repositorio incluye múltiples variantes organizadas por "mix" (datos de entrenamiento: `real`, `real_anime`, `all`) y por "tier" (tamaño de backbone y resolución: tiny, small, medium, big, huge, epic, unfathomable). La versión tiny ocupa 2,6 MB en fp16 y procesa una imagen en 15 ms, lo que la hace apta para filtrado en tiempo real sobre vídeo o capturas de pantalla. La relevancia actual radica en su relación rendimiento/tamaño: según la model card, supera en IoU a SAM 3.1 (0,965 frente a 0,931) con 1,3 M de parámetros frente a 848 M.

La licencia es propietaria (`kinkyraven-latex-1.0`), con una versión comercial posterior, Latex 2, disponible bajo contacto con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV4 (conv small / medium / large según tier) |
| Parametros totales | 1,3 M (tiny), 7,3 M (small), 30,3 M (medium y big) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16 y fp32 (exportación ONNX) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | kinkyraven-latex-1.0 (propietaria, "other") |
| Formato de pesos | ONNX |
| Pipeline | image-segmentation |
| Entrada | `images`, float32, 1x3xHxW, RGB 0-1, letterbox con gris 114 |
| Salida | `skin`, float32, 1x1xHxW, probabilidad 0-1 (piel > 0,5) |
| Resoluciones soportadas | 256 a 3840x2176 según tier |
| Tamano del repo | 4,4 GB |

## Arquitectura y entrenamiento

El modelo es un segmentador binario construido sobre backbones MobileNetV4 convolucionales de `timm` (`mobilenetv4_conv_small.e2400_r224_in1k`, `mobilenetv4_conv_medium.e500_r256_in1k` y `mobilenetv4_conv_large.e600_r384_in1k`), afinados para la tarea de segmentación de piel. La salida es un mapa de probabilidad por píxel del mismo tamaño que la entrada, con umbral 0,5 para la máscara final.

Los datos de entrenamiento se organizan en tres mixes: `real` (fotos, fotogramas de juego y capturas de pantalla), `real_anime` (añade personas dibujadas) y `all` (añade arte antropomórfico, donde el pelaje cuenta como piel). La model card no detalla el número de imágenes ni el pipeline de anotación. La definición de "piel" incluye labios, lengua, ojos, uñas, tatuajes, pezones, genitales y vello púbico; excluye pelo, ropa y joyería.

## Capacidades

- Segmentación binaria de piel por píxel con salida de probabilidad continua.
- Inferencia en tiempo real (15-30 ms por imagen según tier, en el hardware de referencia del autor).
- Soporte de múltiples resoluciones y relaciones de aspecto mediante letterbox.
- Variantes especializadas para contenido real, anime y arte antropomórfico.
- Detección robusta en negativos: 0,02%-0,37% de píxeles clasificados como piel en imágenes sin personas.
- No soporta tool calling, agentes, texto ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Moderación de contenido en directo: el modelo permite aplicar un desenfoque o superposición en tiempo real sobre retransmisiones, con latencia de 15-30 ms por fotograma y sin necesidad de GPU dedicada.
- Control parental en videojuegos: integrado en overlays que censuran automáticamente escenas con desnudez o contenido sensible durante partidas.
- Filtrado de vídeo en el navegador: al ocupar entre 2,6 y 60,5 MB en fp16, puede ejecutarse en WebAssembly/ONNX Runtime Web sobre el dispositivo del usuario.
- Censura de capturas de pantalla: procesado por lotes de capturas para ocultar piel antes de compartirlas o almacenarlas.
- Anonimización de imágenes médicas o de piel: generación de máscaras para eliminar regiones cutáneas en datasets antes de su publicación.
- Preprocesado para pipelines de visión: máscara de piel como entrada auxiliar para modelos de pose, reidentificación o estética.
- Segmentación de personajes en anime y arte: la variante `real_anime` o `all` permite aislar regiones de piel en ilustraciones.

## Benchmarks y rendimiento

IoU sobre imágenes reservadas (held-out) y porcentaje de píxeles marcados como piel en imágenes sin personas (Negatives):

| Mix | Tier | All | Studio | Amateur | COCO | Stock | Screenshots | Games | Anime | Anthro | Negatives |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Real | tiny | 0,892 | 0,965 | 0,915 | 0,702 | 0,750 | 0,757 | 0,509 | - | - | 0,24% |
| Real | small | 0,919 | 0,974 | 0,919 | 0,765 | 0,886 | 0,791 | 0,571 | - | - | 0,02% |
| Real | medium | 0,909 | 0,969 | 0,943 | 0,733 | 0,873 | 0,802 | 0,578 | - | - | 0,11% |
| Real | big | 0,917 | 0,968 | 0,936 | 0,756 | 0,874 | 0,864 | 0,597 | - | - | 0,03% |
| Real + Anime | small | 0,809 | 0,971 | 0,926 | 0,758 | 0,891 | 0,784 | 0,575 | 0,643 | - | 0,25% |
| Real + Anime | big | 0,818 | 0,976 | 0,941 | 0,660 | 0,902 | 0,859 | 0,590 | 0,659 | - | 0,11% |
| Everything | small | 0,750 | 0,972 | 0,906 | 0,762 | 0,883 | 0,804 | 0,549 | 0,646 | 0,613 | 0,29% |
| Everything | big | 0,765 | 0,972 | 0,943 | 0,692 | 0,893 | 0,873 | 0,611 | 0,660 | 0,643 | 0,13% |

Comparativa directa con SAM 3.1 (231 fotos de estudio):

| Modelo | IoU | ms/foto | Parámetros | Fichero |
|---|---|---|---|---|
| SAM 3.1 | 0,931 | 151 | 848 M | 3,5 GB |
| Latex v1 tiny | 0,965 | 15 | 1,3 M | 2,6 MB |
| Latex v1 small | 0,975 | 21 | 7,3 M | 14,6 MB |
| Latex v1 medium | 0,970 | 28 | 30,3 M | 60,5 MB |
| Latex v1 big | 0,968 | 30 | 30,3 M | 60,5 MB |

## Requisitos de hardware

- VRAM: inferior a 1 GB en todos los tiers; los ficheros van de 2,6 MB (tiny fp16) a 120,9 MB (big fp32).
- GPU recomendadas: cualquier GPU moderna o incluso CPU; no requiere A100/H100. Una RTX 4090 o similar está sobredimensionada para este modelo.
- Cabe en GPU de consumo, iGPU e incluso en CPU (los tiempos de 15-30 ms por imagen se obtienen sin hardware de datacenter según la model card).
- Despliegue: ONNX Runtime (Python, C++, Web, Mobile), integrable en pipelines con `onnxruntime`, `Pillow` y `numpy`. No hay soporte nativo en vLLM, llama.cpp u Ollama (no es un LLM).
- Latencia: 15 ms (tiny), 21 ms (small), 28 ms (medium), 30 ms (big) por foto según el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/resolución | Rendimiento (IoU estudio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Latex v1 | Segmentador de piel | 1,3-30,3 M | Hasta 3840x2176 | 0,965-0,975 | Propietaria | Hugging Face |
| SAM 3.1 | Segmentación promptable | 848 M | 1008 px | 0,931 | No disponible | No disponible |
| Latex 2 | Segmentador de piel | no disponible | no disponible | 0,896-0,928 (held-out general) | Comercial | Contacto con el autor |

SAM 3.1 es un modelo de segmentación general promptable, mucho mayor y más lento, mientras que Latex v1 está especializado y optimizado para baja latencia. Latex 2 es la versión comercial del mismo autor, con mejoras en detalles intrincados (encaje, bordes).

## Limitaciones y advertencias

- Licencia propietaria `kinkyraven-latex-1.0`: uso comercial restringido; hay que consultar el fichero LICENSE del repositorio.
- Riesgo de sesgo: el rendimiento cae notablemente en videojuegos (IoU 0,51-0,61) y en anime/antro (0,61-0,66) frente a fotos de estudio (0,96-0,97).
- En imágenes de COCO el IoU baja a 0,66-0,76, lo que indica menor robustez en escenas complejas con múltiples personas u oclusiones.
- Definición de "piel" amplia y no estándar (incluye ojos, uñas, tatuajes, genitales y vello púbico), lo que puede no encajar con usos no relacionados con moderación NSFW.
- El umbral de decisión (0,5) es fijo en la documentación; no se documenta calibración por caso de uso.
- No es un modelo de lenguaje: no tiene capacidades textuales, de razonamiento ni de agentes.
- La model card no documenta composición del dataset, número de imágenes ni proceso de anotación, lo que dificulta auditar sesgos.
- La versión v1 está superada por Latex 2 según el propio autor; para producción con requisitos de calidad conviene evaluar la versión comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kinkyrvn/latex
- Licencia: https://huggingface.co/kinkyrvn/latex/blob/main/LICENSE
- Producto Sub Control: https://subcontrol.kinkyraven.com/
- Contacto comercial (Latex 2): mailto:hey@kinkyraven.com
- Paper de referencia de MobileNetV4 (arXiv:2404.10518): https://arxiv.org/abs/2404.10518
