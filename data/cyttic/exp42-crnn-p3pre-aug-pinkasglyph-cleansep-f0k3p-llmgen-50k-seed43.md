# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed43

## Resumen

El modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed43` es un lector óptico de caracteres basado en CRNN (red convolucional recurrente) con decodificación CTC, entrenado por el usuario `cyttic` como parte de la serie experimental "Pinkas pilot (exp42)". Su función es el reconocimiento de texto manuscrito en documentos históricos del dataset Pinkas (registros comunitarios judíos), no la generación de lenguaje natural, pese a la etiqueta `llmgen` en su nombre que hace referencia al conjunto sintético de preentrenamiento.

El modelo se ha preentrenado desde cero (seed 43) sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleansep-f0k3p-llmgen-50k` y se ha afinado con páginas retenidas del corpus Pinkas original. Con 5.329.926 parámetros, es un modelo compacto diseñado para reconocimiento de líneas de texto hebreo antiguo. Su relevancia radica en su orientación específica a digitalización de patrimonio documental, un nicho donde los OCR genéricos tienen un rendimiento limitado.

No se dispone de información sobre arquitectura detallada en los metadatos del Hub más allá de la naturaleza CRNN con CTC que indica la propia model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo OCR, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre corpus Pinkas, presumiblemente hebreo manuscrito histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Otros datos del repositorio: tamaño del repo 0.0 GB, archivos incluidos `model.safetensors`, `results.json`, `dev_predictions.tsv` y log de entrenamiento. No hay pipeline declarado en el Hub.

## Arquitectura y entrenamiento

El modelo es un CRNN (probablemente una combinación de capas convolucionales para extracción de características seguidas de capas recurrentes y una cabeza CTC para alineación secuencia-a-secuencia sin segmentación explícita). La model card indica explícitamente "crnn CTC reader" y detalla que el entrenamiento se realizó desde cero con semilla 43 sobre un conjunto sintético generado por LLM (`cyttic/heb-pinkasglyph-cleansep-f0k3p-llmgen-50k`).

El entrenamiento emplea aumentación de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), con un pliegue A1 de rotación ("A1 rotation fold 0"). Las páginas retenidas (held-out) son: Pinkas:Page 127_1, Page 122_2, Page 113_2, Page 121_1, Page 114_2 y Page 116_1. No se han publicado detalles sobre número de epoch, tamaño del lote, optimizador, función de pérdida auxiliar o composición exacta del corpus sintético más allá del nombre del repositorio.

## Capacidades

- Reconocimiento de texto (OCR) sobre líneas de manuscrito hebreo del corpus Pinkas.
- Decodificación CTC greedy sobre líneas individuales.
- Manejo de aumentación de datos (rotación y variaciones) en entrenamiento, lo que le confiere cierta robustez a perturbaciones geométricas.
- No dispone de capacidades generativas, de tool calling, de agentes ni multilingües genéricas.
- No soporta visión genérica: opera sobre imágenes de líneas de texto, no sobre imágenes naturales.
- No se han documentado capacidades de razonamiento, matemáticas o código.

## Casos de uso

- Digitalización de archivos comunitarios históricos: aplicar el modelo sobre recortes de líneas de documentos Pinkas escaneados para extraer transcripciones preliminares que luego se validan manualmente, aprovechando su afinidad al dominio.
- Pipeline de OCR en proyectos de patrimonio documental judío: integrar el modelo en el flujo de procesamiento de la colección Pinkas del Zenodo y usar sus predicciones como borrador para revisión humana.
- Investigación en reconocimiento de escritura histórica: utilizar `exp42` como baseline experimental reproducible (seed 43) en experimentos de comparación con otras arquitecturas CRNN o transformer sobre el mismo conjunto de dev.
- Evaluación de técnicas de aumentación: el script `pinkas_augment.py` y los resultados de dev permiten medir el impacto de la aumentación de rotación (pliegue A1) frente a configuraciones sin aumentación.
- Generación de datos sintéticos para entrenamiento: el modelo puede servir para validar la calidad del conjunto `heb-pinkasglyph-cleansep-f0k3p-llmgen-50k` generado por LLM, sirviendo como referencia dentro de experimentos de destilación o data-centric ML.
- Detección de regiones problemáticas en digitalización: dado su CER de 0.2494 en dev, las líneas con mayor divergencia entre predicción y texto de referencia pueden priorizarse para revisión humana o reescaneo.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0.2494 | Dev (3 páginas, 108 líneas, contrast-stretched, decodificación greedy) |
| WER | 0.7575 | Dev (3 páginas, 108 líneas, contrast-stretched, decodificación greedy) |

No se han publicado resultados de benchmarks adicionales en la información disponible. No hay comparación directa publicada con otros modelos del mismo dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,3 millones de parámetros, el modelo ocupa aproximadamente 21 MB en fp32 y unos 11 MB en fp16, más activaciones. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM (GTX 1050, RTX 2060, RTX 4090, A100, H100). El rendimiento estará dominado por el preprocesado de imagen y el I/O.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer actuales y en CPU.
- Opciones de despliegue: al ser un `safetensors` sin pipeline declarado en el Hub, requiere cargarlo con la arquitectura CRNN del autor (no incluida en el repositorio según la información disponible). No consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un CRNN de OCR).
- Latencia y throughput estimados: no disponibles. Para un modelo de 5,3 M de parámetros sobre líneas individuales, se espera inferencia en milisegundos por línea en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/aplicación | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-...-seed43` (este) | 5,33 M | OCR CRNN CTC en Pinkas | CER 0.2494 / WER 0.7575 en dev | MIT | Hugging Face |
| Modelos OCR genéricos (Tesseract, Kraken, Calamari) | no disponible | OCR general / histórico | no disponible en la información proporcionada | varias | código abierto |
| CRNNs genéricos de OCR (p. ej., implementaciones de Shi et al.) | ~8 M típico | OCR de líneas impresas | no disponible | MIT/Apache | repos públicos |

No se han proporcionado comparativas directas con modelos del mismo dominio. Las alternativas más próximas en el ecosistema de OCR histórico (Kraken, Calamari, Transkribus) no aparecen referenciadas en la información disponible, por lo que no se puede realizar una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- El CER de 0.2494 y el WER de 0.7575 en dev indican un rendimiento limitado: aproximadamente 1 de cada 4 caracteres y 3 de cada 4 palabras se predicen incorrectamente en la decodificación greedy. No es apto para transcripción automática sin revisión humana.
- El modelo está entrenado específicamente sobre el corpus Pinkas; su generalización a otros documentos, tipografías o incluso otras colecciones históricas judías no está demostrada.
- La model card no detalla los idiomas; aunque el corpus Pinkas es en hebreo histórico, no hay confirmación explícita del idioma de salida ni del alfabeto cubierto.
- No se ha publicado el código de la arquitectura CRNN en el repositorio, por lo que la reproducibilidad de la inferencia depende de la disponibilidad del código del autor.
- El nombre del modelo menciona `llmgen`, lo que puede inducir a error: no es un modelo de lenguaje, sino un OCR entrenado sobre datos generados con asistencia de LLM.
- Licencia MIT: permite uso comercial y modificación, pero el corpus Pinkas subyacente está bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que debe respetarse la atribución correspondiente al usar datos derivados.
- No hay información sobre sesgos demográficos o de dominio; el riesgo principal es de dominio (documentos fuera de la colección Pinkas).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un experimento de investigación, no de un modelo con soporte de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k-seed43
- Conjunto sintético de preentrenamiento referenciado: `cyttic/heb-pinkasglyph-cleansep-f0k3p-llmgen-50k`
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0.
- Archivos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento.
- Script de aumentación: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card, no enlazado).
