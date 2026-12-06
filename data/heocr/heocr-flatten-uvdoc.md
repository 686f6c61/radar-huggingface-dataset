# HeOCR/heocr-flatten-uvdoc

## Resumen

heocr-flatten-uvdoc es una conversión a ONNX del modelo UVDoc ("UVDoc: Neural Grid-based Document Unwarping", Verhoeven, Magne y Sorkine-Hornung, SIGGRAPH Asia 2023), un sistema de enderezado de documentos fotografiados. El modelo no lo ha entrenado HeOCR: se trata de una exportación del checkpoint original `best_model.pkl` del repositorio `tanguymagne/UVDoc` (commit `4c9b82b5`), reescrito como grafo ONNX de tamaño fijo y con los pesos de mayor volumen cuantizados a int8.

Su función es concreta: dada una imagen RGB de un folio fotografiado en perspectiva o con curvatura (un libro abierto, una hoja doblada), predice una malla de deformación de 45 x 31 puntos que permite rectificar la imagen antes de pasarla a un motor de OCR. HeOCR lo utiliza como etapa de preprocesado dentro de su pipeline de reconocimiento, de ahí el nombre del repositorio.

La relevancia práctica está en el formato: un único fichero ONNX de 7.966.657 bytes (unos 7,6 MB) con entrada y salida fijas, sin dependencia de PyTorch en tiempo de inferencia y con licencia MIT. No es un modelo de lenguaje ni un OCR: es un módulo de visión geométrica especializado y de huella mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal basada en malla (grid-based) para document unwarping; predicción de campo de deformación sobre rejilla 45 x 31 |
| Parametros totales | no disponible (pesos de mayor volumen en int8; fichero ONNX de 7.966.657 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija 1 x 3 x 712 x 488) |
| Tipos de cuantizacion | int8 con una escala por canal para los pesos de mayor tamaño, de-cuantizados a coma flotante al cargar; exportación ONNX |
| Idiomas soportados | no disponible (no procesa texto; opera sobre imágenes) |
| Licencia | MIT (Copyright (c) 2023 Tanguy MAGNE) |
| Formato de pesos | ONNX (`uvdoc_flat_int8.onnx`, sha256 `a09e0eb4b4f1c046408b9c92c059c9c56cf6f15ab1ea454593b42ad86f558803`) |

## Arquitectura y entrenamiento

UVDoc, el modelo original, predice una malla de deformación en lugar de una imagen rectificada directamente: para un conjunto de puntos distribuidos uniformemente sobre la hoja plana, estima sus coordenadas x e y en la fotografía. En esta exportación la salida es exactamente eso, un tensor `grid` de forma 1 x 2 x 45 x 31 con valores normalizados entre -1 y 1, y la entrada es `image`, 1 x 3 x 712 x 488 en RGB con rango 0 a 1. El warping posterior de la imagen a partir de la malla corre a cargo del consumidor del modelo.

El entrenamiento lo realizaron los autores originales con dos conjuntos de datos publicados bajo licencia MIT: Doc3D (documentos renderizados, con texturas procedentes de Yes! Magazine bajo licencia Creative Commons, artículos de CVF Open Access y libros de Project Gutenberg) y el dataset UVDoc (documentos fotografiados junto con sus mallas de referencia). HeOCR no ha entrenado nada: el script `make.py` reproduce la exportación desde un clon del repositorio original con `python make.py PATH_TO_UVDOC` (requiere torch y onnx instalados) y genera los mismos bytes. No se detalla en la información disponible la composición exacta de la arquitectura interna ni el número de tokens o épocas de entrenamiento.

## Capacidades

- Estimación de deformación geométrica de documentos fotografiados: devuelve la malla 45 x 31 que mapea la hoja plana a la imagen capturada.
- Rectificación de perspectiva y curvatura previa a OCR (libros abiertos, hojas dobladas, fotos en ángulo).
- Entrada de tamaño fijo (712 x 488 px) con salida de forma fija, lo que simplifica el despliegue en entornos con requisitos deterministas.
- Ejecución sin PyTorch: el fichero ONNX se puede servir con ONNX Runtime u otros runners compatibles.
- No realiza reconocimiento de texto, detección de regiones, traducción ni generación de lenguaje.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa idioma alguno.

## Casos de uso

- Digitalización de libros: para páginas fotografiadas con curvatura de encuadernación, el modelo estima la malla de deformación y permite rectificar la página antes de pasarla a un OCR, mejorando la tasa de acierto en líneas cercanas al lomo.
- Preprocesado en pipelines OCR móviles: al ser un ONNX de 7,6 MB con entrada fija, se puede integrar como etapa previa en una app de escaneo en dispositivo sin arrastrar el runtime de PyTorch.
- Procesado por lotes de archivos fotográficos: en un servicio de digitalización masiva, aplicar la malla predicha y remuestrear la imagen con una transformación afín o de perspectiva antes de la extracción de texto.
- Corrección de fotos de documentos tomadas por usuarios: en un flujo de atención al cliente donde el usuario envía una foto de una factura o un formulario, el módulo normaliza la geometría y reduce fallos de lectura por inclinación.
- Extracción de datos de formularios en papel: combinado con un detector de regiones y un OCR, la rectificación previa mejora la localización de campos en documentos escaneados con perspectiva.
- Investigación en visión documental: al ser una exportación reproducible del checkpoint original, sirve como referencia para comparar métodos de unwarping o para experimentar con la malla de salida sin depender del código de entrenamiento.
- Integración en herramientas de escritorio de escaneo: el tamaño reducido y la licencia MIT permiten empaquetarlo en utilidades de línea de comandos o plugins de captura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX ocupa 7,6 MB y la entrada es una única imagen de 712 x 488 px, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con ONNX Runtime. Cualquier GPU con soporte de ONNX Runtime (por ejemplo, GTX 1060 en adelante) es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo actual; el cuello de botella es el remuestreo de la imagen, no la red.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), ejecución en Python con `onnxruntime`, integración en servicios C++/Rust mediante los bindings de ONNX Runtime; no aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-flatten-uvdoc | UVDoc exportado a ONNX int8 | Imagen fija 712 x 488 | Malla 45 x 31 | MIT | Hugging Face (este repo) |
| UVDoc original (`tanguymagne/UVDoc`) | Implementación de referencia en PyTorch | Configurable | Malla | MIT | GitHub |
| DocTr / otros unwarping | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el propio UVDoc original: esta versión fija la resolución de entrada, elimina la dependencia de PyTorch y cuantiza parte de los pesos a int8, a cambio de perder flexibilidad de tamaño de entrada. No se dispone de datos de benchmarks para comparar la precisión de esta exportación frente al checkpoint original.

## Limitaciones y advertencias

- Entrada de tamaño fijo: solo acepta imágenes de 712 x 488 px; cualquier otra resolución debe redimensionarse antes, lo que puede alterar la geometría y la calidad de la malla.
- Salida limitada a la malla: no devuelve la imagen rectificada; el consumidor debe aplicar el warping con la malla predicha.
- No es un OCR ni un modelo de lenguaje: no reconoce texto, no responde a prompts y no admite instrucciones.
- La cuantización int8 de los pesos de mayor volumen puede introducir una ligera pérdida de precisión frente al checkpoint original; no se publican métricas que la cuantifiquen.
- No se documentan sesgos ni evaluación de robustez fuera de los conjuntos Doc3D y UVDoc; el rendimiento en documentos con geometrías extremas o condiciones de iluminación atípicas no está caracterizado en la información disponible.
- Licencia MIT permite uso comercial, pero el aviso NOTICE indica que los autores originales no respaldan heocr ni esta copia; conviene conservar los avisos de copyright y licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento por parte de terceros.
- No se especifican requisitos de versiones de ONNX Runtime ni compatibilidad con opsets concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-flatten-uvdoc
- Repositorio de HeOCR: https://github.com/HeOCR/heocr
- UVDoc original (código): https://github.com/tanguymagne/UVDoc
- Página del proyecto UVDoc (ETH Zúrich): https://igl.ethz.ch/projects/uvdoc/
- Dataset UVDoc: https://github.com/tanguymagne/UVDoc-Dataset
- Dataset Doc3D: https://github.com/cvlab-stonybrook/doc3D-dataset
