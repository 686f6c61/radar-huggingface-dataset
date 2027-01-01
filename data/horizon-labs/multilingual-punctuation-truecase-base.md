# Horizon-Labs/multilingual-punctuation-truecase-base

## Resumen

El modelo `Horizon-Labs/multilingual-punctuation-truecase-base` es un modelo de token classification de 307,5 millones de parámetros desarrollado por Horizon-Labs, construido sobre el encoder multilingüe `jhu-clsp/mmBERT-base`. Su tarea es restaurar en una sola pasada tanto la puntuación como las mayúsculas de texto escrito en minúsculas y sin signos, el formato típico de salida de sistemas de reconocimiento automático del habla (ASR), subtítulos o mensajes de chat.

El modelo cubre 88 idiomas de entrenamiento y predice, para cada palabra, el signo que la sigue (`.` `,` `?` `:` `-` o ninguno) y su capitalización (`lower`, `Capitalized` o `UPPER`), mediante 18 etiquetas del tipo `<mark>|<case>`. Es un modelo estándar de token classification compatible con el pipeline de `transformers` y con `transformers.js`, e incluye ficheros ONNX cuantizados para inferencia en CPU y navegador.

Su relevancia actual radica en que resuelve un cuello de botella freqüente en pipelines de transcripción y normalización de texto multilingüe sin requerir segmentación por palabras en idiomas como chino, japonés, hindi o árabe. La versión base de 307M se complementa con una variante small de 140M para entornos con menos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT) |
| Parametros totales | 307.544.082 |
| Parametros activos | No aplica (no es Mixture of Experts) |
| Longitud de contexto | No disponible de forma explícita; encoder ModernBERT con soporte de texto largo procesado en chunks con solapamiento mediante el helper `truecase.py` |
| Tipos de cuantizacion | int8 embeddings (`onnx/model_quantized.onnx`, 641 MB) y fp32; artefactos ONNX para CPU y navegador (dtype `q8` en transformers.js) |
| Idiomas soportados | 88 idiomas de entrenamiento (multilingüe, incluye español, inglés, alemán, francés, árabe, chino, japonés, hindi, bengalí, etíope/amhárico, griego, entre otros) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente afinado desde `jhu-clsp/mmBERT-base`, con 307.544.082 parámetros. La tarea se formula como token classification con 18 etiquetas combinando marca de puntuación y capitalización (`0|lower`, `.|Cap`, `,|UPPER`, etc.). El etiquetado se aplica sobre cada palabra tomando como referencia el último token de la misma, y un helper (`truecase.py`) reconstruye el texto final con puntuación y mayúsculas.

El entrenamiento utiliza los datasets `HuggingFaceFW/fineweb` y `HuggingFaceFW/fineweb-2` como fuente de texto en los 88 idiomas. El modelo requiere que la entrada se pase primero a minúsculas, dado que fue entrenado sobre texto en minúsculas; la capitalización original de la entrada no se aprovecha. Entre las innovaciones destacan la predicción conjunta de puntuación y capitalización en una sola pasada, la generación de signos específicos por idioma sin segmentación previa (por ejemplo `，。？：` en chino y japonés, `।` en hindi y bengalí, `، ؟` en árabe, `;` para preguntas en griego, `። ፣` en amhárico) y la disponibilidad de una versión int8 cuantizada que reproduce la etiqueta de fp32 en el 99,92% de tokens sobre texto minúsculas de validación.

## Capacidades

- Restauración conjunta de puntuación y capitalización en texto previamente en minúsculas y sin signos.
- Predicción de cinco marcas de puntuación (`.` `,` `?` `:` `-`) por palabra, más la clase sin signo.
- Predicción de tres clases de capitalización: minúsculas, inicial mayúscula y todo en mayúsculas.
- Soporte de signos específicos por idioma y escritura: `，。？：` en chino y japonés sin segmentación de palabras, `।` en hindi y bengalí, `، ؟` en árabe, `;` en griego para preguntas y `። ፣` en amhárico.
- Procesamiento de textos largos en chunks con solapamiento mediante el helper `truecase.py`.
- Compatible con el pipeline `token-classification` de `transformers` y con `transformers.js` para ejecución en navegador.
- Disponibilidad de pesos en ONNX (fp32 e int8) para despliegue en CPU.
- Cobertura multilingüe de 88 idiomas de entrenamiento.
- No dispone de capacidades de generación de texto libre, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de etiquetado por token.

## Casos de uso

- Post-procesado de transcripciones ASR: el modelo recibe la salida en minúsculas y sin puntuar de un sistema de reconocimiento de voz y devuelve texto con puntuación y mayúsculas, mejorando la legibilidad de transcripciones en 88 idiomas.
- Generación y normalización de subtítulos: para vídeos y audios con transcripciones automáticas, se aplica el modelo por párrafos para restaurar la puntuación y las mayúsculas antes de la publicación, en idiomas como español, inglés, alemán o francés.
- Normalización de mensajes de chat para búsqueda o clasificación: mensajes escritos en minúsculas y sin signos se reconstruyen a formato estándar para alimentar pipelines de NLP posteriores (análisis de sentimiento, clasificación de intenciones, indexación).
- Limpieza y normalización de corpus en tareas de investigación: para datasets descargados con formato degradado (minúsculas, sin puntuación), el modelo restaura una forma normalizada multilingüe, útil en pipelines de preprocesado.
- Procesado de texto en idiomas sin segmentación de palabras: el modelo escribe los signos `，。？：` en chino y japonés sin necesidad de un segmentador, lo que simplifica la preparación de datos en esos idiomas.
- Despliegue en aplicaciones web y de escritorio: gracias a los ficheros ONNX int8 (641 MB) y a `transformers.js`, puede ejecutarse en navegador o en CPU sin GPU, integrándose en editores de texto, correctores o herramientas de accesibilidad.
- Transcripción de reuniones y actas: para grabaciones largas, el helper `truecase.py` divide el texto en chunks con solapamiento para devolver un acta legible con puntos, comas, interrogaciones y nombres propios capitalizados.

## Benchmarks y rendimiento

El autor reporta métricas promediadas sobre idiomas con la misma entrada para todos los sistemas: un párrafo en minúsculas con los signos `. , ? : ; ! -` eliminados. Los conjuntos de evaluación son Europarl (12 idiomas), TED talks vía TED2020/OPUS (25 idiomas) y FLORES-200 devtest (88 idiomas de entrenamiento y 199 idiomas totales, de los cuales 111 nunca vieron entrenamiento).

Casing F1:

| Modelo | Europarl (12 idiomas) | TED talks (25 idiomas) | FLORES (88 idiomas) | FLORES (199 idiomas) |
|---|---|---|---|---|
| Este modelo (307M) | 0,897 | 0,816 | 0,886 | 0,796 |
| multilingual-punctuation-truecase-small (140M) | 0,887 | 0,805 | 0,883 | No disponible en la información |

Las métricas reportadas son Casing F1 (sobre palabras que deberían ir con mayúscula o en mayúsculas completas), Casing accuracy (sobre todas las palabras) y Punctuation F1 micro promediada sobre las cinco marcas y posiciones exactas. La información disponible no incluye cifras desglosadas de Casing accuracy ni Punctuation F1 para el modelo base, por lo que no se reproducen.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,3 GB en fp32 para los 307M parámetros (más overhead de activaciones y tokenización); alrededor de 641 MB en la versión ONNX int8.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM, por ejemplo RTX 3060, RTX 4070, RTX 4090, A100 o H100; el modelo es lo bastante pequeño para que el límite sea el throughput y no la memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con 2 GB o más, e incluso en CPU razonablemente mediante ONNX.
- Opciones de despliegue: pipeline `token-classification` de `transformers` (PyTorch), `transformers.js` con dtype `q8` para navegador, y ejecución con los ficheros ONNX incluidos (fp32 e int8) para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La versión int8 reproduce la etiqueta de fp32 en el 99,92% de tokens sobre texto de validación, lo que permite su uso en escenarios sensibles a latencia sin pérdida apreciable de exactitud de etiquetas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| multilingual-punctuation-truecase-base (este) | 307,5M | No disponible explícitamente | Apache-2.0 | Puntuación + truecasing, 88 idiomas | Hugging Face + ONNX + transformers.js |
| multilingual-punctuation-truecase-small | 140M | No disponible | Apache-2.0 (asumida por la familia) | Puntuación + truecasing, misma tarea | Hugging Face |
| punctuation-restoration-base | No disponible | No disponible | No disponible en la información | Solo restauración de puntuación (sin truecasing) | Hugging Face |
| jhu-clsp/mmBERT-base | No disponible | No disponible | Apache-2.0 | Modelo base multilingüe, no especializado en tarea | Hugging Face |

El modelo small de 140M es la alternativa directa de menor coste, con Casing F1 ligeramente inferior (0,887 frente a 0,897 en Europarl y 0,805 frente a 0,816 en TED). `punctuation-restoration-base` cubre el caso de texto ya capitalizado que solo necesita puntuación, y `mmBERT-base` no es un competidor directo sino el backbone sin afinado para esta tarea. No se han encontrado en la información otros modelos de la misma tarea y tamaño para ampliar la comparativa.

## Limitaciones y advertencias

- La entrada debe pasarse en minúsculas: el modelo no utiliza la capitalización original del texto y, si se le proporciona texto ya capitalizado, puede verse perjudicado. Para texto capitalizado que solo requiere puntuación existe `punctuation-restoration-base`.
- Solo cubre cinco marcas de puntuación (`. , ? : -`); no predice exclamación `!`, punto y coma, comillas ni paréntesis, que fueron eliminados de la entrada en la evaluación.
- Los signos específicos por idioma (`，。？：`, `।`, `، ؟`, `;` para griego, `። ፣`) dependen de la escritura y del idioma; no se garantiza su corrección fuera de los idiomas entrenados.
- Riesgo de alucinación de puntuación y mayúsculas: al ser un modelo de clasificación por token, puede insertar o eliminar signos y capitalizar incorrectamente nombres propios o extranjerismos, especialmente en idiomas con pocos datos o dominios muy específicos.
- Sesgos potenciales derivados de los datasets `fineweb` y `fineweb-2`, que están sesgados hacia contenido web y hacia determinados idiomas con mayor presencia en la web.
- En idiomas sin distinción de mayúsculas (chino, japonés, árabe u otras escrituras sin caja), las métricas de Casing F1 solo se calculan sobre palabras en alfabeto latino presentes, lo que puede dar una imagen incompleta del rendimiento real.
- Los resultados en los 111 idiomas de FLORES que no vieron entrenamiento (Casing F1 0,796) son inferiores a los de los 88 idiomas entrenados (0,886), por lo que no se recomienda su uso fuera del conjunto entrenado sin validación previa.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los términos de los datasets de origen y los del modelo base `jhu-clsp/mmBERT-base`.
- Para producción se recomienda validar la versión int8 frente a fp32 en el dominio concreto, si bien el autor reporta una reproducción de etiqueta del 99,92% de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-base
- Demo en navegador (Spaces): https://huggingface.co/spaces/Horizon-Labs/multilingual-punctuation-truecase
- Versión small: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-small
- Modelo de solo puntuación (sin truecasing): https://huggingface.co/Horizon-Labs/punctuation-restoration-base
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de entrenamiento fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset de entrenamiento fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Librería transformers.js: https://www.npmjs.com/package/@huggingface/transformers
