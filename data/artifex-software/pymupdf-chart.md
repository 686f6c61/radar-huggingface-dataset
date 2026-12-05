# artifex-software/pymupdf-chart

## Resumen

PyMuPDF Chart 0.1.0 es un modelo de vision-lenguaje especializado en una tarea muy concreta: leer la imagen de un grafico y devolver sus datos como una tabla de texto. Lo desarrolla Artifex Software, la empresa detrás de la librería PyMuPDF, y está pensado para integrarse en flujos de extracción de documentos PDF donde los gráficos incrustados deben convertirse en datos estructurados y reutilizables.

El modelo es un ajuste fino de PaddleOCR-VL, un VLM compacto de la familia PaddleOCR, y conserva su arquitectura multimodal de tipo image-text-to-text. Con unos 905 millones de parámetros totales y pesos en formato safetensors, está diseñado para ejecutarse en una GPU CUDA con un consumo aproximado de 2 GB de memoria, lo que lo hace apto para entornos de producción modestos.

Su relevancia actual radica en la especialización: frente a modelos generalistas que pueden describir un gráfico, este devuelve filas y celdas con un formato predecible (una línea por fila, celdas separadas por ` | `), lo que simplifica el postprocesado y la conversión a Markdown o a estructuras tabulares. La licencia Apache 2.0 facilita su adopción comercial, aunque la dependencia de PyMuPDF tiene su propia licencia AGPL v3.0 o comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text) basada en PaddleOCR-VL, ajustada con Transformers |
| Parametros totales | 905.601.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (salida limitada a 2048 tokens nuevos) |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de PaddleOCR-VL, un VLM de la familia PaddleOCR, y ha sido ajustado finamente para la tarea chart-to-table. La model card indica que los pesos fueron modificados mediante fine-tuning y que los ficheros de configuración se convirtieron al formato nativo de Transformers, lo que permite cargarlo con `AutoModelForImageTextToText` y `AutoProcessor`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal es la especialización de la salida: el modelo genera una línea por fila de tabla, con celdas separadas por ` | ` y la fila de cabecera primero, un formato pensado para integrarse directamente con PyMuPDF y con pipelines de extracción documental. No se mencionan mecanismos como decodificación especulativa o atención lineal.

## Capacidades

- Conversión de imágenes de gráficos a tablas de texto con formato predecible (una fila por línea, celdas separadas por ` | `).
- Extracción de etiquetas, valores, unidades y series a partir de gráficos de barras, líneas y similares.
- Procesamiento de una imagen de gráfico por invocación.
- Integración con PyMuPDF para convertir gráficos encontrados en páginas PDF en tablas.
- Salida compatible con Markdown tras un postprocesado sencillo (envolver cada línea en `|` y añadir la fila separadora).
- Soporte de conversación multimodal mediante plantilla de chat (`apply_chat_template`).
- Idiomas: inglés y coreano según los metadatos; no se documentan capacidades multilingües adicionales.
- No se documentan tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Extracción de datos de gráficos en informes PDF: el modelo se invoca sobre cada gráfico detectado por PyMuPDF y devuelve una tabla que puede insertarse en un informe estructurado o en una base de datos, aprovechando su formato de salida predecible.
- Digitalización de publicaciones científicas: conversión de figuras con gráficos de resultados en tablas reutilizables para revisiones sistemáticas o meta-análisis, siempre con verificación manual dado el riesgo de error en valores estimados.
- Automatización de informes financieros: extracción de series temporales de gráficos de ingresos o evolución en memorias anuales, con el modelo ejecutándose en una GPU modesta (≈2 GB) dentro del pipeline documental.
- Enriquecimiento de bases de conocimiento internas: procesamiento por lotes de documentos corporativos para poblar tablas de datos a partir de gráficos, reduciendo la transcripción manual.
- Preprocesado para RAG documental: convertir gráficos de PDFs en tablas de texto que puedan indexarse y recuperarse junto con el resto del contenido textual.
- Validación y control de calidad de documentos: comparación de la tabla extraída por el modelo con la fuente original para detectar discrepancias en cifras o etiquetas antes de publicar.
- Herramientas de accesibilidad: generación de descripciones tabulares de gráficos para lectores de pantalla o versiones alternativas de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB de memoria GPU según la model card.
- GPU: se requiere una GPU CUDA; la inferencia en CPU no está soportada.
- Entorno probado: Linux x86-64 con PyTorch 2.12.1 (CUDA 13.0) y 2.15.0 (CUDA 13.2), y Transformers 5.23.0.
- Requisitos de software: Python 3.12 con build CUDA de PyTorch y torchvision, y Transformers 5.13 o superior.
- Cabe en GPU de consumo: sí, con 2 GB de VRAM cualquier GPU consumer reciente (por ejemplo, serie RTX 30/40) es suficiente; no se especifican modelos concretos probados.
- Opciones de despliegue: carga nativa con Transformers (`AutoModelForImageTextToText`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PyMuPDF Chart 0.1.0 | 905.601.648 | no disponible | Chart-to-table especializado | Apache 2.0 | Hugging Face |
| PaddleOCR-VL (modelo base) | no disponible | no disponible | OCR y visión-lenguaje general | Apache 2.0 | Hugging Face / PaddlePaddle |
| VLMs generalistas de tamaño similar | no disponible | no disponible | Descripción de imágenes y VQA | variable | variable |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el principal diferenciador frente al modelo base es la especialización en la conversión de gráficos a tablas con un formato de salida fijo.

## Limitaciones y advertencias

- Las etiquetas, valores, unidades y series pueden ser incorrectas; los valores no impresos en el gráfico son estimaciones leídas de los ejes.
- Los gráficos con varios paneles, leyendas o ejes fuera de la imagen, así como las tablas muy largas, son más difíciles de procesar.
- La salida se trunca a 2048 tokens nuevos, lo que limita tablas extensas.
- Una imagen que no sea un gráfico puede producir igualmente una tabla, por lo que conviene validar la entrada.
- Se recomienda comparar los resultados con el gráfico original antes de confiar en ellos.
- Solo admite una imagen por invocación y los idiomas documentados son inglés y coreano.
- La inferencia requiere GPU CUDA; no hay soporte para CPU.
- La licencia del modelo es Apache 2.0, pero PyMuPDF se distribuye por separado bajo GNU AGPL v3.0 o licencia comercial de Artifex, lo que condiciona el uso combinado en productos comerciales.
- Riesgo de alucinación en etiquetas y cifras no visibles en la imagen.

## Enlaces

- Hugging Face: https://huggingface.co/artifex-software/pymupdf-chart
- Repositorio de PyMuPDF: https://github.com/pymupdf/PyMuPDF
- Modelo base PaddleOCR-VL: no disponible en la información proporcionada.
