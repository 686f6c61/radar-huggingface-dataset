# altslate/indic-chat-wordlid-small

## Resumen

Indic Chat Word-level Language ID (small) es un modelo de identificacion de idioma a nivel de palabra, desarrollado por el usuario altslate, especializado en mensajes de chat que mezclan idiomas indios con ingles (code-mixing y code-switching). A diferencia de los clasificadores de idioma tradicionales, que asignan una sola etiqueta por mensaje, este modelo etiqueta cada palabra individualmente, lo que resulta imprescindible en conversaciones reales donde una misma frase alterna entre hindi, telugu, ingles y otras lenguas.

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT con 140.646.926 parametros totales, afinado para token-classification. Cubre trece idiomas (hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayalam, punyabi, urdu, sindhi, cingales, ingles) mas una clase `other` para numeros, puntuacion y lenguas no cubiertas, y funciona tanto en escritura nativa como en texto romanizado.

Su relevancia actual radica en que no existen practicamente modelos abiertos que resuelvan la identificacion de idioma por palabra en este conjunto de doce lenguas indias ni, sobre todo, en mensajes que mezclan dos lenguas indias entre si. Con una licencia Apache 2.0 y un tamano contenido (142 MB en int8), es desplegable en navegador mediante transformers.js y ONNX, lo que lo hace util para preprocesado de pipelines multilingues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), afinado para token-classification |
| Parametros totales | 140.646.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length en el ejemplo de uso) |
| Tipos de cuantizacion | fp32 (ONNX, 563 MB) e int8 dinamico por canal (ONNX, 142 MB) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, sd, si, en, mas clase `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |
| Modelo base | jhu-clsp/mmBERT-small |
| Dataset de entrenamiento | LingoIITGN/COMI-LINGUA (split de train), Dakshina (split de test), datos propios de ingles y otras lenguas |
| Tamano del repositorio | 2,6 GB |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo parte de mmBERT-small, un encoder de la familia ModernBERT orientado a multilingueidad, y se afina como clasificador de tokens con una cabeza de token-classification. La tarea es asignar a cada palabra una de las catorce etiquetas (doce lenguas indias, ingles y `other`). El texto se divide por espacios y se pasa al tokenizador con `is_split_into_words=True`, tomando la etiqueta del primer sub-token de cada palabra.

El entrenamiento combina el split de train de COMI-LINGUA (Hinglish de noticias y redes sociales), el split de test de Dakshina (frases nativas y romanizaciones humanas) y datos propios de ingles y otras lenguas. Los autores eliminaron del train aproximadamente 7.500 frases que tambien aparecian en el test de COMI-LINGUA, ya que los splits del dataset se solapan. Esta limpieza es clave: sin esos datos (la version v1 del modelo), la precision sobre palabras latinas hi/en caia a 0,395, porque COMI-LINGUA etiqueta como ingles las palabras inglesas escritas junto a devanagari, algo que los otros datos no ensenaban.

No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un encoder discriminativo, no de un modelo generativo. La innovacion principal es el propio esquema de etiquetado por palabra con soporte explicito de romanizacion y de mezclas de dos lenguas indias, ademas de la exportacion ONNX con cuantizacion int8 que mantiene casi toda la precision en texto romanizado y mixto.

## Capacidades

- Identificacion de idioma a nivel de palabra en mensajes de chat, con una etiqueta por palabra.
- Soporte de escritura nativa (devanagari, bengali, tamil, telugu, etc.) y de texto romanizado (por ejemplo, "kal mere interview tha").
- Manejo de code-mixing y code-switching: mensajes que alternan lenguas indias con ingles.
- Manejo de mensajes que mezclan dos lenguas indias en una misma frase (por ejemplo, telugu e hindi).
- Clase `other` para numeros, puntuacion y lenguas fuera del conjunto cubierto.
- Etiquetado de prestamos del ingles (office, phone, meeting) como `en`, siguiendo el criterio de los anotadores humanos de COMI-LINGUA.
- Exportacion ONNX para onnxruntime y transformers.js, con inferencia local en navegador.
- No es un modelo generativo: no produce texto, no hace razonamiento, no soporta tool calling ni agentes.

## Casos de uso

- Preprocesado de pipelines de atencion al cliente multilingue en India: el modelo etiqueta cada palabra de un mensaje entrante para decidir a que cola o a que modelo de traduccion enviarlo, distinguiendo hindi romanizado de ingles dentro de la misma frase.
- Moderacion de contenido en chats: identificar la lengua de cada segmento permite aplicar filtros lexicos y reglas por idioma sin depender de un unico idioma dominante por mensaje.
- Enrutamiento en asistentes conversacionales: si un usuario escribe "ente phone charge theernnu, call cheyyam later", el modelo separa malayalam de ingles y permite responder en la lengua mayoritaria o cambiar de modelo generativo por segmento.
- Analitica de idiomas en redes sociales: medir la proporcion real de cada lengua en un corpus de comentarios Hinglish, algo que un clasificador por mensaje no puede hacer por construccion.
- Normalizacion y transliteracion previa: usar las etiquetas por palabra para decidir que segmentos romanizados deben transliterarse a escritura nativa antes de pasarlos a un traductor o a un modelo de resumen.
- Deteccion de idioma en buscadores y sistemas de recuperacion: indexar documentos por segmentos linguisticos y aplicar tokenizacion o stemming especifico de cada lengua.
- Despliegue en navegador o en el borde: con la version ONNX int8 (142 MB), se puede ejecutar la identificacion localmente en una aplicacion web sin enviar el texto del usuario a un servidor.

## Benchmarks y rendimiento

Los resultados publicados en la model card se obtuvieron sobre dos conjuntos de test no usados en entrenamiento ni en la eleccion de hiperparametros.

Prueba 1: split de test de LID de COMI-LINGUA (4.995 frases Hinglish, etiqueta oro = mayoria de 3 anotadores). Se mide exactitud sobre palabras en escritura latina cuya etiqueta oro es `hi` o `en` (32.838 palabras) y sobre todas las palabras `hi`/`en` (97.900).

| Modelo | Palabras latinas hi/en | Todas las palabras hi/en |
|---|---|---|
| PhysicsWallahAI/muril-hinglish-lid (solo hindi-ingles) | 0,875 | 0,888 |
| altslate/indic-chat-wordlid-small | 0,905 | 0,905 |

Prueba 2: 3.000 mensajes mixtos construidos solo con datos reservados (test de Dakshina, ingles reservado y otras lenguas), en doce lenguas.

| Mensajes | Exactitud por palabra | Conjunto de lenguas del mensaje exacto |
|---|---|---|
| Todos (3.000) | 0,944 | 0,861 |
| Con dos o mas lenguas (1.793) | 0,941–0,952 segun tipo de mezcla | 0,837 |
| Dos lenguas indias | 0,941 | no disponible |

Exactitud por palabra y lengua en la prueba 2: bn 0,95; en 0,94; gu 0,94; hi 0,89; kn 0,97; ml 0,95; mr 0,92; pa 0,95; sd 0,94; si 0,97; ta 0,98; te 0,94; ur 0,89; other 0,99. El hindi y el urdu son los mas bajos porque el hindi y el urdu romanizados comparten la mayoria de palabras.

La model card advierte de que el modelo se entreno con el split de train de COMI-LINGUA (tras eliminar el solapamiento con test), mientras que muril-hinglish-lid no, por lo que la comparacion no es del todo equivalente. Para la prueba 2 no existe baseline abierto.

## Requisitos de hardware

- Inferencia en fp32: el modelo completo ocupa unos 563 MB en ONNX; cabe en cualquier GPU consumer con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Inferencia en int8: 142 MB, apto para CPU, movil y navegador via transformers.js.
- GPU recomendadas: no se requieren GPU dedicadas; una RTX 4090, A100 o H100 estan sobredimensionadas para este modelo. Cualquier GPU con 2 GB o mas es suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales (GTX 1650 en adelante) y en la mayoria de iGPU modernas.
- Opciones de despliegue: transformers (PyTorch), onnxruntime, transformers.js 4.3.2 (probado en Node), y cualquier stack que consuma safetensors. No se mencionan vLLM, TGI ni llama.cpp, que no aplican a un encoder de token-classification.
- Latencia y throughput: no disponibles en la informacion proporcionada. El limite practico es de unos 100 palabras por mensaje (512 tokens); los textos mas largos deben dividirse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| altslate/indic-chat-wordlid-small | 140,6 M | 512 tokens | 12 indias + en + other | Etiqueta por palabra, mezclas de dos lenguas indias | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| PhysicsWallahAI/muril-hinglish-lid | no disponible | no disponible | hindi + ingles | Etiqueta por palabra, solo Hinglish | no disponible | Hugging Face |
| altslate/indic-chat-lid-small | no disponible | no disponible | 12 indias + en | Una etiqueta por mensaje | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-small (base) | 140,6 M | no disponible | multilingue | Encoder base sin afinar para LID | no disponible | Hugging Face |

El modelo supera a muril-hinglish-lid en la prueba de COMI-LINGUA (0,905 frente a 0,875 y 0,888), aunque con la salvedad del solapamiento de datos ya comentada. Frente a indic-chat-lid-small, la diferencia es de granularidad: aquel asigna una sola etiqueta por mensaje y es mas rapido, pero es incorrecto por construccion en texto code-mixed.

## Limitaciones y advertencias

- El hindi y el urdu romanizados comparten la mayoria de palabras; la exactitud cae a 0,89 en ambas lenguas y la model card recomienda reportarlas juntas (`hi/ur`) cuando el texto es ASCII.
- La comparacion con muril-hinglish-lid esta sesgada a favor de este modelo porque se entreno con el split de train de COMI-LINGUA; sin esos datos (v1) la exactitud era de solo 0,395.
- La cuantizacion int8 pierde unos 4 puntos en texto de noticias con mucho devanagari de COMI-LINGUA (0,871 frente a 0,908); para ese tipo de texto conviene usar fp32.
- El modelo no es generativo: no produce texto, no razona, no soporta tool calling ni agentes. Es exclusivamente un etiquetador.
- Limite de 512 tokens y recomendacion de no superar unas 100 palabras por mensaje; los textos mas largos deben dividirse.
- La clase `other` agrupa numeros, puntuacion y cualquier lengua fuera de las trece cubiertas, sin distinguir cual es.
- Riesgo de confusion en palabras cortas o ambiguas entre lenguas indias con alfabetos o lexicos proximos; la propia model card reconoce el caso hindi/urdu.
- No se documentan sesgos demograficos ni de dominio mas alla de los derivados del dataset COMI-LINGUA (noticias y redes sociales) y Dakshina.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (COMI-LINGUA y Dakshina) si se redistribuye el modelo o datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-chat-wordlid-small
- Demo en navegador (etiquetado por palabra): https://huggingface.co/spaces/altslate/indic-chat-lid
- Modelo alternativo de una etiqueta por mensaje: https://huggingface.co/altslate/indic-chat-lid-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset COMI-LINGUA: https://huggingface.co/datasets/LingoIITGN/COMI-LINGUA
- Baseline Hinglish: https://huggingface.co/PhysicsWallahAI/muril-hinglish-lid
