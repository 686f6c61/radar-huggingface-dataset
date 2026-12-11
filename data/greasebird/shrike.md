# greasebird/shrike

## Resumen

Shrike es un modelo de clasificación tabular publicado por el desarrollador independiente greasebird (repositorio de código en la cuenta de BevinV). No es un modelo de lenguaje: son dos conjuntos de árboles con boosting de gradiente (LightGBM) que deciden, para cada palabra de una página PDF, si está tachada y si está subrayada. Su función es recuperar la semántica de formato (tachado y subrayado, típicos de los documentos legislativos con marcas de revisión o *redline*) que los parsers de PDF suelen perder al convertir a Markdown.

El modelo ocupa unos 820 KB en formato JSON, se ejecuta en CPU con Python estándar sin necesidad de frameworks de aprendizaje automático en tiempo de inferencia y procesa una página digital en unos 50 ms. Se integra como postprocesador sobre la salida de parsers como Docling, PyMuPDF4LLM, MarkItDown, Unstructured, Marker o LiteParse, y también funciona sobre escaneos con Tesseract.

Es relevante porque ataca un problema concreto y medible en pipelines de extracción documental: la pérdida de marcas de revisión en contratos, facturas y textos legislativos, donde el tachado y el subrayado cambian el significado jurídico del texto. La licencia Apache 2.0 y el tamaño reducido lo hacen desplegable en cualquier entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de árboles con boosting de gradiente (LightGBM), dos tareas independientes (tachado y subrayado) |
| Parametros totales | 200 árboles por tarea, 15 hojas por árbol; 820 KB en JSON (no se expresa en parámetros neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación por palabra; 41 características por palabra y por líneas horizontales solapadas) |
| Tipos de cuantizacion | No aplica; el modelo se distribuye como JSON y se evalúa en Python puro |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (incluido en el paquete `shrike-pdf`; también descargable por separado) |

## Arquitectura y entrenamiento

Shrike no es una red neuronal. Son dos ensembles de árboles con boosting de gradiente, con 200 árboles y 15 hojas cada uno, almacenados como JSON y evaluados en Python sin dependencias de frameworks de aprendizaje automático en tiempo de ejecución. Cada palabra se clasifica a partir de 41 características extraídas de la propia palabra y de las líneas horizontales que la solapan, obtenidas de la capa de texto y de los dibujos vectoriales del PDF, o bien de la imagen de página más Tesseract en el caso de escaneos. La salida es un indicador de tachado y otro de subrayado por palabra.

El entrenamiento se realizó únicamente con datos sintéticos: Chrome en modo headless renderizó 13.500 documentos de una página a partir de HTML aleatorio, de los cuales se usaron 12.150. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste supervisado con datos reales. La innovación técnica no está en el aprendizaje sino en el enfoque: sustituir un problema de visión documental por una clasificación tabular ligera sobre geometría de líneas, lo que permite ejecución en CPU y despliegue trivial.

## Capacidades

- Detección de tachado por palabra en páginas PDF digitales.
- Detección de subrayado por palabra en páginas PDF digitales.
- Integración como postprocesador sobre la salida Markdown o HTML de parsers existentes (Docling, PyMuPDF4LLM, MarkItDown, Unstructured, LangChain, LlamaIndex, Marker, LiteParse, OpenDataLoader PDF, Indra OCR).
- Modo de sustitución de marcas del parser (`--keep_marks` permite solo añadir marcas sin reemplazar las existentes).
- Extracción de intervalos con palabras y cajas delimitadoras en JSON (`shrike detect --json`).
- Soporte de escaneos e imágenes mediante Tesseract (extra `shrike-pdf[scan]`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- **Extracción de enmiendas legislativas**: sobre textos de proyectos de ley con marcas de revisión, shrike recupera qué palabras están tachadas y cuáles subrayadas, información imprescindible para reconstruir la versión vigente frente a la propuesta. Es adecuado porque se entrenó y evaluó precisamente sobre proyectos de ley del estado de Washington.
- **Revisión de contratos**: en contratos con cláusulas tachadas o subrayadas, el modelo permite que el Markdown resultante conserve esas marcas, de modo que un revisor jurídico o un sistema de búsqueda pueda distinguir texto eliminado de texto vigente.
- **Enriquecimiento de pipelines RAG**: al aplicar shrike sobre la salida de un parser antes de la indexación, los fragmentos recuperados conservan la información de formato, lo que mejora la fidelidad de las respuestas en asistentes sobre documentación legal o financiera.
- **Auditoría de facturas y estados financieros**: aunque el autor advierte de falsos positivos en cuatro documentos financieros por bordes de tabla bajo las cifras, el modelo sirve para marcar importes subrayados o corregidos y para revisar manualmente los casos dudosos.
- **Procesamiento por lotes en servidores sin GPU**: al ejecutarse en CPU a unos 50 ms por página digital, permite enriquecer miles de documentos en un contenedor modesto sin coste de acelerador.
- **Preprocesado de escaneos**: con el extra de Tesseract, se aplica sobre imágenes escaneadas de documentos con marcas de revisión, con una tasa de acierto notablemente inferior (59 de 112 comprobaciones con Tesseract propio, 75 de 112 con las palabras OCR de un parser), por lo que se recomienda revisión humana.
- **Integración en herramientas de conversión PDF a Markdown**: desarrolladores de parsers pueden incorporar shrike como paso opcional para añadir marcas de formato sin modificar el texto extraído, ya que las puntuaciones de texto apenas varían (+0,3 a +0,8).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Deteccion de tachado y subrayado | Washington State bills 2025-26 (60 proyectos, 332 paginas, test) | F1 tachado por palabra | 1,000 |
| Deteccion de tachado y subrayado | Washington State bills 2025-26 (60 proyectos, 332 paginas, test) | F1 subrayado por palabra | 1,000 |
| Deteccion de tachado y subrayado | ParseBench-2 (mitad test, Indra OCR 1.2.0 + shrike) | Puntuacion de tachado (formatting_v2) | 91,1 |
| Deteccion de tachado y subrayado | ParseBench-2 (mitad test, Indra OCR 1.2.0 + shrike) | Puntuacion de subrayado (formatting_v2) | 87,5 |

Comparativa de parsers antes y después de aplicar shrike sobre ParseBench-2 (casos pares, intervalos de confianza del 95 % entre paréntesis):

| Parser | Tachado | Subrayado |
|---|---|---|
| Docling 2.157 | 12,7 → 90,7 (85–95) | 23,1 → 88,1 (80–95) |
| OpenDataLoader PDF 2.5.25 | 12,7 → 92,1 (87–96) | 23,1 → 86,8 (78–94) |
| MarkItDown 0.1.10 | 12,7 → 87,9 (81–94) | 23,1 → 89,5 (81–96) |
| Unstructured 0.27.39 (fast) | 12,7 → 84,5 (77–91) | 23,1 → 89,4 (81–96) |
| Indra OCR 1.2.0 | 12,1 → 91,1 (87–95) | 23,1 → 87,5 (79–95) |
| Marker 2.2.1 (fast) | 12,1 → 88,3 (82–93) | 22,6 → 86,7 (79–94) |
| Unstructured 0.27.39 (hi_res) | 12,7 → 76,9 (68–86) | 23,1 → 88,3 (80–96) |
| PyMuPDF4LLM 2.2 | 81,4 → 91,7 (87–96) | 74,0 → 86,0 (78–93) |
| LiteParse 2.23 + Tesseract | 74,0 → 90,6 (85–95) | 61,6 → 89,0 (82–95) |
| LiteParse 2.23 + OCRia-nano 1.5.0 | 84,2 → 91,1 (86–96) | 54,8 → 89,9 (83–96) |

En las páginas de Washington, LiteParse obtiene 0,826 / 0,782 y PyMuPDF4LLM 0,411 / 0,408 en las mismas métricas. En escaneos simulados, shrike supera 59 de 112 comprobaciones con Tesseract y 75 de 112 con las palabras OCR de un parser; en páginas digitales, 109 de 115. La estabilidad entre modelos entrenados con distintas semillas es de ±0,3 puntos.

## Requisitos de hardware

- VRAM: no requiere GPU; se ejecuta en CPU con Python estándar.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier GPU de consumo, pero no la necesita.
- Memoria: el modelo pesa 820 KB en JSON; el consumo dominante es el del parser de PDF y, en escaneos, el de Tesseract.
- Despliegue: paquete `shrike-pdf` instalable con pip desde el repositorio de GitHub (`pip install git+https://github.com/BevinV/shrike`); extra `shrike-pdf[scan]` para escaneos con Tesseract.
- Latencia: aproximadamente 50 ms por página digital; en escaneos, el coste lo determina Tesseract y el OCR previo.
- Throughput: no se publican cifras de páginas por segundo; por la latencia indicada, del orden de decenas de páginas por segundo en un solo núcleo, sin datos oficiales.

## Comparativa con modelos similares

No se dispone de modelos comparables de la misma categoría (clasificadores tabulares ligeros para detección de marcas de formato en PDF) en la información proporcionada. La comparación relevante es contra las marcas nativas de los parsers de PDF, recogida en la tabla de benchmarks: shrike eleva las puntuaciones de tachado y subrayado de Docling, MarkItDown, Unstructured, Marker, LiteParse, Indra OCR y OpenDataLoader PDF desde valores entre 12 y 84 hasta valores entre 77 y 92.

## Limitaciones y advertencias

- Solo admite inglés; no se documenta soporte de otros idiomas.
- Los resultados declarados (F1 de 1,000 y puntuaciones de ParseBench-2) no están verificados de forma independiente y proceden del propio autor.
- El entrenamiento es exclusivamente sintético (HTML aleatorio renderizado con Chrome); el rendimiento en dominios con maquetación atípica puede degradarse.
- En escaneos el rendimiento cae de forma acusada: 59 de 112 comprobaciones con Tesseract propio y 75 de 112 con OCR de un parser, frente a 109 de 115 en páginas digitales.
- Se documentan falsos positivos de subrayado en cuatro documentos de estados financieros, donde los bordes de fila quedan justo bajo las cifras.
- Los casos impares de ParseBench-2 se usaron para ajuste, por lo que sus puntuaciones de subrayado son superiores (95,3 con Indra frente a 87,5) y no deben interpretarse como rendimiento en test limpio.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de licencia y atribución.
- El modelo no genera texto ni razona: solo añade marcas de formato; no sustituye al parser ni al OCR.
- El paquete se distribuye por instalación desde GitHub, no desde PyPI, lo que añade una dependencia de la disponibilidad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/greasebird/shrike
- Repositorio del proyecto: https://github.com/BevinV/shrike
- Documentación de evaluación: https://github.com/BevinV/shrike/blob/main/docs/EVALUATION.md
- Recetas de integración con parsers: https://github.com/BevinV/shrike/blob/main/docs/INTEGRATIONS.md
- Dataset ParseBench-2: https://huggingface.co/datasets/llamaindex/ParseBench-2
