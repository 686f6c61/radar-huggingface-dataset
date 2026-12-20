# MikeDolg/raw2md-models

## Resumen

`MikeDolg/raw2md-models` no es un modelo único, sino un repositorio agregador de 5,5 GB que empaqueta los pesos de seis modelos distintos utilizados por el motor de la herramienta de línea de comandos [raw2md](https://github.com/MikeDolg/raw2md), cuyo propósito es convertir PDF, DjVu y documentos escaneados a Markdown. El repositorio agrupa modelos de detección de layout, detección de líneas de texto, reconocimiento de texto (OCR), detección de errores en capas de texto y reconocimiento de estructura de tablas.

Los modelos proceden de cuatro fuentes independientes: PaddlePaddle (PP-DocLayoutV4), el proyecto Docling (heron), Xiaomi (Xiaomi-OCR-0, basado en `Qwen/Qwen3.5-0.8B-Base`) y Datalab (familia Surya). Cada carpeta conserva la licencia de su origen: tres son Apache-2.0 y tres están bajo AI Pubs Open RAIL-M License (Modified) de Datalab. El repositorio no modifica los pesos: cada carpeta contiene los mismos bytes que el checkpoint original, más un `manifest.json` y, en las carpetas Apache-2.0, el texto de la licencia.

Es relevante porque actúa como espejo fijado a revisiones concretas que raw2md descarga en tiempo de instalación, lo que garantiza reproducibilidad y evita depender de los endpoints originales de cada proveedor. Es un artefacto de infraestructura para pipelines de conversión documental, no un modelo para uso directo mediante `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio agregador de seis checkpoints heterogéneos; Xiaomi-OCR-0 se basa en `Qwen/Qwen3.5-0.8B-Base`) |
| Parámetros totales | No disponible por modelo; el tamaño en disco de cada carpeta oscila entre 77 MB y 1,8 GB |
| Parámetros activos | No disponible (no se indica que ninguno sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos se distribuyen en safetensors sin cuantizar según la información disponible) |
| Idiomas soportados | No disponibles |
| Licencia | Mixta: Apache-2.0 para PP-DocLayoutV4, heron y Xiaomi-OCR-0; AI Pubs Open RAIL-M License (Modified) de Datalab para los tres modelos Surya |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 5,5 GB |
| Descargas | 134 |
| Likes | 0 |
| Fecha de creación | 2026-10-18 |
| Última actualización | 2026-12-19 |

Desglose por carpeta:

| Carpeta | Tarea | Origen | Licencia | Tamaño |
|---|---|---|---|---|
| `layout/pp-doclayoutv4-2026_12_03` | Layout de página | PaddlePaddle | Apache-2.0 | 138 MB |
| `layout/docling-heron-2026_02_09` | Elementos de lista del layout | Docling project | Apache-2.0 | 172 MB |
| `text_recognition/xiaomi-ocr-0-2026_10_29` | Reconocimiento de texto (OCR) | Xiaomi | Apache-2.0 | 1,8 GB |
| `ocr_error_detection/surya-2025_02_18` | Detección de capa de texto defectuosa | Datalab (surya) | Datalab RAIL-M | 271 MB |
| `table_recognition/surya-2025_02_18` | Estructura de tablas | Datalab (surya) | Datalab RAIL-M | 211 MB |
| `text_detection/surya-2025_05_07` | Detección de líneas de texto | Datalab (surya) | Datalab RAIL-M | 77 MB |

## Arquitectura y entrenamiento

El repositorio no documenta arquitecturas ni procesos de entrenamiento propios: es un espejo de checkpoints entrenados por terceros. La model card únicamente identifica el origen de cada uno y la revisión exacta copiada (por ejemplo, `129c3f7aa406953441d56d443ac6883733d69f24` para PP-DocLayoutV4 y `8f39ad3c0b4c58e9c2d2c84a38465abf757272d8` para heron). La única referencia arquitectónica explícita es que Xiaomi-OCR-0 declara `Qwen/Qwen3.5-0.8B-Base` como modelo base, lo que sitúa su componente de reconocimiento de texto en la familia Qwen3.5 de 0,8 mil millones de parámetros.

La innovación técnica del repositorio es de empaquetado y trazabilidad, no de modelado: cada carpeta `<task>/<source>-<date>/` codifica tarea, origen y fecha del checkpoint; un `config.json` en la raíz lista las carpetas de checkpoints y se descarga una vez por instalación (el Hub cuenta esas peticiones como descargas del repositorio). Las versiones de raw2md 0.5.0 y anteriores usaban `layout/surya-2025_09_23` y `text_recognition/surya-2025_09_23`, que ya no están en la rama `main` pero permanecen en el historial para las releases antiguas. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Detección de layout de página (PP-DocLayoutV4): identificación de regiones y bloques en una página.
- Detección de elementos de lista dentro del layout (heron).
- Reconocimiento de texto OCR (Xiaomi-OCR-0, base Qwen3.5-0.8B).
- Detección de líneas de texto (Surya text detection).
- Reconocimiento de estructura de tablas (Surya table recognition).
- Detección de capas de texto defectuosas en PDF, para decidir si es necesario re-OCR (Surya OCR error detection).
- Conversión de documentos PDF, DjVu y escaneados a Markdown como pipeline completo a través de la herramienta raw2md.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Digitalización de archivo administrativo: el pipeline completo (layout + OCR + tablas) convierte PDF escaneados a Markdown indexable, lo que permite alimentar bases de conocimiento o motores de búsqueda documental sin transcripción manual.
- Extracción de tablas de informes financieros: el modelo `table_recognition/surya-2025_02_18` reconstruye la estructura de tablas para exportarlas como tablas Markdown, útil en pipelines contables y de auditoría.
- Control de calidad de PDF nativos: `ocr_error_detection/surya-2025_02_18` detecta capas de texto corruptas o incompletas y permite decidir automáticamente cuándo relanzar el OCR en lugar de confiar en el texto embebido.
- Reproducibilidad en entornos aislados: al fijar revisiones concretas, el repositorio permite a raw2md descargar pesos idénticos en cada instalación, lo que facilita despliegues en entornos con requisitos de auditoría o sin acceso a los endpoints originales de cada proveedor.
- Procesamiento de documentos jurídicos y expedientes: la combinación de detección de layout y OCR sobre documentos de varias columnas y con listas anidadas (heron) mejora la fidelidad de la conversión a Markdown frente a OCR plano.
- Integración en pipelines de ingesta RAG: la salida Markdown con estructura preservada (títulos, listas, tablas) se indexa mejor en sistemas de recuperación aumentada que texto plano extraído sin layout.
- Archivado de publicaciones técnicas y manuales: la conversión de DjVu y PDF a Markdown permite versionar documentación en repositorios Git y aplicar control de cambios textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. Por componente, el mayor es Xiaomi-OCR-0 (1,8 GB en disco, base de 0,8B), que en inferencia en fp16 requiere del orden de 2 GB de VRAM más overhead de activaciones; el resto de modelos (77-271 MB) son ligeros y caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican. Por tamaño, una GPU consumer con 4-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060 o superiores) debería ser suficiente para ejecutar el pipeline completo; no hay datos que justifiquen A100 u H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, dado el tamaño de los checkpoints.
- Opciones de despliegue: el consumo previsto es a través de la herramienta raw2md, que descarga los pesos de este repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| `MikeDolg/raw2md-models` | Suite de 6 modelos para conversión PDF/DjVu a Markdown | 5,5 GB en total | Mixta (Apache-2.0 + Datalab RAIL-M) | Hugging Face, espejo fijado por revisión |
| `PaddlePaddle/PP-DocLayoutV4_safetensors` | Detección de layout de página (componente del anterior) | 138 MB | Apache-2.0 | Hugging Face |
| `docling-project/docling-layout-heron` | Layout de listas (componente del anterior) | 172 MB | Apache-2.0 | Hugging Face |
| `xiaomi-research/Xiaomi-OCR-0` | OCR (componente del anterior, base Qwen3.5-0.8B) | 1,8 GB | Apache-2.0 | Hugging Face |
| Surya (Datalab) | Detección de texto, tablas y errores OCR (componentes del anterior) | 77-271 MB por checkpoint | Datalab RAIL-M | `models.datalab.to` y espejo en este repo |

La comparativa relevante es contra los repositorios originales de cada componente: este repositorio no aporta mejoras de rendimiento, solo una copia fijada a revisiones concretas con licencias separadas por carpeta.

## Limitaciones y advertencias

- Licencia mixta y restrictiva en parte: los tres modelos Surya están bajo AI Pubs Open RAIL-M License (Modified) de Datalab. La sección 8 extiende la licencia a copias, derivados y salidas del modelo, y el párrafo 5 hace aplicables las restricciones de uso del Anexo A a modelos y derivados. Cualquier uso fuera del Anexo A requiere licencia comercial de Datalab (https://www.datalab.to/).
- La licencia GPL-3.0-or-later del código de raw2md no se aplica a los archivos de este repositorio; cada carpeta se rige por la licencia de su origen.
- El repositorio no es un modelo invocable directamente: no tiene pipeline declarado, no documenta idiomas soportados ni contexto, y está pensado para ser consumido por raw2md.
- Riesgo de alucinación en el componente OCR: no hay evaluación publicada en la información disponible sobre tasas de error por idioma o tipo de documento.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe sin verificar los modelos de origen.
- Las carpetas `layout/surya-2025_09_23` y `text_recognition/surya-2025_09_23` usadas por raw2md 0.5.0 y anteriores no están en la rama `main`; solo son accesibles fijando la revisión histórica correspondiente.
- El repositorio de Xiaomi-OCR-0 no incluye archivo de licencia en el Hub; la model card declara Apache-2.0 en metadatos y en la sección "Citation and License", lo que conviene verificar antes de un uso comercial.
- Sin datos de benchmarks ni de latencia: no es posible comparar rendimiento con alternativas sin evaluar los modelos de origen por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MikeDolg/raw2md-models
- Herramienta raw2md: https://github.com/MikeDolg/raw2md
- PP-DocLayoutV4 (PaddlePaddle): https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_safetensors
- Docling layout heron: https://huggingface.co/docling-project/docling-layout-heron
- Xiaomi-OCR-0: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Xiaomi-OCR-0 (repositorio alternativo, misma revisión): https://huggingface.co/SeerRay-Lab/Xiaomi-OCR-0
- Surya (Datalab): https://github.com/datalab-to/surya/tree/v0.17.1
- Configuración de checkpoints de Surya: https://github.com/datalab-to/surya/blob/v0.17.1/surya/settings.py
- Datalab (licencias comerciales): https://www.datalab.to/
- Licencia del repositorio: https://huggingface.co/MikeDolg/raw2md-models#license
