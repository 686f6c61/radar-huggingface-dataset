# lenaplhugface/speecg-fullstop-q8

## Resumen

`lenaplhugface/speecg-fullstop-q8` es una copia cuantizada a 8 bits y exportada a ONNX del modelo `oliverguhr/fullstop-punctuation-multilang-large`, un XLM-RoBERTa large de Guhr et al. (2021) entrenado para predecir puntuación en transcripciones. El repositorio lo publica el usuario `lenaplhugface` para alimentar Spee-CG (speech coherence graph), una herramienta de navegador que analiza descripciones breves de imágenes para medir coherencia del habla frente a normas de referencia.

El modelo resuelve la tarea de restaurar los finales de oración en transcripciones literales de voz antes de su evaluación: asigna a cada palabra una etiqueta de token-classification (sin marca, punto, coma, interrogante, guion o dos puntos). Su relevancia actual es de despliegue: al ocupar 561 MB en QInt8 y funcionar con transformers.js 3.x, permite ejecutar un XLM-RoBERTa large en el navegador del cliente sin backend Python.

No se ha reentrenado ningún peso. Los únicos cambios respecto al modelo original son el formato (ONNX) y la precisión (cuantización dinámica a QInt8), con una reducción de tamaño de unos 2,2 GB a 561 MB. El repositorio ocupa 0,6 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa large (transformer encoder, token-classification) |
| Parametros totales | no disponible (el modelo base es XLM-RoBERTa large; el número exacto no se indica en la información disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible explícitamente; la herramienta Spee-CG procesa ventanas de 200 palabras con solapamiento de 40 palabras |
| Tipos de cuantizacion | ONNX Runtime dynamic quantization a QInt8 (8 bits con signo) |
| Idiomas soportados | `en` declarado en el repositorio; el modelo original cubre alemán, francés e italiano, pero esta copia solo se ha comprobado en inglés |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 561 MB) más `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json` y `config.json`; pesos originales en PyTorch no incluidos en el repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder XLM-RoBERTa large con cabeza de clasificación de tokens, heredada sin cambios de `oliverguhr/fullstop-punctuation-multilang-large`. La tarea es token-classification con seis etiquetas: `"0"` (sin marca), `.`, `,`, `?`, `-` y `:`. El modelo original fue publicado por Guhr et al. en SwissText 2021 ("FullStop: Multilingual Deep Models for Punctuation Prediction"), orientado a predicción de puntuación multilingüe en texto de reconocimiento automático del habla.

El proceso de adaptación documentado consta de tres pasos: exportación a ONNX desde el modelo PyTorch original; cuantización dinámica con ONNX Runtime a pesos QInt8, que reduce el tamaño de unos 2,2 GB a 561 MB; y ajuste de `tokenizer_class` a `XLMRobertaTokenizer` en `tokenizer_config.json` para que transformers.js cargue el tokenizador original sin modificaciones. No se documenta ningún reentrenamiento, ajuste fino posterior ni uso de RLHF o DPO sobre esta copia.

Un detalle técnico relevante es que el modelo no decide finales de oración a nivel de palabra completa: la herramienta Spee-CG toma la etiqueta del primer token de cada palabra y considera `.` y `?` como finales de oración, procesando ventanas de 200 palabras con solapamiento de 40 palabras. La concordancia con el modelo a precisión completa en 160 transcripciones en inglés de descripción de imágenes (pacientes con psicosis y hablantes sanos, cinco cohortes) presenta un ~11 % de finales de oración colocados de forma distinta; las métricas derivadas de Spee-CG mantienen una correlación de Spearman de 0,98 a 1,00 en las cuatro trazas a nivel de oración, con una diferencia mediana de 1,0 punto en el percentil compuesto (percentil 95 de 5,0; máximo 8,1).

## Capacidades

- Predicción de puntuación por token en transcripciones de voz: punto, coma, interrogante, guion, dos puntos o ausencia de marca.
- Segmentación de oraciones en texto sin puntuar, mediante la detección de `.` y `?`.
- Ejecución íntegra en navegador con transformers.js 3.x sin servidor Python, usando el backend ONNX Runtime.
- Tokenización multilingüe de XLM-RoBERTa heredada del modelo base (el tokenizador original se carga sin cambios).
- Procesamiento por ventanas de 200 palabras con solapamiento de 40 palabras para textos más largos que la ventana del modelo.
- Carga única en el navegador: los archivos se descargan una vez y se conservan en caché para visitas posteriores.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de pensamiento; su única capacidad es la clasificación de tokens.

## Casos de uso

- Preprocesado de transcripciones asr en el navegador: restaurar finales de oración en salidas de reconocimiento automático del habla antes de análisis posteriores, aprovechando la cuantización QInt8 y la carga única de los archivos en caché.
- Evaluación de coherencia del habla (Spee-CG): paso previo de puntuación sobre descripciones de imágenes en inglés, con las oraciones resultantes comparadas contra normas de referencia de hablantes sanos.
- Herramientas web de solo cliente para investigación clínica: no hay que enviar transcripciones a un servidor, ya que la inferencia ONNX ocurre en el navegador, lo que simplifica el tratamiento de datos sensibles.
- Normalización de subtítulos o guiones de entrevista: añadir comas y puntos intermedios a texto plano de sesiones transcritas para mejorar su legibilidad.
- Análisis lingüístico en pipelines de bajo coste: aplicar una cabecera de clasificación de tokens sobre XLM-RoBERTa large sin desplegar una GPU ni mantener un servicio Python.
- Prototipado rápido de funciones de puntuación: probar el modelo desde una página web con la API de transformers.js 3.x antes de decidir si se migra a una infraestructura de servidor.
- Procesamiento por lotes en ventanas: dividir documentos largos en ventanas de 200 palabras con solapamiento de 40 palabras y agregar las etiquetas de final de oración deduplicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única evaluación documentada es la concordancia frente al modelo a precisión completa:

| Prueba | Resultado |
|---|---|
| Concordancia de finales de oración con el modelo completo | ~11 % de finales colocados de forma distinta (160 transcripciones en inglés, cinco cohortes) |
| Correlación de Spearman en las cuatro trazas de oración de Spee-CG | 0,98 a 1,00 |
| Diferencia mediana en el percentil compuesto de Spee-CG | 1,0 punto (percentil 95: 5,0; máximo: 8,1) |

No se aportan datos comparativos frente a otros modelos de puntuación en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo cuantizado ocupa 561 MB, por lo que el consumo de memoria de los pesos es de unos 0,56 GB; el pico total (activaciones, tokenizador y buffers de ONNX Runtime en ventanas de 200 palabras) es considerablemente mayor, pero no se publica una cifra.
- GPU recomendadas: no se especifican; al ser una clasificación de tokens con encoder de ~560 MB, no requiere GPU de centro de datos. El caso de uso principal es ejecución en navegador sobre el cliente del usuario, con ONNX Runtime Web.
- Cabe en GPU de consumo (por ejemplo, cualquier tarjeta con al menos ~1 GB libre) y en inferencia únicamente sobre CPU de portátil; no se dan valores de latencia ni de rendimiento por segundo.
- Opciones de despliegue: transformers.js 3.x con backend ONNX Runtime (con `dtype: "q8"` y `remotePathTemplate` apuntando a la subcarpeta `fullstop-punctuation-multilang-large-q8/`), y, al ser ONNX, ONNX Runtime en Python o Node. No se documenta soporte ni guía para vLLM, llama.cpp, Ollama, TGI u otros servidores de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lenaplhugface/speecg-fullstop-q8` | no disponible (XLM-RoBERTa large base) | no disponible (ventanas de 200 palabras en la aplicación) | ONNX QInt8, 561 MB | MIT | Hugging Face; 0 descargas y 0 likes |
| `oliverguhr/fullstop-punctuation-multilang-large` (modelo base) | no disponible (XLM-RoBERTa large) | no disponible | PyTorch, ~2,2 GB | MIT | Hugging Face; referencia original de Guhr et al., 2021 |
| Otros modelos de puntuación (por ejemplo modelos de tipo fullstop en inglés o multilingüe de menor tamaño) | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia entre la copia QInt8 y el modelo base es únicamente de formato y precisión: la copia no se ha reentrenado, y la concordancia reportada es del ~11 % de finales de oración distintos frente al modelo a precisión completa. La información disponible no permite establecer una comparación cuantitativa con otras alternativas de puntuación.

## Limitaciones y advertencias

- Los pesos no se reentrenaron; la copia hereda los sesgos y errores del modelo original XLM-RoBERTa large.
- Comprobada solo en transcripciones de habla en inglés; el modelo original cubre alemán, francés e italiano, pero esta cuantización no se ha validado en esos idiomas.
- Riesgo de error de puntuación en habla espontánea: la puntuación de lenguaje hablado es incierta incluso para anotadores humanos; si las diferencias de segmentación de oraciones son críticas, debe usarse el modelo a precisión completa.
- El ~11 % de discrepancias en finales de oración frente al modelo completo implica degradación no nula en tareas que dependen de la segmentación; la concordancia reportada (0,98 a 1,00 en trazas) es specific a la configuración de Spee-CG.
- Restricciones de licencia: MIT, igual que el modelo original, sin restricciones documentadas de uso comercial; se recomienda citar el trabajo de Guhr et al. (2021) y el artículo de Spee-CG (en preparación).
- No es un dispositivo clínico: en Spee-CG es un paso de preprocesado cuyo resultado se contrasta con normas de referencia.
- Los archivos están en una subcarpeta (`fullstop-punctuation-multilang-large-q8/`) y requieren sobrescribir `remotePathTemplate` durante la carga con transformers.js; si no se hace, la descarga falla.
- El soporte es únicamente de clasificación de tokens: no debe usarse como modelo generativo ni como servicio de chat.
- No se publican benchmarks estándar ni datos de latencia, por lo que el rendimiento debe medirse en el entorno de destino antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lenaplhugface/speecg-fullstop-q8
- Modelo base: https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- CDN de la librería usada en el ejemplo: https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.7.1
- Referencia del modelo original: Guhr O, Schumann A-K, Bahrmann F, Böhme H-J. FullStop: Multilingual Deep Models for Punctuation Prediction. Proceedings of the Swiss Text Analytics Conference (SwissText) 2021.
- Artículo de Spee-CG: en preparación; referencia pendiente según la model card.
