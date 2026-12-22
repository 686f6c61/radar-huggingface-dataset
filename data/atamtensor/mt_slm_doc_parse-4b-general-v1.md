# atamtensor/mt_slm_doc_parse-4b-general-v1

## Resumen

`mt_slm_doc_parse-4b-general-v1` es un modelo especializado en conversión de imágenes de páginas de documentos a Markdown, desarrollado por el usuario `atamtensor` para la arena `doc_parse-4b-general-v1` de Microtensor. Se construye mediante un ajuste LoRA sobre el modelo base Qwen/Qwen3.5-4B (Apache 2.0), con el adaptador fusionado posteriormente en los pesos del modelo base, dando como resultado un checkpoint de aproximadamente 4.660 millones de parámetros en formato safetensors bf16.

El modelo resuelve una tarea concreta: recibe una imagen de página y devuelve su contenido estructurado en Markdown, con un comentario de caja delimitando cada bloque, tablas convertidas a HTML, fórmulas matemáticas en LaTeX, gráficos representados por su título más una tabla HTML con los valores mostrados, y cabecera, pie y número de página como comentarios HTML. Por su tamaño (4B) y su pipeline `image-text-to-text`, es relevante para despliegues de extracción documental en entornos con recursos moderados, donde modelos más grandes de visión-lenguaje resultarían prohibitivos.

El modelo declara una puntuación media de 0,972 sobre un conjunto público de 300 páginas retenidas (`heldout_300_pages`), con un límite inferior de 0,968 y 293 páginas superando el umbral de 0,85. No obstante, el repositorio no registra descargas ni likes en el momento de redactar esta ficha, y la información pública sobre idiomas y benchmarks generales es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen/Qwen3.5-4B), con torre de visión y proyecciones de atención y MLP del modelo de lenguaje |
| Parametros totales | 4.659.865.088 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en bf16 safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16; 48 tensores pequeños que el base almacena en F32 se guardan en BF16 para el motor de carga) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en el commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` y aplica un ajuste LoRA de rango 64 y alpha 128 sobre las proyecciones de atención y MLP del modelo de lenguaje. El entrenamiento se realizó únicamente sobre los tokens de respuesta y el adaptador se fusionó después en los pesos base, de modo que el checkpoint resultante conserva los nombres y formas de tensor del modelo original. La torre de visión y el resto de tensores no tocados por el adaptador son los del modelo base.

Los datos provienen del conjunto público `microtensor-io/doc-parse-4b-general-v1` (commit `df1adc2a251172f5e07b16871ddfa9f0bb52c0a6`), compuesto por páginas de documento junto con su Markdown esperado en el formato de salida de la arena. La ejecución `training/runs/a3` se llevó a cabo durante 1200 pasos con 8 páginas por paso, lo que equivale a 9600 páginas, con una tasa de aprendizaje máxima de 0,0001. La decodificación recomendada es greedy, y `generation_config.json` fija `repetition_penalty` en 1,05 para reducir repeticiones desbocadas en tablas largas. Todo el registro de entrenamiento (receta, fuentes de datos, configuración y métricas por paso) se incluye en el directorio `training/` del repositorio.

## Capacidades

- Conversión de imagen de página a Markdown estructurado, con comentarios de caja delimitando cada bloque.
- Extracción de tablas y su serialización como HTML.
- Reconocimiento de fórmulas matemáticas y su conversión a LaTeX.
- Interpretación de gráficos: devuelve el título del gráfico y una tabla HTML con los valores mostrados.
- Tratamiento de cabeceras, pies y números de página mediante comentarios HTML.
- Pipeline `image-text-to-text` compatible con `AutoModelForImageTextToText`.
- Capacidad conversacional declarada en los tags del Hub.
- Soporte de tool calling, agentes, modo de razonamiento o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de archivos administrativos: el modelo convierte escaneos de expedientes en Markdown con bloques delimitados, lo que permite indexar el contenido en buscadores internos sin reescribir manualmente la estructura.
- Extracción de tablas financieras: al serializar tablas como HTML, los valores pueden parsearse directamente en pipelines de ingestión de balances y facturas, reduciendo el trabajo de postprocesado.
- Conversión de artículos científicos a Markdown con LaTeX: las fórmulas matemáticas se conservan en LaTeX, lo que facilita su renderizado en plataformas como Jupyter o LaTeX posterior.
- Procesamiento de informes con gráficos: el modelo devuelve el título del gráfico y una tabla HTML con los valores visibles, útil para construir resúmenes numéricos automatizados de informes periódicos.
- Pipelines de OCR estructurado en entornos con recursos limitados: al ser un modelo de 4B en bf16, puede desplegarse en GPUs de gama media o consumer alta, a diferencia de modelos de visión-lenguaje de 30B o más.
- Integración en flujos de revisión documental: la decodificación greedy con `repetition_penalty` 1,05 y la salida estructurada permiten comparar el Markdown generado con el documento original en controles de calidad automatizados.
- Archivado de documentación técnica con cabeceras y pies: los comentarios HTML de cabecera, pie y número de página permiten reconstruir la paginación original en el Markdown resultante.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| `heldout_300_pages` (300 paginas publicas retenidas) | Puntuacion media de pagina | 0,972 |
| `heldout_300_pages` | Limite inferior | 0,968 |
| `heldout_300_pages` | Paginas que superan 0,85 | 293 de 300 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores corresponden exclusivamente a la tarea de conversión de páginas a Markdown.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4,66B × 2 bytes), más el overhead de la torre de visión, el cache KV y el procesamiento de imagen; en la práctica se recomienda reservar entre 12 y 16 GB para contexto moderado.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 24GB para inferencia en bf16 sin cuantización.
- Compatibilidad con GPU consumer: sí, en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 3090). En tarjetas de 8-12 GB sería necesario cuantizar, aunque no se publican checkpoints cuantizados oficiales.
- Opciones de despliegue: el repositorio se carga con `AutoModelForImageTextToText` de Transformers; no se documentan recetas específicas para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_parse-4b-general-v1 | 4,66B | No disponible | Imagen de pagina a Markdown | Apache 2.0 | Hugging Face (`atamtensor`) |
| Qwen/Qwen3.5-4B (modelo base) | 4B aprox. | No disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face (`Qwen`) |
| Alternativas de doc-parse de 4B | No disponible | No disponible | Conversion de documentos | No disponible | No disponible |

El modelo base Qwen/Qwen3.5-4B es el punto de comparación natural: comparte arquitectura, licencia y tamaño, pero `mt_slm_doc_parse-4b-general-v1` está especializado en la conversión de páginas a Markdown con un formato de salida concreto (comentarios de caja, tablas HTML, LaTeX, gráficos). No se dispone de datos públicos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en un único formato de salida (el de la arena `doc_parse-4b-general-v1`); fuera de ese formato su comportamiento no está documentado.
- Los idiomas soportados no están declarados en el Hub; se desconoce si el ajuste LoRA degrada capacidades multilingües del modelo base.
- No se han publicado benchmarks generales (razonamiento, código, matemáticas) que permitan evaluar la degradación del modelo base tras el ajuste.
- La puntuación de 0,972 procede de páginas públicas retenidas del mismo conjunto de la arena; no hay evaluación sobre documentos fuera de distribución, como escaneos de baja calidad o layouts inusuales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B impone sus propios términos; conviene verificarlos antes de desplegar en producción.
- El repositorio no registra descargas ni likes, y no se documentan cuantizaciones oficiales, lo que limita las opciones de despliegue en hardware modesto.
- Riesgo de alucinación en tablas y gráficos: el modelo genera valores HTML a partir de la imagen; en tablas densas o gráficos con etiquetas pequeñas puede producir cifras incorrectas, por lo que se recomienda validación en pipelines críticos.
- La decodificación recomendada es greedy con `repetition_penalty` 1,05; otros parámetros de muestreo no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atamtensor/mt_slm_doc_parse-4b-general-v1
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general-v1
- Repositorio de entrenamiento (directorio `training/` dentro del propio repositorio del modelo): https://huggingface.co/atamtensor/mt_slm_doc_parse-4b-general-v1/tree/main/training
