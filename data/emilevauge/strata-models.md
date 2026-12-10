# emilevauge/strata-models

## Resumen

Strata models es una colección de redes neuronales exportadas a ONNX que constituyen el motor de visión por computador del modo retrato de Strata, una aplicación de cámara RAW para Android desarrollada por emilevauge. El repositorio no contiene modelos entrenados desde cero, sino exportaciones de pesos sin modificar de modelos públicos de terceros (BiRefNet lite, ViTMatte small, Depth Anything V2 Metric Indoor Small y WAFT-Stereo), empaquetadas para su ejecución en dispositivos móviles.

El interés técnico reside en el formato de distribución: cada red se ofrece en dos variantes. Una versión estándar `NAME.onnx` que se ejecuta en CPU sobre cualquier teléfono, y una versión `NAME_ctx.onnx` acompañada de un fichero `NAME_ctx_qnn.bin` compilada específicamente para la NPU Hexagon HTP V79 del Snapdragon 8 Elite mediante ONNX Runtime QNN 2.8. Esta doble vía permite aceleración por hardware con retroceso automático a CPU cuando el procesador no es compatible.

La colección cubre cuatro tareas de visión: segmentación de sujeto (máscara), matting de alta precisión en el borde (canal alfa), estimación de profundidad métrica y disparidad estéreo. El tamaño total del repositorio es de 0,9 GB y la licencia es mixta, ya que cada red conserva la licencia de sus autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varias: transformer de segmentación (BiRefNet lite), transformer de matting (ViTMatte small), transformer de profundidad monocular (Depth Anything V2), red estéreo con encoder y cabezas de clasificación/regresión (WAFT-Stereo DAv2S-4) |
| Parametros totales | no disponible (no se indica el recuento por red en la información proporcionada) |
| Parametros activos | no aplica (no son modelos MoE) |
| Longitud de contexto | no aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuyen exportaciones ONNX en precisión original y binarios compilados para QNN |
| Idiomas soportados | no aplica (modelos de visión) |
| Licencia | mixta: MIT (BiRefNet lite, ViTMatte small), Apache 2.0 (Depth Anything V2 Metric Indoor Small), BSD 3-Clause (WAFT-Stereo) |
| Formato de pesos | ONNX (`.onnx`) y binarios de contexto QNN (`.bin`) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro familias de modelos con arquitecturas distintas. BiRefNet lite es una red de segmentación de sujeto basada en transformer que opera a 1024 x 1024 píxeles y produce una máscara binaria del sujeto. ViTMatte small es un modelo de matting basado en Vision Transformer que refina el canal alfa en la banda de borde, con entradas de 512 x 512 y una variante de 448 x 448 que la aplicación prioriza. Depth Anything V2 Metric Indoor Small es un modelo de profundidad monocular métrica con entrada de 518 x 518, orientado a interiores. WAFT-Stereo DAv2S-4 es una red de estimación de disparidad estéreo con encoder y dos cabezas (clasificación y regresión) que opera a 640 x 640.

No se aporta información sobre el entrenamiento original de estas redes, ya que las exportaciones conservan los pesos públicos sin modificar. La innovación del repositorio no está en el entrenamiento sino en el pipeline de exportación y compilación: los scripts `tools/export_birefnet.py`, `tools/vitmatte.py`, `tools/export_metric_depth.py`, `tools/export_waft.py` y `tools/compile_npu.py` generan las variantes CPU y las compiladas para la NPU Hexagon. La variante `_ctx.onnx` actúa como stub que referencia su fichero `.bin` correspondiente, por lo que ambos nombres deben mantenerse juntos.

## Capacidades

- Segmentación de sujeto: genera una máscara del sujeto principal a partir de una imagen de 1024 x 1024 píxeles (BiRefNet lite).
- Matting de borde: calcula el canal alfa de alta precisión en la banda de borde a 512 x 512 o 448 x 448 píxeles (ViTMatte small).
- Estimación de profundidad métrica: produce mapas de profundidad en unidades métricas para escenas de interior a 518 x 518 píxeles (Depth Anything V2 Metric Indoor Small).
- Disparidad estéreo: estima el mapa de disparidad a partir de un par de imágenes estéreo a 640 x 640 píxeles (WAFT-Stereo).
- Ejecución en CPU en cualquier teléfono mediante las variantes `.onnx` estándar.
- Aceleración por NPU en el Snapdragon 8 Elite (Hexagon HTP V79) mediante las variantes `_ctx.onnx` y sus binarios QNN, con retroceso automático a CPU en procesadores no compatibles.
- No incluye generación de texto, razonamiento, código, tool calling ni capacidades multilingües: es una colección exclusivamente de visión.

## Casos de uso

- Modo retrato en aplicaciones de cámara móvil: la combinación de BiRefNet lite para la máscara de sujeto y ViTMatte small para el alfa de borde permite recortar al sujeto y aplicar desenfoque de fondo con transiciones suaves, incluso en el pelo y bordes finos.
- Efecto bokeh sintético con profundidad real: Depth Anything V2 Metric Indoor Small aporta profundidad métrica que permite simular un desenfoque físicamente coherente en función de la distancia al sujeto, útil en fotografía de interior.
- Procesamiento de imágenes RAW en Android: al ser exportaciones ONNX ligeras, pueden integrarse en el pipeline de la app tras la captura RAW para generar máscaras y mapas de profundidad en el propio dispositivo.
- Visión estéreo para profundidad en dispositivos con doble cámara: WAFT-Stereo calcula disparidad a partir de un par estéreo, lo que permite obtener mapas de profundidad densos sin depender de un modelo monocular.
- Edición fotográfica con selección de sujeto: la máscara de BiRefNet lite puede usarse para selecciones automáticas en herramientas de edición, aislando al sujeto para ajustes locales de exposición o color.
- Composición y reemplazo de fondo: el canal alfa de ViTMatte small permite extraer al sujeto con precisión de borde para sustituir el fondo en aplicaciones de retoque.
- Aceleración en dispositivos de gama alta: en teléfonos con Snapdragon 8 Elite, las variantes QNN descargan el cómputo a la NPU, reduciendo el consumo energético y la latencia frente a la ejecución en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio está orientado a ejecución en dispositivos móviles, no a GPU de escritorio.
- GPU recomendadas: no aplica; el destino son CPU móviles y la NPU Hexagon HTP V79 del Snapdragon 8 Elite.
- Compatibilidad con GPU de consumo: no se indica soporte para GPU de escritorio; las variantes CPU están pensadas para ejecutarse en cualquier teléfono.
- Aceleración por hardware: exclusivamente la NPU Hexagon HTP V79 del Snapdragon 8 Elite mediante ONNX Runtime QNN 2.8. En otros procesadores, la app recurre a las variantes CPU.
- Opciones de despliegue: ONNX Runtime (CPU) y ONNX Runtime QNN 2.8 (NPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Strata models (BiRefNet lite) | Segmentación de sujeto | 1024 x 1024 | MIT | ONNX, CPU y NPU QNN |
| BiRefNet lite original (ZhengPeng7) | Segmentación de sujeto | 1024 x 1024 | MIT | Pesos originales en Hugging Face |
| Strata models (ViTMatte small) | Matting de borde | 512 x 512 / 448 x 448 | MIT | ONNX, CPU y NPU QNN |
| ViTMatte small original (hustvl) | Matting de borde | 512 x 512 | MIT | Pesos originales en Hugging Face |
| Strata models (Depth Anything V2 Metric Indoor Small) | Profundidad métrica | 518 x 518 | Apache 2.0 | ONNX, CPU y NPU QNN |
| Depth Anything V2 Metric Indoor Small original | Profundidad métrica | 518 x 518 | Apache 2.0 | Pesos originales en Hugging Face |
| Strata models (WAFT-Stereo DAv2S-4) | Disparidad estéreo | 640 x 640 | BSD 3-Clause | ONNX, NPU QNN |
| WAFT-Stereo original (princeton-vl) | Disparidad estéreo | variable | BSD 3-Clause | Código y pesos en GitHub |

La diferencia principal frente a los modelos originales no es de rendimiento ni de arquitectura, sino de empaquetado: Strata models ofrece exportaciones ONNX listas para móvil y variantes compiladas para la NPU del Snapdragon 8 Elite, mientras que los originales se distribuyen en sus formatos nativos de investigación.

## Limitaciones y advertencias

- No son modelos entrenados por el autor: son exportaciones de pesos públicos sin modificar, por lo que heredan los sesgos y limitaciones de los modelos originales.
- Las variantes `_ctx.onnx` y sus `.bin` solo funcionan en la NPU Hexagon HTP V79 del Snapdragon 8 Elite; en otros procesadores no cargan y la app debe recurrir a las variantes CPU.
- La variante `_ctx.onnx` es un stub que referencia su fichero `.bin` por nombre: si se renombra uno de los dos, la carga falla.
- La licencia es mixta y cada red conserva la licencia de sus autores (MIT, Apache 2.0, BSD 3-Clause); es necesario revisar cada una para uso comercial o redistribución.
- Depth Anything V2 Metric Indoor Small está orientado a interiores; su precisión métrica puede degradarse en escenas exteriores.
- WAFT-Stereo requiere un par de imágenes estéreo calibradas; no funciona con una sola imagen.
- No se proporcionan métricas de precisión, latencia ni consumo en la información disponible, lo que impide evaluar su rendimiento real en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/emilevauge/strata-models
- BiRefNet lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- ViTMatte small: https://huggingface.co/hustvl/vitmatte-small-composition-1k
- Depth Anything V2 Metric Indoor Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Indoor-Small-hf
- WAFT-Stereo: https://github.com/princeton-vl/WAFT-Stereo
