# MikeDolg/raw2md-models

## Resumen

`MikeDolg/raw2md-models` es un repositorio de paquetes de pesos que actúa como espejo congelado de los modelos que utiliza el motor de la herramienta de línea de comandos **raw2md**, un conversor de PDF, DjVu y documentos escaneados a Markdown. El repositorio no contiene un único modelo entrenado por su autor, sino siete carpetas con checkpoints de cinco fuentes distintas (PaddlePaddle, Docling project, Xiaomi, Microsoft y Datalab/surya), cada una con su licencia original. El tamaño total del repositorio es de 5,6 GB.

El propósito del repositorio es la reproducibilidad: raw2md descarga los pesos desde aquí en una revisión fija, de modo que el pipeline de conversión de documentos no dependa de repositorios de terceros que puedan cambiar o desaparecer. Se cubren tareas de detección de layout de página, detección de líneas de texto, reconocimiento de texto (OCR), reconocimiento de estructura de tablas y detección de errores en capas de texto existentes.

Es relevante ahora porque consolida en una sola dependencia revisada piezas de distinta procedencia que un pipeline de document AI necesita y que de otro modo habría que integrar por separado. El modelo de OCR principal, Xiaomi-OCR-0, está basado en `Qwen/Qwen3.5-0.8B-Base` según su model card, y el repositorio refleja la transición de raw2md desde surya (versión 0.5.0 y anteriores) hacia PP-DocLayoutV4, heron y Xiaomi-OCR-0 en versiones posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible de forma unitaria: el repositorio agrupa checkpoints de layout, deteccion de texto, OCR, estructura de tablas y deteccion de errores; Xiaomi-OCR-0 se basa en Qwen/Qwen3.5-0.8B-Base |
| Parametros totales | no disponible (tamanos por carpeta: 138 MB, 172 MB, 1,8 GB, 115 MB, 271 MB, 211 MB y 77 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se declaran variantes GGUF cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | mixta por carpeta: Apache-2.0 (PP-DocLayoutV4, heron, Xiaomi-OCR-0), MIT (Table Transformer v1.1), Datalab RAIL-M (tres checkpoints de surya); el repo declara `ai-pubs-open-rail-m-modified-apache-2.0-and-mit` |
| Formato de pesos | safetensors |
| Tamano del repositorio | 5,6 GB |
| Pipeline declarado | no disponible |
| Descargas / likes | 169 / 0 |
| Fecha de creacion | 2026-10-18 |
| Ultima actualizacion | 2026-12-20 |

Desglose de carpetas del repositorio:

| Carpeta | Tarea | Origen | Licencia | Tamano |
|---|---|---|---|---:|
| `layout/pp-doclayoutv4-2026_12_03` | layout de pagina | PaddlePaddle | Apache-2.0 | 138 MB |
| `layout/docling-heron-2026_02_09` | items de lista del layout | Docling project | Apache-2.0 | 172 MB |
| `text_recognition/xiaomi-ocr-0-2026_10_29` | reconocimiento de texto (OCR) | Xiaomi | Apache-2.0 | 1,8 GB |
| `table_recognition/table-transformer-1.1-all-2023_11_18` | estructura de tabla | Microsoft | MIT | 115 MB |
| `ocr_error_detection/surya-2025_02_18` | deteccion de capa de texto deficiente | Datalab (surya) | Datalab RAIL-M | 271 MB |
| `table_recognition/surya-2025_02_18` | estructura de tabla | Datalab (surya) | Datalab RAIL-M | 211 MB |
| `text_detection/surya-2025_05_07` | deteccion de lineas de texto | Datalab (surya) | Datalab RAIL-M | 77 MB |

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura propia ni un proceso de entrenamiento: los archivos son copias byte a byte de checkpoints publicados por terceros, identificados por revisión concreta del Hub. Las carpetas incluyen únicamente los bytes originales más un `manifest.json` (listado de archivos de la carpeta) y un archivo `LICENSE` en las carpetas Apache-2.0 y MIT; no se modifican los pesos ni las configuraciones de cada checkpoint.

Las referencias de origen son explícitas: `PaddlePaddle/PP-DocLayoutV4_safetensors` (revisión `129c3f7aa406953441d56d443ac6883733d69f24`), `docling-project/docling-layout-heron` (revisión `8f39ad3c0b4c58e9c2d2c84a38465abf757272d8`), `xiaomi-research/Xiaomi-OCR-0` y `SeerRay-Lab/Xiaomi-OCR-0` (misma revisión `bbd8cf8d21f256b3644b44cb860f3a7cecb93c30`), `microsoft/table-transformer-structure-recognition-v1.1-all` (revisión `7587a7ef111d9dcbf8ac695f1376ab7014340a0c`) y checkpoints de surya 0.17.1 descargados originalmente desde `https://models.datalab.to`. La model card de Xiaomi-OCR-0 nombra `Qwen/Qwen3.5-0.8B-Base` como modelo base. En la raíz del repositorio hay un `config.json` que lista las carpetas de checkpoint; no forma parte de ningún checkpoint y se descarga una vez por instalación.

Existe un cambio de composición entre versiones de raw2md: hasta 0.5.0 el layout se resolvía con `layout/surya-2025_09_23` y el texto con `text_recognition/surya-2025_09_23`, mientras que las versiones posteriores usan PP-DocLayoutV4, heron y Xiaomi-OCR-0. Del mismo modo, la estructura de tablas pasa de `table_recognition/surya-2025_02_18` a Table Transformer v1.1. Las dos carpetas antiguas de layout y OCR no están en la rama `main`, pero permanecen en el historial para que las versiones antiguas sigan descargándolas en la revisión fijada.

## Capacidades

- Detección de layout de página (etiquetado de regiones del documento en una página escaneada o nativa).
- Detección de ítems de lista dentro del layout de página.
- Detección de líneas de texto, paso previo al recorte de regiones para OCR.
- Reconocimiento de texto (OCR) sobre regiones de imagen, con Xiaomi-OCR-0 como modelo principal en versiones recientes de raw2md.
- Reconocimiento de estructura de tablas (filas, columnas y celdas), con Table Transformer v1.1 en versiones posteriores a 0.5.0 y surya en versiones anteriores.
- Detección de errores en capas de texto existentes, para identificar capas OCR de mala calidad en PDF.
- Conversión de documentos PDF, DjVu y escaneos a Markdown mediante la herramienta raw2md que consume este repositorio.
- No se documentan capacidades de generación de texto libre, razonamiento conversacional, tool calling, agentes, visión general, audio ni modo de pensamiento; este repositorio no declara soporte multilingüe ni lista de idiomas.

## Casos de uso

- Digitalización de archivo administrativo: el pipeline completo (layout + detección de líneas + OCR) convierte lotes de PDF escaneados en Markdown estructurado, manteniendo la jerarquía de secciones mediante los modelos de layout.
- Extracción de tablas de informes financieros: Table Transformer v1.1 identifica la estructura de la tabla y el OCR lee el contenido de cada celda, lo que permite exportar a Markdown tablas que en el PDF original están dibujadas como líneas o sin bordes.
- Control de calidad de PDF con capa OCR: el modelo de detección de errores de surya permite decidir si la capa de texto existente es fiable o si conviene reejecutar OCR sobre la imagen, evitando reprocesar documentos ya correctos.
- Pipeline reproducible en entornos sin acceso fiable a terceros: al fijar revisiones concretas de cada checkpoint, las instalaciones de raw2md pueden verificarse por hash y quedar auditadas frente a cambios ajenos.
- Conversión de documentación técnica con listas y anidamientos: heron complementa a PP-DocLayoutV4 en la detección de ítems de lista, útil para manuales y documentación con numeración jerárquica.
- Procesos de ingesta para RAG: el Markdown resultante de PDF y DjVu se usa como corpus de entrada en pipelines de recuperación, donde la fidelidad en orden de lectura y tablas afecta directamente la calidad del índice.
- Análisis de revistas y publicaciones académicas de escaneo irregular: la combinación de detección de líneas (77 MB) y OCR (1,8 GB) permite procesar páginas con columnas múltiples o figuras intercaladas.
- Automatización de migraciones de repositorios documentales DjVu a formatos de texto plano, ejecutando raw2md por lotes con revisiones de modelo bloqueadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño total del repositorio en disco: 5,6 GB. Las siete carpetas pueden cargarse por separado; el modelo más grande es Xiaomi-OCR-0 (1,8 GB), seguido de los checkpoints de surya de detección de errores (271 MB) y estructura de tabla (211 MB).
- No se declara VRAM mínima ni recomendada. Con los tamaños de los checkpoints, la inferencia de OCR (1,8 GB de pesos en safetensors) resulta viable en GPU consumer de gama media; los modelos de layout, detección de texto y estructura de tablas están entre 77 MB y 211 MB y no presentan restricción práctica de memoria en GPU modernas.
- GPU recomendadas: no disponible en la información. No se declaran requisitos de arquitectura de GPU (Ampere, Ada, Hopper) ni compatibilidad con aceleradores específicos.
- Opciones de despliegue: el consumo previsto es a través de raw2md (versión 0.5.0 y posteriores con los checkpoints vigentes), que descarga cada carpeta en una revisión fija. No se declaran integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors no implica por sí mismo compatibilidad con esos servidores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `MikeDolg/raw2md-models` | Conjunto de checkpoints para conversión de documentos (layout, OCR, tablas) | Tareas específicas de document AI; contexto no aplicable | Mixta: Apache-2.0, MIT y Datalab RAIL-M por carpeta | Hugging Face, 169 descargas, 0 likes |
| surya (Datalab) | Suite de OCR y layout de documentos | Detección de texto, layout, tablas y errores de capa; parámetro de contexto no aplicable | Datalab RAIL-M para los checkpoints incluidos | Proyecto open source en `github.com/datalab-to/surya`; los checkpoints del repo provienen de surya 0.17.1 |
| PP-DocLayoutV4 (PaddlePaddle) | Detección de layout de página | Layout de documentos; no disponible el resto de especificaciones | Apache-2.0 | HF `PaddlePaddle/PP-DocLayoutV4_safetensors` |
| Docling layout heron | Detectores de layout y elementos de lista | Layout e ítems de lista | Apache-2.0 | HF `docling-project/docling-layout-heron` |
| Xiaomi-OCR-0 | OCR basado en Qwen/Qwen3.5-0.8B-Base | Reconocimiento de texto; arquitectura y contexto no disponibles en detalle | Apache-2.0 según model card (el repositorio de origen no contiene archivo de licencia) | HF `xiaomi-research/Xiaomi-OCR-0` y `SeerRay-Lab/Xiaomi-OCR-0` |
| Table Transformer v1.1 (Microsoft) | Reconocimiento de estructura de tabla | Estructura de tablas; contexto no aplicable | MIT | HF `microsoft/table-transformer-structure-recognition-v1.1-all`, repo `microsoft/table-transformer` |

No se dispone de comparativas cuantitativas de rendimiento entre estos modelos en la información disponible; los datos de benchmarks no se publican en el repositorio.

## Limitaciones y advertencias

- Licencia mixta: el repositorio declara `ai-pubs-open-rail-m-modified-apache-2.0-and-mit`, pero cada carpeta tiene su propia licencia. Las tres carpetas de surya están bajo Datalab RAIL-M, con términos distintos de Apache-2.0 y MIT, lo que puede restringir el uso comercial o exigir condiciones adicionales que deben revisarse antes de reutilizar los pesos.
- La licencia GPL-3.0-or-later de raw2md no se aplica a los archivos del repositorio; a la inversa, la disponibilidad del repositorio no convierte las carpetas RAIL-M en Apache-2.0.
- Xiaomi-OCR-0 carece de archivo de licencia en su repositorio original del Hub; la model card declara Apache-2.0 en los metadatos y en la sección "Citation and License", pero la evidencia documental es menos estricta que en las demás carpetas.
- El repositorio no implementa un pipeline propio: cada checkpoint debe combinarse con la versión correspondiente de raw2md y con las dependencias originales de cada fuente (PaddlePaddle, Docling, surya, Hugging Face Transformers para Table Transformer).
- Las dos carpetas antiguas (`layout/surya-2025_09_23` y `text_recognition/surya-2025_09_23`) no están en la rama `main`; los scripts o despliegues que las referencien fuera de raw2md deberán resolver el historial del repositorio.
- No hay datos publicados sobre sesgos, idiomas soportados, riesgo de alucinación en OCR ni tasas de error de reconocimiento; la ausencia de benchmarks dificulta estimar la calidad relativa de la salida.
- No se documentan cuantizaciones ni pesos alternativos; la descarga obliga a 5,6 GB por instalación si se necesitan todas las tareas.
- Al ser un espejo de terceros, la calidad, el mantenimiento y las actualizaciones dependen de los proyectos originales, no de MikeDolg; las revisiones fijadas evitan deriva, pero también congelan correcciones futuras.
- El repositorio no tiene likes ni una comunidad activa manifiesta; la validación externa del pipeline es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MikeDolg/raw2md-models
- Herramienta raw2md: https://github.com/MikeDolg/raw2md
- Sección de licencia del repositorio: https://huggingface.co/MikeDolg/raw2md-models#license
- PP-DocLayoutV4 (PaddlePaddle): https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_safetensors
- Docling layout heron: https://huggingface.co/docling-project/docling-layout-heron
- Xiaomi-OCR-0 (xiaomi-research): https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Xiaomi-OCR-0 (SeerRay-Lab): https://huggingface.co/SeerRay-Lab/Xiaomi-OCR-0
- Table Transformer v1.1 (Microsoft): https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all
- Repositorio de Table Transformer: https://github.com/microsoft/table-transformer
- Proyecto surya: https://github.com/datalab-to/surya/tree/v0.17.1
- Configuración de nombres de checkpoints de surya: https://github.com/datalab-to/surya/blob/v0.17.1/surya/settings.py
