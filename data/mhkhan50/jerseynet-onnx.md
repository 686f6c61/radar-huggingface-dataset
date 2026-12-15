# MHkhan50/jerseynet-onnx

## Resumen

JerseyNet es un detector de objetos anchor-free, en la línea de CenterNet, especializado en localizar números de camiseta en imágenes de hockey sobre hielo. Lo desarrolla Muzammal Hussain (Glasgow, Reino Unido) y se distribuye como exportación ONNX bajo licencia MIT. Su particularidad es que se ha entrenado desde inicialización aleatoria, sin pesos preentrenados de ImageNet ni COCO, y el trabajo asociado mide explícitamente cuánto de la brecha frente a YOLOv8n se debe al preentrenamiento.

El modelo no lee los dígitos: solo dibuja una caja alrededor de cada número de camiseta, de modo que un reconocedor de texto en escena (por ejemplo, un modelo de scene-text) se ejecutaría sobre esas cajas. La entrada es una imagen RGB float32 de 384 × 384 píxeles letterboxeada, y las salidas son los tres mapas típicos de CenterNet (`heatmap`, `wh` y `offset`). El repositorio de Hugging Face ocupa 0,0 GB y acumula 17 descargas y 2 likes en el momento de la consulta.

Es relevante ahora porque documenta con rigor experimental una pregunta poco tratada en detección de objetos: cuánto rendimiento se pierde al prescindir de preentrenamiento cuando el dominio es muy específico y el conjunto de datos es pequeño (3.165 imágenes de entrenamiento de 128 × 128 px). El modelo se ofrece para investigación, dado que las fotografías subyacentes pueden tener derechos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector anchor-free estilo CenterNet (heatmap de centros, tamaño de caja y offset subcelda) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 384 × 384 px) |
| Tipos de cuantizacion | no disponible (exportación ONNX en float32) |
| Idiomas soportados | no disponible (modelo de visión sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`jerseynet.onnx`) |

## Arquitectura y entrenamiento

JerseyNet sigue el esquema de CenterNet: predice un heatmap de puntuaciones de centro, un mapa de anchura/altura de caja (`wh`) y un mapa de offset subcelda, que se decodifican conjuntamente para obtener las cajas. La entrada es `image` de forma `[1, 3, 384, 384]`, RGB, letterboxeada a cuadrado con valor de relleno 114, escalada a 0–1 y normalizada con media 0,5 y desviación típica 0,25. Las salidas del grafo ONNX son `heatmap`, `wh` y `offset`.

El entrenamiento parte de inicialización aleatoria, sin pesos de ImageNet ni COCO. La receta seleccionada en el ablation incluye aumentación mosaic, pérdida de caja GIoU y entrada de 384 px, con semilla 2; la receta se eligió sobre el split de validación y el de test no intervino. Los datos provienen de la exportación `jersey-2` de Roboflow: imágenes de hockey sobre hielo (mayoritariamente fotogramas de retransmisión y fotos de prensa) de 128 × 128 px, una sola clase (`number`) y 3.165 imágenes de entrenamiento. El paper asociado analiza de dónde procede la brecha restante frente a YOLOv8n y concluye que aproximadamente dos tercios se explican por la aumentación.

## Capacidades

- Localización de números de camiseta en imágenes de hockey sobre hielo mediante cajas delimitadoras.
- Detección anchor-free con decodificación CenterNet (heatmap de centros, tamaño y offset).
- Inferencia en ONNX Runtime con salidas verificadas: coinciden con una pasada forward en NumPy con una tolerancia de 1e-5.
- Exportación validada: el modelo ONNX obtiene el mismo AP que el checkpoint de PyTorch según el evaluador del repositorio.
- No incluye reconocimiento de dígitos: solo localiza, no lee el número.
- No dispone de tool calling, capacidades de agente, modo de razonamiento ni procesamiento de audio o vídeo.
- Demo ejecutable en el navegador mediante JavaScript (`demo/core.js`), con la misma lógica de decodificación que `detector.decode` del repositorio.

## Casos de uso

- Análisis de retransmisiones de hockey: detectar las cajas de todos los números de camiseta visibles en un fotograma para, en una segunda etapa, aplicar un OCR de texto en escena y obtener la identidad de los jugadores.
- Etiquetado asistido de datasets deportivos: preanotar cajas de números sobre nuevas imágenes para acelerar la revisión manual antes de entrenar un modelo mayor.
- Seguimiento de jugadores en pipelines de visión: usar las cajas de número como anclas para asociar detecciones entre fotogramas junto a un tracker.
- Estadística de visibilidad de dorsales: contar cuántos números aparecen por fotograma o por secuencia para métricas de cobertura de cámara en retransmisiones.
- Investigación sobre preentrenamiento en detección: reproducir el ablation del paper (mosaic, GIoU, resolución de entrada) y comparar curvas frente a YOLOv8n entrenado desde cero.
- Prototipado en navegador: integrar el ONNX en una aplicación web con la demo de JavaScript como referencia para validar el pipeline completo sin backend.
- Filtrado previo en archivos de prensa deportiva: descartar o priorizar imágenes en las que no se localiza ningún número de camiseta antes de pasarlas a un reconocedor más costoso.

## Benchmarks y rendimiento

Resultados en el split de test (147 imágenes, 234 cajas):

| Modelo | AP50:95 | AP50 |
|---|---|---|
| Esta exportación ONNX (semilla 2) | 0,314 | 0,593 |
| JerseyNet, misma receta, media ± sd sobre 3 semillas | 0,308 ± 0,005 | 0,597 ± 0,006 |
| YOLOv8n desde cero, 384 px (3 semillas) | 0,366 ± 0,005 | 0,649 ± 0,003 |

El modelo exportado obtiene el mismo AP que el checkpoint de PyTorch con el evaluador del repositorio. El paper atribuye aproximadamente dos tercios de la brecha frente a YOLOv8n a la aumentación de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo es una exportación ONNX de un detector pequeño con entrada fija de 384 × 384 px, pero no se publica el número de parámetros ni el tamaño del fichero.
- GPU recomendadas: no disponible. Por el tamaño del repositorio (0,0 GB) y la resolución de entrada, es esperable que quepa en GPUs de consumo, aunque el autor no lo documenta.
- Cabe en GPU de consumo: no confirmado explícitamente; no hay datos publicados.
- Opciones de despliegue: ONNX Runtime (ejemplo oficial en Python con `onnxruntime` y `huggingface_hub`), ejecución en navegador mediante la demo en JavaScript del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | AP50:95 (test) | AP50 (test) | Preentrenamiento | Licencia |
|---|---|---|---|---|---|---|
| JerseyNet ONNX (este modelo) | CenterNet anchor-free | 384 px | 0,314 | 0,593 | Ninguno (desde cero) | MIT |
| YOLOv8n desde cero | YOLO anchor-free | 384 px | 0,366 ± 0,005 | 0,649 ± 0,003 | Ninguno (desde cero) | no disponible en la información |
| YOLOv8n preentrenado en COCO | YOLO anchor-free | no disponible | no disponible | no disponible | COCO | no disponible en la información |

La comparación directa que publica el autor es contra YOLOv8n entrenado desde cero con la misma resolución de entrada; no se reportan resultados de YOLOv8n con pesos preentrenados en el conjunto de test.

## Limitaciones y advertencias

- Entrenado solo con imágenes pequeñas (128 px) de hockey sobre hielo; otros deportes, ángulos de cámara o resoluciones no están probados.
- Los números pequeños (menos de 8 px a 128 px) son difíciles: AP50:95 de aproximadamente 0,10.
- Solo localiza; no lee los dígitos, por lo que requiere un reconocedor adicional para obtener el número.
- El conjunto de datos original es una exportación de Roboflow listada como dominio público, pero las fotografías subyacentes pueden tener derechos propios; las imágenes no se redistribuyen y el modelo se ofrece para investigación.
- La licencia del repositorio es MIT, pero la advertencia del autor sobre derechos de las imágenes de entrenamiento debe tenerse en cuenta antes de un uso comercial.
- El conjunto de test es muy pequeño (147 imágenes, 234 cajas), por lo que las métricas tienen alta incertidumbre.
- No hay información sobre sesgos, comportamiento fuera de dominio ni robustez frente a oclusiones o condiciones de iluminación adversas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/jerseynet-onnx
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24040745
- Software, notebooks y resultados (Zenodo): https://doi.org/10.5281/zenodo.24040615
- Repositorio GitHub: https://github.com/MHKhan50/jersey-number-detection
- Demo en el navegador (Hugging Face Spaces): https://huggingface.co/spaces/MHkhan50/jersey-number-detection
- Código de decodificación de la demo: https://github.com/MHKhan50/jersey-number-detection/blob/main/demo/core.js
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Página del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
