# AndreBurnt/stos-9um-3d-ink

## Resumen

Lift9 es un conjunto de pesos ajustados (fine-tunes) del modelo `scrollprize/stos` para deteccion de tinta en tomografias 3D de rollos de papiro carbonizados del Vesuvius Challenge (Herculano). El autor, AndreBurnt, publica cuatro checkpoints de aproximadamente 102 MB cada uno que funcionan como sustitucion directa ("drop-in") en el pipeline de inferencia `stos.infer` de `ScrollPrize/villa` sin modificar codigo: basta cambiar `--checkpoint`.

El modelo trabaja a resolucion nativa de 9 µm sobre volumenes de tomografia computarizada 3D, y su aportacion principal es el ajuste fino sobre dos y tres rollos (Tier-2 mas replay y ranking) para mejorar la generalizacion a rollos no vistos. Los resultados publicados muestran mejoras estadisticamente significativas frente al `stos-25.57m` base en el rollo retenido `PHerc0841` (band-max 0.5821 frente a 0.5453; between-core 0.6184 frente a 0.5374) y en el segundo rollo no visto `PHerc1447` (0.547 frente a 0.523).

Es relevante porque demuestra que pesos de 102 MB pueden ejecutarse en una GPU consumer (verificado en Colab Tesla T4 en 23,7 s y 2,28 GB de RSS pico) o incluso en CPU (menos de un minuto y 1,6-2,5 GB de RAM en un equipo de 8 nucleos), lo que baja drasticamente la barrera para experimentar con lectura de rollos en el Vesuvius Challenge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal 3D de deteccion de tinta basada en `scrollprize/stos` (arquitectura exacta no disponible en la informacion) |
| Parametros totales | 25,57 M (referencia `stos-25.57m` sobre la que se ajusta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision 3D sobre volumenes CT; ventana definida por el `--bbox` de inferencia) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en punto flotante `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (dos variantes: formato drop-in para `villa` `stos.infer` y formato evaluador Lift9) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `scrollprize/stos` (25,57 M de parametros) orientado a la deteccion de tinta en volumenes de tomografia 3D a 9 µm. Los pesos se entrenan con objetivos de destilacion a partir de mapas 2,4 µm de `stos` y etiquetas `reader-v2-labels` con licencia MIT, segun la confirmacion de los organizadores del Vesuvius Challenge del 10 de diciembre de 2026. El ajuste se realiza sobre dos rollos Tier-2 (`v8b`, release principal) y tres rollos (`v11a`, que anade `PHerc0009B`), con tecnicas de replay y ranking.

Un detalle tecnico destacable es que los 52 tensores `film.2.weight` estan a cero, de modo que el modelo no necesita flag de espaciado y produce `max |diff| = 0.0` frente al evaluador al ejecutarse con `--bbox`, `--tifxyz` y `--max-ram-gb` (PR #2887). Se documento tambien un experimento negativo de destilacion 2,5D→3D (`v12`, no publicado): fusionar mapas oficiales 2,5D `scrollprize/ink_9um` al 50/50 con los objetivos 3D de `stos` a 2,4 µm empataba con `v11a` en `PHerc1447` (0,5432, Holm p = 1,00) y empeoraba en `PHerc0841` (0,5563, −2,6 frente a `v8b`), por lo que se recomienda mantener `v8b` y `v11a`.

## Capacidades

- Deteccion de tinta en volumenes de tomografia 3D de papiro carbonizado a resolucion nativa de 9 µm.
- Inferencia sobre recortes arbitrarios mediante `--bbox` y sobre superficies segmentadas mediante `--tifxyz`.
- Compatibilidad directa con el pipeline `vesuvius.ink_detection.stos.infer` de `ScrollPrize/villa`, incluyendo `--max-ram-gb`.
- Ejecucion en GPU consumer (Colab T4) y en CPU sin cambios de codigo.
- Salida en OME-Zarr de probabilidad de tinta 3D.
- No dispone de capacidades linguisticas, de generacion de texto, tool calling ni agentes: es un modelo de vision 3D especializado.

## Casos de uso

- Lectura de rollos del Vesuvius Challenge: sustituir el checkpoint base de `stos.infer` por `stos_9um_v8b_ema.pt` para obtener predicciones de tinta con mejor between-core en `PHerc0841` (0,6184 frente a 0,5374) sin tocar el pipeline.
- Evaluacion comparativa de metodos de segmentacion: usar los pesos en formato evaluador Lift9 (`lift9_v8b_ema_release.pt`) para reproducir los resultados publicados con bootstrap pareado de 2.000 muestras sobre bloques de 64³.
- Experimentacion en recursos limitados: ejecutar la demo de Colab en T4 (23,7 s, 2,28 GB pico) o en CPU de 8 nucleos (menos de un minuto, 1,6-2,5 GB de RAM) para validar recortes de 256³ de `PHerc0841` antes de lanzar inferencias completas.
- Generalizacion a rollos nuevos: emplear `v11a`, entrenado con tres rollos, cuando el objetivo sea un rollo no visto como `PHerc1447`, donde obtiene 0,547 frente a 0,537 de `v8b`.
- Reproduccion de verificaciones de la comunidad: reconstruir el conjunto de puntos de `PHerc0841` a 9,366 µm y comprobar los recuentos por segmento (30.905 / 18.750 / 10.558; 60.213 en total).
- Integracion en pipelines de investigacion con presupuesto de memoria: usar `--max-ram-gb` y recortes con margen de al menos un chunk (128 voxeles) alrededor del `--bbox` para evitar lecturas en cero de chunks ausentes en Zarr locales parciales.

## Benchmarks y rendimiento

Protocolo oficial `256³` Blend, bootstrap pareado de 2.000 muestras sobre bloques de 64³:

| Modelo | PHerc0841 band-max | PHerc0841 between-core | PHerc1447 (w058 + w060, 443.226 pts) |
|---|---|---|---|
| Base `stos-25.57m` | 0,5453 | 0,5374 | 0,523 |
| `v8b` (principal) | 0,5821 (+3,7 [-0,1, +7,6], p = 0,029) | 0,6184 (+8,1 [+2,3, +13,9], p = 0,002) | 0,537 (p = 0,0625) |
| `v11a` (tres rollos) | 0,5873 (+4,2 [-0,2, +8,6], p = 0,0295) | 0,6158 (+7,8 [+1,9, +13,9], p = 0,0055) | 0,547 (+2,4, Holm p = 0,018) |
| `v12` (ablacion negativa, no publicada) | — | — | 0,5432 (Holm p = 1,00); en PHerc0841 0,5563 (−2,6 frente a `v8b`) |

Referencia de lector de superficie 2D sobre `PHerc1447`: 0,836.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan unos 102 MB; el consumo medido es de 2,28 GB de RSS pico en GPU (Colab Tesla T4) y 1,6-2,5 GB de RAM pico en CPU para recortes de 256³.
- GPU recomendadas: verificada en Tesla T4 (Colab); por tamano de pesos y memoria, cualquier GPU con al menos 3-4 GB de VRAM deberia ser suficiente, aunque no se publican pruebas en otras tarjetas.
- Cabe en GPU consumer: si, verificado en Tesla T4; tambien funciona en CPU de 8 nucleos y 16 GB de RAM sin GPU.
- Opciones de despliegue: `ScrollPrize/villa` (`vesuvius.ink_detection.stos.infer`), demo de Colab incluida, y contenedor Docker y scripts de entrenamiento/evaluacion en el repositorio de GitHub.
- Latencia y throughput: 23,7 s de tiempo total con `--batch-size 2` en T4 para un recorte de 256³ de `PHerc0841`; menos de un minuto en CPU de 8 nucleos. No se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / contexto | Rendimiento en PHerc0841 (between-core) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stos-25.57m` base | 25,57 M | 2,4 µm (objetivos de destilacion) | 0,5374 | No disponible en la informacion | Disponible via `scrollprize/stos` |
| Lift9 `v8b` | 25,57 M | 9 µm nativo | 0,6184 | MIT | Hugging Face y GitHub |
| Lift9 `v11a` | 25,57 M | 9 µm nativo | 0,6158 (y 0,547 en PHerc1447) | MIT | Hugging Face y GitHub |
| `scrollprize/ink_9um` (2,5D oficial) | No disponible | 9 µm | No disponible | No disponible en la informacion | Disponible |
| Lector de superficie 2D (referencia) | No disponible | 2D | No disponible | No disponible | Referencia comparativa (0,836 en PHerc1447) |

## Limitaciones y advertencias

- Es un modelo especializado en deteccion de tinta en CT de papiro; no sirve para tareas de texto, codigo ni vision general.
- En `PHerc1447`, la mejora de `v8b` sobre la base no alcanza significacion estadistica (p = 0,0625); solo `v11a` la obtiene (Holm p = 0,018).
- El experimento `v12` muestra que mezclar objetivos 2,5D oficiales con los 3D empeora el rendimiento; no se recomienda reconstruir esa variante.
- Al leer Zarr locales parciales, los chunks ausentes se leen como ceros sin aviso: hay que dejar al menos un chunk (128 voxeles) de margen alrededor del `--bbox` para reproducir los resultados de S3.
- La licencia MIT depende de la elegibilidad confirmada por los organizadores del Vesuvius Challenge para los objetivos de destilacion 2,4 µm y `reader-v2-labels`; conviene revisar los terminos del reto para usos derivados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y la model card no documenta composicion completa del dataset de entrenamiento ni hiperparametros.
- La arquitectura interna y los tipos de cuantizacion no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AndreBurnt/stos-9um-3d-ink
- Repositorio GitHub (codigo, scripts, Dockerfile, JSONs de resultados): https://github.com/andreBurnt/stos-9um-3d-ink
- Demo de Colab: https://colab.research.google.com/github/andreBurnt/stos-9um-3d-ink/blob/main/notebooks/colab_demo_stos_9um.ipynb
- Modelo base: `scrollprize/stos` (referenciado en la model card)
- Pipeline de inferencia: `ScrollPrize/villa` (`vesuvius.ink_detection.stos.infer`, PR #2887)
