# Lucifer53/birefnet-lite-512-webgpu

## Resumen

BiRefNet lite 512 WebGPU es una conversión del modelo de segmentación de imagen BiRefNet lite (ZhengPeng7/BiRefNet_lite) a un grafo ONNX optimizado específicamente para el backend WebGPU de onnxruntime-web. Lo desarrolla el usuario Lucifer53 y su propósito es ejecutar eliminación de fondos (background removal) directamente en el navegador del visitante, sin subir las imágenes a ningún servidor. Se trata, por tanto, de un artefacto de despliegue más que de un modelo nuevo: los pesos y las matemáticas son idénticos al export original float16 de 512 x 512 de studioludens/birefnet-lite-512.

La relevancia de esta ficha es acotada pero concreta: demuestra el trabajo de ingeniería necesario para que un modelo de segmentación funcione con aceleración GPU en el navegador. El autor sustituye 80 nodos GatherND (usados como sustituto de la convolución deformable) por Gather sobre una vista [H*W, C] indexada en y*W+x, convierte 20 nodos Sum en cadenas de Add y pliega la aritmética de formas con onnx-simplifier. El resultado reduce el arranque de sesión de unos 18 s a 5 s en una GPU integrada Intel Iris Xe, con una inferencia de 512 x 512 en torno a 3 s.

El modelo resuelve una tarea única: generar una máscara de recorte (matte) a partir de una imagen RGB de 512 x 512. No es un modelo de lenguaje ni un modelo multimodal generativo. Su licencia es MIT y el repositorio ocupa 0,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BiRefNet lite (red de segmentación binaria de imagen de alta resolución) exportada a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 512 x 512) |
| Tipos de cuantización | float16 (export original); el grafo ONNX se distribuye en float16 |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | MIT (Copyright (c) 2024 ZhengPeng, Copyright (c) 2026 Studio Ludens V.O.F.) |
| Formato de pesos | ONNX (grafo optimizado para onnxruntime-web con backend WebGPU) |

## Arquitectura y entrenamiento

El modelo subyacente es BiRefNet lite, una variante ligera de BiRefNet orientada a segmentación de imagen de alta resolución con recorte de bordes finos. Esta conversión no reentrena ni modifica los pesos: parte del export float16 de 512 x 512 de studioludens/birefnet-lite-512 (revisión 962e67969ec6acec9c19fab76acee4f5e22e990c) y reescribe el grafo para que el backend WebGPU lo ejecute de forma eficiente. Los detalles de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

La innovación técnica está en la reescritura del grafo. Los 80 nodos GatherND que el exportador usa como sustituto de la convolución deformable se reemplazan por Gather sobre una vista [H*W, C] en y*W+x, porque GatherND caía al CPU y copiaba tensores grandes en cada ejecución. Los 20 nodos Sum se convierten en cadenas de Add y la aritmética de formas se pliega con onnx-simplifier. La entrada `input_image` es float32 [1, 3, 512, 512] en RGB escalado a 0-1 con media ImageNet (0.485, 0.456, 0.406) y desviación (0.229, 0.224, 0.225); la salida `output_image` es [1, 1, 512, 512] de logits a los que se aplica sigmoid para obtener el matte. Requiere WebGPU con extensión shader-f16.

## Capacidades

- Segmentación de imagen y eliminación de fondo: genera una máscara binaria de 512 x 512 a partir de una imagen RGB.
- Recorte de bordes finos, característico de la familia BiRefNet.
- Ejecución en el navegador del cliente mediante onnxruntime-web y WebGPU, sin envío de imágenes a servidores.
- Entrada de resolución fija 512 x 512; no admite otras resoluciones sin reexportar.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Eliminación de fondo en el navegador: el caso principal, tal como lo usa el sitio paidtofree.in/remove-background; el modelo procesa la imagen localmente y evita subir fotos a un servidor, lo que reduce costes de ancho de banda y mejora la privacidad.
- Herramientas de edición fotográfica web: integrar el matte en un editor que permita recortar sujetos y componer sobre nuevos fondos sin backend.
- Generación de avatares y fotos de perfil: recorte automático del sujeto en aplicaciones de RRSS o portfolios, con inferencia en cliente.
- Preprocesado para pipelines de visión: obtener máscaras de primer plano antes de tareas de clasificación, detección o composición en un flujo que corre en el navegador.
- Catálogos de producto: separar el producto del fondo para uniformar imágenes de e-commerce, ejecutando el modelo en la propia página de administración.
- Aplicaciones educativas o demos de segmentación: mostrar en tiempo real cómo funciona un modelo de recorte sin infraestructura de servidor.
- Privacidad en documentos sensibles: recortar personas u objetos de imágenes médicas o personales sin que salgan del dispositivo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de despliegue en una GPU integrada Intel Iris Xe: arranque de sesión reducido de unos 18 s a 5 s y una inferencia de 512 x 512 en torno a 3 s.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,1 GB y el grafo es float16, por lo que la huella de pesos es del orden de decenas de MB.
- GPU recomendadas: cualquier GPU con soporte WebGPU y extensión shader-f16; el autor valida Intel Iris Xe (integrada).
- Cabe en GPU de consumidor: sí, al ser un modelo ligero y ejecutarse en el navegador; no requiere GPU dedicada.
- Opciones de despliegue: onnxruntime-web con backend WebGPU; alternativas no documentadas en la información disponible.
- Latencia y throughput: aproximadamente 3 s por imagen de 512 x 512 en Intel Iris Xe; el resto de hardware no está documentado.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucifer53/birefnet-lite-512-webgpu | ONNX para WebGPU | 512 x 512 | no aplica | MIT | Hugging Face |
| studioludens/birefnet-lite-512 | Export ONNX float16 | 512 x 512 | no aplica | no disponible | Hugging Face |
| ZhengPeng7/BiRefNet_lite | Modelo original | variable | no aplica | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Resolución de entrada fija de 512 x 512; imágenes de otra resolución requieren redimensionado previo y pueden perder detalle en bordes.
- Requiere un navegador con WebGPU y soporte de shader-f16; en equipos sin esa capacidad el modelo no se ejecutará o caerá a un backend más lento.
- El modelo solo produce máscaras de segmentación; no genera texto ni responde a instrucciones.
- Riesgo de recortes imperfectos en sujetos con bordes ambiguos, pelo fino o fondos complejos; no hay datos de evaluación publicados en esta ficha.
- Sesgos: no documentados en la información disponible; al ser un modelo de segmentación, pueden aparecer sesgos heredados de los datos de entrenamiento originales de BiRefNet.
- Licencia MIT permite uso comercial, pero se deben conservar los avisos de copyright de ZhengPeng y Studio Ludens V.O.F.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción más allá del sitio del autor.
- Es un artefacto de despliegue, no un modelo entrenado desde cero; cualquier mejora de calidad debe venir del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucifer53/birefnet-lite-512-webgpu
- Modelo base original: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Export de origen: https://huggingface.co/studioludens/birefnet-lite-512
- Demo del autor: https://www.paidtofree.in/remove-background
