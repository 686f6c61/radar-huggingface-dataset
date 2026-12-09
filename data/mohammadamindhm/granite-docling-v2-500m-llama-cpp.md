# MohammadAminDHM/granite-docling-v2-500m-llama.cpp

## Resumen

Granite Docling V2 500M es un modelo multimodal de comprensión y parseo de documentos desarrollado originalmente por IBM Research. Convierte imágenes de páginas (PDFs, escaneos, capturas) en representación estructurada DocTag, incluyendo tablas en formato OTSL, fórmulas, listas y regiones de layout. Esta ficha describe la conversión a GGUF realizada por MohammadAminDHM para su uso con llama.cpp a través del backend mtmd (multimodal).

El modelo base combina un codificador visual de estilo SigLIP de 12 capas con tres tomas deepstack y un decodificador transformer de 28 capas, 1024 dimensiones ocultas y un vocabulario de 133.800 tokens. Aunque el nombre comercial indica 500M, los tensores safetensors del checkpoint real suman 386.630.656 parámetros. El contexto y los datos exactos de entrenamiento no están disponibles en la información proporcionada.

La relevancia de esta conversión es práctica: permite ejecutar un parser de documentos especializado en hardware modesto mediante llama.cpp, con cuantizaciones desde F16 hasta Q3_K_M. No obstante, requiere una build específica de llama.cpp (PR #33607) que aún no forma parte de una release upstream, y la versión estándar de Ollama no carga esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: torre visual SigLIP de 12 capas con deepstack taps [3, 7, 10] + decodificador de 28 capas, 1024 hidden, vocab 133800 |
| Parametros totales | 386.630.656 (safetensors del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (texto); mmproj solo en F16 |
| Idiomas soportados | en (la model card reporta salida coherente también en una página en persa RTL) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto + mmproj separados); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue un esquema image-text-to-text. El codificador visual es una torre de 12 capas de estilo SigLIP con tres tomas deepstack en las capas 3, 7 y 10, que alimentan tanto el flujo base como tres flujos auxiliares al decodificador. El proyector dispone de dos rutas de conector: coarse (factor de escala 4, 64 tokens por tile de 512 px, por defecto) y fine (factor de escala 2, 256 tokens por tile, activada con `--fine-route`). El checkpoint original incluye además un enrutador de densidad que predice la ruta en inferencia, pero es una heurística de tiling fuera del forward pass y no se incluye en los GGUF.

El decodificador tiene 28 capas, 1024 dimensiones ocultas y un multiplicador de embedding de 12 plegado en los embeddings de imagen. La conversión excluye las cabeceras de decodificación especulativa `mtp.*` (el modelo de referencia tampoco las carga) y los tensores `model.density_router.*`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Parseo de documentos a formato DocTag: extracción estructurada de texto, títulos, listas y regiones de layout a partir de imágenes de página.
- Reconocimiento de tablas en formato OTSL, además de DocTag.
- Procesamiento de fórmulas y elementos tipográficos dentro del documento.
- Entrada multimodal imagen-texto mediante el proyector mmproj emparejado con el modelo de texto.
- Dos rutas de conector seleccionables (coarse y fine) que permiten equilibrar coste de tokens y detalle.
- Soporte de páginas con escritura RTL verificada en pruebas del autor (página en persa).
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- Capacidad multilingüe limitada: el tag de idioma oficial es solo inglés, aunque la verificación menciona una página en persa.

## Casos de uso

- Digitalización de facturas y albaranes: se envía la imagen de cada página al modelo con el prompt `<doclang>` y se obtiene DocTag estructurado que un pipeline posterior puede convertir a JSON o CSV para sistemas de contabilidad.
- Extracción de tablas financieras: el soporte nativo de OTSL permite recuperar la estructura de tablas de balances e informes anuales sin post-procesado geométrico complejo.
- Ingesta de documentación técnica para RAG: el modelo convierte manuales y especificaciones escaneadas en texto estructurado que alimenta un índice vectorial, con la ruta fine activada para páginas densas.
- Archivística y preservación digital: procesamiento por lotes en CPU con cuantización Q5_K_M o Q6_K para generar capas de texto buscable sobre fondos escaneados, sin necesidad de GPU.
- Automatización de back office en hardware modesto: al caber en cuantizaciones de ~240-420 MB, se puede desplegar en servidores sin GPU o en estaciones de trabajo convencionales mediante llama.cpp.
- Preprocesado de contratos y expedientes: la ruta coarse por defecto reduce el coste de tokens por página (64 por tile) y acelera el triaje inicial de grandes volúmenes documentales antes de un análisis más fino.
- Verificación de layout en pipelines de OCR: el modelo puede actuar como segunda etapa que valida y estructura la salida de un OCR clásico, detectando tablas y regiones que el OCR lineal pierde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta verificaciones de ingeniería: las embeddings finales del decodificador coinciden con la referencia de Hugging Face para ambas rutas (coarse 64 x 4096 y fine 256 x 4096, con similitud coseno ~1.000000 en el flujo base y los tres deepstack), y en pruebas de humo en CPU las cuantizaciones Q8_0, Q6_K y Q5_K_M reprodujeron exactamente el texto de respuesta de F16, mientras que Q3_K_M difirió. El propio autor advierte que esto no es un benchmark de calidad.

## Requisitos de hardware

- VRAM estimada: el modelo de texto en Q4_K_M ocupa 265.754.112 bytes (~254 MB) y el mmproj F16 347.105.600 bytes (~331 MB); en total, menos de 1 GB para la pareja completa en Q4_K_M. En F16, el texto son ~742 MB y el conjunto ronda 1,1 GB.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM es suficiente; no se requiere A100 ni H100. El modelo está pensado para ejecución en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX de gama media o superior, e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` o el servidor con `LLAMA_ARG_FINE_ROUTE=1`; requiere una build del PR #33607 o posterior a su merge. La release estándar de Ollama no carga esta arquitectura; el autor probó una build personalizada de Ollama.
- Latencia y throughput: no disponibles. Solo se documenta que las pruebas de humo se ejecutaron en CPU con una página por variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M (esta conversión) | 386,6 M | no disponible | Parseo de documentos a DocTag/OTSL | Apache 2.0 | GGUF vía llama.cpp (PR #33607) |
| ibm-granite/granite-docling-v2-500m | 386,6 M | no disponible | Modelo base de referencia | Apache 2.0 | safetensors en Hugging Face |
| Otros parsers de documentos open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Requiere una build específica de llama.cpp (PR #33607); las releases upstream y la versión estándar de Ollama no soportan esta arquitectura, lo que complica el despliegue en producción.
- El enrutador de densidad del checkpoint original no está incluido en los GGUF: la ruta coarse o fine debe elegirse manualmente con `--fine-route`.
- Las cabeceras de decodificación especulativa `mtp.*` no se incluyen, por lo que no hay aceleración por decodificación especulativa en esta conversión.
- La cuantización Q3_K_M produjo salidas distintas de F16 en las pruebas del autor; para calidad estructural de DocTag se recomienda Q5_K_M o superior.
- El proyector debe mantenerse en F16; el autor desaconseja cuantizar a baja precisión los mergers deepstack.
- Idioma oficial solo inglés; el rendimiento en otros idiomas (incluido el castellano) no está validado más allá de una prueba anecdótica en persa.
- Riesgo de alucinación en la estructura generada: no se han publicado métricas de fidelidad de DocTag frente al documento original.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado predominantemente en inglés puede degradarse en documentos con tipografía o idiomas no vistos.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de una build no upstream de llama.cpp traslada el riesgo de mantenimiento al integrador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MohammadAminDHM/granite-docling-v2-500m-llama.cpp
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Pull request de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33607
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
