# altslate/indic-chat-lid-small

## Resumen

Indic Chat LID (small) es un modelo de identificación de idioma (LID) desarrollado por altslate, un autor independiente, especializado en mensajes cortos de chat escritos en 12 idiomas del sur de Asia. El modelo resuelve un problema concreto y poco atendido: la identificación de idioma en texto romanizado, es decir, idiomas índicos escritos con el alfabeto latino tal y como se teclea en el móvil (por ejemplo, "kal mere interview tha"). Los modelos LID generalistas como fastText LID-218 o GlotLID rinden bien en escritura nativa, pero fallan de forma notable en este registro romanizado.

El modelo parte de jhu-clsp/mmBERT-small y cuenta con 140.651.546 parámetros totales, lo que lo sitúa en la gama pequeña y lo hace apto para inferencia en CPU y en el navegador. Distingue 26 etiquetas: 12 códigos de idioma en escritura nativa, los mismos 12 con sufijo -Latn para texto romanizado, más `en` y `other`. Su ventana de entrada efectiva es de 64 tokens, pensada para mensajes y pasajes cortos.

Su relevancia actual radica en que cubre un hueco práctico en pipelines de moderación, enrutado y análisis de conversaciones multilingües en India, donde la mezcla de escrituras y el code-mixing son la norma. El modelo se distribuye con pesos safetensors y exportaciones ONNX (fp32 e int8) y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parámetros totales | 140.651.546 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (truncado de entrada) |
| Tipos de cuantización | ONNX fp32 (563 MB) y ONNX int8 dinámico por canal (142 MB); safetensors en precisión original |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, sd, si, en (en escritura nativa y romanizada para los 12 índicos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT en su variante small, derivado de jhu-clsp/mmBERT-small, adaptado a clasificación de texto con 26 etiquetas. La tarea es de clasificación de secuencia sobre mensajes truncados a 64 tokens, lo que condiciona todo el diseño: está pensado para entradas cortas y no para documentos largos.

En cuanto a los datos, el autor documenta que los conjuntos de evaluación no se usaron para entrenamiento ni para elegir hiperparámetros. El conjunto de entrenamiento incluye las romanizaciones humanas del split *dev* de Dakshina, lo que introduce una fuga de información respecto al split *test* de Dakshina (el autor lo reconoce explícitamente). Los temas del entrenamiento son disjuntos de los del test sintético generado con Qwen3.8-27B. No se detalla en la información disponible el número total de tokens de entrenamiento ni si hubo una fase de ajuste fino supervisado más allá de la clasificación.

La innovación principal no es arquitectónica sino de cobertura: el modelo aprende etiquetas separadas para escritura nativa y romanizada, algo que los LID generalistas no ofrecen. El autor complementa el modelo con una herramienta de transliteración (altslate/indic-chat-xlit-small) para convertir el texto romanizado a escritura nativa una vez identificado el idioma.

## Capacidades

- Identificación de idioma en 12 idiomas índicos (hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, malabar, panyabí, urdú, sindhi, cingalés) más inglés.
- Distinción entre escritura nativa y romanizada mediante etiquetas separadas (-Latn).
- Manejo de code-mixing y hinglish en mensajes cortos de chat.
- Clasificación de una sola etiqueta por mensaje con puntuación de confianza.
- Inferencia en navegador mediante transformers.js y ONNX (int8), sin enviar texto a servidores.
- Integración con la librería transformers mediante pipeline de text-classification.
- Compatible con Text Embeddings Inference y endpoints.
- No soporta generación de texto, tool calling, agentes ni visión: es un clasificador.

## Casos de uso

- Enrutado de conversaciones en atención al cliente: clasificar cada mensaje entrante como hindi romanizado, tamil nativo o inglés permite dirigirlo al agente o al modelo de respuesta adecuado. La ventana de 64 tokens es suficiente para mensajes de chat.
- Moderación de contenido multilingüe: identificar el idioma de un mensaje antes de aplicar reglas o modelos de toxicidad específicos por lengua, evitando falsos positivos por script.
- Análisis de conversaciones de soporte con PII: el modelo fue evaluado en mensajes de soporte con identificadores y números de teléfono, y distingue hinglish de inglés con alta precisión, lo que ayuda a separar flujos antes de la detección de datos personales.
- Preprocesado para transliteración: combinado con altslate/indic-chat-xlit-small, permite identificar el idioma romanizado y convertirlo a escritura nativa para alimentar modelos que solo aceptan script nativo.
- Analítica de producto en apps de mensajería: agregar estadísticas de uso por idioma y por escritura (nativa frente a romanizada) en mercados del sur de Asia, clasificando muestras de mensajes y tomando la mayoría.
- Filtrado previo en pipelines de datos: descartar o etiquetar mensajes en idiomas no cubiertos (etiqueta `other`) antes de entrenar o evaluar otros modelos.
- Inferencia en el dispositivo: al disponer de ONNX int8 de 142 MB, puede ejecutarse en el navegador o en dispositivos modestos para aplicaciones de privacidad sensible.

## Benchmarks y rendimiento

Todos los resultados son accuracy macro promediada por idioma, según la model card. Ningún conjunto de test se usó para entrenamiento ni para elegir hiperparámetros, salvo la salvedad de Dakshina indicada más abajo.

Test B: mensajes de chat romanizados (720, 60 por idioma), escritos por Qwen3.8-27B.

| Modelo | Romanizado | Nativo |
|---|---|---|
| GlotLID | 0,423 | 1,000 |
| IndicLID | 0,393 | 0,849 |
| Indic Chat LID small | 0,760 | 0,999 |

Test A: split de test de Dakshina (romanizaciones humanas, 500 frases por idioma).

| Palabras | GlotLID | IndicLID | Indic Chat LID small |
|---|---|---|---|
| Primeras 3 | 0,623 | 0,473 | 0,855 |
| Primeras 5 | 0,768 | 0,540 | 0,928 |
| Primeras 8 | 0,841 | 0,604 | 0,966 |
| Completo | 0,880 | 0,676 | 0,976 |

Test C: mensajes estilo soporte con identificadores y teléfonos (800).

| Modelo | Hinglish (hi-Latn) | Inglés | Nativo (7 idiomas) |
|---|---|---|---|
| GlotLID | 0,309 | 0,994 | 0,987–1,000 |
| Indic Chat LID small | 0,894 | 0,994 | 0,987–1,000 |

Rendimiento por idioma en romanizado (test B): bn 0,86; gu 0,76; hi 0,84; kn 0,80; ml 0,78; mr 0,82; pa 0,65; sd 0,80; si 0,85; ta 0,69; te 0,78; ur 0,49. Con hindi y urdú fusionados: 0,810. La exportación int8 coincide con PyTorch en la etiqueta superior en el 98,0% de 4.392 mensajes de test.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los pesos (140 M de parámetros); el ONNX fp32 ocupa 563 MB y el int8 142 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o A100 no aportan ventaja significativa por el tamaño del modelo, que está limitado por latencia más que por cómputo.
- Cabe en GPU consumer y en CPU: el modelo es apto para ejecución en CPU y en navegador con transformers.js.
- Opciones de despliegue: transformers (pipeline), onnxruntime, transformers.js, Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput: no se publican cifras concretas en la información disponible; por el tamaño, se espera un throughput alto en lote y latencia de milisegundos en CPU para mensajes cortos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Romanizado índico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic Chat LID small | 140 M | 12 índicos + inglés | Sí, etiquetas -Latn | Apache 2.0 | Hugging Face, ONNX |
| GlotLID | no disponible | Muy amplio | No específico (0,423 en test B) | no disponible | Hugging Face |
| IndicLID (AI4Bharat) | no disponible | Amplio, índico | Parcial (0,393 en test B) | no disponible | Hugging Face, GitHub |
| fastText LID-218 | no disponible | 218 | Sin etiquetas romanizadas | no disponible | fastText |

GlotLID y IndicLID cubren muchos más idiomas y son mejores en inglés fuera de chat, pero quedan muy por detrás en romanizado índico. Indic Chat LID small es más limitado en cobertura pero superior en el registro romanizado de chat.

## Limitaciones y advertencias

- Una sola etiqueta por mensaje: el texto code-mixed entre dos idiomas índicos recibe una única etiqueta, a menudo con alta confianza (el ejemplo de telugu más hindi se clasifica como hi-Latn al 99%).
- Confusión hindi/urdú: el urdú romanizado obtiene solo 0,49 de accuracy; el hindi corto romanizado a menudo se acerca al urdú.
- Inglés: GlotLID es igual de bueno en inglés de chat y mejor fuera de chat; este modelo a veces etiqueta como hi-Latn un mensaje inglés con algunas palabras en hindi.
- Idiomas no cubiertos: solo existe la etiqueta `other` para el resto. En frases romanizadas de 9 idiomas índicos no cubiertos, asigna una de sus 12 etiquetas a un porcentaje variable (Manipuri 10%, Bodo 14%, Sánscrito 28%, Odia 35%, Nepalí 39%, Cachemir 40%, Maithili 46%, Asamés 51%, Konkani 57%); los peores casos son vecinos cercanos (asamés a bn-Latn, konkani a mr-Latn).
- Fuga de datos en la evaluación: el entrenamiento incluye romanizaciones humanas del split dev de Dakshina, de los mismos anotadores que el test, por lo que los resultados de Test A están inflados; el Test B es la medida más justa.
- Contexto limitado a 64 tokens: para documentos largos hay que clasificar por frases y tomar la mayoría.
- Exportación int8: ligeramente inferior a PyTorch (98,0% de coincidencia en la etiqueta superior).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos del chat corto.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea con alta confianza en entradas ambiguas o fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-chat-lid-small
- Demo en el navegador: https://huggingface.co/spaces/altslate/indic-chat-lid
- Modelo de transliteración complementario: https://huggingface.co/altslate/indic-chat-xlit-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Test set Bhasha-Abhijnaanam / IndicLID: https://github.com/AI4Bharat/IndicLID
