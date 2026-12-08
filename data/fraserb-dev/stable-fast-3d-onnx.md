# FraserB-dev/stable-fast-3d-onnx

## Resumen

Stable Fast 3D ONNX es una exportación a formato ONNX de las redes neuronales del modelo Stable Fast 3D de Stability AI, realizada por el usuario FraserB-dev. El objetivo no es otro que permitir la reconstrucción de mallas 3D a partir de una única imagen en dispositivos con recursos limitados, como teléfonos móviles, mediante onnxruntime-web y WebGPU. Para ello, el autor ha troceado la red de generación de triplanos en varios ficheros que se ejecutan secuencialmente, de forma que ningún tensor intermedio supere los 64 MB y cada buffer de GPU móvil (limitado a 128 MB) pueda alojarlo.

El paquete contiene únicamente las redes neuronales en fp16 (look, shape y decoder); no incluye el postprocesado de malla (marching tetrahedra), el desplegado UV ni el horneado de texturas, por lo que el resultado es una representación triplanar y consultas de densidad/color, no un fichero de malla listo para usar. El repositorio ocupa 5,0 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

Es relevante porque demuestra una vía práctica para llevar image-to-3D a inferencia en navegador o en dispositivo, algo poco habitual con modelos de esta familia, y porque documenta una estrategia de particionado de atención y fusión de tokens que puede reutilizarse en otras exportaciones ONNX de redes con atención sobre muchos tokens. La licencia es la Stability AI Community License, que impone condiciones específicas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de imagen a triplano (heredero de LRM/Stable Fast 3D), exportado a ONNX en fp16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa una imagen de 512x512 y 1297 tokens visuales) |
| Tipos de cuantizacion | fp16 en pesos; entradas y salidas en float32 |
| Idiomas soportados | no disponible (modelo de visión, sin interfaz de texto) |
| Licencia | Stability AI Community License (license_name: stabilityai-ai-community) |
| Formato de pesos | ONNX (look_fp16, shape_fp16, shape_prep_fp16, shape_block0-3_fp16, shape_out_fp16, decoder_fp16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Stable Fast 3D: un codificador de imagen que produce 1297 tokens de 1024 dimensiones, seguido de un transformer que genera un triplano de 3x40x384x384 y un decodificador que, dado un punto 3D, devuelve densidad, offset, color y normal. La exportación ONNX respeta esa estructura pero la reorganiza: `look_fp16.onnx` recibe la imagen RGB de 512x512 compuesta sobre gris 0.5 y emite los tokens; `shape_fp16.onnx` convierte esos tokens en el triplano completo (requiere unos 4 GB de memoria de GPU); y la variante particionada (`shape_prep_fp16`, `shape_block0` a `shape_block3`, `shape_out_fp16`) ejecuta la misma red por bloques, con la atención procesada de 2 cabezas en 2 cabezas y un lote de consultas a la vez, y los tokens del triplano fusionados en 8 lotes, de modo que ningún tensor intermedio supere los 64 MB. La cámara por defecto de SF3D (campo de visión de 40 grados, distancia 1,6) está incorporada en `look`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni si hubo RLHF o DPO; esos datos corresponden al modelo original de Stability AI y no se detallan en la model card de esta exportación. La innovación técnica destacable es precisamente el particionado descrito: trocear atención y fusión de tokens para encajar en límites de buffer de GPU móvil, ejecutando los ficheros en orden y uno a uno. El autor reporta que, frente al modelo PyTorch original sobre una misma imagen, el error medio del triplano es de 0,003 y el error máximo de color de 0,06.

## Capacidades

- Reconstrucción 3D a partir de una única imagen RGB de 512x512, en formato de triplano más consultas de densidad, offset, color y normal por punto.
- Inferencia en dispositivo y en navegador mediante onnxruntime-web con WebGPU, gracias al particionado en ficheros de menos de 64 MB por tensor intermedio.
- Ejecución por bloques con control de memoria: permite cargar una parte de la red cada vez en GPUs con buffers de 128 MB.
- Extracción de tokens visuales (1297 tokens de 1024 dimensiones) reutilizables para otras cabezas o pipelines.
- Consulta de geometría y apariencia en puntos arbitrarios dentro del rango ±0,87, lo que habilita muestreo propio y mallado externo.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No incluye visión de alto nivel (captioning, VQA) ni audio.

## Casos de uso

- Reconstrucción 3D en el navegador: integrar los ficheros ONNX en una aplicación web con onnxruntime-web y WebGPU para que el usuario suba una foto y obtenga un triplano y muestras de densidad/color sin enviar la imagen a un servidor, lo que reduce latencia y preserva la privacidad.
- Escaneo 3D desde el móvil: ejecutar `look`, `shape_prep`, `shape_block0` a `3` y `shape_out` de forma secuencial en un teléfono de gama alta, cargando un fichero cada vez para respetar el límite de 128 MB por buffer.
- Prototipado de pipelines de assets 3D: usar el triplano generado como entrada a un mallador propio (marching tetrahedra con umbral 10, como en el original) y a un desplegado UV y horneado de texturas externos, ya que el paquete no los incluye.
- Investigación en compresión y particionado de modelos: reutilizar la estrategia de atención por lotes de consultas y fusión de tokens en 8 lotes como referencia para exportar otras redes con atención sobre muchos tokens a ONNX.
- Generación de contenido para comercio electrónico: a partir de una foto de producto, obtener una representación 3D consultable para vistas previas interactivas en web, aceptando que el mallado y las texturas se resuelven fuera del modelo.
- Validación de equivalencia numérica: comparar las salidas ONNX con las del modelo PyTorch original usando las métricas reportadas (error medio de triplano 0,003, error máximo de color 0,06) como test de regresión en un pipeline de exportación.
- Demostraciones educativas de image-to-3D: mostrar en un taller cómo una red de triplanos puede ejecutarse por bloques en hardware modesto, con la cámara de 40 grados y distancia 1,6 ya incorporada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la comparación con el modelo PyTorch original sobre una imagen: error medio del triplano de 0,003 y error máximo de color de 0,06. No se reportan latencias ni throughput.

## Requisitos de hardware

- `shape_fp16.onnx` en un solo fichero requiere aproximadamente 4 GB de memoria de GPU.
- La variante particionada (`shape_prep`, `shape_block0` a `3`, `shape_out`) está diseñada para GPUs con buffers de como máximo 128 MB por asignación, típicas de móviles; ningún tensor intermedio supera los 64 MB.
- En consumer GPU de escritorio (RTX 3060 12 GB, RTX 4090 24 GB) cabe con holgura la versión de un solo fichero; en GPUs integradas o móviles conviene la versión particionada.
- Despliegue previsto: onnxruntime-web con WebGPU en navegador; también es posible onnxruntime nativo en escritorio o servidor.
- No se proporcionan datos de latencia ni de throughput; el rendimiento dependerá del backend WebGPU y del número de consultas de decodificador.
- El decodificador (`decoder_fp16.onnx`) se invoca con N puntos en ±0,87 y devuelve densidad, offset, color y normal por punto, por lo que el coste escala con N.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Salida | Licencia | Formato |
|---|---|---|---|---|---|
| FraserB-dev/stable-fast-3d-onnx | no disponible | imagen 512x512, 1297 tokens | triplano, densidad, color, normal | Stability AI Community License | ONNX fp16 |
| stabilityai/stable-fast-3d (original) | no disponible | imagen 512x512 | malla con UV y texturas | Stability AI Community License | PyTorch |
| Otros image-to-3D de la familia LRM/TripoSR | no disponible | imagen única | malla | variable | PyTorch/ONNX |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada. La diferencia principal frente al original es el formato ONNX particionado y la ausencia de mallado, UV y horneado de texturas.

## Limitaciones y advertencias

- Solo contiene las redes neuronales: no incluye marching tetrahedra (umbral 10), desplegado UV ni horneado de texturas, por lo que no produce una malla lista para usar.
- La salida es un triplano y consultas por punto; el usuario debe implementar el mallado y el muestreo.
- El decodificador solo es válido para puntos dentro de ±0,87; fuera de ese rango el comportamiento no está garantizado.
- La cámara está fijada (40 grados de campo de visión, distancia 1,6) e incorporada en `look`, lo que limita el encuadre de las imágenes de entrada.
- La entrada debe ser una imagen RGB de 512x512 compuesta sobre gris 0.5; no se documenta el preprocesado más allá de eso.
- No hay información sobre sesgos, riesgo de alucinación geométrica ni robustez ante imágenes fuera de distribución; se recomienda validar cualitativamente antes de producción.
- La licencia Stability AI Community License impone condiciones para uso comercial; es necesario revisar LICENSE.md antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-08), por lo que no hay evidencia de uso en producción ni de mantenimiento.
- El paquete ocupa 5,0 GB, lo que puede ser problemático para distribución en web; conviene servirlo por partes.
- No se documentan idiomas porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FraserB-dev/stable-fast-3d-onnx
- Modelo base: https://huggingface.co/stabilityai/stable-fast-3d
- Licencia (LICENSE.md en el repositorio del modelo base): https://huggingface.co/stabilityai/stable-fast-3d/blob/main/LICENSE.md
- onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- WebGPU: https://developer.mozilla.org/es/docs/Web/API/WebGPU_API
