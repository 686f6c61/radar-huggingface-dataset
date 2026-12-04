# byoussef/DepthPro2-litert

## Resumen

Depth Pro 2 es un modelo de estimación de profundidad monocular desarrollado por Apple, y esta ficha describe la conversión no oficial a LiteRT (`.tflite`) publicada por el usuario byoussef. El modelo original estima profundidad métrica (en metros) a partir de una sola imagen o fotograma, y esta conversión lo empaqueta para ejecutarse sobre GPU mediante LiteRT, tanto en navegador con WebGPU a través de LiteRT.js como en Python con `ai-edge-litert`.

La relevancia de esta publicación no está en la arquitectura del modelo base, sino en el formato de despliegue: ofrece variantes de cuatro tamaños (S, B, L y H+) más un modelo auxiliar de campo de visión, cada una en versión para foto y para vídeo. Las variantes de vídeo incorporan un estado recurrente que procesa los tres fotogramas anteriores, lo que reduce el parpadeo temporal de la profundidad entre fotogramas consecutivos.

El paquete ocupa 11,3 GB en el repositorio, aunque los ficheros individuales van desde 95 MB (modelo de campo de visión) hasta 3490 MB (H+ para foto). La entrada estándar es un tensor float32 de forma (1, 3, 480, 854) con RGB en el rango [0, 1], y la salida es un mapa de profundidad inversa de (1, 480, 854). La licencia es Apple AMLR, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de estimación de profundidad monocular; conversión a LiteRT/TFLite) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 480x854 px) |
| Tipos de cuantización | float16 (por defecto en GPU con `shader-f16`), float32 (forzable con `precision: 'fp32'` / `enforce_f32`); variantes de vídeo con sufijo `_w4` |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | Apple AMLR (`apple-amlr`), enlace en el repo del modelo base |
| Formato de pesos | `.tflite` (LiteRT), variantes para foto y para vídeo |
| Resolución de entrada | 480x854 (foto y vídeo); modelo de campo de visión: 864x480 recortado a 832 columnas centrales |
| Salida | `inverse_depth` (1, 480, 854); profundidad en metros = `f_px / (854 * inverse_depth)` |
| Tamaños disponibles | S (98 MB foto), B (387 MB), L (1337 MB), H+ (3490 MB), campo de visión (95 MB) |
| Aceleración | GPU vía LiteRT (WebGPU en navegador, GPU en Python) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Depth Pro 2 en la documentación proporcionada; la model card de esta conversión se centra exclusivamente en el formato de despliegue y en las interfaces de entrada/salida. Tampoco se detallan los datos de entrenamiento, el número de tokens (no aplica en un modelo de visión) ni si hubo fases de ajuste fino con RLHF o DPO, que en cualquier caso no serían el mecanismo habitual para un estimador de profundidad.

La innovación técnica destacable de esta publicación es el diseño de las variantes de vídeo: además del fotograma actual, aceptan un estado compuesto por cuatro tensores (`valid`, `keys`, `values`, `prefixes`) que representa la memoria de los fotogramas anteriores, y devuelven el estado siguiente (`next_valid`, `next_keys`, `next_values`, `next_prefixes`). El modelo mira los tres fotogramas previos, lo que reduce el parpadeo de la profundidad. El estado se inicializa a ceros y se encadena fotograma a fotograma, permaneciendo en la GPU en el flujo de navegador. Adicionalmente, el modelo de campo de visión estima los ángulos horizontal y vertical en grados para fotos sin distancia focal conocida, permitiendo calcular `f_px = 0.5 * 480 / tan(vertical / 2)`.

## Capacidades

- Estimación de profundidad métrica monocular a partir de una imagen RGB, con salida en metros tras aplicar la fórmula de conversión con la distancia focal.
- Estimación de profundidad en vídeo con reducción de parpadeo temporal gracias al estado recurrente de tres fotogramas.
- Estimación del campo de visión (horizontal y vertical) para imágenes sin metadatos de distancia focal.
- Ejecución en navegador mediante LiteRT.js sobre WebGPU (Chrome y Firefox).
- Ejecución en Python con `ai-edge-litert` y aceleración GPU.
- Cuatro niveles de calidad/velocidad (S, B, L, H+): los modelos mayores son más nítidos y más lentos.
- Precisión configurable: float16 por defecto en GPU con soporte `shader-f16`, float32 forzable.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Efecto bokeh o desenfoque de fondo en aplicaciones web: cargando el modelo S o B en el navegador con LiteRT.js y WebGPU, se obtiene un mapa de profundidad por fotograma que permite separar primer plano y fondo en tiempo real sin backend.
- Reconstrucción 3D y escaneo de interiores: a partir de la profundidad métrica en metros y del campo de visión estimado, se pueden generar nubes de puntos o mallas para visores web o pipelines de fotogrametría.
- Realidad aumentada en el navegador: la profundidad por fotograma de cámara permite ocluir objetos virtuales detrás de elementos reales; las variantes de vídeo reducen el parpadeo que rompería la ilusión.
- Procesado de vídeo en local para edición: el estado recurrente de tres fotogramas hace viable aplicar profundidad coherente a clips sin infraestructura de servidor, útil en herramientas de edición o postproducción ligeras.
- Robótica y vehículos de bajo coste: ejecutando en Python sobre GPU embebida, el modelo ofrece profundidad métrica a 480x854 para navegación o evitación de obstáculos donde no se dispone de sensores de profundidad dedicados.
- Accesibilidad y descripción de escenas: la profundidad estimada puede alimentar sistemas que describan la disposición espacial de una escena (qué está delante y qué detrás) a partir de una sola foto.
- Preprocesado para modelos generativos: mapas de profundidad como condicionamiento en pipelines de generación de imagen (ControlNet y similares) ejecutados en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los ficheros da una cota inferior (98 MB para S hasta 3490 MB para H+ en foto).
- LiteRT.js aborta cuando acumula aproximadamente 700 MB de modelos en memoria; conviene liberar modelos con `model.delete()` antes de compilar el siguiente.
- En navegador solo cargan de forma fiable S y B; L y H+ no cargan en LiteRT.js 2.6.0 porque copia el fichero completo a la memoria WebAssembly y aborta. Para L y H+ hay que usar Python.
- GPU recomendadas: no disponible de forma explícita; se requiere una GPU con soporte WebGPU (Chrome o Firefox) para el flujo de navegador y una GPU compatible con LiteRT para Python. Safari 27.2 devuelve profundidad incorrecta.
- Cabe en GPU de consumo: previsiblemente sí para S y B (ficheros de 98 y 387 MB), aunque no se confirma en la documentación.
- Opciones de despliegue: LiteRT.js sobre WebGPU en navegador; `ai-edge-litert` con `HardwareAccelerator.GPU` en Python.
- Latencia y throughput: no disponibles; la model card solo indica cualitativamente que los modelos mayores son más lentos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros estimadores de profundidad monocular, por lo que no es posible establecer una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- Conversión no oficial: el autor no está afiliado a Apple y Apple no respalda esta publicación.
- Licencia Apple AMLR: es necesario revisar el enlace de licencia del modelo base antes de cualquier uso comercial; la licencia figura como "other" con nombre `apple-amlr`.
- Resolución de entrada fija de 480x854; no se documenta soporte para otras resoluciones.
- L y H+ no funcionan en LiteRT.js 2.6.0; quedan restringidos a ejecución fuera del navegador.
- Safari 27.2 produce profundidad incorrecta; el soporte de navegador se limita a Chrome y Firefox.
- El modelo de campo de visión debe ejecutarse siempre en float32: en float16 la distancia focal se desvía hasta un 2%.
- La gestión de memoria en navegador es frágil: superar unos 700 MB de modelos provoca abortos.
- No se documentan sesgos, tasas de alucinación ni comportamiento en condiciones de iluminación adversas; al ser un modelo de visión, los errores se manifiestan como profundidad incorrecta, no como texto inventado.
- No se especifican los idiomas soportados ni metadatos de entrenamiento, lo que dificulta evaluar su robustez fuera de los escenarios de demostración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byoussef/DepthPro2-litert
- Modelo base: https://huggingface.co/apple/DepthPro2
- Demo en Spaces: https://huggingface.co/spaces/byoussef/DepthPro2-WebGPU
- Licencia del modelo base: https://github.com/apple-aiml-research/ml-depth-pro-2/blob/main/LICENSE_MODEL
- LiteRT.js (documentación): https://ai.google.dev/edge/litert/web
- Paquete LiteRT.js en CDN: https://cdn.jsdelivr.net/npm/@litertjs/core@2.6.0/+esm
- Referencia arXiv citada en los tags: arxiv:2611.26603 (no verificada en la información disponible)
