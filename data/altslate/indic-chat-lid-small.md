# altslate/indic-chat-lid-small

## Resumen

Indic Chat LID (small) es un modelo de identificacion de idioma (LID) desarrollado por altslate, especializado en mensajes cortos de chat en 12 lenguas del sur de Asia, tanto en escritura nativa como en alfabeto latino (texto romanizado, tal como se escribe en el movil). Se construye sobre el checkpoint jhu-clsp/mmBERT-small, una arquitectura ModernBERT de aproximadamente 140 millones de parametros, y se distribuye bajo licencia Apache 2.0.

El problema que resuelve es concreto: los modelos LID generalistas funcionan bien con escritura nativa pero fallan con texto romanizado. Segun la model card, fastText LID-218 no tiene etiquetas romanizadas para lenguas indicas, y en el conjunto de prueba romanizado del autor GlotLID alcanza un 42 % y AI4Bharat IndicLID un 39 %, frente al 77 % de este modelo (93 % con solo 5 palabras en romanizaciones humanas de Dakshina).

Es relevante ahora porque una parte enorme del trafico real de chat en India y paises vecinos se produce en Hinglish y otras variedades code-mixed escritas en latin, un dominio historicamente mal cubierto. El modelo clasifica en 26 etiquetas: 12 codigos ISO de lengua en escritura nativa, los mismos 12 con sufijo `-Latn` para romanizado, mas `en` y `other`. La entrada se trunca a 64 tokens, por lo que esta pensado para mensajes y pasajes cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/mmBERT-small |
| Parametros totales | 140.651.546 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (truncado de entrada) |
| Tipos de cuantizacion | ONNX fp32 y ONNX int8 dinamico por canal (per-channel dynamic int8); safetensors en fp32 |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, sd, si, en (nativo y romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 y quantized int8) |
| Tarea | Clasificacion de texto (language identification) |
| Etiquetas | 26: 12 codigos nativos + 12 con sufijo `-Latn` + `en` + `other` |
| Tamano del repo | 2.6 GB |
| Descargas | 186 |
| Compatibilidad | text-embeddings-inference, endpoints_compatible, transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT pequeno (140 M de parametros) afinado para clasificacion de secuencias sobre jhu-clsp/mmBERT-small, un checkpoint multilingue de la familia mmBERT. La salida es una cabeza de clasificacion sobre 26 etiquetas que distinguen lengua y sistema de escritura (nativo frente a `-Latn`). La entrada se trunca a 64 tokens, coherente con el uso previsto en mensajes de chat.

Los detalles de composicion del dataset de entrenamiento no estan disponibles en la informacion proporcionada, salvo dos hechos relevantes: el conjunto de entrenamiento incluye las romanizaciones humanas del split *dev* de Dakshina (lo que el autor reconoce que infla los resultados del Test A), y se usaron datos de topics disjuntos de los de evaluacion. No se documenta en la informacion disponible si hubo RLHF, DPO ni el numero exacto de tokens de entrenamiento. La innovacion principal no es arquitectonica sino de cobertura de datos: el modelo aprende etiquetas explicitas para texto romanizado indico, un espacio que los LID generalistas no modelan.

## Capacidades

- Identificacion de idioma en mensajes cortos de chat para 12 lenguas del sur de Asia.
- Distincion entre escritura nativa y texto romanizado mediante etiquetas con sufijo `-Latn`.
- Manejo de code-mixing y Hinglish (hindi romanizado), con 89,4 % de acierto en mensajes de soporte con identificadores y telefonos.
- Clasificacion de mensajes con ruido tipico de chat: IDs, numeros de telefono y mezcla de ingles.
- Deteccion de ingles (`en`) y de lenguas fuera de cobertura (`other`).
- Exportacion ONNX para inferencia en navegador con transformers.js (dtype q8) y ejecucion local sin enviar texto a servidores.
- Integracion con text-embeddings-inference y endpoints compatibles.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de atencion al cliente: clasificar cada mensaje entrante como hindi, tamil, bengali romanizado o ingles antes de asignarlo a un agente o a un flujo automatizado, aprovechando el 89,4 % de acierto en Hinglish con IDs y telefonos.
- Moderacion y analitica de chat en apps de mensajeria: etiquetar el idioma real de los mensajes (incluido romanizado) para segmentar metricas por comunidad linguistica.
- Preprocesado para transliteracion: usar la etiqueta `-Latn` para decidir cuando aplicar un modelo de transliteracion a escritura nativa, como altslate/indic-chat-xlit-small, antes de pasar el texto a un pipeline NLP en lengua nativa.
- Deteccion de PII multilingue: el modelo se evaluo en un conjunto de mensajes de soporte con IDs y telefonos, por lo que encaja como primer paso para identificar el idioma antes de aplicar reglas de redaccion de datos personales.
- Filtrado de datasets: clasificar grandes volumenes de mensajes cortos para separar Hinglish de ingles y de lenguas nativas antes de construir corpus de entrenamiento.
- Clasificacion en el navegador: desplegar el ONNX int8 (142 MB) con transformers.js para etiquetar texto localmente sin salida de datos, util en entornos con requisitos de privacidad.
- Normalizacion de tickets de soporte: detectar el idioma de cada mensaje para dirigirlo al modelo de traduccion o de respuesta adecuado.

## Benchmarks y rendimiento

Resultados de la model card (accuracy macro promediada por lengua). Ninguno de estos conjuntos se uso para entrenamiento ni para elegir hiperparametros.

Test B: mensajes de chat romanizados (720, 60 por lengua), escritos por Qwen3.8-27B:

| Modelo | Romanizado | Nativo |
|---|---|---|
| GlotLID | 0,423 | 1,000 |
| IndicLID | 0,393 | 0,849 |
| Indic Chat LID (small) | 0,760 | 0,999 |

Por lengua en romanizado: bn 0,86; gu 0,76; hi 0,84; kn 0,80; ml 0,78; mr 0,82; pa 0,65; sd 0,80; si 0,85; ta 0,69; te 0,78; ur 0,49. Con hindi y urdu fusionados: 0,810.

Test A: split de test de Dakshina (romanizaciones humanas, 500 frases por lengua):

| Palabras | GlotLID | IndicLID | Indic Chat LID (small) |
|---|---|---|---|
| Primeras 3 | 0,623 | 0,473 | 0,855 |
| Primeras 5 | 0,768 | 0,540 | 0,928 |
| Primeras 8 | 0,841 | 0,604 | 0,966 |
| Completas | 0,880 | 0,676 | 0,976 |

Escritura nativa, primeras 5 palabras: GlotLID 0,984; IndicLID 0,878; este modelo 0,994.

Test C: mensajes estilo soporte con IDs y telefonos (800):

| Modelo | Hinglish (hi-Latn) | Ingles | Nativo (7 lenguas) |
|---|---|---|---|
| GlotLID | 0,309 | 0,994 | 0,987-1,000 |
| Indic Chat LID (small) | 0,894 | 0,994 | 0,987-1,000 |

Rendimiento ONNX int8: coincide con la etiqueta top de PyTorch en el 98,0 % de 4.392 mensajes de test; el export fp32 presenta una diferencia maxima de logits de 8e-5.

## Requisitos de hardware

- Inferencia en CPU: viable con el ONNX int8 de 142 MB; el fp32 ocupa 563 MB.
- VRAM estimada: por debajo de 1 GB en fp32 para el modelo completo; el int8 cabe en menos de 300 MB.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en navegador via transformers.js.
- Despliegue: transformers (pipeline de text-classification), onnxruntime, transformers.js, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 140 M con contexto de 64 tokens, el coste por peticion es bajo.
- GPU de datacenter (A100, H100) no necesarias para este tamano; utiles solo para clasificacion masiva en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Cobertura romanizada indic | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Indic Chat LID (small) | 140 M | Si, 12 lenguas con etiquetas `-Latn` | 64 tokens | Apache 2.0 | Especializado en chat corto |
| GlotLID | no disponible | No (0,423 en Test B romanizado) | no disponible | no disponible | Mucha mas cobertura de lenguas; mejor en ingles fuera de chat |
| AI4Bharat IndicLID | no disponible | Parcial (0,393 en Test B) | no disponible | no disponible | Pipeline FTN/FTR completo; cubre lenguas fuera de las 12 |
| Horizon-Labs/language-detection-small | 140 M | No (solo etiquetas de escritura nativa) | no disponible | Apache 2.0 | No puede hacer la tarea principal de este modelo |

## Limitaciones y advertencias

- Urdu romanizado es el punto debil: 0,49 de acierto, porque el hindi romanizado corto se confunde a menudo con urdu (fusionando ambos sube a 0,810).
- El Test A esta inflado: el entrenamiento incluye romanizaciones humanas del split *dev* de Dakshina, de los mismos anotadores que el test; el Test B es la medida mas justa.
- Ingles: GlotLID es igual de bueno en chat (0,994 ambos en Test C) y mejor fuera de chat; este modelo a veces etiqueta como `hi-Latn` un mensaje en ingles con algunas palabras en hindi.
- Lenguas fuera de cobertura: solo existe la etiqueta `other`; en frases romanizadas de 9 lenguas indicas no cubiertas asigna una de sus 12 etiquetas con frecuencia variable (Manipuri 10 %, Bodo 14 %, Sanskrit 28 %, Odia 35 %, Nepali 39 %, Kashmiri 40 %, Maithili 46 %, Assamese 51 %, Konkani 57 % en frases completas; peor con solo 5 palabras, 37-83 %). Los casos mas graves son vecinos proximos: Assamese hacia `bn-Latn` y Konkani hacia `mr-Latn`.
- Entrada truncada a 64 tokens: no apta para documentos largos; para textos extensos hay que clasificar varias frases y tomar la mayoria.
- La cuantizacion int8 reduce ligeramente la precision respecto a las tablas (98,0 % de coincidencia con PyTorch en la etiqueta top).
- Riesgo de alucinacion no aplica (no es generativo), pero si de falsa confianza: conviene tratar predicciones de baja puntuacion como desconocidas, especialmente con lenguas no cubiertas.
- Sesgos: no documentados en la informacion disponible; al entrenarse con datos de chat, puede reflejar la distribucion de topics y estilos de ese corpus.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-chat-lid-small
- Demo en navegador (Space): https://huggingface.co/spaces/altslate/indic-chat-lid
- Modelo de transliteracion asociado: https://huggingface.co/altslate/indic-chat-xlit-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- AI4Bharat IndicLID (repositorio y test set Bhasha-Abhijnaanam): https://github.com/AI4Bharat/IndicLID
- Horizon-Labs/language-detection-small (comparado): https://huggingface.co/Horizon-Labs/language-detection-small
