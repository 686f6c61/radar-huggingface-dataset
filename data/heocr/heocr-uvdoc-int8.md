# HeOCR/heocr-uvdoc-int8

## Resumen

HeOCR/heocr-uvdoc-int8 es una conversión a ONNX con cuantización int8 del modelo UVDoc ("UVDoc: Neural Grid-based Document Unwarping", publicado en SIGGRAPH Asia 2023 por Floor Verhoeven, Tanguy Magne y Olga Sorkine-Hornung). No es un modelo de lenguaje ni un OCR: es una red neuronal de visión que estima la deformación geométrica de una hoja fotografiada y devuelve una rejilla 2D que permite rectificarla antes de pasarla a un motor de lectura. HeOCR no ha entrenado nada; su aportación es empaquetar los pesos originales en un único fichero ONNX de 7.966.657 bytes apto para inferencia ligera.

El modelo resuelve un paso concreto de los pipelines de digitalización de documentos: las páginas capturadas con cámara de móvil llegan curvadas, con perspectiva y con pliegues, lo que degrada el reconocimiento posterior. UVDoc predice, para una malla regular de puntos sobre la hoja plana, sus coordenadas (x, y) en la fotografía original en el rango [-1, 1], lo que permite aplicar una transformación inversa y obtener una imagen aplanada. Es relevante para proyectos de OCR open source que necesitan un preprocesado de bajo coste computacional ejecutable en CPU o en dispositivos con poca memoria.

La entrada es fija: un tensor `image` de forma 1 x 3 x 712 x 488 en RGB normalizado a [0, 1]. La salida es un tensor `grid` de forma 1 x 2 x 45 x 31. El repositorio de Hugging Face ocupa 0,0 GB según la ficha y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de visión para document unwarping basada en rejilla (UVDoc, SIGGRAPH Asia 2023); no disponible el detalle de capas en la información proporcionada |
| Parametros totales | no disponible (el fichero ONNX pesa 7.966.657 bytes en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen fija 1 x 3 x 712 x 488) |
| Tipos de cuantizacion | int8 con una escala por canal; los pesos se convierten a punto flotante al cargar el fichero |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma del texto) |
| Licencia | MIT (Copyright (c) 2023 Tanguy MAGNE) |
| Formato de pesos | ONNX (`uvdoc_flat_int8.onnx`) |
| Entrada | `image`, 1 x 3 x 712 x 488, RGB en [0, 1] |
| Salida | `grid`, 1 x 2 x 45 x 31, coordenadas x e y en [-1, 1] |
| SHA-256 del fichero | `a09e0eb4b4f1c046408b9c92c059c9c56cf6f15ab1ea454593b42ad86f558803` |

## Arquitectura y entrenamiento

El modelo subyacente es UVDoc, una red de visión que predice una rejilla deformada de 45 x 31 puntos a partir de una imagen de documento de 488 x 712 píxeles. En esta copia, la red se exporta a ONNX con la rejilla 2D como única salida y los pesos mayores almacenados en int8 con una escala por canal, reconvertidos a coma flotante en la carga. El script `make.py` del repositorio regenera el mismo fichero a partir de un clon del código fuente de UVDoc (commit `4c9b82b537057aff2526e6dd118a847cdd072e82`, fichero `model/best_model.pkl`) con torch y onnx instalados.

El entrenamiento original de UVDoc, según la model card, se realizó sobre dos conjuntos de datos publicados bajo licencia MIT: Doc3D (documentos renderizados; sus texturas de página provienen de Yes! Magazine bajo licencia Creative Commons, de artículos de CVF Open Access y de libros de Project Gutenberg) y el conjunto UVDoc (documentos fotografiados junto con sus rejillas de referencia). No se detalla en la información disponible el número de tokens, épocas ni si hubo etapas de ajuste fino adicionales; al ser un modelo de visión, no aplican RLHF ni DPO.

## Capacidades

- Estimación de la deformación geométrica de una hoja fotografiada y salida de una rejilla 2D de 45 x 31 puntos con coordenadas en [-1, 1].
- Rectificación (flattening) de documentos curvados o con perspectiva, como paso previo a OCR.
- Inferencia sobre imágenes RGB de tamaño fijo 712 x 488, con normalización [0, 1].
- Ejecución en formato ONNX, compatible con runtimes ligeros en CPU.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para unwarping.
- No dispone de modo de razonamiento (thinking), visión general, audio ni diálogo.

## Casos de uso

- Digitalización con cámara de móvil: el modelo recibe la foto de una página curvada y devuelve la rejilla que permite aplicar una transformación inversa y obtener una imagen plana antes de pasarla a un motor de OCR, mejorando la tasa de reconocimiento en documentos con pliegues.
- Integración en un pipeline de OCR open source como heocr: se coloca como etapa de preprocesado entre la captura y el reconocimiento, con un coste de inferencia bajo al ejecutarse en ONNX.
- Escaneo de libros y archivos: permite procesar páginas fotografiadas de libros antiguos con curvatura de encuadernación, un caso frecuente en proyectos de digitalización de patrimonio documental.
- Aplicaciones móviles o de escritorio sin GPU: al ser un fichero ONNX de unos 8 MB con pesos int8, puede ejecutarse en CPU o en dispositivos de recursos limitados dentro de una app de escaneo.
- Procesado por lotes en servidor: la entrada de tamaño fijo 712 x 488 facilita el batching y la integración en servicios de digitalización documental con ONNX Runtime.
- Validación de calidad de captura: la rejilla predicha puede usarse para detectar si una foto está demasiado deformada o fuera de encuadre antes de continuar el pipeline.
- Preprocesado en sistemas de gestión documental: normalizar facturas, formularios o albaranes fotografiados antes de extraer campos con un modelo de OCR o de información documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX pesa 7.966.657 bytes (aproximadamente 8 MB) en int8, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño del modelo, cualquier GPU moderna es suficiente y no se requiere una A100 o H100.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte ONNX Runtime (por ejemplo, gamas RTX 20/30/40 o integradas).
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y cualquier runtime compatible con ONNX; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Entrada fija de 1 x 3 x 712 x 488, lo que simplifica la planificación de memoria en producción.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR/heocr-uvdoc-int8 | Document unwarping (ONNX int8) | no disponible (fichero de ~8 MB) | Imagen fija 1 x 3 x 712 x 488 | MIT | Hugging Face (0 descargas, 0 likes en la consulta) |
| UVDoc original (tanguymagne/UVDoc) | Document unwarping (PyTorch) | no disponible | Imagen; pesos en `model/best_model.pkl` | MIT | GitHub |
| DocTr / otros modelos de rectificación documental | Document unwarping | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

La alternativa directa es el UVDoc original en PyTorch: misma red y mismos pesos, pero requiere torch para la inferencia. Esta copia ONNX int8 reduce el tamaño y las dependencias a cambio de una entrada de tamaño fijo y una salida limitada a la rejilla. No se dispone de datos de benchmarks para comparar la precisión entre ambas versiones.

## Limitaciones y advertencias

- Es un modelo de visión para unwarping, no un OCR ni un modelo de lenguaje: no genera texto ni responde preguntas.
- La entrada está fijada a 712 x 488 píxeles; las imágenes de otras dimensiones deben redimensionarse o recortarse antes, lo que puede afectar a la precisión.
- La salida es una rejilla de 45 x 31 puntos en [-1, 1]; la transformación inversa para obtener la imagen plana debe implementarla el usuario.
- La cuantización int8 con una escala por canal puede introducir una pérdida de precisión frente a los pesos originales en coma flotante; no se han publicado métricas que la cuantifiquen.
- La model card indica que los autores originales no respaldan heocr ni esta copia; conviene revisar el fichero `NOTICE` para conocer los cambios realizados.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de predicciones de rejilla erróneas en documentos muy deformados, con poca textura o con iluminación adversa.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright de Tanguy Magne y el `NOTICE` de HeOCR.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia pública de validación por la comunidad.
- No se dispone de información sobre sesgos ni sobre el rendimiento en idiomas o tipos de documento concretos.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-uvdoc-int8
- Repositorio heocr: https://github.com/HeOCR/heocr
- UVDoc (código fuente): https://github.com/tanguymagne/UVDoc
- Página del proyecto UVDoc: https://igl.ethz.ch/projects/uvdoc/
- Conjunto de datos UVDoc: https://github.com/tanguymagne/UVDoc-Dataset
- Conjunto de datos Doc3D: https://github.com/cvlab-stonybrook/doc3D-dataset
