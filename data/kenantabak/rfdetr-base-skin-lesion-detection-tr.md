# kenantabak/rfdetr-base-skin-lesion-detection-tr

## Resumen

RF-DETR-Base (DINOv2) para detección de lesiones cutáneas es un modelo de detección de objetos entrenado por kenantabak como parte del banco de pruebas abierto EVREN, que compara seis familias de arquitecturas de visión por computador en cuatro dominios distintos. El modelo parte de la arquitectura RF-DETR con backbone DINOv2, un detector transformer sin supresión de no máximos (NMS-free), y se ha afinado sobre un conjunto dermatoscópico de 2.271 imágenes etiquetadas en cuatro clases: acné, carcinoma basocelular (bcc), melanoma y nevus.

El modelo se distribuye exclusivamente en formato ONNX (108,71 MB, entrada estática de 560×560 con lote 1), lo que permite ejecución en CPU sin dependencias de PyTorch. Según el autor, sobre las fronteras difusas típicas de las lesiones dermatoscópicas alcanzó la mayor precisión global de validación entre las seis familias de arquitecturas probadas, con un mAP@50 del 81,17 % y un mAP@50-95 del 56,80 %.

Su relevancia es doble: por un lado, demuestra que un detector transformer con backbone DINOv2 puede superar a alternativas CNN en un dominio médico concreto con un coste de entrenamiento contenido (67,7 minutos en una NVIDIA H200); por otro, publica un pipeline ONNX reproducible y auditable visualmente, algo poco habitual en modelos médicos de este tamaño. No es un dispositivo de diagnóstico clínico y su licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Base con backbone DINOv2, detector transformer NMS-free |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 560×560) |
| Tipos de cuantizacion | no disponible (solo se publica el ONNX en FP32) |
| Idiomas soportados | no aplica (modelo de visión); etiquetas de clase en inglés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`best.onnx`, 108,71 MB, FP32, lote estático 1) |
| Resolucion de entrada | 560 × 560, normalización ImageNet (mean/std) |
| Clases | 4: `acne`, `bcc`, `melanoma`, `nevus` |
| Salidas | `dets` [1, 300, 4] (cajas normalizadas cx, cy, w, h) y `labels` [1, 300, 5] (4 clases foreground + fondo en canal 4) |
| Umbral de confianza recomendado | 0,35 (según el ejemplo de la model card) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en transformer que elimina la necesidad de supresión de no máximos (NMS) en la fase de post-proceso, lo que simplifica el despliegue y reduce la latencia en producción. El backbone es DINOv2, un modelo de representaciones visuales auto-supervisado que aporta características densas de alta calidad, especialmente útil en dominios donde los bordes entre clases son difusos, como las lesiones dermatoscópicas. La cabeza de detección predice directamente un conjunto fijo de 300 consultas (cajas y logits de clase), de ahí la forma de salida `[1, 300, 5]`.

El entrenamiento se realizó sobre 2.271 imágenes dermatoscópicas con 4 clases, durante 40 épocas, con precisión mixta (AMP) en una única NVIDIA H200 de 141 GB HBM3e, con un pico de VRAM de 20,0 GB y un tiempo total de 67,7 minutos. El autor indica que este tiempo es 6,8 veces inferior al de YOLO26m en el mismo entorno. No se detalla en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento (no aplica en visión) ni si hubo aumento de datos o balanceo de clases. Tampoco se especifica si se aplicó alguna técnica de regularización adicional más allá de la normalización ImageNet obligatoria en inferencia.

Una innovación destacable es la auditoría visual pre-release: 20 imágenes no vistas en entrenamiento (16 de validación y 4 de test, sin solapamiento) evaluadas con el ONNX, obteniendo F1 = 0,712, precisión = 0,703, recall = 0,722 y un 96,15 % de exactitud de clase sobre los verdaderos positivos. Esta práctica de verificación visual con superposición de ground truth y predicciones es poco común y aporta trazabilidad al resultado.

## Capacidades

- Detección de objetos en imágenes dermatoscópicas con 4 clases: acné, carcinoma basocelular, melanoma y nevus.
- Localización de cajas delimitadoras en coordenadas normalizadas (cx, cy, w, h) sobre la imagen de entrada.
- Clasificación simultánea de cada detección con probabilidades sigmoideas por clase (4 foreground + fondo).
- Inferencia en CPU pura mediante ONNX Runtime, sin necesidad de GPU ni de PyTorch.
- Ejecución determinista con entrada estática de 560×560 y lote 1, adecuada para pipelines por imagen.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión.
- No tiene capacidades multilingües ni de audio; las etiquetas de clase están en inglés.
- No dispone de modo "thinking" ni de etiquetas think; no es un modelo generativo.

## Casos de uso

- **Triaje preliminar en investigación dermatológica**: el modelo puede procesar imágenes dermatoscópicas y devolver las cuatro clases con sus cajas, sirviendo como primer filtro en estudios retrospectivos. Su mAP@50 del 81,17 % y la auditoría visual con F1 = 0,712 lo hacen adecuado para experimentación, no para decisión clínica.
- **Pre-etiquetado de datasets médicos**: dado su formato ONNX y su velocidad en CPU (495,9 ms por imagen en un Xeon a 2,20 GHz con 4 hilos), puede integrarse en un pipeline de anotación asistida que proponga cajas y clases a revisores humanos, reduciendo el coste de etiquetado en nuevos conjuntos dermatoscópicos.
- **Despliegue en entornos sin GPU**: al ejecutarse con ONNX Runtime en CPU, es viable en estaciones de trabajo hospitalarias o portátiles sin acelerador, con un throughput de 2,02 FPS por hilo de proceso, suficiente para revisiones por lotes no interactivas.
- **Benchmarking de arquitecturas de visión**: el modelo forma parte del banco EVREN de 24 ejecuciones y 6 familias; puede usarse como referencia reproducible para comparar RF-DETR frente a YOLO, Faster R-CNN u otras arquitecturas en dominios médicos con bordes difusos.
- **Educación y formación en visión por computador médica**: su ejemplo de inferencia en NumPy puro y ONNX Runtime, junto con la auditoría visual publicada, lo convierten en un caso didáctico completo para enseñar despliegue de detectores en producción sin framework pesado.
- **Validación de pipelines de post-proceso**: la salida con 300 consultas y la ausencia de NMS permiten probar decodificadores unificados y comparar estrategias de umbralización (el autor recomienda 0,35) en un caso real con fronteras ambiguas.
- **Investigación sobre sesgo y robustez en imágenes médicas**: al ser un modelo pequeño y de licencia permisiva, es útil para estudiar cómo afectan cambios de iluminación, resolución o equipo dermatoscópico a las detecciones en las cuatro clases.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@50 | 81,17 % |
| mAP@50-95 | 56,80 % |
| Precision | 79,23 % |
| Recall | 74,71 % |
| F1 (auditoria ONNX, 20 imagenes) | 0,712 |
| Precision (auditoria ONNX) | 0,703 |
| Recall (auditoria ONNX) | 0,722 |
| Exactitud de clase en verdaderos positivos | 96,15 % |
| Inferencia CPU (Xeon 2,20 GHz, 4 hilos, FP32) | 495,9 ms (2,02 FPS) |
| VRAM pico de entrenamiento | 20,0 GB |
| Tiempo de entrenamiento | 67,7 min (40 epocas, 1× H200) |

No se han publicado resultados comparativos frente a otros modelos en la información disponible más allá de la afirmación de que supera a las otras cinco familias de arquitecturas del banco EVREN en precisión global de validación.

## Requisitos de hardware

- **VRAM para inferencia**: no aplica en el modo publicado; el ONNX está pensado para CPU en FP32. En GPU, el modelo ocupa aproximadamente 109 MB de pesos más activaciones, por lo que cabría en cualquier GPU con 2 GB o más.
- **GPU recomendadas**: no se especifican; cualquier GPU moderna (RTX 3060 en adelante, A100, H100) puede ejecutar el ONNX con `CUDAExecutionProvider`, aunque el autor no publica latencias en GPU.
- **CPU**: el benchmark oficial usa un Intel Xeon a 2,20 GHz con 4 hilos, obteniendo 495,9 ms por imagen (2,02 FPS). En CPU consumer el rendimiento será similar o algo inferior según núcleos y frecuencia.
- **¿Cabe en GPU consumer?**: sí, con holgura; el modelo es de 108,71 MB y la entrada es 560×560 con lote 1.
- **Opciones de despliegue**: ONNX Runtime (CPU o CUDA), integrable en Python con NumPy; no se publican pesos en safetensors, GGUF ni formatos para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: 495,9 ms/imagen y 2,02 FPS en el entorno de referencia; el lote es estático 1, por lo que no hay throughput por lotes sin reexportar el modelo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases / dominio | mAP@50 | Licencia | Formato |
|---|---|---|---|---|---|
| rfdetr-base-skin-lesion-detection-tr | RF-DETR + DINOv2 | 4 clases dermatológicas | 81,17 % | CC-BY-4.0 | ONNX |
| YOLO26m (referencia del autor) | CNN | genérico / mismo dataset | no disponible | según framework | no disponible |
| Otras familias del banco EVREN | CNN y transformer | mismo dataset | inferiores según el autor | variable | variable |

No se dispone de resultados numéricos de los modelos comparables en la información proporcionada; el autor solo indica que RF-DETR-Base obtuvo la mayor precisión global entre las seis familias probadas y que entrenó 6,8 veces más rápido que YOLO26m.

## Limitaciones y advertencias

- **No es un dispositivo médico**: el autor lo libera estrictamente para investigación, educación y benchmarking; no debe usarse para diagnóstico clínico ni para decisiones terapéuticas.
- **Dataset pequeño**: 2.271 imágenes y 4 clases implican riesgo de sobreajuste y baja generalización a otras poblaciones, tonos de piel, equipos dermatoscópicos o resoluciones.
- **Sesgos desconocidos**: no se documenta la distribución demográfica, geográfica ni de fototipos del dataset, por lo que no se puede evaluar el sesgo por subgrupo.
- **Riesgo de alucinación de detecciones**: como todo detector, puede producir cajas falsas positivas, especialmente con umbrales bajos; el autor recomienda 0,35, pero no se aporta análisis de calibración.
- **Dependencia estricta del preprocesado**: la normalización ImageNet (mean/std) es obligatoria según la model card; omitirla degrada las predicciones.
- **Entrada estática**: 560×560 y lote 1; no admite batching ni resoluciones variables sin reexportar el ONNX.
- **Licencia CC-BY-4.0**: permite uso comercial con atribución, pero las licencias de los frameworks subyacentes (RF-DETR, DINOv2) se aplican por separado y deben revisarse antes de producción.
- **Sin verificación independiente**: los benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).
- **Idioma**: las etiquetas y la documentación están en inglés; no hay soporte multilingüe porque no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/rfdetr-base-skin-lesion-detection-tr
- Página del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/cilt-lezyonu-tespiti-rf-detr-base-dinov2-4-sinif
- Repositorio del benchmark en GitHub: https://github.com/kenantabak/evren-multiarch-cv-onnx-benchmark
- Dataset del benchmark en Hugging Face: https://huggingface.co/datasets/kenantabak/evren-multiarch-cv-onnx-benchmark
- Artículo técnico en Dev.to: https://dev.to/kenantabak/cnn-vs-transformer-4-farkli-alanda-24-kontrollu-nesne-tespiti-deneyi-ve-onnx-cpu-gercegi-2jn
