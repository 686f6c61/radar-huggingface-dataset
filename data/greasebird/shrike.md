# greasebird/shrike

## Resumen

Shrike es un modelo de clasificación tabular muy ligero, desarrollado por el usuario greasebird, que resuelve un problema concreto en el procesamiento de documentos PDF: recuperar las marcas de tachado (strikethrough) y subrayado (underline) que los parsers de PDF habitualmente pierden al convertir a Markdown o HTML. Se compone de dos conjuntos de árboles de boosting de gradiente (LightGBM) que deciden, palabra a palabra, si esa palabra está tachada y si está subrayada, a partir de 41 características extraídas de la capa de texto y de los trazos vectoriales de la página.

No es un modelo de lenguaje ni un transformer: es un clasificador tabular de 820 KB almacenado como JSON y evaluado en Python puro, sin necesidad de frameworks de ML en tiempo de ejecución. Funciona en CPU a unos 50 ms por página nativa digital, lo que lo hace apto para integrarse como post-proceso de cualquier pipeline de parsing de documentos (Docling, PyMuPDF4LLM, MarkItDown, Unstructured, LangChain, LlamaIndex, etc.).

Su relevancia actual radica en que los redlines legislativos y contractuales (documentos donde los cambios se marcan con tachados y subrayados) son un caso de uso crítico en legal tech y administración pública, y los parsers actuales destruyen esa información semántica. Shrike la restaura sin alterar el texto del parser.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de árboles de boosting de gradiente (LightGBM), 200 árboles por tarea, 15 hojas por árbol |
| Parametros totales | No aplica (modelo tabular, no neuronal); 820 KB en JSON |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación por palabra, 41 características de entrada) |
| Tipos de cuantizacion | No aplica (árboles almacenados como JSON) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (evaluado en Python puro) |

## Arquitectura y entrenamiento

Shrike no es una red neuronal sino dos ensembles de árboles de boosting de gradiente (LightGBM), uno para la tarea de detección de tachado y otro para la de subrayado. Cada ensemble consta de 200 árboles con 15 hojas cada uno, serializados como JSON y evaluados directamente en Python sin dependencias de framework de ML. La entrada son 41 características por palabra, calculadas tanto a partir de la capa de texto del PDF como de los trazos vectoriales (líneas horizontales) que se solapan con la palabra; para escaneos, las características se extraen de la imagen de página más Tesseract. La salida es un flag de tachado y un flag de subrayado por palabra.

El entrenamiento se realizó sobre datos de proyectos legislativos del estado de Washington (2025-26) y sobre el benchmark ParseBench-2 de LlamaIndex. La model card indica que los casos impares de ParseBench-2 se usaron para ajuste (tuning) y los pares como conjunto de test held-out. No se especifica el número de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica a un modelo tabular). La estabilidad del modelo se documenta: modelos construidos con la misma receta a partir de distintas semillas aleatorias puntúan dentro de 0,3 puntos entre sí.

## Capacidades

- Detección de tachado (strikethrough) a nivel de palabra en páginas de PDF.
- Detección de subrayado (underline) a nivel de palabra en páginas de PDF.
- Integración como post-proceso de cualquier parser de PDF: recibe el Markdown/HTML del parser y devuelve el mismo texto con las marcas añadidas.
- Soporte de PDFs nativos digitales (born-digital) y, con Tesseract, de escaneos e imágenes.
- Salida en formato JSON con spans, palabras y cajas delimitadoras.
- Funcionamiento en CPU en Python puro, sin GPU ni framework de ML.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües más allá del inglés.

## Casos de uso

- Redlines legislativos: restaurar tachados y subrayados en proyectos de ley para que los equipos jurídicos y legislativos vean exactamente qué texto se elimina y qué se añade, sin depender de la fidelidad del parser.
- Revisión de contratos: marcar cambios en versiones de contratos en PDF para flujos de negociación, donde el tachado y el subrayado indican modificaciones respecto a la versión anterior.
- Pipelines de parsing documental: añadir shrike como paso posterior a Docling, PyMuPDF4LLM, MarkItDown o Unstructured para recuperar formato que estos parsers pierden, manteniendo el texto original intacto.
- Extracción de datos financieros: en estados financieros y documentos contables donde las líneas de borde se confunden con subrayados, shrike ayuda a distinguir marcas reales (con las limitaciones documentadas en la sección de limitaciones).
- Automatización de auditoría documental: detectar qué palabras de un documento han sido tachadas o subrayadas para alimentar sistemas de control de cambios o de cumplimiento normativo.
- Procesamiento a gran escala en servidores sin GPU: al ejecutarse en CPU a ~50 ms por página nativa, permite procesar lotes grandes de PDFs en infraestructura convencional.
- Integración en herramientas de edición y conversión: añadir marcas a la salida Markdown de conversores para preservar la semántica de redline en wikis, repositorios o sistemas de gestión documental.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| Washington State bills 2025-26 (60 bills, 332 páginas), test | Strikeout word F1 | 1.000 |
| Washington State bills 2025-26 (60 bills, 332 páginas), test | Underline word F1 | 1.000 |
| ParseBench-2 (mitad test, Indra OCR 1.2.0 + shrike) | Strikeout score | 91.1 |
| ParseBench-2 (mitad test, Indra OCR 1.2.0 + shrike) | Underline score | 87.5 |

En el conjunto de proyectos de ley de Washington, shrike obtiene F1 de 1.000 para tachado (5.304 palabras) y 1.000 para subrayado (7.724 palabras), frente a 0.826/0.782 de LiteParse y 0.411/0.408 de PyMuPDF4LLM en las mismas páginas. En ParseBench-2 (casos pares, held-out), la model card reporta mejoras de cada parser antes → después de shrike con intervalos bootstrap del 95%: Docling 2.157 pasa de 12,7 a 90,7 en strikeout y de 23,1 a 88,1 en underline; PyMuPDF4LLM 2.2 de 81,4 a 91,7 y de 74,0 a 86,0; LiteParse 2.23 + OCRia-nano 1.5.0 de 84,2 a 91,1 y de 54,8 a 89,9. Los casos impares (usados para tuning) puntúan más alto en underline (95,3 con Indra frente a 87,5). En escaneos simulados, 59 de 112 comprobaciones pasan con Tesseract integrado y 75 de 112 cuando se pasan las palabras OCR del propio parser; en páginas nativas digitales pasan 109 de 115.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU en Python puro.
- GPU recomendadas: no aplica (no usa GPU).
- Cabe en cualquier equipo consumer: el modelo pesa 820 KB en JSON y no necesita framework de ML en tiempo de ejecución.
- Opciones de despliegue: paquete `shrike-pdf` (pip install desde GitHub), con CLI (`shrike parse`, `shrike mark`, `shrike detect`) y API Python (`shrike.mark`, `shrike.detect`, `shrike.load_model`). Para escaneos requiere Tesseract.
- Latencia: aproximadamente 50 ms por página nativa digital en CPU.
- Throughput: no disponible de forma explícita; se deduce proporcional a la latencia por página.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Marcas de redline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shrike | Ensemble LightGBM tabular | Post-proceso de parsers | Sí (tachado y subrayado) | Apache 2.0 | Hugging Face + GitHub |
| LiteParse 2.23 | Parser de PDF | Parsing completo | Parcial (F1 0.826/0.782 en el test de Washington) | No disponible | No disponible |
| PyMuPDF4LLM 2.2 | Parser de PDF | Parsing a Markdown | Parcial (F1 0.411/0.408 en el test de Washington) | No disponible | No disponible |
| Docling 2.157 | Parser de PDF | Parsing a Markdown/JSON | Parcial (12,7/23,1 en ParseBench-2 antes de shrike) | No disponible | No disponible |

Shrike no compite con los parsers sino que los complementa: se aplica sobre su salida. La comparativa relevante es la mejora que aporta a cada parser, detallada en la sección de benchmarks.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado para otros idiomas.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false` en el model-index).
- En escaneos el rendimiento cae notablemente: 59 de 112 comprobaciones con Tesseract integrado y 75 de 112 con OCR del parser, frente a 109 de 115 en páginas nativas digitales.
- La mayoría de los errores de subrayado en la mitad de test de ParseBench-2 se concentran en cuatro documentos de estados financieros, donde los bordes de fila quedan directamente bajo las cifras y se confunden con subrayados.
- Los casos impares de ParseBench-2 se usaron para tuning, por lo que sus puntuaciones (por ejemplo 95,3 en underline con Indra) no son comparables con las del conjunto held-out.
- No altera el texto del parser: los cambios en las puntuaciones de texto son de +0,3 a +0,8, pero no corrige errores de OCR o de extracción de texto.
- Al ser un modelo tabular de árboles, no tiene capacidades generativas, de razonamiento ni de tool calling; su ámbito es estrictamente la clasificación de marcas por palabra.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las dependencias (Tesseract para escaneos) y las licencias de los parsers con los que se combine.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/greasebird/shrike
- Repositorio GitHub: https://github.com/BevinV/shrike
- Documentación de evaluación: https://github.com/BevinV/shrike/blob/main/docs/EVALUATION.md
- Recetas de integración con parsers: https://github.com/BevinV/shrike/blob/main/docs/INTEGRATIONS.md
- Notebook de demostración en Google Colab: https://colab.research.google.com/github/BevinV/shrike/blob/main/notebooks/demo.ipynb
- Dataset ParseBench-2: https://huggingface.co/datasets/llamaindex/ParseBench-2
- Imagen de ejemplo: https://huggingface.co/greasebird/shrike/resolve/main/example.png
