# duc130406cp/fin-ocrfix-byt5-base

## Resumen

fin-ocrfix-byt5-base es un modelo de corrección posterior de errores OCR especializado en informes financieros en vietnamita e inglés, desarrollado por el usuario duc130406cp y publicado bajo licencia Apache 2.0. Se trata de un fine-tuning de google/byt5-base, un modelo encoder-decoder basado en T5 que opera directamente sobre bytes UTF-8 en lugar de tokens de subpalabras, lo que le permite reconstruir caracteres diacríticos del vietnamita y símbolos numéricos con precisión a nivel de byte. El modelo cuenta con 582.832.896 parámetros y un tamaño de repositorio de 1,2 GB en formato safetensors.

El problema que resuelve es la corrección de texto extraído mediante Tesseract 5.3.4 de informes financieros, donde los errores típicos incluyen diacríticos perdidos, confusión entre dígitos y letras, y separadores numéricos corruptos. El modelo se entrenó con aproximadamente 207.000 pares de líneas OCR y líneas originales extraídas de informes públicos de 28 empresas, con un presupuesto de 240.000 ejemplos, learning rate de 4e-4, precisión bf16 y semilla 3, seleccionando el checkpoint según la tasa de error de caracteres (CER) en validación.

Es relevante porque aborda un cuello de botella concreto en pipelines de extracción documental financiera: la corrección automática de líneas OCR antes de alimentar sistemas de análisis o extracción estructurada. El modelo forma parte de la aplicación fin-ocrfix y se presenta como su modelo por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo T5 (ByT5), basada en google/byt5-base |
| Parametros totales | 582.832.896 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | Vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ByT5-base de Google: un transformer encoder-decoder que tokeniza el texto a nivel de bytes UTF-8, sin vocabulario de subpalabras. Esta elección es especialmente adecuada para vietnamita, idioma con abundantes diacríticos que los tokenizadores BPE suelen fragmentar o corromper, y para la corrección de errores OCR donde cada byte cuenta. El modelo base google/byt5-base tiene 582 millones de parámetros, cifra que coincide con los parámetros reportados en el Hub.

El entrenamiento consistió en un fine-tuning supervisado sobre aproximadamente 207.000 pares (línea OCR de Tesseract 5.3.4, línea original) extraídos de informes financieros públicos de 28 empresas, con filtrado de duplicados respecto a los conjuntos de evaluación. Se utilizó un presupuesto de 240.000 ejemplos, learning rate de 4e-4, precisión bf16 y semilla 3. La selección del checkpoint se realizó según CER sobre el conjunto de validación. Las entradas se prefijan con `ocr vi: ` o `ocr en: ` y se procesan una línea por vez. No se menciona uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Corrección de errores OCR línea a línea en informes financieros, en vietnamita e inglés.
- Reconstrucción de diacríticos vietnamitas y caracteres especiales gracias a la tokenización a nivel de byte.
- Corrección de confusiones típicas de Tesseract (dígitos por letras, separadores numéricos, signos de puntuación).
- Procesamiento condicionado por idioma mediante prefijos `ocr vi: ` y `ocr en: `.
- Generación de texto tipo seq2seq (pipeline text2text-generation / text-generation en el Hub).
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Normalización de líneas OCR en pipelines de extracción de estados financieros: el modelo recibe cada línea extraída por Tesseract y devuelve una versión corregida antes de pasarla a un extractor de tablas o a un sistema de contabilidad, reduciendo errores en cifras y etiquetas contables.
- Limpieza previa a la indexación documental: en un repositorio de informes anuales escaneados, se aplica el modelo línea a línea para mejorar la calidad del texto antes de indexarlo en un motor de búsqueda o en un sistema RAG, lo que mejora la recuperación de fragmentos con términos financieros en vietnamita.
- Corrección de encabezados y etiquetas de partidas contables: las etiquetas como "Tổng tài sản ngắn hạn" suelen perder diacríticos en OCR; el modelo restituye la forma correcta y facilita el mapeo a un catálogo de cuentas.
- Preprocesado en herramientas de auditoría y cumplimiento: al procesar lotes de informes de 28 o más empresas, el modelo unifica la representación de partidas y reduce el trabajo manual de revisión, siempre con la capa de protección de cifras del proyecto fin-ocrfix.
- Mejora de la calidad en OCR de documentos bilingües vietnamita-inglés: el prefijo de idioma permite alternar entre ambos en un mismo pipeline según el segmento del informe.
- Generación de conjuntos de datos limpios para entrenar otros modelos: se puede usar el modelo para corregir corpus OCR históricos y producir texto de referencia para tareas de extracción de información financiera.
- Integración en la aplicación fin-ocrfix: el modelo es el componente por defecto del proyecto, por lo que su uso principal es servir de motor de corrección dentro de ese flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de evaluación oficiales (CER sobre validación) se encuentran en el repositorio del proyecto fin-ocrfix, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB solo para pesos (582 M de parámetros); en bf16/fp16, alrededor de 1,2 GB, más memoria para activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16/fp16; A100, H100, RTX 4090, RTX 3090, RTX 4080 o RTX 3060 de 12 GB son suficientes con margen amplio.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo GTX 1650 4 GB, RTX 3050 8 GB, RTX 4060 8 GB) usando bf16 o cuantización de 8 bits.
- Opciones de despliegue: transformers (AutoTokenizer + T5ForConditionalGeneration, como en el ejemplo de la model card), vLLM, TGI, llama.cpp (si se convierte a GGUF) y Ollama (si se empaqueta). No se documentan despliegues específicos en la información disponible.
- Latencia y throughput estimados: no disponibles. Al procesar una línea por llamada, el throughput depende del tamaño de lote y de la longitud de las líneas; no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fin-ocrfix-byt5-base | 582.832.896 | No disponible | Corrección OCR financiera vi/en | Apache 2.0 | Hugging Face (duc130406cp) |
| google/byt5-base | 582.832.896 | No disponible | Modelo base multilingüe a nivel de byte | Apache 2.0 | Hugging Face (Google) |
| google/mt5-base | ~580 M | No disponible | Modelo base multilingüe (subpalabras) | Apache 2.0 | Hugging Face (Google) |

La comparativa se limita al modelo base del que deriva y a un modelo multilingüe de tamaño similar; no se dispone de datos de rendimiento comparativo publicados para fin-ocrfix-byt5-base frente a alternativas específicas de corrección OCR.

## Limitaciones y advertencias

- El modelo solo ha aprendido los errores de Tesseract 5.3.4 sobre impresiones de informes financieros; con otros motores OCR o con texto fuera de dominio la calidad puede degradarse.
- Riesgo de alucinación en cifras: la model card advierte explícitamente de que el modelo no debe usarse solo para texto con datos financieros sin una capa de protección y verificación de números; en la aplicación fin-ocrfix la salida pasa siempre por esa capa.
- Cobertura lingüística limitada a vietnamita e inglés; no se garantiza comportamiento en otros idiomas.
- Procesa una línea por vez, por lo que no aprovecha contexto entre líneas ni estructura de tabla; la corrección es local.
- No se han publicado métricas de evaluación en la información disponible, lo que dificulta estimar su rendimiento real frente a alternativas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base google/byt5-base también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene revisar los términos del proyecto fin-ocrfix si se integra su aplicación.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/duc130406cp/fin-ocrfix-byt5-base
- Repositorio del proyecto fin-ocrfix: https://github.com/duc130406cp/fin-ocrfix
- Modelo base google/byt5-base: https://huggingface.co/google/byt5-base
