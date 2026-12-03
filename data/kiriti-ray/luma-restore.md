# Kiriti-Ray/luma-restore

## Resumen

LumaRestore es un modelo compacto de restauración de imágenes en color (RGB) orientado a la mejora de escenas con poca luz, desarrollado por Kiriti-Ray. Se trata de una red convolucional de tan solo 18.677 parámetros que reutiliza un único bloque de actualización compartido a lo largo de hasta tres pasadas iterativas, junto con un mecanismo de salida temprana adaptativa que decide cuándo detener el refinamiento. El modelo se entrena desde cero y se publica con licencia MIT.

El problema que aborda es el de la mejora de imágenes subexpuestas: parte de una imagen en condiciones de baja luminosidad y produce una versión restaurada con mayor exposición y detalle. La propuesta diferencial no es tanto la calidad absoluta como la eficiencia computacional: el modelo explora si un restaurador ligero puede ahorrar pasadas de refinamiento en imágenes que ya se han estabilizado, midiendo el cambio de salida en una rejilla de 4 × 4.

Es relevante en el contexto de despliegue en dispositivos con recursos limitados, ya que la inferencia se ejecuta en milisegundos y el modelo cabe holgadamente en cualquier hardware moderno. Los resultados publicados en la model card muestran, sin embargo, que una sola pasada fija obtiene el mejor PSNR (18,40 dB) en el conjunto de test, mientras que las políticas adaptativas quedan ligeramente por detrás en calidad media.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red convolucional con bloque de actualización compartido e inferencia iterativa (hasta 3 pasadas) |
| Parámetros totales | 18.677 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

LumaRestore aplica en primer lugar una elevación de exposición mediante raíz cuadrada y mantiene dos variables de estado entre etapas: un mapa espacial de ganancia logarítmica y un residuo aditivo de detalle RGB. Un pequeño bloque convolucional opera a media resolución y predice tres actualizaciones: un mapa de ganancia suavizado que modifica la exposición, un residuo RGB que modifica el detalle y una compuerta aprendida que limita la actualización de detalle en las sombras usando un prior de luminancia local. Los mismos pesos se reutilizan en cada etapa.

El entrenamiento se realizó desde cero con el conjunto LOL-v2 Real (689 pares originales, divididos en 609 para entrenamiento y 80 para validación por nombre de fichero; los 100 pares oficiales de test se evalúan a su resolución nativa de 600 × 400). Se usaron recortes alineados de 128 × 128, semilla fija, optimizador AdamW y la misma función de pérdida de imagen para el modelo iterativo y para una CNN de control de 17.595 parámetros. El modelo iterativo recibe supervisión profunda en las tres salidas con pesos de pérdida 0,20, 0,30 y 0,50. El checkpoint se selecciona por el mejor PSNR medio de validación a 224 píxeles de lado largo, y los umbrales de parada se calibran a resolución completa minimizando el número medio de etapas sujeto a un presupuesto de 0,15 dB de PSNR de validación respecto a tres etapas fijas. El entrenamiento se ejecutó en un MacBook Pro con Apple M5 Max.

La innovación principal es la política de salida temprana: se mide el cambio de salida en una rejilla de 4 × 4 y se usa el mayor cambio absoluto medio RGB de cualquier celda, de modo que una región activa pequeña puede mantener el refinamiento. Existe una segunda política que mide el cambio medio de toda la imagen. Ambas comparten pesos y se calibran por separado; los umbrales seleccionados fueron 0,295 (regional) y 0,265 (imagen completa), con un exponente gamma ajustado de 0,250.

## Capacidades

- Restauración de imágenes RGB con poca luz (image-to-image).
- Elevación de exposición controlada mediante mapa de ganancia espacial.
- Recuperación de detalle mediante residuo RGB aditivo.
- Control de ruido en sombras mediante compuerta aprendida basada en luminancia local.
- Inferencia iterativa configurable: una, dos o tres pasadas con los mismos pesos.
- Salida temprana adaptativa por región (rejilla 4 × 4) o por imagen completa.
- Ejecución en CPU/GPU de Apple vía Metal; el modelo es lo bastante pequeño para correr en cualquier dispositivo.
- No soporta tool calling, agentes, texto, visión semántica ni audio: es exclusivamente un restaurador de imagen.

## Casos de uso

- Fotografía móvil en condiciones de baja luz: integrar el modelo en el pipeline de cámara para aclarar capturas subexpuestas antes del guardado, dado que la latencia de una pasada es de aproximadamente 1,21 ms en Metal.
- Preprocesado para visión por computador: mejorar imágenes de cámaras de vigilancia o robótica nocturna antes de pasarlas a un detector o segmentador, reduciendo el coste frente a modelos de restauración de mayor tamaño.
- Edición fotográfica por lotes: procesar colecciones de imágenes oscuras con un modelo de 18.677 parámetros que cabe en memoria y se ejecuta en milisegundos por imagen.
- Aplicaciones embebidas y de borde: desplegar la restauración en dispositivos con recursos limitados (Raspberry Pi, móviles, cámaras IP) gracias al reducido número de parámetros y a la posibilidad de usar una sola pasada.
- Investigación en restauración iterativa: usar el modelo y sus scripts de evaluación como referencia reproducible para estudiar políticas de salida temprana y compromisos calidad-cómputo.
- Prototipado rápido de pipelines de mejora: al ser MIT y PyTorch puro, sirve como bloque base sobre el que experimentar con nuevas compuertas, pérdidas o políticas de parada.
- Generación de datos aumentados: aclarar imágenes oscuras de un dataset para aumentar la diversidad de iluminación en tareas de entrenamiento posteriores.

## Benchmarks y rendimiento

Resultados sobre los 100 pares oficiales de test (PSNR en RGB [0,1], SSIM con ventana gaussiana 11 × 11, latencias medidas en Metal con batch size 1):

| Método | PSNR (dB) | SSIM | Pasadas medias | Latencia mediana (ms) |
|---|---:|---:|---:|---:|
| Entrada con poca luz | 9,72 | 0,199 | 0,00 | — |
| Gamma ajustada en validación | 17,56 | 0,624 | 0,00 | 0,18 |
| CNN de una pasada | 17,88 | **0,689** | 1,00 | 0,62 |
| Bloque compartido, una pasada | **18,40** | 0,664 | 1,00 | 1,21 |
| Bloque compartido, dos pasadas | 17,26 | 0,642 | 2,00 | 1,62 |
| Bloque compartido, tres pasadas | 17,53 | 0,643 | 3,00 | 2,04 |
| Salida adaptativa regional | 18,35 | 0,663 | 1,02 | 1,71 |
| Salida adaptativa por imagen completa | 18,29 | 0,662 | 1,05 | 1,67 |

Observaciones publicadas: una pasada fija obtiene el mejor PSNR (18,40 dB); las pasadas adicionales reducen el PSNR medio en este split. La CNN de una pasada alcanza el mejor SSIM (0,689) y la menor latencia entre los modelos aprendidos (0,62 ms). La salida temprana regional promedia 1,02 pasadas (se detuvo tras una pasada en 98 imágenes y tras dos en 2) y mejora en 0,82 dB el PSNR de tres pasadas fijas (intervalo bootstrap pareado del 95 %: +0,64 a +1,00 dB). La diferencia entre las políticas regional y global fue de +0,06 dB (intervalo −0,07 a +0,18 dB).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia; el modelo tiene 18.677 parámetros y opera sobre imágenes de 600 × 400 a media resolución interna.
- GPU recomendadas: cualquier GPU moderna sirve; el autor midió latencias en Apple M5 Max con Metal. En GPU NVIDIA (RTX 4090, A100, H100) el modelo es trivial en términos de memoria y cómputo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU; también en dispositivos de borde.
- Opciones de despliegue: el repositorio proporciona un CLI de PyTorch (`python -m luma_restore.infer`) y el paquete instalable con `pip install -e .`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen de este tipo); sería necesario exportar a ONNX u otro runtime para producción.
- Latencia y throughput: latencia mediana de 1,21 ms (una pasada), 1,62 ms (dos pasadas) y 2,04 ms (tres pasadas) en Metal con batch size 1, excluyendo carga, transferencia de datos y cálculo de métricas. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | PSNR en LOL-v2 Real (test) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| LumaRestore (una pasada) | 18.677 | CNN iterativa con salida temprana | 18,40 dB | MIT | Hugging Face |
| CNN de control del mismo autor | 17.595 | CNN de una pasada | 17,88 dB | MIT (en el mismo repo) | Incluida en el proyecto |
| Gamma ajustada en validación | 0 | Transformación global | 17,56 dB | No aplica | Baseline trivial |
| GRUN (referencia citada) | No disponible | Separación iterativa iluminación/contenido | No disponible en la información proporcionada | No disponible | Paper arXiv |
| Restore, Assess, Repeat (CVPR 2026) | No disponible | Framework unificado de restauración iterativa | No disponible en la información proporcionada | No disponible | Paper CVPR |

No se dispone de cifras comparativas de los trabajos citados (GRUN, Restore Assess Repeat, Adaptive Low Light Enhancement) en la información proporcionada; la comparación numérica solo es posible frente a los baselines del propio proyecto.

## Limitaciones y advertencias

- El mejor PSNR se obtiene con una sola pasada fija; las pasadas adicionales y las políticas adaptativas no superan a la pasada única en calidad media en este split, lo que cuestiona el beneficio del mecanismo iterativo en su configuración actual.
- La división entrenamiento/validación se hizo por nombre de fichero, por lo que no se ha establecido la independencia de escenas dentro del split original; puede haber fuga de información entre conjuntos.
- El modelo se entrena y evalúa únicamente en LOL-v2 Real; no hay evidencia de generalización a otras cámaras, dominios o condiciones de ruido.
- No se documentan sesgos demográficos ni de contenido, pero al ser un modelo de imagen puede amplificar artefactos o ruido en regiones oscuras según el contenido.
- Riesgo de artefactos y de sobreaclarado en imágenes que ya están bien expuestas; el modelo está pensado para entradas subexpuestas.
- No se especifican limitaciones idiomáticas ni de contexto (no aplican), pero tampoco se documenta el comportamiento con imágenes en otros espacios de color distintos de RGB.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del dataset LOL-v2 Real si se redistribuyen datos o derivados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el tamaño del repo aparece como 0,0 GB; la madurez y el soporte de la comunidad son mínimos.
- Las latencias publicadas son específicas de Apple Metal y no se extrapolan directamente a otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiriti-Ray/luma-restore
- Paper GRUN (citado): https://arxiv.org/abs/2611.31690
- Paper Restore, Assess, Repeat (CVPR 2026): https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_Restore_Assess_Repeat_A_Unified_Framework_for_Iterative_Image_Restoration_CVPR_2026_paper.pdf
- Paper Adaptive Low Light Enhancement: https://arxiv.org/abs/2504.00400
- Dataset LOL-v2 Real (autores): https://github.com/flyywh/CVPR-2020-Semi-Low-Light
- Mirror del dataset (revisión fijada): https://huggingface.co/datasets/okhater/lolv2-real/tree/db2979107f7c22d372c6e4f1b06fd6203069af0a
