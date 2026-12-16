# mlboydaisuke/Pleias-OCR-LiteRT

## Resumen

Pleias-OCR-LiteRT es una conversión a LiteRT (TFLite) del sistema de OCR modular Pleias-OCR, desarrollado originalmente por PleIAs. El modelo original es un sistema OCR de 28 millones de parámetros con licencia MIT que lee imágenes de páginas y produce Markdown estructurado, con tablas en HTML y fórmulas en LaTeX. Esta versión, publicada por mlboydaisuke, empaqueta las 14 redes del sistema como grafos LiteRT en float32 junto con el paquete Python original del autor para ejecutar el pipeline completo de página.

La relevancia de esta conversión radica en que permite ejecutar el OCR en dispositivos con LiteRT (incluido Android mediante el runtime de Google), aunque el pipeline completo de página (detección, post-procesado, enrutado, decodificación, layout y Markdown) sigue siendo Python con OpenCV, por lo que en Android solo se han validado las redes individualmente, no la página completa. El repositorio ocupa 0,1 GB e incluye los 14 grafos `.tflite` (112.117.208 bytes en total), el motor LiteRT, vocabulario, tablas de configuración y la tabla de embeddings de layout.

Es una opción interesante para quienes necesitan OCR ligero (28M de parámetros) ejecutable en CPU sin GPU, con salida estructurada lista para pipelines de document parsing, aunque con limitaciones importantes: tamaños de entrada fijos, solo float32 y pipeline de página dependiente de Python/OpenCV.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sistema OCR modular de 14 redes (no disponible la arquitectura interna de cada red) |
| Parámetros totales | 28 millones (según la model card original de Pleias-OCR) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo image-to-text, no de texto) |
| Tipos de cuantización | Float32 únicamente; no hay versión int8 |
| Idiomas soportados | No disponibles en la ficha; la model card menciona páginas de prueba en neerlandés, coreano, inglés, japonés, francés, chino y árabe |
| Licencia | MIT (con carpeta `pleias_ocr/omr_runtime/` bajo Apache-2.0) |
| Formato de pesos | LiteRT / TFLite (14 grafos `.tflite`), más tablas `.npy` y paquete Python |

## Arquitectura y entrenamiento

El sistema original Pleias-OCR es un OCR modular compuesto por 14 redes neuronales que cubren detección de líneas, reconocimiento de texto (incluyendo reconocedores para otros alfabetos y para escritura manuscrita), localización de líneas manuscritas, análisis de layout y decodificación a Markdown. La conversión a LiteRT mantiene las 14 redes como grafos independientes en float32, con tamaños de entrada fijos derivados de las ocho páginas de muestra usadas durante la validación de la conversión.

No se dispone de información sobre los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. La conversión se realizó con la herramienta `hf-to-litertlm` a partir de la revisión `1b64b7684b08` de PleIAs/Pleias-OCR. La validación reportada compara la salida de los grafos LiteRT con el modelo PyTorch original en ocho páginas de muestra (neerlandés, coreano, inglés, japonés, francés, chino, árabe y una página en inglés con fórmulas), obteniendo el mismo Markdown con tasa de error de caracteres 0 y el mismo número de líneas. En un Pixel 8a, ejecutando cada red por separado con LiteRT CompiledModel a 4 hilos (79 llamadas en total), todas las salidas float quedaron dentro de 0,001 de la salida de referencia en Linux y todas las salidas enteras fueron idénticas.

## Capacidades

- OCR de imágenes de página completa con salida en Markdown.
- Conversión de tablas a HTML y de fórmulas a LaTeX.
- Salida estructurada: el método `predict_file` devuelve un objeto con `markdown` y `json`.
- Reconocimiento de múltiples escrituras: la model card menciona páginas de prueba en neerlandés, coreano, inglés, japonés, francés, chino y árabe.
- Reconocimiento de escritura manuscrita (existe un reconocedor específico y un localizador de líneas manuscritas, aunque no se usaron en las páginas de muestra).
- Ejecución en CPU Linux x86-64 con Python; redes individuales validadas en CPU de Pixel 8a.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades de LLM.

## Casos de uso

- Digitalización de documentos escaneados en servidores sin GPU: el sistema de 28M de parámetros corre en CPU Linux x86-64 con Python y produce Markdown listo para indexar, con tablas en HTML y fórmulas en LaTeX, lo que lo hace adecuado para pipelines de extracción de documentos científicos o administrativos.
- Extracción de fórmulas matemáticas de artículos: la conversión a LaTeX permite integrar el OCR en flujos de publicación académica o en bases de conocimiento matemático sin post-procesado manual de fórmulas.
- Procesamiento de documentos multilingües: al haberse validado páginas en neerlandés, coreano, inglés, japonés, francés, chino y árabe, es utilizable en entornos con corpus mixtos, siempre que los tamaños de página estén dentro de los límites fijos del detector.
- Integración en aplicaciones Android mediante LiteRT: las 14 redes pueden ejecutarse con LiteRT CompiledModel en CPU (validado en Pixel 8a), aunque el pipeline de página completo requiere reimplementar en Android la parte de OpenCV (detección, routing, layout y Markdown).
- Pipeline de document parsing con salida JSON: el método `predict_file` devuelve `markdown` y `json`, lo que facilita la integración en sistemas de gestión documental que necesitan campos estructurados además del texto.
- Prototipado y evaluación de OCR ligero: con 0,1 GB de repo y licencia MIT, es una base práctica para comparar calidad de OCR en CPU frente a modelos mayores, usando las ocho páginas de muestra como conjunto de verificación.
- Reconocimiento de escritura manuscrita: el sistema incluye un reconocedor de manuscrito y un localizador de líneas manuscritas, aunque la model card indica que no se ejercitaron en las páginas de muestra; sería aplicable a formularios o notas manuscritas tras validar esos grafos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la validación de fidelidad de la conversión: tasa de error de caracteres 0 y el mismo número de líneas en las ocho páginas de muestra frente al modelo PyTorch original, y desviación máxima de 0,001 en salidas float (salidas enteras idénticas) en Pixel 8a. La model card indica que la velocidad "sigue ajustándose".

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; el modelo tiene 28M de parámetros en float32 (los 14 grafos `.tflite` suman 112.117.208 bytes, unos 107 MB).
- GPU recomendadas: no se mencionan; la validación se hizo en CPU Linux x86-64 y en CPU de Pixel 8a.
- Cabe en cualquier equipo consumer: el repo completo ocupa 0,1 GB y la ejecución validada es en CPU.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.2.0`) con Python 3.12; el ejemplo de la model card usa `uv` con `numpy`, `pillow`, `opencv-python-headless` y `onnxruntime` (el paquete original importa `onnxruntime` al arrancar). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la velocidad sigue en ajuste.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pleias-OCR-LiteRT | 28M | No disponible (image-to-text) | CER 0 frente al original en 8 páginas de muestra | MIT | Hugging Face, LiteRT/TFLite |
| PleIAs/Pleias-OCR (original) | 28M | No disponible (image-to-text) | Referencia de la conversión | MIT | Hugging Face, PyTorch |
| Otros OCR (no disponibles en la información) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos OCR en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Tamaños de entrada fijos: los grafos tienen dimensiones de entrada fijas tomadas de las ocho páginas de muestra; una página cuyo canvas del detector, tiras de línea o número de líneas quede fuera de esos límites provoca un error que nombra la red afectada.
- Pipeline de página dependiente de Python y OpenCV: en Android solo se han ejecutado las redes individualmente, no la página completa; portar el pipeline completo a Android requiere reescribir esa parte.
- Solo float32: no existe versión int8, lo que limita la reducción de tamaño y el rendimiento en dispositivos móviles.
- Dependencia de `onnxruntime`: el paquete original del autor lo importa al arrancar, por lo que debe instalarse aunque la inferencia use LiteRT.
- Riesgo de alucinación y sesgos: no hay información disponible sobre sesgos ni tasas de error en producción; la validación se limita a ocho páginas de muestra.
- Idiomas: la ficha de Hugging Face no lista idiomas soportados; el multilingüismo se infiere de las páginas de muestra y no de una declaración formal.
- Licencia: MIT en general, pero la carpeta `pleias_ocr/omr_runtime/` mantiene Apache-2.0 con su propio LICENSE y NOTICE (incluye `copisteria` de KobiMusic); hay que respetar ambas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Pleias-OCR-LiteRT
- Modelo base: https://huggingface.co/PleIAs/Pleias-OCR
- Herramienta de conversión: https://github.com/john-rocky/hf-to-litertlm
- Documentación de la conversión: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/pleias-ocr.md
- Dependencia incluida (copisteria): https://github.com/kobimusic/copisteria
