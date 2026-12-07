# foliokestrel/folio-finland-swedish-newspaper-ocr

## Resumen

Folio Finland Swedish newspaper OCR es un modelo especializado en reconocimiento óptico de caracteres (OCR) para líneas de texto impreso en sueco histórico publicado en Finlandia. Lo desarrolla el usuario foliokestrel y se distribuye como un modelo derivado (fine-tune cuantizado) de foliokestrel/folio-swedish-newspaper-ocr. Su propósito es transcribir líneas recortadas de periódicos antiguos o páginas completas acompañadas de polígonos de línea en formato PAGE XML o ALTO XML, un caso de uso poco cubierto por los OCR genéricos debido a la tipografía antiqua, el deterioro del papel y las particularidades ortográficas del sueco de Finlandia.

El modelo es extremadamente compacto: 1.317.439 parámetros y un fichero ONNX de aproximadamente 1,33 MB que se ejecuta íntegramente en CPU. A pesar de su tamaño, el autor reporta un 1,06% de CER (tasa de error por carácter) sobre 898 líneas de nueve cabeceras de periódico no vistas durante el entrenamiento, frente al 5,47% del modelo padre sueco de altura variable sobre los mismos recortes. Es relevante ahora porque demuestra que un modelo de OCR de dominio muy específico puede superar a alternativas genéricas mucho mayores en su nicho, con un coste de despliegue mínimo.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos de Hugging Face; los detalles de arquitectura interna, composición del dataset de entrenamiento y datos de benchmarks más allá del CER reportado no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de imagen a texto; pesos en ONNX y safetensors) |
| Parametros totales | 1.317.439 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa una línea de imagen por inferencia) |
| Tipos de cuantizacion | modelo ONNX ya compactado (1,33 MB); no se detallan otros formatos |
| Idiomas soportados | sueco (sv), específicamente sueco histórico de Finlandia |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (model.onnx) y safetensors |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la información disponible. Por el pipeline declarado (image-to-text) y el tamaño (1,3 millones de parámetros), se trata de un modelo de reconocimiento de líneas de texto que mapea un recorte de imagen a una secuencia de caracteres, sin que la model card especifique si emplea un codificador convolucional con decodificador CTC, un transformer ligero u otra variante. El modelo es un derivado cuantizado del modelo base foliokestrel/folio-swedish-newspaper-ocr, orientado específicamente al sueco histórico impreso en Finlandia.

El autor reporta que la evaluación se realizó sobre 898 líneas procedentes de nueve cabeceras de periódico no vistas, con 411 ediciones de carácter frente a 38.644 caracteres de referencia (1,06% CER), comparado con el 5,47% del modelo padre sueco de altura variable sobre los mismos recortes. No se publican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de líneas de texto impreso histórico en sueco de Finlandia (tipografía antiqua, prensa del siglo XIX y principios del XX).
- Procesamiento de páginas completas de periódico cuando se le suministran polígonos de línea en PAGE XML (versiones 2013 o 2019) o en ALTO XML.
- Lectura de escaneos en escala de grises de 8 bits y de 16 bits sin signo.
- Selección automática del lector cuando el idioma es desconocido, muestreando hasta cinco líneas.
- Salida en JSONL por línea, con coordenadas de la línea en el escaneo original.
- Herramientas de búsqueda de frases sobre transcripciones existentes (Folio o Tesseract TSV) y de localización de resultados en el escaneo.
- Exportación de recortes de línea etiquetados para Hugging Face Datasets y Tesseract tras la corrección.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Digitalización de herencia periodística finlandesa: el modelo transcribe líneas de periódicos históricos en sueco de Finlandia con un 1,06% de CER, lo que permite generar corpus de texto buscables a partir de colecciones escaneadas sin revisión manual exhaustiva.
- Corrección de OCR existente en bibliotecas: la herramienta de puntuación compara un grupo de reconocimiento OCR-D contra las imágenes de línea revisadas, lo que sirve para evaluar y mejorar transcripciones ALTO o PAGE ya producidas por otros motores.
- Búsqueda de citas en colecciones ALTO: el flujo de búsqueda devuelve cada línea coincidente con su rectángulo de píxeles, útil para investigadores que necesitan localizar una cita y verla sobre el escaneo original.
- Edición y revisión colaborativa: el lector de navegador permite abrir una columna de 1889, transcribir líneas y exportar correcciones a PAGE XML, lo que encaja en proyectos de crowdsourcing de transcripción.
- Creación de datasets de entrenamiento: tras la revisión, el exportador genera recortes PNG originales con texto revisado listos para Hugging Face Datasets y Tesseract, lo que alimenta el reentrenamiento de modelos OCR.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con un modelo de 1,33 MB, se puede integrar en servidores modestos, portátiles o pipelines de digitalización masiva sin infraestructura acelerada.
- Procesamiento por lotes de páginas con PAGE XML: el comando `folio-svfi-pagexml` lee los polígonos suministrados y escribe lecturas en JSONL, adecuado para automatizar la transcripción de lotes completos de escaneos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| CER sobre 898 líneas de 9 cabeceras no vistas | 1,06% (411 ediciones / 38.644 caracteres) | Modelo padre sueco de altura variable: 5,47% sobre los mismos recortes |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo ONNX de 1,33 MB está diseñado para ejecutarse en CPU sin GPU.
- VRAM estimada: no aplica; el modelo se ejecuta en memoria del sistema.
- GPU recomendadas: no necesarias; no se documenta soporte GPU específico.
- Cabe en cualquier equipo consumer: el requisito principal es Python 3.10 o 3.11 y las dependencias del fichero requirements.txt.
- Opciones de despliegue: paquete Python `folio_finland_swedish_ocr` (wheel), scripts `folio_fraktur.py` y `read_page_lines.py`, comandos `folio-svfi-line`, `folio-svfi-pagexml` y `folio-svfi-page`, y lector en navegador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| folio-finland-swedish-newspaper-ocr | 1.317.439 | no disponible (línea a línea) | 1,06% | CC BY-SA 4.0 | Hugging Face, ONNX |
| folio-swedish-newspaper-ocr (modelo padre) | no disponible | no disponible | 5,47% sobre los mismos recortes | no disponible | Hugging Face |
| OCR genéricos (Tesseract, etc.) | no aplica | no aplica | no disponible en la información | variable | amplia |

No se dispone de datos comparativos con otros modelos especializados en OCR histórico de sueco de Finlandia en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para sueco histórico impreso en Finlandia; no se garantiza su rendimiento en sueco contemporáneo ni en otras lenguas.
- Requiere imágenes de línea recortadas o polígonos de línea en PAGE XML o ALTO XML; no localiza líneas por sí solo en un escaneo sin esa información de layout.
- El autor advierte que en el ejemplo de 1899 el TIFF y su fichero PAGE difieren en las dimensiones declaradas; los polígonos publicados se verificaron en coordenadas nativas del escaneo, por lo que es necesario usar `--native-coordinates` cuando corresponda.
- Riesgo de alucinación y errores en tipografía deteriorada, manchas o líneas de baja resolución; se recomienda revisión humana en producción.
- La licencia CC BY-SA 4.0 exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar el uso comercial.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá del CER reportado.
- El modelo es un derivado cuantizado del modelo base; cambios en el modelo padre no se reflejan automáticamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-finland-swedish-newspaper-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Guía de API Python e instalación: python/README.md (dentro del repositorio)
- Lector de periódicos descargable (ZIP de 215 MB): https://huggingface.co/foliokestrel/folio-finland-swedish-newspaper-ocr/resolve/6e838197198cf92204728425e190cc237ff039b6/bilingual/alto/phrase-search/downloads/finland-newspaper-reader.zip
- Lector en navegador: https://foliokestrel-swedish-newspaper-lines.static.hf.space/antiqua/page.html
- Ejemplo de corrección de 22 líneas de 1889: https://foliokestrel-swedish-newspaper-lines.static.hf.space/antiqua/1889-proofreading.html
- Lector ALTO: https://foliokestrel-swedish-newspaper-lines.static.hf.space/alto/index.html
- Página completa de Wasa-Posten 1909: https://foliokestrel-swedish-newspaper-lines.static.hf.space/alto/wasa-posten-1909.html
