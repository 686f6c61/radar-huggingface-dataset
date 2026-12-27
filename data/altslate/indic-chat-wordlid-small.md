# altslate/indic-chat-wordlid-small

## Resumen

Indic Chat Word-level Language ID (small) es un modelo de etiquetado a nivel de palabra (token classification) desarrollado por altslate bajo licencia Apache 2.0. Su tarea es asignar a cada palabra de un mensaje de chat su idioma correspondiente, trabajando tanto con escritura nativa como con texto romanizado y, sobre todo, con mensajes que mezclan idiomas (code-mixing y code-switching), incluyendo dos idiomas indios en una misma frase. Cubre 13 idiomas: hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayalam, punjabi, urdu, sindhi, sinhala e inglés, más la etiqueta `other` para números, puntuación y otros idiomas.

El modelo parte de jhu-clsp/mmBERT-small (arquitectura ModernBERT) y cuenta con 140.646.926 parámetros en total. Se distribuye en formato PyTorch (safetensors) y ONNX, e incluye una variante cuantizada en int8 dinámico de 142 MB, lo que permite ejecutarlo en el navegador con transformers.js a través del Space asociado. Todos los datos de entrenamiento y evaluación provienen del dataset COMI-LINGUA (LingoIITGN) y de Dakshina.

Es relevante porque el LID a nivel de palabra en texto conversacional code-mixed es un problema sin apenas modelos abiertos que cubran 12 idiomas indios y sus mezclas: según la model card, no existe otro modelo abierto que etiquete palabras en estos idiomas y en mezclas de dos lenguas indias, por lo que la evaluación en ese escenario no tiene línea base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.646.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (recomendado; la model card sugiere mensajes de hasta ~100 palabras y dividir textos más largos) |
| Tipos de cuantizacion | ONNX fp32 (563 MB) y ONNX int8 dinámico por canal (142 MB); pesos PyTorch/safetensors en fp32 |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, sd, si, en (+ etiqueta other) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX |
| Tarea | token-classification (language identification a nivel de palabra) |
| Tamano del repositorio | 2.6 GB |
| Libreria | transformers (tambien onnxruntime y transformers.js) |
| Dataset de entrenamiento | LingoIITGN/COMI-LINGUA y Dakshina (test held-out para evaluacion) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de la familia mmBERT-small de JHU CLSP, con 140,6 millones de parámetros, afinado para clasificación de tokens con una cabeza de clasificación sobre las etiquetas de idioma. La entrada se tokeniza a nivel de palabra (`is_split_into_words=True`) y se asigna a cada palabra la etiqueta de su primer sub-token, de modo que la salida es una etiqueta por palabra, no por sub-token.

El entrenamiento se realizó sobre el split de entrenamiento de COMI-LINGUA, tras eliminar unas 7.500 frases que aparecían tanto en train como en test (los splits del dataset original presentan solapamiento). La model card advierte de que la versión v1, entrenada sin esa limpieza de datos, solo alcanzaba 0,395 en la métrica de palabras latinas hi/en, porque COMI-LINGUA etiqueta como inglés palabras inglesas escritas junto a texto en devanagari, convención que los otros datos de entrenamiento no enseñaban. No se menciona el uso de RLHF ni DPO. La evaluación se realizó sobre dos conjuntos: el split LID de COMI-LINGUA (4.995 frases Hinglish, etiqueta oro por mayoría de 3 anotadores) y 3.000 mensajes mixtos construidos con datos held-out de Dakshina (test), inglés y otras lenguas.

## Capacidades

- Etiquetado de idioma a nivel de palabra para 13 idiomas indios e inglés, más la clase `other` para números, puntuación y otras lenguas.
- Funciona con escritura nativa (devanagari, bengalí, tamil, etc.) y con texto romanizado (p. ej. "kal mere interview tha").
- Detecta code-mixing y code-switching dentro de un mismo mensaje, incluida la mezcla de dos idiomas indios en una frase.
- Distingue palabras con préstamos ingleses integrados en texto indio (p. ej. *office*, *phone* se etiquetan como `en`, siguiendo la convención de los anotadores de COMI-LINGUA).
- Devuelve etiquetas a nivel de palabra y permite agregar por porcentaje de idioma por mensaje mediante el código de ejemplo de la model card.
- Inferencia en navegador mediante ONNX y transformers.js (Space altslate/indic-chat-lid con la opción "Per word").
- Variante ONNX int8 para entornos con recursos limitados y ONNX fp32 para máxima fidelidad.
- No dispone de capacidades de generación de texto, razonamiento, tool calling ni visión: es un clasificador de tokens.

## Casos de uso

- Moderación de chats multilingües en India: etiquetar cada palabra permite aplicar políticas por idioma (bloqueo de contenido solo en una lengua, detección de spam romanizado) en plataformas donde los usuarios mezclan hindi, telugu e inglés en una misma frase.
- Enrutado de conversaciones a agentes o modelos especializados: al calcular el porcentaje de idioma por mensaje (como en el helper `summary` de la model card) se puede derivar la conversación al bot o al modelo de mayor capacidad en ese idioma.
- Análisis de code-switching en investigación sociolingüística: obtener el mapa palabra-etiqueta permite cuantificar la alternancia de lenguas, las palabras de préstamo y los patrones de romanización en corpus de redes sociales.
- Preprocesamiento para pipelines de PLN en hindi/urdu: separar palabras latinas `hi` de `en` antes de aplicar un modelo de análisis de sentimiento o NER específico por idioma.
- Extracción de idioma para motores de búsqueda y recomendación: indexar mensajes de chat con el idioma dominante y las palabras clave por idioma, mejorando la relevancia en contenido Hinglish.
- Verificación de idioma en formularios y encuestas: detectar respuestas que mezclan dos lenguas indias o que están escritas en romanizado cuando se esperaba escritura nativa, para decidir si se pide reformulación.
- Análisis de atención al cliente multilingüe: con mensajes de hasta ~100 palabras y la variante ONNX int8 (142 MB), se puede ejecutar en el navegador o en una CPU para clasificar tickets en tiempo real.

## Benchmarks y rendimiento

Evaluación 1: split LID de COMI-LINGUA (hindi-inglés, 4.995 frases Hinglish, etiqueta oro = mayoría de 3 anotadores). Métrica fijada antes de ver resultados: precisión en palabras con oro `hi`/`en`.

| Modelo | Palabras hi/en en alfabeto latino (32.838) | Todas las palabras hi/en (97.900) |
|---|---|---|
| PhysicsWallahAI/muril-hinglish-lid (solo hindi-inglés) | 0,875 | 0,888 |
| altslate/indic-chat-wordlid-small | 0,905 | 0,905 |

Caveat declarado: este modelo se entrenó sobre el split de entrenamiento de COMI-LINGUA (tras eliminar ~7.500 frases solapadas con test), mientras que muril-hinglish-lid no; sin ese dato (su v1) el modelo solo alcanzaba 0,395.

Evaluación 2: 3.000 mensajes mixtos construidos con datos held-out de Dakshina (test), inglés y otras lenguas, con etiquetas exactas.

| Mensajes | Precisión por palabra | Conjunto de idiomas del mensaje exacto |
|---|---|---|
| Todos (3.000) | 0,944 | 0,861 |
| Con 2 o más idiomas (1.793) | 0,941–0,952 según tipo de mezcla | 0,837 |
| Dos idiomas indios | 0,941 | – |

Precisión por idioma: bn 0,95; en 0,94; gu 0,94; hi 0,89; kn 0,97; ml 0,95; mr 0,92; pa 0,95; sd 0,94; si 0,97; ta 0,98; te 0,94; ur 0,89; other 0,99. No existe línea base para esta evaluación, según la model card. La variante ONNX fp32 obtiene la misma etiqueta que PyTorch en todas las palabras comprobadas (10.737 palabras del test-mix y 19.700 de COMI); la variante int8 obtiene 0,944 frente a 0,947 de precisión por palabra en los primeros 1.000 mensajes del test-mix, pero pierde unos 4 puntos en el texto de noticias con mucho devanagari de COMI-LINGUA (0,871 frente a 0,908).

## Requisitos de hardware

- Con 140,6 millones de parámetros y la cabeza de clasificación, el modelo cabe en cualquier GPU consumer e incluso en CPU: no requiere GPU dedicada para inferencia en lotes pequeños.
- ONNX int8 dinámico: 142 MB, apto para navegador (transformers.js) y entornos embebidos con pocos GB de RAM.
- ONNX fp32: 563 MB, recomendado cuando el texto de entrada es predominantemente en devanagari (p. ej. noticias en hindi), por la pérdida de ~4 puntos del int8 en ese dominio.
- GPU recomendadas: no se indica un modelo concreto en la model card; dada la escala (encoder small), cualquier GPU con suficientes GB para el lote (RTX 4090, A100, H100) o CPU es viable. No se han publicado cifras de latencia ni throughput.
- Despliegue: transformers (PyTorch), onnxruntime y transformers.js (inferencia local en navegador con el Space asociado). La model card no menciona vLLM, llama.cpp, Ollama ni TGI; al ser un encoder de token classification, los dos primeros no aplican.

## Comparativa con modelos similares

| Modelo | Tarea | Idiomas | Parámetros | Licencia | Precisión Latin hi/en | Notas |
|---|---|---|---|---|---|---|
| altslate/indic-chat-wordlid-small | LID a nivel de palabra | 13 (12 indios + en) | 140,6 M | Apache 2.0 | 0,905 | Mezclas de dos idiomas indios; ONNX/transformers.js |
| PhysicsWallahAI/muril-hinglish-lid | LID (hindi-inglés) | hi, en | no disponible | no disponible | 0,875 | Solo hindi-inglés; sin datos de otros idiomas en la model card |
| altslate/indic-chat-lid-small | LID a nivel de mensaje | 13 | no disponible | Apache 2.0 | no disponible | Más rápido, pero una sola etiqueta por mensaje, inadecuado para code-mixing |

La model card indica que no existe otro modelo abierto que etiquete palabras en estos 12 idiomas indios ni en mezclas de dos lenguas indias, por lo que la evaluación en escenarios multiidioma carece de línea base pública.

## Limitaciones y advertencias

- El hindi romanizado se etiqueta a menudo como `ur` (urdu): en la práctica conviene contar `hi` y `ur` juntos cuando las palabras están en alfabeto latino, como hace el código de ejemplo. Por ello hindi y urdu son los idiomas con menor precisión (0,89).
- El modelo comete errores puntuales como etiquetar *cancel* como hindi en el ejemplo de la model card.
- Los préstamos ingleses (*office*, *phone*) se etiquetan como `en` siguiendo la convención de COMI-LINGUA; si tu aplicación espera la etiqueta india, habrá falsos positivos.
- La precisión en COMI-LINGUA depende de haber entrenado con el split de train del dataset; sin esos datos (versión v1) la precisión cae a 0,395 en palabras latinas hi/en.
- La variante int8 dinámico pierde unos 4 puntos en texto con mucho devanagari; para noticias en escritura nativa se recomienda fp32.
- El modelo divide palabras por espacios; no maneja bien tokenizaciones de idiomas sin espacios o mensajes con puntuación pegada.
- Ventana de entrada limitada a 512 tokens con recomendación de usar mensajes de ~100 palabras; los mensajes más largos deben dividirse.
- No es un modelo generativo: no razona, no hace tool calling y no produce texto; solo asigna etiquetas.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero no cubre los términos de uso de los datos originales (COMI-LINGUA y Dakshina), que conviene revisar.
- La model card no documenta sesgos demográficos, de género ni geográficos; el corpus de origen (redes sociales y noticias de India) puede sesgar el comportamiento en otros dominios.
- No hay resultados de benchmarks de modelos comparables en el escenario multidioma, por lo que la evaluación externa podría diferir de las cifras publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-chat-wordlid-small
- Space de demostración: https://huggingface.co/spaces/altslate/indic-chat-lid
- Variante a nivel de mensaje: https://huggingface.co/altslate/indic-chat-lid-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset COMI-LINGUA: https://huggingface.co/datasets/LingoIITGN/COMI-LINGUA
- Modelo comparado: https://huggingface.co/PhysicsWallahAI/muril-hinglish-lid
