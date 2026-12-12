# MikeDolg/raw2md-models

## Resumen

raw2md-models no es un modelo único, sino un repositorio agregador que empaqueta los pesos que utiliza el motor de la herramienta de línea de comandos raw2md, dedicada a convertir PDF, DjVu y documentos escaneados a Markdown. El autor, MikeDolg, mantiene el repositorio con copias byte a byte de checkpoints de terceros, fijadas a revisiones concretas, para que raw2md pueda descargarlas de forma determinista. El repositorio ocupa 5,5 GB y agrupa ocho carpetas organizadas por tarea y procedencia.

Las tareas cubiertas son detección de maquetación de página, detección de líneas de texto, reconocimiento de texto (OCR), detección de errores en la capa de texto, reconocimiento de estructura de tablas y detección de elementos de lista. Los pesos provienen de cuatro fuentes: PaddlePaddle (PP-DocLayoutV4), el proyecto Docling (layout heron), Xiaomi (Xiaomi-OCR-0, basado en Qwen3.5-0.8B-Base) y Datalab (la familia surya).

Su relevancia actual reside en que sirve como dependencia reproducible para un pipeline de conversión documental a Markdown: raw2md descarga estos ficheros a una revisión fija, lo que facilita despliegues estables y auditables. No se trata de un modelo generativo de propósito general, sino de un conjunto de componentes especializados en visión documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto heterogéneo de modelos de visión documental; Xiaomi-OCR-0 se basa en Qwen3.5-0.8B-Base) |
| Parametros totales | no disponible (tamaños por carpeta: 138 MB, 172 MB, 1,8 GB, 1,4 GB, 1,4 GB, 271 MB, 211 MB, 77 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors sin indicación de variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Mixta: Apache-2.0 (PP-DocLayoutV4, heron, Xiaomi-OCR-0) y AI Pubs Open RAIL-M License (Modified) de Datalab (carpetas surya) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: agrega checkpoints de cuatro desarrolladores distintos. PP-DocLayoutV4 (PaddlePaddle) y docling-layout-heron (proyecto Docling) cubren la detección de maquetación de página y la identificación de elementos de lista. Xiaomi-OCR-0, cuyo modelo base es Qwen3.5-0.8B-Base, realiza reconocimiento de texto. La familia surya (Datalab) aporta cinco componentes: detección de maquetación, reconocimiento de texto, detección de errores en la capa de texto, reconocimiento de estructura de tablas y detección de líneas de texto.

No se dispone de información sobre volúmenes de entrenamiento, composición de datasets ni uso de RLHF o DPO para ninguno de los componentes. La única innovación documentada es de empaquetado: cada carpeta conserva los bytes originales del checkpoint, se añade un `manifest.json` con la lista de ficheros y, en las carpetas Apache-2.0, el texto completo de la licencia. El fichero `config.json` de la raíz enumera las carpetas de checkpoints y se descarga una vez por instalación.

## Capacidades

- Detección de maquetación de página (PP-DocLayoutV4, heron, surya).
- Detección de líneas de texto (surya).
- Reconocimiento de texto OCR (Xiaomi-OCR-0, surya).
- Detección de errores en la capa de texto de documentos (surya).
- Reconocimiento de estructura de tablas (surya).
- Detección de elementos de lista dentro de la maquetación (heron).
- Conversión de PDF, DjVu y documentos escaneados a Markdown mediante la herramienta raw2md.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del procesamiento de imagen documental.

## Casos de uso

- Digitalización de archivos PDF a Markdown: raw2md usa PP-DocLayoutV4 y heron para segmentar la página y Xiaomi-OCR-0 para leer el texto, generando Markdown listo para ingestión en sistemas de documentación.
- Ingestión de documentación técnica en pipelines RAG: la conversión a Markdown preserva estructura de tablas y listas, lo que mejora la calidad de los fragmentos indexados en bases vectoriales.
- Procesamiento de documentos escaneados heredados: la detección de líneas de texto de surya y el OCR permiten recuperar contenido de digitalizaciones sin capa de texto.
- Extracción de tablas de informes financieros: el componente de reconocimiento de tablas de surya reconstruye la estructura de celdas para su posterior parseo.
- Control de calidad de OCR: el detector de errores en la capa de texto de surya identifica páginas con capas de texto defectuosas antes de confiar en la extracción directa.
- Reproducibilidad en CI/CD: al fijar revisiones concretas, los equipos pueden construir imágenes de contenedor con hashes estables de los pesos para pipelines de conversión documental.
- Migración de corpus DjVu a Markdown: raw2md soporta DjVu además de PDF, lo que permite unificar formatos legacy en un único formato de texto estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el componente mayor (Xiaomi-OCR-0) ocupa 1,8 GB en disco y las carpetas surya de OCR y maquetación 1,4 GB cada una, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; por tamaño de los checkpoints, una RTX 4090 o incluso GPUs con 8-12 GB de VRAM deberían ser suficientes para ejecutar los componentes individualmente.
- Cabe en GPU de consumo: sí, según los tamaños de checkpoint documentados.
- Opciones de despliegue: la vía prevista es la herramienta raw2md; no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raw2md-models | Agregador de componentes OCR/maquetación | 5,5 GB total | no disponible | Mixta (Apache-2.0 + RAIL-M) | Hugging Face |
| surya (Datalab) | Suite OCR y maquetación | ~3,4 GB (componentes aquí incluidos) | no disponible | RAIL-M | Hugging Face / models.datalab.to |
| PP-DocLayoutV4 (PaddlePaddle) | Detección de maquetación | 138 MB | no disponible | Apache-2.0 | Hugging Face |
| Xiaomi-OCR-0 | OCR sobre base Qwen3.5-0.8B | 1,8 GB | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier limitación de los modelos originales se hereda sin cambios.
- La licencia es mixta; las carpetas surya están bajo AI Pubs Open RAIL-M (Modified) de Datalab, con restricciones de uso de la Attachment A y necesidad de licencia comercial de Datalab para usos fuera de esas restricciones.
- La licencia GPL-3.0-or-later del código de raw2md no se aplica a los pesos de este repositorio.
- El repositorio de Xiaomi-OCR-0 no incluye fichero de licencia; la Apache-2.0 se declara solo en metadatos y en la sección de cita de su model card.
- Las carpetas surya de maquetación y OCR se mantienen únicamente por compatibilidad con raw2md 0.5.0 y anteriores; las versiones posteriores ya no las descargan.
- No se documentan idiomas soportados, sesgos ni tasas de alucinación de los componentes.
- El fichero `config.json` de la raíz no forma parte de ningún checkpoint y se descarga una vez por instalación, lo que infla el contador de descargas del repositorio.
- Riesgo de deriva si los repositorios originales cambian: la reproducibilidad depende de las revisiones fijadas en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MikeDolg/raw2md-models
- Herramienta raw2md: https://github.com/MikeDolg/raw2md
- PP-DocLayoutV4: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_safetensors
- docling-layout-heron: https://huggingface.co/docling-project/docling-layout-heron
- Xiaomi-OCR-0: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Xiaomi-OCR-0 (repositorio alternativo): https://huggingface.co/SeerRay-Lab/Xiaomi-OCR-0
- surya (repositorio): https://github.com/datalab-to/surya/tree/v0.17.1
- Datalab: https://www.datalab.to/
