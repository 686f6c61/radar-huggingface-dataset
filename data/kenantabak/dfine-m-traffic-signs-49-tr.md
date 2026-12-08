# kenantabak/dfine-m-traffic-signs-49-tr

## Resumen

D-FINE-M (NMS-Free) es un modelo de detección de objetos basado en la arquitectura D-FINE (una variante de DETR sin supresión de no máximos), desarrollado por el autor kenantabak como parte del proyecto EVREN Multi-Architecture Object Detection & ONNX CPU Benchmark. El modelo está especializado en la detección de 49 clases de señales de tráfico direccionales, con preservación de orientación (sin aumento de espejo horizontal, `fliplr=0.0`), y se distribuye exclusivamente en formato ONNX listo para inferencia en CPU.

El modelo resuelve el problema de la detección eficiente de señalización vial en entornos de conducción autónoma y sistemas de asistencia al conductor, ofreciendo un pipeline sin post-procesamiento NMS, lo que simplifica el despliegue. Según el autor, fue entrenado sobre 1.478 imágenes y alcanzó el mayor recall (86,30 %), el menor tamaño ONNX (75,25 MB) y la inferencia CPU más rápida (336,6 ms) entre las seis arquitecturas comparadas en su benchmark.

Es relevante porque demuestra que un transformer de detección tipo DETR puede ser competitivo en latencia y huella de despliegue frente a arquitecturas CNN en un caso de uso realista de visión embebida. La licencia es CC-BY-4.0 y el repositorio ocupa 0,4 GB. No se proporcionan datos sobre idiomas, parámetros totales ni longitud de contexto, ya que se trata de un modelo de visión y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-M (DETR sin NMS, transformer de detección) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada fija 640×640) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX en FP32; el autor reporta inferencia FP32) |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`best.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura D-FINE, una familia de detectores basada en DETR que elimina la necesidad de supresión de no máximos (NMS) mediante un esquema de coincidencia uno-a-uno entre predicciones y objetos reales. La entrada es una imagen RGB fija de 640×640 píxeles, normalizada al rango [0, 1] y en formato NCHW (`[1, 3, 640, 640]`). La salida consiste en `logits` (clasificación por consulta) y `boxes` (coordenadas normalizadas en formato centro-ancho-alto).

El entrenamiento se realizó sobre 1.478 imágenes de 49 clases de señales de tráfico direccionales, con `fliplr=0.0` para preservar la orientación semántica de las señales. Según el autor, se ejecutaron 60 épocas en una NVIDIA H200 (141 GB HBM3e) con precisión mixta automática (AMP), con una duración de 29,7 minutos, lo que supone 3,9 veces más rápido que YOLO26m en su configuración. No se detalla la composición del dataset, el número de tokens (no aplica) ni si hubo RLHF/DPO (no aplica a visión). La innovación destacable es la ausencia de NMS, que reduce la latencia de post-procesamiento y simplifica el pipeline de despliegue.

## Capacidades

- Detección de objetos en imágenes RGB con resolución fija de 640×640.
- Clasificación y localización de 49 clases de señales de tráfico direccionales, con preservación de orientación.
- Inferencia sin NMS (NMS-free), lo que elimina el post-procesamiento de supresión de no máximos.
- Exportación a ONNX para ejecución en CPU con ONNX Runtime (proveedor `CPUExecutionProvider`).
- Detección de señales pequeñas y distantes (según auditoría visual del autor: `no_overtaking`, `do_not_enter`, `speed_limit_80`, `give_way`, `stop`).
- Salida con logits por consulta y cajas normalizadas, compatible con decodificación en NumPy puro.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Asistencia a la conducción (ADAS): el modelo detecta señales de tráfico en tiempo real sobre fotogramas de cámara a 640×640, y su naturaleza NMS-free reduce la latencia en el pipeline embebido del vehículo.
- Inventario y auditoría de señalización vial: procesamiento por lotes de imágenes de carretera para catalogar señales presentes, usando la salida de cajas y clases para generar informes automáticos.
- Sistemas de navegación aumentada: integración de las detecciones en aplicaciones de mapas para resaltar señales relevantes (límites de velocidad, prohibiciones) en la interfaz del conductor.
- Vehículos autónomos de bajo consumo: despliegue en CPU (Intel Xeon a 2,20 GHz, 4 hilos, FP32) con 336,6 ms por imagen (2,97 FPS), adecuado para sistemas de percepción de bajo coste o vehículos de velocidad reducida.
- Validación de datasets de tráfico: uso del modelo como etiquetador automático o verificador de anotaciones en pipelines de curación de datos, gracias a su recall del 86,30 %.
- Simulación y pruebas de percepción: integración en entornos de simulación de conducción para evaluar la robustez del detector ante señales pequeñas y distantes antes de desplegar en hardware real.
- Investigación comparativa de arquitecturas: referencia reproducible para comparar D-FINE frente a CNN y otros transformers en tareas de detección con restricciones de CPU y tamaño de modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| mAP@50 | 84,32 % |
| mAP@50-95 | 71,50 % |
| Precision | 83,37 % |
| Recall | 86,30 % |
| Tamano ONNX | 75,25 MB |
| Inferencia CPU (Intel Xeon @ 2,20 GHz, 4 hilos, FP32) | 336,6 ms (2,97 FPS) |
| Tiempo de entrenamiento | 29,7 min (60 epocas, 1× NVIDIA H200, AMP) |

El autor indica que, entre las seis arquitecturas comparadas en su benchmark, este modelo obtuvo el mayor recall, el menor tamaño ONNX y la inferencia CPU más rápida. No se proporcionan resultados comparativos numéricos de las otras arquitecturas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo se distribuye para CPU; el tamaño ONNX es de 75,25 MB en FP32).
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizó en una NVIDIA H200. Para inferencia en GPU no se aportan datos.
- Cabe en GPU de consumo: no confirmado; por tamaño (75,25 MB) es plausible en cualquier GPU con suficiente memoria, pero no hay datos oficiales.
- Despliegue: ONNX Runtime con `CPUExecutionProvider` (documentado por el autor); compatible con cualquier runtime que soporte ONNX.
- Latencia y throughput: 336,6 ms por imagen (2,97 FPS) en Intel Xeon a 2,20 GHz, 4 hilos, FP32, según medición del autor.
- Hardware de referencia del benchmark: CPU Intel Xeon @ 2,20 GHz; GPU NVIDIA H200 para entrenamiento.

## Comparativa con modelos similares

No se dispone de datos numéricos de los modelos comparados en la información proporcionada. El autor menciona que comparó seis arquitecturas (incluyendo YOLO26m) en su benchmark, pero solo reporta los resultados de este modelo. La siguiente tabla recoge únicamente lo conocido:

| Modelo | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dfine-m-traffic-signs-49-tr | no disponible | no aplica | 84,32 % | CC-BY-4.0 | ONNX en Hugging Face |
| YOLO26m | no disponible | no aplica | no disponible | no disponible | no disponible |
| Otras arquitecturas del benchmark EVREN | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); deben validarse de forma independiente.
- El modelo está entrenado exclusivamente sobre 49 clases de señales de tráfico direccionales; no detecta otras clases ni objetos fuera de ese dominio.
- La resolución de entrada es fija (640×640) y la normalización es [0, 1] en RGB; un preprocesamiento distinto degrada el rendimiento.
- El entrenamiento usó `fliplr=0.0` para preservar la orientación; aumentar con espejo horizontal en producción puede introducir errores semánticos en señales direccionales.
- No se documentan sesgos concretos ni tasas de alucinación (no aplica el concepto de alucinación en detección, pero sí falsos positivos y falsos negativos).
- La latencia reportada (336,6 ms) es empírica en un hardware concreto y no constituye una garantía universal; el autor recomienda validar en el hardware y dominio de conducción propios.
- La licencia CC-BY-4.0 permite uso comercial con atribución; las licencias del framework de entrenamiento subyacente aplican por separado.
- No se especifican limitaciones de idioma (no aplica), pero tampoco se documenta el rendimiento en condiciones de baja iluminación, clima adverso u oclusión.
- El repositorio tiene 44 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/dfine-m-traffic-signs-49-tr
- Página del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/cok-sinifli-trafik-levhasi-tanima-d-fine-m-49-sinif
- Benchmark completo (GitHub): https://github.com/kenantabak/evren-multiarch-cv-onnx-benchmark
- Dataset de benchmark (Hugging Face): https://huggingface.co/datasets/kenantabak/evren-multiarch-cv-onnx-benchmark
- Artículo técnico en Dev.to: https://dev.to/kenantabak/cnn-vs-transformer-4-farkli-alanda-24-kontrollu-nesne-tespiti-deneyi-ve-onnx-cpu-gercegi-2jn
