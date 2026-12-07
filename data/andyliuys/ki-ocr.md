# AndyLiuys/Ki-OCR

## Resumen

Ki-OCR es un modelo especializado en análisis y conversión de documentos (document parsing) con un enfoque particular en el reconocimiento de fórmulas matemáticas. Lo desarrolla el grupo NJUNLP y se distribuye a través de la cuenta de Hugging Face AndyLiuys. El modelo es un destilado de OXR-1.0, un parser de documentos de 1.300 millones de parámetros, y su objetivo es mejorar la capacidad de reconocimiento de fórmulas manteniendo la calidad general del parsing de documentos.

La relevancia de Ki-OCR radica en su enfoque de destilación on-policy (On-Policy Distillation, OPD) aplicada a un dominio especializado. En lugar de entrenar desde cero, el modelo parte de OXR-1.0 como estudiante y utiliza MiniCPM-OCR 1.0 como profesor, alineando los vocabularios de ambos modelos y minimizando la divergencia KL inversa sobre los 64 candidatos principales. Este enfoque permite mejorar una capacidad concreta (fórmulas) sin degradar el resto del pipeline.

Con 1.378.795.752 parámetros y un tamaño de repositorio de 2,8 GB, Ki-OCR se posiciona como una alternativa compacta para tareas de parsing de documentos en producción. Su licencia es la oxr-license, una licencia personalizada derivada del modelo base, lo que condiciona su uso comercial. El modelo está disponible en formato safetensors con código personalizado (custom_code) y requiere infraestructura específica para su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de visión-lenguaje especializado en parsing de documentos, derivado de OXR-1.0) |
| Parametros totales | 1.378.795.752 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | oxr-license (licencia personalizada, derivada de OXR-1.0) |
| Formato de pesos | safetensors |
| Modelo base | SoMarkAI/OXR-1.0 |
| Tamano del repositorio | 2,8 GB |
| Tags | ki_ocr, custom_code, region:us |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

Ki-OCR conserva la arquitectura y el pipeline de parsing de documentos de OXR-1.0, con adaptaciones en el código y la configuración para el registro y la carga del modelo. Se trata de un modelo de visión-lenguaje especializado en la conversión de imágenes de documentos a Markdown estructurado, incluyendo texto, fórmulas, tablas y orden de lectura. No se dispone de detalles sobre el número de capas, dimensión oculta o mecanismo de atención en la información proporcionada.

El entrenamiento se basa en el dataset público IBEM-v1-cropped, una versión recortada de IBEM que contiene imágenes de fórmulas matemáticas de documentos científicos con sus anotaciones en LaTeX. Se utilizan únicamente imágenes de fórmulas en modo display (aisladas). La innovación técnica principal es la destilación on-policy (OPD): el modelo estudiante (OXR-1.0) genera sus propias secuencias de tokens a partir de las imágenes de fórmulas, y el profesor (MiniCPM-OCR 1.0) proporciona supervisión a nivel de token sobre los prefijos generados por el estudiante. Para manejar vocabularios distintos, se alinean los tokens candidatos y se minimiza la divergencia KL inversa sobre los 64 candidatos alineados. El ajuste se realiza con LoRA y los pesos adaptados se fusionan para la inferencia. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Parsing de documentos completo: conversión de imágenes de documentos a Markdown estructurado, incluyendo texto, fórmulas, tablas y orden de lectura.
- Reconocimiento de fórmulas matemáticas: capacidad mejorada para transcribir fórmulas en display a LaTeX, con un CDM de 97,6332 en OmniDocBench.
- Reconocimiento de tablas: generación de tablas en formato estructurado con TEDS de 96,6306 y TEDS-S de 98,4685 en OmniDocBench.
- Orden de lectura: reconstrucción del orden de lectura con un Edit de 0,1224 en OmniDocBench.
- Procesamiento de documentos científicos: entrenado específicamente con fórmulas de documentos científicos, adecuado para artículos académicos y publicaciones técnicas.
- Inferencia sobre PDFs nativos: los benchmarks de olmOCR-bench se ejecutaron con entradas PDF nativas, lo que indica soporte para este formato.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, modo thinking, visión general, audio u otras capacidades especiales.

## Casos de uso

- Digitalización de artículos científicos: Ki-OCR convierte PDFs de publicaciones académicas a Markdown estructurado, preservando fórmulas en LaTeX y tablas, lo que facilita la indexación y búsqueda en repositorios científicos. Su entrenamiento específico con IBEM-v1-cropped lo hace adecuado para este dominio.
- Extracción de fórmulas para bases de datos matemáticas: el modelo puede procesar imágenes de fórmulas aisladas y generar su representación en LaTeX, útil para construir corpus de fórmulas o alimentar motores de búsqueda matemática.
- Conversión de documentación técnica a Markdown: empresas con manuales técnicos, informes o patentes pueden usar Ki-OCR para transformar documentos escaneados o en PDF a Markdown, manteniendo la estructura de tablas y el orden de lectura.
- Pipeline de ingestión de documentos para RAG: el Markdown generado por Ki-OCR puede alimentar sistemas de recuperación aumentada por generación (RAG), ya que preserva la estructura semántica del documento original, incluyendo fórmulas y tablas.
- Procesamiento de literatura científica en lote: con un rendimiento evaluado en OmniDocBench v1.6 full (1.651 páginas), Ki-OCR puede integrarse en flujos automatizados de procesamiento por lotes de documentos científicos, siempre que se disponga de GPU con soporte BF16.
- Archivado y preservación digital: bibliotecas y archivos pueden utilizar Ki-OCR para convertir colecciones de documentos a un formato estructurado y legible por máquina, facilitando la preservación a largo plazo y el acceso público.
- Evaluación de calidad de OCR en publicaciones: investigadores pueden usar Ki-OCR como referencia para comparar la calidad de extracción de fórmulas y tablas en distintos motores de OCR, gracias a su rendimiento documentado en OmniDocBench, DocParsingBench y olmOCR-bench.

## Benchmarks y rendimiento

Resultados en OmniDocBench (v1.6 full, según la model card):

| Modelo | Tipo | Tamano | Overall ↑ | Text Edit ↓ | Formula CDM ↑ | Table TEDS ↑ | Table TEDS-S ↑ | Read Order Edit ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Ki-OCR | VLM especializado | 1,3B | 97,2812 | 0,0242 | 97,6332 | 96,6306 | 98,4685 | 0,1224 |
| Sangfor-OCR | VLM especializado | 1,2B | 97,12 | 0,0288 | 98,5932 | 95,6527 | 97,5051 | 0,1174 |
| Youtu-Parsing-Omni | Parser omni-modal | 5B | 97,11 | 0,026 | 96,84 | 97,13 | 98,55 | 0,11 |
| OXR-1.0 | VLM especializado | 1,3B | 97,03 | 0,0244 | 96,93 | 96,61 | 98,44 | 0,1216 |
| TeleOCR | VLM especializado | 1,2B | 96,91 | 0,0267 | 96,5895 | 96,8183 | 98,1806 | 0,1184 |
| OvisOCR3 | VLM especializado | 0,8B | 96,6861 | 0,025846 | 97,6571 | 94,9858 | 97,3552 | 0,113291 |

Resultados en DocParsingBench:

| Modelo | Overall ↑ | Text ↑ | Formula ↑ | Table ↑ |
|---|---:|---:|---:|---:|
| Ki-OCR | 88,41 | 90,98 | 87,12 | 80,21 |
| OXR-1.0 | 87,76 | 90,60 | 85,76 | 80,04 |

Resultados en olmOCR-bench (entradas PDF nativas):

| Modelo | Overall ↑ | ArXiv Math ↑ | Baseline ↑ | Headers/Footers ↑ | Long Tiny Text ↑ | Multi Column ↑ | Old Scans ↑ | Old Scans Math ↑ | Tables ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ki-OCR | 87,18 | 91,49 | 97,49 | 93,55 | 90,95 | 84,95 | 58,75 | 88,86 | 91,39 |
| OXR-1.0 | 87,11 | 91,49 | 97,27 | 93,68 | 90,95 | 85,29 | 58,37 | 88,43 | 91,39 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra exacta. Con 1.378.795.752 parámetros en BF16, los pesos ocupan aproximadamente 2,76 GB, por lo que se necesita al menos esa cantidad más el espacio para activaciones y buffers. El repo completo pesa 2,8 GB.
- GPU recomendadas: el autor indica que se ha probado en una NVIDIA A100 80GB. Se requiere una GPU NVIDIA con soporte para BF16 y un driver compatible con CUDA 13.
- Cabe en GPU de consumo: no se especifica. Dado el tamaño de los pesos (aproximadamente 2,76 GB en BF16), es plausible que quepa en GPUs de consumo con suficiente VRAM, pero no se confirma en la información disponible.
- Opciones de despliegue: el autor proporciona un Dockerfile (docker/Dockerfile.allinone) y un servicio de inferencia que se ejecuta con Docker y NVIDIA Container Toolkit. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall OmniDocBench | Formula CDM | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Ki-OCR | 1,3B | No disponible | 97,2812 | 97,6332 | oxr-license | Hugging Face (AndyLiuys/Ki-OCR) |
| OXR-1.0 | 1,3B | No disponible | 97,03 | 96,93 | No disponible | Hugging Face (SoMarkAI/OXR-1.0) |
| Sangfor-OCR | 1,2B | No disponible | 97,12 | 98,5932 | No disponible | No disponible |
| TeleOCR | 1,2B | No disponible | 96,91 | 96,5895 | No disponible | No disponible |
| OvisOCR3 | 0,8B | No disponible | 96,6861 | 97,6571 | No disponible | No disponible |
| Youtu-Parsing-Omni | 5B | No disponible | 97,11 | 96,84 | No disponible | No disponible |

Ki-OCR obtiene el mayor Overall en OmniDocBench entre los modelos comparados, con una mejora de 0,25 puntos sobre OXR-1.0 y de 0,16 sobre Sangfor-OCR. En Formula CDM, Sangfor-OCR y OvisOCR3 superan a Ki-OCR, mientras que en Table TEDS-S, Youtu-Parsing-Omni es ligeramente superior. La comparativa se limita a los datos publicados en la model card; no se dispone de información sobre contexto, licencia o disponibilidad de los modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no se cuantifica. Como modelo generativo de parsing, puede producir texto o fórmulas plausibles pero incorrectas, especialmente en documentos con baja calidad de imagen o fórmulas ambiguas.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados. El entrenamiento se centra en fórmulas matemáticas de documentos científicos, lo que puede limitar su rendimiento en otros dominios o tipos de fórmula.
- Restricciones de licencia: la licencia oxr-license es una licencia personalizada derivada de OXR-1.0. Es necesario revisar el archivo LICENSE del repositorio para conocer las condiciones exactas de uso comercial y atribución.
- Dependencia de infraestructura: el despliegue requiere Linux, Docker, NVIDIA Container Toolkit, una GPU NVIDIA con soporte BF16 y un driver compatible con CUDA 13. Esto limita su uso en entornos sin estas dependencias.
- Evaluación local: los resultados de Ki-OCR en OmniDocBench, DocParsingBench y olmOCR-bench son de evaluación local del autor, no de una evaluación independiente. En olmOCR-bench, el autor indica que no pudo reproducir el Overall de 87,84 del informe oficial de OXR-1.0, por lo que reporta resultados locales para ambos modelos.
- Madurez: el modelo tiene 71 descargas y 1 like en Hugging Face, lo que indica una adopción muy limitada y poca validación por parte de la comunidad.
- Código personalizado: el repositorio incluye custom_code, lo que puede requerir confiar en el código del autor para cargar el modelo y puede complicar la integración con frameworks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AndyLiuys/Ki-OCR
- Repositorio GitHub: https://github.com/NJUNLP/Ki-OCR
- README en chino: https://github.com/NJUNLP/Ki-OCR/blob/main/README_CN.md
- Modelo base OXR-1.0: https://huggingface.co/SoMarkAI/OXR-1.0
- Repositorio GitHub de OXR: https://github.com/SoMarkAI/OXR
- Informe de benchmarks de OXR: https://github.com/SoMarkAI/OXR/blob/main/docs/benchmark.md
- Modelo profesor MiniCPM-OCR 1.0: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Dataset IBEM-v1-cropped: https://huggingface.co/datasets/deepcopy/IBEM-v1-cropped
- Dataset IBEM (DOI): https://doi.org/10.5281/zenodo.7963703
- OmniDocBench (repositorio oficial): https://github.com/opendatalab/OmniDocBench
- OmniDocBench (dataset): https://huggingface.co/datasets/opendatalab/OmniDocBench
- Evaluador oficial de OmniDocBench: https://github.com/opendatalab/OmniDocBench
