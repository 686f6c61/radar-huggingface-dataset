# duc130406cp/fin-ocrfix-byt5-base-ocr

## Resumen

fin-ocrfix-byt5-base-ocr es un modelo de corrección posterior de OCR (OCR post-correction) desarrollado por el usuario duc130406cp, especializado en reparar errores de reconocimiento óptico en informes financieros escaneados en vietnamita e inglés. Se trata de un fine-tune del modelo fin-ocrfix-byt5-base, que a su vez deriva de la arquitectura ByT5-base de Google, un transformer encoder-decoder byte-level con aproximadamente 582 millones de parámetros.

El modelo resuelve un problema muy concreto: los pipelines de OCR (en este caso PP-OCRv5 combinado con VietOCR) producen errores en texto financiero escaneado, como caracteres confundidos o palabras corruptas, que degradan la calidad de los datos extraídos. Este modelo aplica una corrección selectiva línea a línea, con la particularidad de que fue entrenado descartando pares donde los dígitos diferían entre la línea OCR y la original, lo que lo hace especialmente conservador con cifras financieras.

Es relevante porque demuestra un enfoque de fine-tuning riguroso y reproducible (criterios de aceptación registrados antes del entrenamiento, selección de checkpoint por CER) sobre un dominio de alto valor como son los informes anuales escaneados. Su licencia Apache 2.0 y su formato safetensors lo hacen directamente desplegable con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5 / ByT5, byte-level) |
| Parametros totales | 582.832.896 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (vi) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ByT5-base, una variante de T5 que opera directamente sobre bytes UTF-8 en lugar de tokens subword. Esta característica es especialmente adecuada para corrección de OCR, ya que permite procesar caracteres corruptos o poco frecuentes sin depender de un vocabulario de tokens que podría no cubrirlos. El modelo tiene 582.832.896 parámetros y sigue el esquema encoder-decoder estándar de T5, cargable mediante `T5ForConditionalGeneration`.

El entrenamiento se realizó como un segundo fine-tune sobre fin-ocrfix-byt5-base (revisión `282611d`), con un dataset de 15.700 líneas que combina 7.850 pares de líneas OCR (generadas con PP-OCRv5 + VietOCR) y líneas originales extraídas de 34 informes anuales del conjunto de entrenamiento, más 7.850 líneas del dataset de entrenamiento inicial. Se descartaron los pares en los que los dígitos diferían entre la línea OCR y la original. Hiperparámetros: learning rate 1e-4, batch efectivo 64, precisión bf16, semilla 3, máximo 4 épocas, con selección de checkpoint según CER en el conjunto de validación (paso 800). El modelo espera una entrada con prefijo `ocr vi: ` o `ocr en: ` y procesa una línea por inferencia.

## Capacidades

- Corrección de errores de OCR en texto financiero línea a línea, en vietnamita e inglés.
- Procesamiento byte-level que permite manejar caracteres corruptos o fuera de vocabulario.
- Selección de idioma mediante prefijos explícitos (`ocr vi: `, `ocr en: `).
- Generación de texto condicionada a una línea de entrada (pipeline text2text-generation).
- Conservadurismo con cifras: el entrenamiento excluyó pares con discrepancias numéricas, lo que reduce el riesgo de alterar números financieros.
- No dispone de soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Limpieza de pipelines OCR en informes financieros: el modelo se inserta como etapa posterior a PP-OCRv5 + VietOCR para corregir líneas con errores de reconocimiento antes de alimentar bases de datos o sistemas de análisis.
- Extracción de datos de informes anuales escaneados: al corregir el texto OCR línea a línea, mejora la calidad de los campos textuales (nombres de partidas, notas al pie) que acompañan a las cifras.
- Digitalización de archivos contables históricos en vietnamita: el soporte byte-level y el entrenamiento en vietnamita lo hacen adecuado para documentos con diacríticos que los OCR suelen confundir.
- Preprocesado para RAG sobre documentos financieros: la corrección previa reduce el ruido en los chunks indexados, mejorando la recuperación semántica.
- Validación de calidad en flujos de digitalización: puede usarse para normalizar líneas antes de compararlas con originales o con reglas de negocio.
- Procesamiento de documentos bilingües vi/en: el prefijo de idioma permite enrutar líneas según el idioma detectado en el documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la selección de checkpoint se hizo por CER en validación (paso 800) y que los resultados comparativos están en `results/v3/finetune_byt5_result.json` del repositorio del proyecto, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB solo para pesos; en bf16/fp16 alrededor de 1,2 GB, más memoria de activaciones y KV cache.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 4090) usando bf16/fp16.
- GPU recomendadas para producción: A100, H100 o L4 para procesamiento por lotes de alto throughput; RTX 4090 para despliegue local.
- Opciones de despliegue: librería transformers (`T5ForConditionalGeneration`), servidores de inferencia compatibles con modelos T5 (TGI, vLLM si soporta la arquitectura), y conversión a GGUF para llama.cpp si se requiere ejecución en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fin-ocrfix-byt5-base-ocr | 582.832.896 | No disponible | Corrección OCR financiera vi/en | Apache 2.0 | Hugging Face |
| fin-ocrfix-byt5-base (modelo base) | No disponible | No disponible | Corrección OCR financiera vi/en | Apache 2.0 | Hugging Face |
| ByT5-base (Google) | ~582 M | No disponible | Texto a texto byte-level genérico | Apache 2.0 | Hugging Face |

El modelo base fin-ocrfix-byt5-base es el punto de partida del fine-tune; este modelo añade entrenamiento específico sobre errores OCR reales de informes financieros escaneados. ByT5-base es el modelo genérico original, sin especialización en corrección OCR ni en dominio financiero.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo no debe usarse solo para texto con cifras financieras sin una capa de verificación numérica posterior.
- El entrenamiento excluyó pares con dígitos discrepantes, por lo que el modelo puede no corregir errores que afecten a números.
- Solo cubre vietnamita e inglés; no hay soporte documentado para otros idiomas.
- Procesa una línea por inferencia, lo que limita el contexto disponible por llamada.
- No se han publicado benchmarks ni métricas de rendimiento en la información disponible, lo que dificulta evaluar su calidad frente a alternativas.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en producción por parte de la comunidad.
- Riesgo de alucinación inherente a modelos generativos: puede introducir cambios no deseados en el texto si no se valida la salida.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del proyecto fin-ocrfix del que forma parte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duc130406cp/fin-ocrfix-byt5-base-ocr
- Modelo base: https://huggingface.co/duc130406cp/fin-ocrfix-byt5-base
- Repositorio del proyecto: https://github.com/duc130406cp/fin-ocrfix
