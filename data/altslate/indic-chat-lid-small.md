# altslate/indic-chat-lid-small

## Resumen

Indic Chat LID (small) es un modelo de identificacion de idioma (LID, por sus siglas en ingles) de 140 millones de parametros desarrollado por el usuario altslate, orientado especificamente a mensajes cortos de chat en 12 idiomas del sur de Asia, tanto en escritura nativa como romanizada (transliterada al alfabeto latino tal como se teclea en el movil). Se construye sobre el modelo base jhu-clsp/mmBERT-small y se distribuye con licencia Apache 2.0.

El modelo aborda un problema practico que los clasificadores generalistas resuelven mal: identificar el idioma de textos code-mixing y romanizados como "kal mere interview tha" o "tuition-e jabe ki bhabcho?". Los modelos generalistas de LID apenas etiquetan texto indic romanizado; segun la model card, GlotLID obtiene un 42% de acierto en su conjunto de prueba de chat romanizado e IndicLID un 39%, frente al 76% de este modelo.

Su relevancia actual radica en que cubre 26 etiquetas (12 idiomas en escritura nativa, los mismos 12 con sufijo -Latn, ingles y other) y se exporta a ONNX y GGUF para despliegue ligero en navegador o en CPU, lo que facilita su integracion en pipelines de moderacion, enrutado de idioma o preprocesado multilingue sin infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), modelo base jhu-clsp/mmBERT-small |
| Parametros totales | 140.651.546 (140M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (las entradas se truncan a 64 tokens) |
| Tipos de cuantizacion | FP32, F16, int8 dinamico por canal (ONNX quantized), Q8_0 (GGUF) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, sd, si, en (12 idiomas del sur de Asia en escritura nativa y romanizada + ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 563 MB y int8 142 MB), GGUF (Q8_0 164 MB y F16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) de jhu-clsp/mmBERT-small, un encoder transformer de la familia ModernBERT de 140 millones de parametros, especializado en tareas de clasificacion de texto con ventana efectiva de 64 tokens. La cabecera de clasificacion emite 26 etiquetas: los codigos `hi bn ta te mr gu kn ml pa ur sd si` para escritura nativa, los mismos con sufijo `-Latn` para texto romanizado, mas `en` y `other`. Uso estandar mediante la libreria transformers con `pipeline("text-classification", ...)`.

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero si indica que los datos de entrenamiento incluyen romanizaciones humanas del split dev de Dakshina, tema distinto de los conjuntos de prueba B y C, generados por un modelo de lenguaje (Qwen3.8-27B) para evitar fuga de informacion. No se menciona RLHF ni DPO, algo esperable en un clasificador. La exportacion fp32 a ONNX coincide con PyTorch con una diferencia maxima de logits de 8e-5, y la version int8 dinamica mantiene la misma etiqueta top-1 en el 98,0% de 4.392 mensajes de prueba; la version GGUF Q8_0 coincide en el 99,8% de 11.984 mensajes de desarrollo.

## Capacidades

- Deteccion de idioma en 12 idiomas del sur de Asia en escritura nativa (hindi, bengali, tamil, telugu, marati, gujarati, kannada, malayu, punyabi, urdu, sindhi, cingales) con precision del 99,9% en chat nativo (test B).
- Deteccion de idioma en texto romanizado (transliterado al latin), incluido Hinglish y otros casos de code-mixing, con 76% de accuracy macro en chat romanizado.
- Distincion entre idioma nativo y variante romanizada mediante las etiquetas `-Latn`.
- Etiquetado de ingles (`en`) y de cualquier otro idioma como `other`.
- Clasificacion robusta en mensajes de soporte con identificadores y numeros de telefono (test C).
- Modelo disenado exclusivamente para clasificacion de idioma; no genera texto ni soporta tool calling, agentes, vision o audio.
- Compatible con transformers (Python), ONNX Runtime y transformers.js (JavaScript), y con llama.cpp/GGUF.
- Etiquetado complementario con altslate/indic-chat-xlit-small para convertir texto romanizado a escritura nativa una vez identificado el idioma.

## Casos de uso

- Enrutado de conversaciones en plataformas de mensajeria: identificar si un mensaje entrante esta en hindi romanizado, tamil nativo o ingles permite dirigirlo al modulo de traduccion, al agente adecuado o al flujo de moderacion correspondiente; los 64 tokens de contexto cubren mensajes de chat tipicos.
- Preprocesado de pipelines de NLP multilingues: antes de tokenizar con un modelo especifico de idioma, clasificar fragmentos cortos y romper documentos largos en frases clasificadas por mayoria, tal como recomienda la model card.
- Moderacion de contenido en redes sociales y foros indios: el 89,4% de acierto en Hinglish (test C) frente al 30,9% de GlotLID lo hace adecuado para detectar contenido en code-mixing hispano-indio que los filtros generalistas etiquetan como ingles.
- Atencion al cliente automatizada en India: procesar mensajes de soporte con numeros de pedido o telefono (test C) permite decidir el idioma de respuesta antes de invocar un LLM generativo multilingue.
- Conversion de texto romanizado a escritura nativa: combinado con indic-chat-xlit-small, primero se identifica el idioma (`-Latn`) y despues se translitera, util para normalizar bases de datos de chat antes de entrenar otros modelos.
- Deteccion de cambios de idioma en conversaciones multi-turno: al clasificar cada turno por separado, se puede reconstruir el perfil linguistico de un usuario o detectar code-switching entre hindi y ingles.
- Ejecucion en el navegador: la version ONNX int8 (142 MB) permite ofrecer clasificacion de idioma local en una aplicacion web con transformers.js sin enviar el texto a servidores, algo relevante en aplicaciones con datos personales.

## Benchmarks y rendimiento

Todos los valores son accuracy macro promediada por idioma; ningun conjunto de prueba se uso en entrenamiento ni para elegir hiperparametros.

Test B: mensajes de chat romanizados generados por Qwen3.8-27B (720 mensajes, 60 por idioma):

| Modelo | Romanizado | Nativo |
|---|---|---|
| GlotLID | 0,423 | 1,000 |
| IndicLID | 0,393 | 0,849 |
| Indic Chat LID small | 0,760 | 0,999 |

Por idioma en romanizado: bn 0,86; gu 0,76; hi 0,84; kn 0,80; ml 0,78; mr 0,82; pa 0,65; sd 0,80; si 0,85; ta 0,69; te 0,78; ur 0,49. Con hindi y urdu fusionados: 0,810.

Test A: split de prueba de Dakshina (romanizaciones humanas, 500 frases por idioma):

| Palabras | GlotLID | IndicLID | Indic Chat LID small |
|---|---|---|---|
| Primeras 3 | 0,623 | 0,473 | 0,855 |
| Primeras 5 | 0,768 | 0,540 | 0,928 |
| Primeras 8 | 0,841 | 0,604 | 0,966 |
| Completo | 0,880 | 0,676 | 0,976 |

Escritura nativa, primeras 5 palabras: GlotLID 0,984; IndicLID 0,878; este modelo 0,994.

Test C: mensajes de soporte con IDs y telefonos (800 mensajes, generados por Qwen3.8-27B para otro proyecto):

| Modelo | Hinglish (hi-Latn) | Ingles | Nativo (7 idiomas) |
|---|---|---|---|
| GlotLID | 0,309 | 0,994 | 0,987-1,000 |
| Indic Chat LID small | 0,894 | 0,994 | 0,987-1,000 |

No se comparo con Horizon-Labs/language-detection-small (140M, Apache 2.0) porque solo tiene etiquetas de escritura nativa y carece de etiquetas para indic romanizado.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 560 MB en FP32, unos 280 MB en FP16, unos 142 MB en ONNX int8 y unos 164 MB en GGUF Q8_0.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090 o inferiores) y tambien en CPU; para esta ventana de 64 tokens y este tamano de modelo la latencia de CPU es estrictamente dominante.
- Despliegue recomendado: transformers (Python, pipeline de text-classification), ONNX Runtime (fp32 o int8), transformers.js con `dtype: "q8"` para navegador o Node, y llama.cpp mediante el repositorio altslate/indic-chat-lid-small-GGUF (Q8_0 o F16) con cliente numpy incluido.
- Latencia y throughput concretos: no disponibles en la informacion proporcionada; el modelo se describe como apto para ejecutarse localmente en el navegador.
- Compatible con Text Embeddings Inference y endpoints compatibles segun los metadatos del Hub.

## Comparativa con modelos similares

| Modelo | Parametros | Cobertura | Romanizado indic | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic Chat LID small (altslate) | 140M (mmBERT-small) | 12 idiomas sur de Asia (nativo + romanizado) + en + other | Si, 76% macro en chat (test B) | Apache 2.0 | transformers, ONNX, GGUF, transformers.js |
| GlotLID | no disponible en la informacion | Muchos idiomas; sin etiquetas para indic romanizado | 42% en chat romanizado | no disponible | Hugging Face |
| IndicLID (AI4Bharat) | no disponible en la informacion | Amplio conjunto de idiomas indios (incluye maithili, nepalí y otros) | 39% en chat romanizado | no disponible | Hugging Face / GitHub |
| Horizon-Labs/language-detection-small | 140M | Etiquetas solo de escritura nativa | No aplica | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Confusion entre hindi y urdu romanizados: en el test B, urdu romanizado obtiene solo 0,49 de acierto (el ejemplo de la model card etiqueta "kal mere interview tha" como ur-Latn con 0,84 de confianza); con hindi y urdu fusionados el acierto sube a 0,810.
- Ingles: GlotLID iguala o supera a este modelo fuera de chat; el modelo etiqueta ocasionalmente como hi-Latn un mensaje ingles con unas pocas palabras de hindi.
- Cobertura limitada: los idiomas fuera de los 12 soportados se clasifican como `other`; en frases romanizadas en idiomas indios no cubiertos (Bhasha-Abhijnaanam) el modelo asigna una etiqueta incorrecta con una tasa que va del 10% en manipuri al 46% en maithili (la lista completa de la model card esta truncada).
- El Test A esta inflado porque los datos de entrenamiento incluyen romanizaciones humanas del split dev de Dakshina de los mismos anotadores que el test; la model card señala el Test B como medida mas justa.
- Entradas truncadas a 64 tokens: los documentos largos deben dividirse en frases y clasificarse por mayoria.
- La version ONNX int8 reduce ligeramente la precision frente a PyTorch (coincidencia top-1 del 98,0% en 4.392 mensajes); la version GGUF Q8_0 coincide en el 99,8% de 11.984 mensajes de desarrollo.
- Licencia Apache 2.0: uso comercial permitido con las condiciones de la licencia (atribucion y aviso de cambios), sin restricciones adicionales conocidas.
- Riesgo de alucinacion no aplicable en sentido estricto por ser clasificador, pero si riesgo de etiquetado erroneo en textos cortos, code-mixing intenso y variedades romanizadas no representadas (por ejemplo, punyabi romanizado obtiene 0,65 y tamil romanizado 0,69 en el test B).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-chat-lid-small
- Space de demostracion en navegador: https://huggingface.co/spaces/altslate/indic-chat-lid
- Modelo de transliteracion complementario: https://huggingface.co/altslate/indic-chat-xlit-small
- Pesos GGUF: https://huggingface.co/altslate/indic-chat-lid-small-GGUF
- Modelo base: jhu-clsp/mmBERT-small (Hugging Face)
- Conjunto de prueba IndicLID / Bhasha-Abhijnaanam: https://github.com/AI4Bharat/IndicLID
- Comparativa mencionada: https://huggingface.co/Horizon-Labs/language-detection-small
