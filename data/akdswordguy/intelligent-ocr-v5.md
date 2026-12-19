# akdswordguy/intelligent-ocr-v5

## Resumen

Intelligent OCR v5 es un modelo de reconocimiento de texto manuscrito en inglés desarrollado por el usuario akdswordguy, consistente en un fine-tuning de `microsoft/trocr-base-stage1` (arquitectura TrOCR, encoder de visión ViT más decoder de texto tipo Transformer) especializado en lectura de líneas manuscritas. El modelo se distribuye junto a un modelo de lenguaje de trigramas de palabras que la aplicación compañera utiliza en sus pasadas de corrección. Su relevancia radica en que ofrece métricas de error competitivas en el conjunto de test de IAM (CER del 3,37 % y WER del 9,27 % en modo insensible a mayúsculas), con una licencia estrictamente no comercial derivada de los términos del dataset IAM.

El checkpoint está pensado para recibir una única línea de escritura ya recortada como entrada, no una página completa: la detección y segmentación de líneas es responsabilidad de la aplicación que lo integra. El repositorio contiene únicamente los pesos (1,5 GB), sin datos de entrenamiento ni transcripciones, y no redistribuye el dataset IAM. La licencia `iam-non-commercial-research` restringe el uso a investigación, estudio, docencia y uso personal, prohibiendo cualquier uso comercial o redistribución como parte de un producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder de visión ViT + decoder Transformer de texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | iam-non-commercial-research (other) |
| Formato de pesos | safetensors (repositorio de 1,5 GB en transformers) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/trocr-base-stage1`, elegido deliberadamente en lugar de `trocr-base-handwritten` porque este último ya había sido ajustado sobre IAM y habría invalidado la evaluación. La entrada esperada es una línea de escritura manuscrita recortada; la decodificación emplea búsqueda por haces con 4 beams y supresión de tokens especiales (`beam4_suppress`), una configuración que el autor midió frente a la decodificación greedy (1,8 veces más rápida pero claramente peor). El checkpoint se inicializó desde un checkpoint anterior del mismo proyecto entrenado solo con IAM.

Los datos de entrenamiento combinan IAM train (división independiente del escritor) al 55 %, GNHK train al 20 %, school_notebooks_EN train al 10 % y líneas sintéticas al 15 %. Se entrenó durante 8 épocas con 17 000 líneas por época, tasa de aprendizaje de 5e-6 y aumentación fotográfica con probabilidad 0,2 por transformación. Junto al reconocedor se distribuye un modelo de lenguaje de trigramas de palabras (entrenado con WikiText-103) que la aplicación usa en sus pasadas de corrección.

## Capacidades

- Reconocimiento de texto manuscrito en inglés a nivel de línea (image-to-text).
- Decodificación por búsqueda de haces (4 beams) con supresión de tokens especiales.
- Corrección posterior mediante un modelo de trigramas de palabras incluido en el repositorio.
- Lectura de escritura manuscrita limpia y bien iluminada con alta precisión (CER del 3,37 % en IAM test).
- Capacidad limitada de lectura de texto impreso (el autor indica que lo lee, pero mal).
- Sin soporte de tool calling, agentes, visión general, audio ni modo de razonamiento.
- No multilingüe: únicamente inglés.

## Casos de uso

- Digitalización de notas manuscritas de investigación: el modelo convierte líneas recortadas de cuadernos o formularios en texto editable, con CER esperado del 6-11 % en escritura escolar no vista, adecuado para transcripción asistida con revisión humana.
- Archivo y preservación documental en ámbito académico: digitalización de colecciones manuscritas en inglés dentro de proyectos de investigación o bibliotecas, donde la licencia no comercial encaja con el uso previsto.
- Herramientas de accesibilidad para estudiantes: integración en aplicaciones que transcriben apuntes manuscritos para personas con dificultades de lectura, siempre en contexto educativo o personal.
- Extracción de texto en pipelines de OCR con segmentación previa: combinado con un detector de líneas (que debe aportar la aplicación), permite procesar páginas completas y obtener texto en orden de lectura.
- Corrección ortográfica asistida: el modelo de trigramas de palabras incluido permite corregir errores típicos del reconocedor (espacios insertados dentro de palabras, confusiones de caracteres) en una segunda pasada.
- Evaluación comparativa de reconocedores manuscritos: como referencia reproducible sobre IAM test (CER 3,37 %, WER 9,27 %) para investigadores que comparan arquitecturas TrOCR frente a alternativas.
- Prototipado de aplicaciones de lectura de manuscritos en móvil: el autor documenta un CER de ~40 % de extremo a extremo en fotos de cuadernos reales, útil para calibrar expectativas antes de invertir en segmentación.

## Benchmarks y rendimiento

Resultados medidos sobre divisiones de test selladas, leídas una sola vez y nunca usadas para seleccionar configuración. Métricas insensibles a mayúsculas y con espacios colapsados; entre paréntesis, métricas estrictas sensibles a mayúsculas.

| Split | Líneas | CER | WER |
|---|---|---|---|
| IAM test | 1 925 | 3,37 % (3,53 %) | 9,27 % (9,80 %) |
| school_notebooks_EN test | 505 | 10,78 % (11,04 %) | 21,33 % (22,60 %) |

El autor advierte que school_notebooks_EN solo tiene 12 escritores (6 train / 3 val / 3 test), por lo que cada cifra promedia tres personas; el CER por escritor en los seis escritores retenidos oscila entre 5,75 % y 14,72 % (un rango de 2,6 veces). En escritura escolar no vista, el rango esperado es de ~6-11 % CER y ~17-21 % WER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,5 GB, lo que sugiere que el checkpoint en precisión completa cabe en GPUs de gama media, pero no se especifica el consumo exacto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por tamaño del repositorio (1,5 GB) es plausible que quepa en GPUs de consumo, pero el dato no está en la información disponible.
- Opciones de despliegue: la librería indicada es `transformers`; el autor no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor solo menciona que la decodificación greedy era 1,8 veces más rápida que la búsqueda por haces de 4 beams, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intelligent-ocr-v5 (este modelo) | no disponible | no disponible | IAM test: CER 3,37 %, WER 9,27 % | iam-non-commercial-research | Hugging Face (0 descargas, 0 likes) |
| microsoft/trocr-base-handwritten | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (modelo base de referencia) |
| microsoft/trocr-base-stage1 | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (modelo base del que deriva) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia no comercial: los pesos derivan del dataset IAM, distribuido solo para investigación no comercial. Se permite investigación, estudio, docencia y uso personal; se prohíbe cualquier uso comercial o redistribución como parte de un producto. El código del proyecto es MIT, pero los pesos no.
- IAM mide el reconocedor, no un producto: en fotos de cuadernos reales la aplicación alcanza ~40 % CER de extremo a extremo, y ~21 % con cajas de línea correctas, lo que indica que aproximadamente la mitad del error proviene de la segmentación de líneas, no de la lectura.
- Solo escritura manuscrita: el texto impreso se lee, pero mal.
- Solo líneas en orden de lectura: columnas, tablas, notas marginales y diagramas se procesan como líneas de texto.
- Artefacto conocido: el checkpoint inserta a veces espacios dentro de palabras (`aswell` → `as well`, `CSE` → `C B E C`); tiene el mejor CER y el peor WER de los tres checkpoints del proyecto por esta razón.
- Solo inglés: no soporta otros idiomas.
- Variabilidad entre escritores: en school_notebooks_EN el CER por escritor varía de 5,75 % a 14,72 %, y un escritor nuevo puede caer fuera de ese rango.
- El repositorio contiene solo pesos: no incluye datos IAM, imágenes de entrenamiento ni transcripciones; quien necesite el dataset debe obtenerlo de sus mantenedores bajo sus propios términos.
- Riesgo de alucinación: no documentado explícitamente, pero el artefacto de inserción de espacios y la naturaleza generativa del decoder implican transcripciones potencialmente incorrectas que requieren revisión.

## Enlaces

- Hugging Face: https://huggingface.co/akdswordguy/intelligent-ocr-v5
- Licencia y términos del dataset IAM: https://fki.tic.heia-fr.ch/databases/iam-handwriting-database
- Modelo base: https://huggingface.co/microsoft/trocr-base-stage1
- Referencia de IAM: Marti & Bunke, *The IAM-database: an English sentence database for offline handwriting recognition*, IJDAR 2002 (no se proporciona URL directa en la información disponible).
- Referencia de GNHK: Lee, Chung & Lee, *GNHK: A Dataset for English Handwriting in the Wild*, ICDAR 2021, CC BY 4.0 (no se proporciona URL directa en la información disponible).
- Dataset school_notebooks_EN: `ai-forever`, MIT (no se proporciona URL directa en la información disponible).
- WikiText-103 (solo para el modelo de lenguaje): CC BY-SA 3.0 (no se proporciona URL directa en la información disponible).
