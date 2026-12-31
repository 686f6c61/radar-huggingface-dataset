# divabhattacharya/gemma-3-1b-it-indic-translit

## Resumen

`divabhattacharya/gemma-3-1b-it-indic-translit` es un ajuste fino de `google/gemma-3-1b-it` especializado en transliteración bidireccional entre escritura latina (romanización) y las escrituras nativas de 12 idiomas índicos: bengalí, guyaratí, hindi, kannada, malayalam, maratí, panyabí, sindhi, cingalés, tamil, telugu y urdu. Lo desarrolla el usuario de Hugging Face divabhattacharya y se publica bajo licencia Gemma.

El modelo resuelve un problema concreto y poco cubierto: convertir texto romanizado a la escritura nativa (por ejemplo, `kal mil rahe hain kya, 5 baje?` a देवनागरी) y viceversa, tanto a nivel de palabra como de frase completa, usando un único modelo para las dos direcciones y los doce idiomas. Su innovación técnica es el tratamiento a nivel de carácter: la entrada y la salida se escriben con un token por carácter aprovechando que el vocabulario de Gemma ya contiene todos los caracteres, sin añadir tokens ni parámetros al modelo base.

Es relevante porque demuestra que un ajuste fino pequeño (1,3 mil millones de parámetros) sobre un modelo abierto puede superar de forma clara a su modelo base en una tarea de normalización lingüística, y porque publica todo el código de evaluación y las predicciones del conjunto de test, lo que permite reproducir y auditar los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only `gemma3_text` (base: google/gemma-3-1b-it) |
| Parametros totales | 1.301.875.840 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (los pesos se distribuyen en safetensors; el despliegue con cuantización no está documentado por el autor) |
| Idiomas soportados | bn, gu, hi, kn, ml, mr, pa, sd, si, ta, te, ur (12 idiomas del dataset Dakshina) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (librería transformers); repo de 5,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de 1.301.875.840 parámetros, y se ajusta mediante fine-tuning supervisado sobre el conjunto de datos Dakshina, que cubre 12 idiomas índicos en las dos direcciones de transliteración. No se añadieron tokens al vocabulario ni parámetros nuevos: se explota el hecho de que el vocabulario de Gemma contiene cada carácter como un token individual, de modo que el texto a transliterar (y la respuesta) se codifica con un token por carácter, sustituyendo el espacio por `▁` y usando los tokens de bytes UTF-8 `<0xXX>` para caracteres ausentes del vocabulario.

La decisión de tokenización a nivel de carácter es la aportación principal. Según la model card, con los mismos datos y ajustes de entrenamiento, el exact match de palabras en Roman → Indic pasó de 48,7 con la tokenización subword normal de Gemma a 59,9, y en Indic → Roman de 76,7 a 86,3 (medias de 12 idiomas sobre el split de test de Dakshina). El propio autor advierte de que no es un experimento perfectamente controlado solo por la tokenización: con el mismo número de tokens por paso, las secuencias más largas a nivel de carácter produjeron más pasos de optimizador (6.028 frente a 3.928). El modelo se entrenó exclusivamente con entrada dividida en caracteres, por lo que es obligatorio usar el código de preprocesado publicado. Existe una versión anterior con tokenización subword conservada en la revisión `v1-subword`. No se documenta el número total de tokens de entrenamiento, la composición detallada del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Transliteración Roman → Indic y Indic → Roman para 12 idiomas: bengalí, guyaratí, hindi, kannada, malayalam, maratí, panyabí, sindhi, cingalés, tamil, telugu y urdu.
- Procesamiento tanto de palabras aisladas como de frases completas, con signos de puntuación y dígitos en la entrada (por ejemplo, `5 baje?` se conserva como `5 बजे?`).
- Conversación mediante la plantilla de chat de Gemma (`user`/`model` con `<start_of_turn>` y `<end_of_turn>`), con instrucciones en inglés que especifican idioma y dirección.
- Decodificación greedily documentada en los ejemplos de la model card.
- Naturaleza bilingüe latina/nativa en un único modelo, sin necesidad de dos cabezales ni dos checkpoints.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido documentados.

## Casos de uso

- Normalización de entradas de usuario en aplicaciones de chat: un usuario escribe `mala marathi bolta yete` en una app de atención al cliente y el modelo lo convierte a escritura devanagari antes de pasarlo a un sistema de análisis o a un índice de búsqueda en maratí.
- Romanización de contenido nativo para motores de búsqueda: dado un corpus en tamil, kannada o telugu, se genera la forma latina para construir índices o consultas en un buscador que indexa en alfabeto latino.
- Generación de etiquetas y metadatos multilingües: para un catálogo de productos con nombres en hindi, panyabí o urdu, se obtiene la transliteración latina con la que alimentar campos de URL, slugs o palabras clave.
- Tratamiento de datos para entrenamiento de modelos: convertir texto romanizado de redes sociales a escritura nativa para alinear un corpus informal con un corpus de referencia en escritura estándar.
- Sistemas de dictado o entrada por voz en romanización: los motores de ASR que transcriben idiomas índicos en alfabeto latino pueden pasar su salida por el modelo para obtener el texto en la escritura correcta antes de mostrarlo al usuario.
- Localización de formularios y mensajes cortos: transliteración automática de nombres propios y direcciones entre escrituras para sistemas que solo aceptan una de las dos representaciones.
- Evaluación y benchmarking de tokenización: el repositorio incluye predicciones de test, validación y chat-test, por lo que sirve como referencia reproducible para estudiar el impacto de la tokenización a nivel de carácter en modelos multilingües.

## Benchmarks y rendimiento

Resultados sobre el split de test de Dakshina con decodificación greedy, según la model card (normalización Unicode NFC, latín en minúsculas, puntuación eliminada, espacios colapsados; palabras evaluadas con exact match contra cualquiera de las referencias listadas y CER; frases con WER y CER; medias sobre 12 idiomas, con 110.231 elementos de palabra y 119.760 elementos de frase).

| Tarea | Metrica | Base gemma-3-1b-it | Modelo subword (v1) | Este modelo |
|---|---|---|---|---|
| Palabras, Roman → Indic | Exact match (%) | 48,7 | No disponible en la informacion proporcionada | 59,9 |
| Palabras, Indic → Roman | Exact match (%) | 76,7 | No disponible en la informacion proporcionada | 86,3 |

El resto de métricas (CER, WER y desglose por idioma) no están completos en la información disponible; el autor remite al GitHub y a la carpeta `eval/` del repositorio para los resultados y predicciones completos.

Ejemplos reales de salida (greedy) recogidos en la model card, incluidos los fallos:

| Idioma | Direccion | Entrada | Salida |
|---|---|---|---|
| Hindi | R→I | `kal mil rahe hain kya, 5 baje?` | कल मिल रहे हैं क्या, 5 बजे? |
| Marathi | R→I | `mala marathi bolta yete` | मला मराठी बोलता येते |
| Tamil | R→I | `naan nalla irukken` | நான் நல்ல இருக்கேன் |
| Hindi | R→I | `aaj mausam bahut achha hai` | आज मौसम बहुत अछा है (error: अच्छा) |
| Gujarati | R→I | `kem cho` | કેમ ચો (error: કેમ છો) |
| Hindi | R→I | `kl mil rhe h kya bro, 5 bje?` | केएल मिल रहे एच क्या ब्रो, 5 बीजे? (error: las abreviaturas de chat se deletrean) |
| Hindi | I→R | `मुझे कल सुबह दिल्ली जाना है` | mujhe kal subah dilli jana hai |
| Tamil | I→R | `நான் நல்லா இருக்கேன்` | naan nalla irukken |
| Kannada | I→R | `ಕನ್ನಡ ನಾಡು` | Kannada naadu |

## Requisitos de hardware

- El modelo tiene 1.301.875.840 parámetros. En bfloat16 ocupa aproximadamente 2,6 GB de pesos; el repositorio completo ocupa 5,3 GB. En float32 serían unos 5,2 GB. La model card no publica cifras de VRAM medidas.
- La model card recomienda explícitamente usar bfloat16 en GPU compatibles y float32 en GPU sin bfloat16 (cita una Colab T4 como ejemplo), porque Gemma-3 desborda en float16.
- Cabe en GPU de consumo: con bfloat16 necesita alrededor de 3-4 GB de VRAM contando caché de clave-valor, por lo que es viable en RTX 3060/4060/4090, y en float32 en torno a 6-7 GB, viable en RTX 3080/4090 y en GPUs de datacenter como A100 o H100 con holgura sobrada.
- Opciones de despliegue: transformers (código de referencia obligatorio, incluido en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM (el autor menciona diferencias de redondeo en bfloat16 entre transformers y vLLM en 7 de 288 elementos) y endpoints de Hugging Face. No se documentan conversiones a GGUF ni soporte verificado de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `divabhattacharya/gemma-3-1b-it-indic-translit` | 1,30 mil millones | Transliteración carácter a carácter, 12 idiomas, dos direcciones | No disponible | EM palabras 59,9 (R→I) y 86,3 (I→R) en Dakshina test | Gemma | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| `divabhattacharya/gemma-3-1b-it-indic-translit` (revision `v1-subword`) | 1,30 mil millones | Misma tarea con tokenización subword | No disponible | No disponible | Gemma | Hugging Face |
| `google/gemma-3-1b-it` | 1,30 mil millones | Modelo base conversacional multilingüe | No disponible | EM palabras 48,7 (R→I) y 76,7 (I→R) en Dakshina test | Gemma | Hugging Face |
| Otros modelos de transliteración indic | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso obligatorio del preprocesado publicado: el modelo se entrenó solo con entrada dividida en caracteres. Con `tokenizer.apply_chat_template` y entrada subword normal, la salida coincide con la del modo correcto en solo 10 de 288 elementos de prueba.
- Riesgo de error en abreviaturas informales: las abreviaturas de chat romanizadas se deletrean, como muestra el ejemplo `kl mil rhe h kya bro` → `केएल मिल रहे एच क्या ब्रो`.
- Errores ortográficos documentados en la escritura nativa, por ejemplo Gujarati `kem cho` → `કેમ ચો` en lugar de `કેમ છો` y Hindi `achha` → `अछा` en lugar de `अच्छा`.
- La ventaja de la tokenización por caracteres no está aislada de forma controlada: el autor reconoce que las secuencias más largas generaron más pasos de optimizador (6.028 frente a 3.928).
- Desbordamiento numérico en float16: Gemma-3 requiere bfloat16 o float32; usar float16 produce fallos.
- Pequeñas discrepancias numéricas en bfloat16 entre transformers y vLLM: 7 de 288 elementos de test difieren en frases largas.
- Sesgos: no se documentan análisis de sesgos; el modelo hereda los sesgos y comportamientos del modelo base y del corpus Dakshina, centrado en 12 idiomas índicos y en textos de referencia.
- Idiomas fuera de los 12 del conjunto Dakshina no están soportados de forma fiable.
- El modelo no está pensado como asistente general: aunque conserva la plantilla de chat de Gemma, está ajustado exclusivamente para transliteración, y no se documentan capacidades de razonamiento, código, matemáticas o tool calling.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use y, en el caso de las variantes de Google, a la política de uso prohibido; conviene revisar los términos antes de desplegar en producción.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no existe validación comunitaria ni soporte documentado más allá del autor.
- Longitud de contexto no disponible: la model card no indica la ventana efectiva de posiciones del ajuste ni qué longitud máxima de palabra o frase se evaluó.
- Todo el rendimiento reportado depende de la normalización descrita (NFC, minúsculas en latín, eliminación de puntuación, colapso de espacios); sin ella, las métricas no son directamente comparables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divabhattacharya/gemma-3-1b-it-indic-translit
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Código, resultados completos y análisis de errores: https://github.com/Divabhattacharya/gemma-indic-transliteration
- Predicciones de test, validación y chat-test: carpeta `eval/` del repositorio de Hugging Face
- Versión subword anterior: revisión `v1-subword` del mismo repositorio
- Licencia Gemma: https://ai.google.dev/gemma/terms
