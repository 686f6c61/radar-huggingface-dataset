# MHkhan50/jerseynet-onnx

## Resumen

JerseyNet es un detector de objetos anchor-free, de estilo CenterNet, entrenado desde inicialización aleatoria para localizar números de camiseta en imágenes de hockey sobre hielo. Lo desarrolla Muzammal Hussain (Glasgow, Reino Unido) y se distribuye como exportación ONNX bajo el identificador MHkhan50/jerseynet-onnx. No lee los dígitos: únicamente dibuja una caja alrededor de cada número, de modo que un reconocedor de texto en escena (por ejemplo, un modelo de scene-text) tendría que ejecutarse sobre esas cajas para obtener el valor numérico.

El modelo tiene relevancia fundamentalmente metodológica: demuestra cuánta brecha separa a un detector entrenado desde cero de uno con pesos preentrenados (YOLOv8n a 384 px), cuantificando en el paper asociado que aproximadamente dos tercios de la diferencia proviene de las técnicas de augmentación. En el split de test (147 imágenes, 234 cajas) alcanza 0,314 de AP50:95 y 0,593 de AP50, frente a 0,366 ± 0,005 y 0,649 ± 0,003 de YOLOv8n entrenado también desde cero.

Es una exportación muy ligera (repo de 0,0 GB) con entradas fijas de 384×384 px, licencia MIT en el artefacto publicado y uso declarado para investigación, pensada para integraciones en navegador o pipelines de inferencia ligeros mediante ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector anchor-free estilo CenterNet (heatmap de centros, tamaño de caja y offset sub-celda) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 384×384 px) |
| Tipos de cuantizacion | no disponible (exportación ONNX en float32, según el ejemplo de uso) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | ONNX (jerseynet.onnx) |

## Arquitectura y entrenamiento

JerseyNet es un detector denso anchor-free en el estilo de CenterNet: predice un heatmap de puntuaciones de centro, un mapa `wh` con las dimensiones de la caja y un mapa `offset` con el desplazamiento sub-celda. La entrada es un tensor float32 de forma `[1, 3, 384, 384]` en RGB, con letterbox (relleno de valor 114), escalado a 0–1 y normalización con media 0,5 y desviación 0,25. La decodificación sigue el esquema de CenterNet y está replicada en el repositorio (`detector.decode` en Python y `demo/core.js` en JavaScript).

El entrenamiento parte de inicialización aleatoria, sin pesos de ImageNet ni COCO. La receta seleccionada (elegida sobre el split de validación, sin tocar el de test) combina mosaic augmentation, pérdida de caja GIoU, entrada de 384 px y la semilla 2. Los datos provienen de la exportación `jersey-2` de Roboflow: 3.165 imágenes de hockey sobre hielo, mayoritariamente fotogramas de retransmisión y fotos de prensa, a 128×128 px y con una única clase (`number`). La exportación figura como dominio público en Roboflow, pero las fotografías subyacentes podrían conservar derechos propios, por lo que no se redistribuyen las imágenes y el modelo se ofrece para investigación.

## Capacidades

- Detección de cajas delimitadoras alrededor de números de camiseta en imágenes de hockey sobre hielo.
- Detección anchor-free con un máximo de cajas por imagen dictado por el postprocesado del heatmap (selección de picos y umbral).
- Inferencia mediante ONNX Runtime, con salidas `heatmap`, `wh` y `offset`.
- Ejecución en navegador (demo con JavaScript) y en Python (`onnxruntime` + `huggingface_hub`).
- No reconoce ni transcribe los dígitos: solo localiza.
- No soporta tool calling, agentes, ni capacidades multimodales de texto.
- Verificación de paridad: las salidas coinciden con el checkpoint en PyTorch a 1e-5 frente a un forward en NumPy.

## Casos de uso

- Etiquetado asistido en anotación deportiva: prellenar las cajas de números en frames de hockey antes de la revisión humana, reduciendo el coste de generar datasets de entrenamiento o de evaluación.
- Primer eslabón de un pipeline de identificación de jugadores: acoplar un reconocedor de texto en escena sobre las cajas producidas para obtener el número y cruzarlo con una plantilla del equipo.
- Analítica de retransmisiones: procesar lotes de fotogramas para contar detecciones de dorsales y generar estadísticas por plano o por tiempo de juego.
- Segmentación de material de archivo para edición: localizar automáticamente los dorsales en fotos de prensa para recortar o etiquetar colecciones.
- Investigación en detección sin preentrenamiento: usar el modelo y su receta como línea base reproducible (semillas, augmentación, pérdida) en experimentos sobre el impacto del preentrenamiento.
- Despliegue en el navegador: la exportación ONNX con entrada fija de 384 px permite inferencia local en cliente para demos interactivas de análisis de imagen sin backend.
- Filtrado de calidad de datasets: detectar automáticamente imágenes con números visibles de tamaño suficiente para separar ejemplos útiles de los que no lo son.

## Benchmarks y rendimiento

Resultados sobre el split de test (147 imágenes, 234 cajas):

| Modelo | AP50:95 | AP50 |
|---|---|---|
| Esta exportación ONNX (semilla 2) | 0,314 | 0,593 |
| JerseyNet, misma receta, media ± sd sobre 3 semillas | 0,308 ± 0,005 | 0,597 ± 0,006 |
| YOLOv8n desde cero, 384 px (3 semillas) | 0,366 ± 0,005 | 0,649 ± 0,003 |

La exportación ONNX obtiene el mismo AP que el checkpoint en PyTorch con el evaluador del repositorio y coincide con un forward en NumPy con un error máximo de 1e-5. El paper publicado en Zenodo atribuye aproximadamente dos tercios de la brecha con YOLOv8n a la augmentación. Para números pequeños (menos de 8 px a 128 px), el AP50:95 cae a alrededor de 0,10.

## Requisitos de hardware

- Inferencia en CPU: viable por el tamaño reducido del repositorio (0,0 GB) y la entrada fija de 384×384 px; no se publica latencia medida.
- VRAM estimada: no disponible de forma explícita; con entrada float32 de 1×3×384×384 el modelo cabe holgadamente en cualquier GPU consumer, incluso en las de gama de entrada.
- GPU: no se especifican modelos recomendados; cualquier GPU con soporte de ONNX Runtime (por ejemplo, A100, H100, RTX 4090) ejecutaría la inferencia sin cuello de memoria.
- Consumer GPU: sí, cabe en GPU consumer de cualquier gama por el tamaño reducido del artefacto.
- Despliegue: ONNX Runtime (Python y navegador vía ONNX Runtime Web); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de visión.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP50:95 (test) | AP50 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| JerseyNet ONNX (este) | no disponible | 384×384 px | 0,314 | 0,593 | MIT (artefacto); uso declarado para investigación | Hugging Face, ONNX |
| JerseyNet PyTorch (misma receta) | no disponible | 384×384 px | 0,308 ± 0,005 | 0,597 ± 0,006 | MIT en artefacto | Repositorio GitHub y Zenodo |
| YOLOv8n desde cero, 384 px | no disponible en el material | 384×384 px | 0,366 ± 0,005 | 0,649 ± 0,003 | no disponible en el material | Entrenamiento propio del autor del paper |

## Limitaciones y advertencias

- Entrenado solo con imágenes de hockey sobre hielo de baja resolución (128 px); otros deportes, ángulos de cámara o resoluciones no están probados.
- Los números pequeños (menos de 8 px a 128 px) se detectan mal: AP50:95 en torno a 0,10.
- Solo localiza; no lee los dígitos, por lo que no sirve como OCR directo.
- La licencia MIT cubre el artefacto publicado, pero el autor declara el modelo para investigación: las fotografías de origen pueden tener derechos propios y no se redistribuyen.
- No hay datos publicados de sesgos, paridad multilingüe ni robustez fuera del dominio de hockey; el dataset es pequeño (3.165 imágenes de entrenamiento, 147 de test).
- Los resultados dependen de la semilla (sd de 0,005 en AP50:95), así que las comparativas con otros modelos deben hacerse con múltiples semillas.
- En producción, no hay garantías de latencia ni throughput publicadas; el postprocesado del heatmap (selección de picos y umbral) hay que replicarlo exactamente para que las métricas se mantengan.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/jerseynet-onnx
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24040745
- Software y notebooks (Zenodo): https://doi.org/10.5281/zenodo.24040615
- Repositorio GitHub: https://github.com/MHKhan50/jersey-number-detection
- Demo en el navegador: https://huggingface.co/spaces/MHkhan50/jersey-number-detection
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Página del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
