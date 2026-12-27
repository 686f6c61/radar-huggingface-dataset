# MikeDolg/raw2md-models

## Resumen

`MikeDolg/raw2md-models` es un repositorio de pesos que agrupa los ocho checkpoints que utiliza el motor de la herramienta de línea de comandos raw2md, un conversor de documentos PDF, DjVu y escaneados a Markdown. No se trata de un modelo único: el repositorio empaqueta piezas de cinco orígenes distintos (PaddlePaddle, Docling project, Xiaomi, Microsoft y Datalab/surya) para cubrir las etapas de detección de texto, reconocimiento de texto, análisis de layout de página, estructura de tablas y detección de capas de texto defectuosas.

La relevancia del repositorio es de tipo operativo: raw2md descarga estos ficheros desde una revisión fija, de modo que el repositorio actúa como espejo reproducible con manifiestos (`manifest.json`) y licencias por carpeta. El tamaño total del repo es de 5,7 GB, con checkpoints que van desde 77 MB (detección de líneas de surya) hasta 1,8 GB (reconocimiento de texto Xiaomi-OCR-0, basado en Qwen3.5-0.8B-Base).

Las versiones posteriores a raw2md 0.5.0 sustituyen varios componentes antiguos de surya por PP-DocLayoutV4, docling-layout-heron, PP-OCRv6 y Table Transformer v1.1, manteniendo surya para tareas de detección de errores en la capa de texto y de estructura de tablas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: conjunto de checkpoints de múltiples arquitecturas (detectores de layout, OCR y reconocimiento de estructura de tablas). Xiaomi-OCR-0 declara Qwen3.5-0.8B-Base como modelo base; el resto no detalla arquitectura en la información disponible |
| Parametros totales | No disponible por checkpoint; el repo ocupa 5,7 GB en total |
| Parametros activos | No aplica (no se describe ningún modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Compuesta: ai-pubs-open-rail-m-modified-apache-2.0-and-mit (por carpeta: Apache-2.0 en layout PP-DocLayoutV4, heron, Xiaomi-OCR-0 y PP-OCRv6; MIT en Table Transformer v1.1; Datalab RAIL-M en surya) |
| Formato de pesos | safetensors (tag del repo) más `manifest.json`, `LICENSE` y `config.json` en la raíz |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio: los pesos son copias byte a byte de checkpoints originales, con rutas y revisiones fijadas. Cada carpeta sigue el esquema `<tarea>/<origen>-<fecha>/`:

- `layout/pp-doclayoutv4-2026_12_03` (138 MB, PaddlePaddle, Apache-2.0), copia de `PaddlePaddle/PP-DocLayoutV4_safetensors` en la revisión `129c3f7aa406953441d56d443ac6883733d69f24`.
- `layout/docling-heron-2026_02_09` (172 MB, Docling project, Apache-2.0), copia de `docling-project/docling-layout-heron` en la revisión `8f39ad3c0b4c58e9c2d2c84a38465abf757272d8`.
- `text_recognition/xiaomi-ocr-0-2026_10_29` (1,8 GB, Xiaomi, Apache-2.0), copia de `xiaomi-research/Xiaomi-OCR-0` (y de `SeerRay-Lab/Xiaomi-OCR-0`, que apuntan a la misma revisión `bbd8cf8d21f256b3644b44cb860f3a7cecb93c30`); su model card declara Qwen3.5-0.8B-Base como base.
- `table_recognition/table-transformer-1.1-all-2023_11_18` (115 MB, Microsoft, MIT), copia de `microsoft/table-transformer-structure-recognition-v1.1-all` en la revisión `7587a7ef111d9dcbf8ac695f1376ab7014340a0c`.
- `text_detection/pp-ocrv6-medium-2026_06_12` (88 MB, PaddlePaddle, Apache-2.0), copia de `PaddlePaddle/PP-OCRv6_medium_det_safetensors` en la revisión `4236c2b61741a259c091fd879dcc4edc339e916c`.
- `ocr_error_detection/surya-2025_02_18` (271 MB, Datalab, RAIL-M), `table_recognition/surya-2025_02_18` (211 MB, Datalab, RAIL-M) y `text_detection/surya-2025_05_07` (77 MB, Datalab, RAIL-M), checkpoints que descarga `surya-ocr` 0.17.1 y cuyos nombres provienen de `surya/settings.py` en la etiqueta v0.17.1.

No hay datos sobre número de tokens, composición del dataset, RLHF/DPO ni innovaciones técnicas (decodificación especulativa, atención lineal, etc.). La única modificación introducida por el autor es la adición de `manifest.json` y `LICENSE` en carpetas Apache-2.0 y MIT, y de un `config.json` raíz que lista las carpetas de checkpoint y que raw2md descarga una vez por instalación (esas peticiones se contabilizan como descargas del repo).

## Capacidades

- Detección de líneas de texto en imagen (PP-OCRv6 medium y surya).
- Reconocimiento de texto OCR (Xiaomi-OCR-0, derivado de Qwen3.5-0.8B-Base).
- Análisis de layout de página (PP-DocLayoutV4 y docling-heron).
- Reconocimiento de estructura de tablas (Table Transformer v1.1 y surya).
- Detección de capas de texto OCR defectuosas para decidir si forzar re-OCR (surya ocr_error_detection).
- Conversión de PDF, DjVu y documentos escaneados a Markdown como flujo completo vía raw2md.
- No se documentan capacidades de chat, tool calling, agentes, multilingüismo, modo reasoning ni modalidades como audio o vídeo; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Pipeline de digitalización de archivo documental: raw2md encadena detección de texto, OCR y análisis de layout para convertir lotes de PDF y DjVu en Markdown sin depender de servicios externos, gracias al espejo con revisiones fijas.
- Reproducibilidad en CI: al fijar cada checkpoint a una revisión concreta y añadir `manifest.json` por carpeta, un pipeline puede verificar bytes descargados y detectar derivas de versión de modelo en un entorno de integración continua.
- Extracción de tablas de informes financieros o científicos: Table Transformer v1.1 y el modelo de tablas de surya reconstruyen la estructura de la tabla antes de serializarla a Markdown, evitando pérdida de encabezados y celdas combinadas.
- Limpieza de corpus antes de construcción de RAG: el detector de capa de texto de surya decide si un PDF tiene una capa de texto defectuosa y, en tal caso, se aplica OCR, evitando indexar texto corrupto.
- Catalogación de documentos escaneados en administraciones públicas: detección de layout con PP-DocLayoutV4 y heron para segmentar bloques y listas ordenadas en Markdown.
- Procesado offline en máquinas sin GPU dedicada: los checkpoints más pesados pesan 1,8 GB y varios rondan los 100-300 MB, lo que permite ejecutar el pipeline en CPU con el conjunto completo instalado localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 5,7 GB para el repositorio completo; cada checkpoint por separado va de 77 MB a 1,8 GB.
- VRAM estimada para inferencia: no disponible. Como referencia por tamaño, Xiaomi-OCR-0 (1,8 GB de pesos) apunta a unos pocos GB de memoria, y los checkpoints de layout, detección y tablas (77-271 MB) caben holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; por tamaño de pesos, el pipeline completo es compatible con GPUs consumer como RTX 4090, y las tareas de layout, detección y tablas funcionan en GPU de gama media o CPU.
- Opciones de despliegue: el uso previsto es a través de la CLI raw2md, que descarga los checkpoints en instalación y en revisiones fijas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | raw2md-models | surya (Datalab) | PP-DocLayoutV4 / PP-OCRv6 (PaddlePaddle) | docling project |
|---|---|---|---|---|
| Tipo | Espejo que empaqueta checkpoints de varios orígenes | Suite de OCR y layout propia | Modelos específicos de layout y OCR | Conjunto de modelos de layout y conversión |
| Tamaño | 5,7 GB en total; 77 MB a 1,8 GB por checkpoint | El repo incluye sus propios checkpoints (77-271 MB aquí) | 138 MB (layout) y 88 MB (detección) | 172 MB (heron, copia en este repo) |
| Licencia | Mixta: Apache-2.0, MIT y RAIL-M | Datalab RAIL-M | Apache-2.0 | Apache-2.0 (para heron) |
| Disponibilidad | Hugging Face (este repo) | Hub y modelos Datalab | Hugging Face y GitHub PaddlePaddle | Hugging Face y GitHub docling |
| Objetivo | Conversión PDF/DjVu/escaneados a Markdown con revisiones fijas | OCR, layout, detección y tablas de propósito general | Detección de layout y OCR | Conversión de documentos y enriquecimiento de layout |

No hay datos de rendimiento comparativo entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Licencia compuesta: el repo declara `ai-pubs-open-rail-m-modified-apache-2.0-and-mit`; cada carpeta tiene su licencia propia (Apache-2.0, MIT o Datalab RAIL-M). Las carpetas de surya, con RAIL-M, imponen restricciones de uso comercial y redistribución que deben revisarse antes de uso en producción.
- La licencia GPL-3.0-or-later del código de raw2md no aplica a los pesos; conviene distinguir el uso del código de la herramienta y el de los checkpoints de terceros.
- El repositorio no es un modelo entrenado por su autor: se heredan sesgos, limitaciones y tasas de error de cada checkpoints original, y su procedencia y datos de entrenamiento no están documentados aquí.
- Riesgo de alucinación: no hay datos sobre comportamiento del OCR; como todo sistema OCR, cabe la confusión de caracteres en imágenes de baja calidad, aunque tampoco se documentan tasas de error.
- Idiomas admitidos: no disponibles; no se puede asumir soporte multilingüe.
- No existen carpetas de comprehensión semántica, generación libre, tool calling ni agentes; el uso está limitado a tareas de visión documental.
- raw2md 0.5.0 y anteriores dependían de carpetas de surya (layout y reconocimiento) que ya no están en `main`; siguen en el historial, por lo que quien reproduzca versiones antiguas debe fijar la revisión correspondiente.
- La información disponible no incluye requisitos de hardware, benchmarks ni idiomas, por lo que cualquier plan de despliegue en producción debe medirse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MikeDolg/raw2md-models
- Código de raw2md: https://github.com/MikeDolg/raw2md
- PP-DocLayoutV4 (PaddlePaddle): https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_safetensors
- PP-OCRv6 medium det (PaddlePaddle): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det_safetensors
- docling-layout-heron: https://huggingface.co/docling-project/docling-layout-heron
- Xiaomi-OCR-0 (xiaomi-research): https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Xiaomi-OCR-0 (SeerRay-Lab): https://huggingface.co/SeerRay-Lab/Xiaomi-OCR-0
- Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Table Transformer v1.1 all: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all
- Repositorio GitHub de Table Transformer: https://github.com/microsoft/table-transformer
- Repositorio GitHub de surya (etiqueta v0.17.1): https://github.com/datalab-to/surya/tree/v0.17.1
