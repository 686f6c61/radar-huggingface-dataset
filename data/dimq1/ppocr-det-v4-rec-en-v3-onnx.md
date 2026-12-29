# DimQ1/ppocr-det-v4-rec-en-v3-onnx

## Resumen

DimQ1/ppocr-det-v4-rec-en-v3-onnx es un repositorio que empaqueta en formato ONNX dos modelos de la familia PaddleOCR: el detector de texto PP-OCRv4 y el reconocedor en inglés PP-OCRv3, junto con el diccionario de caracteres del reconocedor (`dict.txt`, 190 bytes). No es una release oficial de los proyectos upstream, sino una copia sin modificar publicada por el usuario DimQ1, según indica la propia model card.

El problema que resuelve es el de OCR en dos etapas: localizar líneas de texto en una imagen (detección) y transcribir dígitos y letras latinas (reconocimiento). Su relevancia práctica está en el tamaño reducido de los artefactos (4,7 MB el detector y 9,0 MB el reconocedor) y en el formato ONNX, que permite ejecutar la inferencia en CPU o GPU mediante ONNX Runtime sin depender del stack completo de PaddlePaddle, algo útil para aplicaciones de escritorio que procesan imágenes localmente.

No se dispone de información sobre arquitectura interna detallada, número de parámetros, longitud de contexto ni proceso de entrenamiento en la información proporcionada; la model card solo documenta los ficheros, sus hashes y la licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelos PaddleOCR: detector PP-OCRv4 y reconocedor PP-OCRv3, exportados a ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de imagen) |
| Tipos de cuantización | no disponible (los ficheros publicados son ONNX sin cuantizar según la model card) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`det.onnx`, `rec.onnx`) más `dict.txt` |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna de los modelos. Se trata de dos modelos independientes de PaddleOCR: un detector de texto PP-OCRv4 (`det.onnx`, 4.745.517 bytes) y un reconocedor inglés PP-OCRv3 (`rec.onnx`, 8.967.018 bytes), acompañados de un diccionario de caracteres (`dict.txt`, 190 bytes) que define el vocabulario del reconocedor. Ambos se distribuyen como ficheros ONNX sin modificar respecto a los proyectos upstream.

No hay datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de ajuste (RLHF, DPO u otras) ni innovaciones técnicas específicas. La model card únicamente documenta versiones (v1.0.0), hashes SHA-256 de cada fichero y la política de versionado por tags inmutables.

## Capacidades

- Detección de líneas de texto en imágenes mediante `det.onnx` (PP-OCRv4).
- Reconocimiento de texto impreso en inglés, incluyendo dígitos y letras latinas, mediante `rec.onnx` (PP-OCRv3).
- Pipeline image-to-text en dos etapas: detección de regiones de texto y posterior reconocimiento.
- Ejecución mediante ONNX Runtime, lo que permite inferencia en CPU o GPU sin PaddlePaddle.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del OCR.
- El reconocedor está limitado al conjunto de 190 caracteres definido en `dict.txt`; no se documenta soporte multilingüe más allá del inglés.

## Casos de uso

- Digitalización de gráficos impresos en aplicaciones de escritorio: la model card indica explícitamente que una app de escritorio descarga estos ficheros para leer gráficos impresos en el equipo del usuario, aprovechando el tamaño reducido (menos de 15 MB en total) y la ejecución local con ONNX Runtime.
- Extracción de texto de capturas y documentos escaneados en inglés: el pipeline detección + reconocimiento permite obtener el texto de una imagen sin enviar datos a servicios externos, lo que resulta adecuado para flujos con requisitos de privacidad.
- Procesamiento por lotes de formularios y etiquetas en inglés: al ser modelos pequeños y en ONNX, se pueden ejecutar en CPU en servidores sin GPU para tareas de extracción de campos numéricos y alfanuméricos.
- Integración en pipelines de visión por computador existentes: los ficheros ONNX se cargan directamente en ONNX Runtime dentro de aplicaciones Python, C++ o .NET, lo que facilita añadir OCR a sistemas ya desplegados.
- Digitalización de tablas y gráficas con ejes y leyendas en inglés: el detector localiza las líneas de texto y el reconocedor transcribe dígitos y etiquetas, útil para extraer valores de gráficos impresos.
- Preprocesado para sistemas de búsqueda documental: convertir imágenes de documentos en inglés a texto indexable antes de pasarlo a un motor de búsqueda o a un modelo de lenguaje.
- Verificación de integridad en despliegues reproducibles: la model card publica SHA-256 por fichero y tags inmutables, lo que permite fijar versiones exactas en entornos de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de los ficheros (4,7 MB y 9,0 MB), la inferencia en CPU es viable y el consumo de memoria es reducido.
- GPU recomendadas: no disponible; al ser modelos ONNX pequeños, cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) es suficiente, aunque no se documentan requisitos específicos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer, dado el tamaño de los modelos; no se aportan cifras oficiales.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de OCR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de este repositorio que permitan una comparativa cuantitativa. Como alternativas de la misma categoría (OCR en inglés en formato ONNX o ligero) podrían considerarse las releases oficiales de PaddleOCR (PP-OCRv4/v3) y otros modelos OCR de código abierto, pero no se han proporcionado datos comparativos en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimQ1/ppocr-det-v4-rec-en-v3-onnx | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (ONNX) |
| PaddleOCR oficial (PP-OCRv4/v3) | no disponible | no aplica | no disponible | Apache-2.0 (según upstream) | Repositorio PaddleOCR |
| Otras alternativas OCR | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El reconocedor solo cubre inglés y un vocabulario de 190 caracteres definido en `dict.txt`; no se documenta soporte para otros idiomas ni para alfabetos no latinos.
- No es una release oficial de PaddleOCR: la model card indica que son copias sin modificar de los proyectos upstream y remite a `NOTICE.md`; conviene verificar la procedencia y los hashes antes de usarlos en producción.
- No se documentan sesgos, tasas de alucinación ni métricas de precisión; al ser un sistema OCR, los errores de reconocimiento en imágenes de baja calidad, fuentes decorativas o texto manuscrito son un riesgo no cuantificado.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de copias de modelos upstream conviene revisar también las licencias y avisos de los proyectos originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que puede no estar completamente poblado o que la métrica no refleja los ficheros; conviene comprobar la disponibilidad real de los artefactos.
- No se documenta ningún proceso de cuantización ni optimización; el rendimiento real en CPU/GPU no está medido en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DimQ1/ppocr-det-v4-rec-en-v3-onnx
- Fichero detector (tag v1.0.0): https://huggingface.co/DimQ1/ppocr-det-v4-rec-en-v3-onnx/resolve/v1.0.0/det.onnx
- Repositorio PaddleOCR (upstream, no enlazado en la model card): no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
