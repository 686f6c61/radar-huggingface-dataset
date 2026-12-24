# haiping/FlexGlue-velox

## Resumen

FlexGlue-velox es una conversión al formato `.vi` propio del motor velox del modelo FlexGlue (release v0.1, 6 capas de matcher), desarrollado por el laboratorio Computer Vision and Geometry Lab y empaquetado aquí por el usuario haiping. Resuelve el problema de matching de imágenes: dado un par de fotos, devuelve los puntos clave que tienen en común como listas de coordenadas en píxeles `[x0, y0, x1, y1]`.

La arquitectura se apoya en un backbone DINOv3 ConvNeXt-B con cabezas de matcher y descriptor, y el paquete se distribuye en dos variantes: `flexglue_v2.vi` (capas del matcher en FP8, resto en BF16, 213 MB) y `flexglue.vi` (todo BF16, 243 MB). Según la model card, sobre una RTX 5090 procesa un par de imágenes en 14 ms y 16 ms respectivamente, y describir una imagen lleva unos 7 ms.

El modelo es experimental y no se ha reentrenado: la única modificación respecto al original es el formato de archivo y la precisión de almacenamiento. Su licencia es mixta y restrictiva: el backbone DINOv3 se rige por la DINOv3 License (que limita su uso) y las cabezas por MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ConvNeXt-B con cabezas de matcher (6 capas) y descriptor; inferencia mediante motor velox |
| Parametros totales | No disponible (tamaño del repo: 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 en capas del matcher y BF16 en el resto (`flexglue_v2.vi`); BF16 completo (`flexglue.vi`) |
| Idiomas soportados | No disponible (modelo de visión, no de texto) |
| Licencia | Mixta: DINOv3 License para el backbone y MIT para las cabezas del matcher (`dinov3-license-and-mit`) |
| Formato de pesos | `.vi` (formato propio del motor velox) |

## Arquitectura y entrenamiento

FlexGlue combina un backbone DINOv3 ConvNeXt-B con 6 capas de matcher y cabezas de descriptor. Su tarea es la detección de correspondencias entre pares de imágenes: el endpoint `/v1/image-match` devuelve, por cada par, una lista de puntos `[x0, y0, x1, y1]` en píxeles, con un parámetro `max_points` ajustable (el ejemplo de la model card usa 1500 puntos).

Esta conversión no implica reentrenamiento de pesos, según la model card. Los únicos cambios introducidos son el formato de archivo (`.vi` para velox) y la precisión de almacenamiento: en `flexglue_v2.vi` las capas del matcher se guardan en FP8 y el resto en BF16, mientras que `flexglue.vi` mantiene todo en BF16. No se han publicado detalles sobre datos de entrenamiento, número de tokens ni procedimiento de alineación.

## Capacidades

- Matching de imágenes por puntos clave: encuentra correspondencias entre dos fotografías y devuelve coordenadas en píxeles.
- Detección de puntos clave (`keypoint-detection`, según el pipeline del repo).
- Endpoint HTTP en velox (`POST /v1/image-match`) con parámetros `images`, `pairs` y `max_points`.
- Rendimiento: 14 ms por par en RTX 5090 con la variante FP8/BF16 y 16 ms con BF16; unos 7 ms por descripción de imagen.
- Equivalencia de resultados: la model card indica que, sobre 343 pares de fotos, ambas versiones dan los mismos veredictos dentro de la variabilidad de intercambiar las dos fotos.
- No soporta texto, tool calling ni capacidades multilingües.

## Casos de uso

- Verificación de lugares fotográficos: dado un par de imágenes, el modelo devuelve puntos candidatos que después se validan geométricamente (por ejemplo, con una matriz fundamental y MAGSAC) antes de afirmar que muestran el mismo lugar. Es adecuado por su baja latencia (14 ms/par) y su salida directa en píxeles.
- Pipeline de reconstrucción 3D: las correspondencias entre fotos alimentan la estimación de pose o el levantamiento de estructuras; el parámetro `max_points` permite ajustar la densidad de puntos candidatos al coste del paso posterior.
- Deduplicación y detección de duplicados en catálogos de imágenes: comparar pares de fotos de un archivo para detectar copias o similares, procesando lotes con el endpoint de velox.
- Emparejamiento en aplicaciones de fotografía (por ejemplo, emparejar fotos de viaje por ubicación): el modelo propone correspondencias y un módulo de validación geométrica decide.
- Servicios de geolocalización visual: combinar las correspondencias del modelo con bases de referencia para localizar imágenes, aprovechando que el modelo es una pieza de un pipeline más amplio y no un detector de lugares por sí solo.
- Investigación y prototipos de matching con DINOv3: cuantización FP8 (213 MB) facilita desplegar el pipeline en una GPU de consumo para experimentación, manteniendo una variante BF16 para comparar precisión.
- Evaluación comparativa de matchers: las dos variantes publicadas permiten medir el impacto de FP8 frente a BF16 con la misma infraestructura y el mismo motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos numéricos ofrecidos son de latencia y no de exactitud: 14 ms por par en RTX 5090 con `flexglue_v2.vi` y 16 ms con `flexglue.vi`, y aproximadamente 7 ms para describir una imagen. También se menciona una comparación sobre 343 pares de fotos con los mismos veredictos entre versiones, sin cifras de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de archivo (213 MB y 243 MB) el modelo es pequeño, pero el autor no publica consumo de memoria.
- GPU de referencia del autor: RTX 5090, con las latencias indicadas (14 ms y 16 ms por par).
- Compatibilidad con GPU de consumo: no se documenta en la model card; no hay datos de latencia en otras tarjetas.
- Despliegue: motor velox 0.3.1 con el parche #352 o posterior, arrancado con `--flexglue-artifact flexglue_v2.vi`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato `.vi` es específico de velox).
- Latencia y throughput: 14 ms/par (v2, FP8/BF16) y 16 ms/par (v1, BF16) en RTX 5090; 7 ms por descripción de imagen. Throughput no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlexGlue-velox (`flexglue_v2.vi`) | No disponible | No disponible | 14 ms/par en RTX 5090 | DINOv3 + MIT | Hugging Face (este repo) |
| FlexGlue-velox (`flexglue.vi`) | No disponible | No disponible | 16 ms/par en RTX 5090 | DINOv3 + MIT | Hugging Face (este repo) |
| Alternativas de matching de imágenes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Resultados candidatos: la model card advierte que las correspondencias devueltas son candidatas y deben verificarse geométricamente (por ejemplo, con una matriz fundamental y MAGSAC) antes de concluir que dos fotos muestran el mismo lugar.
- Licencia restrictiva del backbone: DINOv3 ConvNeXt-B se distribuye bajo la DINOv3 License, que restringe su uso; usar o redistribuir el archivo implica aceptar sus términos. Las cabezas del matcher son MIT.
- El modelo es experimental (release v0.1 de FlexGlue).
- No se han reentrenado pesos: cualquier limitación del FlexGlue original se hereda.
- Requiere una versión específica de velox (0.3.1 con el parche #352 o posterior); no hay soporte documentado para otros motores de inferencia.
- No hay datos de sesgos, alucinación, idiomas ni rendimiento fuera de la RTX 5090.
- No hay información sobre uso comercial más allá de las dos licencias citadas; conviene revisar ambos ficheros de licencia antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/haiping/FlexGlue-velox
- Proyecto FlexGlue: https://github.com/cvg/flexglue
- Licencia DINOv3: https://huggingface.co/haiping/FlexGlue-velox/blob/main/DINOv3_LICENSE.md
- Licencia MIT de las cabezas de FlexGlue: https://huggingface.co/haiping/FlexGlue-velox/blob/main/LICENSE-FlexGlue-MIT
