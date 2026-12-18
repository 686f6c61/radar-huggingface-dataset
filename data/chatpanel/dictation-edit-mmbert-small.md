# ChatPanel/dictation-edit-mmbert-small

## Resumen

dictation-edit-mmbert-small es un modelo de clasificación de intenciones y etiquetado de tokens (token classification) desarrollado por ChatPanel, pensado para decidir qué hacer con una transcripción de dictado por voz. A diferencia de un modelo generativo, no produce texto: clasifica la frase en una de nueve categorías (`text`, `scratch`, `replace`, `change`, `rename_speaker`, `language`, `transform`, `transform_stop`, `format`), determina el alcance de la edición y etiqueta con BIO los tokens que forman el comando. Se apoya en el encoder multilingüe jhu-clsp/mmBERT-small (140M parámetros, más de 1.800 idiomas) y se distribuye en ONNX int8 para ejecutarse en CPU de portátil en pocos milisegundos mediante transformers.js.

El modelo resuelve un problema concreto de los editores por dictado: separar las palabras que deben escribirse de las órdenes habladas ("scratch that", "change Tuesday to Thursday", "speaker 3 is Sam", "switch to Telugu", "make that more formal"), incluso cuando aparecen en medio de una línea larga sin puntuación. Al no generar texto, el riesgo de que el modelo introduzca palabras que nadie dijo queda eliminado por diseño: las palabras de una edición son siempre las de la propia transcripción. La versión actual (v14) añade comandos de formato (negrita, cursiva, encabezado, viñeta) y se entrenó con 80.000 ejemplos generados en nueve idiomas, incluidos inglés, español, francés, alemán, hindi, hinglish, telugu, chino y japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-small) con cabeceras de clasificación multi-tarea y de etiquetado de tokens |
| Parametros totales | 140M (modelo base mmBERT-small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160 tokens en total (utterance + final del texto escrito, truncado por la izquierda) |
| Tipos de cuantizacion | int8, cuantización dinámica per-channel |
| Idiomas soportados | en, es, fr, de, hi, te, zh, ja (más hinglish en alfabeto latino) |
| Licencia | MIT |
| Formato de pesos | ONNX (`v14/onnx/model_quantized.onnx`, 142 MB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder multilingüe de 140M parámetros con tokenizador de Gemma 2. Sobre la salida media-pooled del encoder se añaden tres cabeceras de clasificación (`kind`, `scope` y `style`) y una cabecera de token classification sobre cada token con esquema BIO. Todas las cabeceras se entrenaron conjuntamente durante dos épocas con AdamW (lr 5e-5 para el encoder y 10× para las cabeceras, batch 32).

Los datos de entrenamiento son 60.000 ejemplos generados en nueve idiomas (80.000 en la versión v14). Las frases de texto y las locuciones "solo palabras" proceden de Amazon MASSIVE 1.1 (CC BY 4.0); los comandos se redactaron por idioma e incluyen señuelos que suenan a comando pero son contenido ("I told her to scratch that plan"). Cada ejemplo se validó ejecutándolo con el código de edición antes de conservarlo. Una de cada cinco formulaciones se reservó para validación. La versión v14 incorpora comandos de formato en todos los idiomas, señuelos adicionales, texto escrito con saltos de línea y markdown, y comandos sin puntuación; la mitad de los comandos aparecen dentro de una línea más larga, a menudo sin mayúsculas ni puntuación, y algunos llegan mal transcritos o como inglés escrito en letras telugu o devanagari.

## Capacidades

- Clasificación de intención en nueve categorías (`kind`): texto a escribir, borrado, reemplazo, cambio, renombrado de hablante, cambio de idioma, transformación de estilo, parada de transformación y formato.
- Determinación de alcance (`scope`) en seis valores: ninguno, última frase, último párrafo, todo, desde ahora en adelante y siguiente frase.
- Clasificación de estilo de formato (`style`) en nueve valores: ninguno, salto de línea, párrafo, viñeta, encabezado, negrita, cursiva, subrayado y resaltado.
- Etiquetado BIO de tokens con las etiquetas `new`, `find`, `to`, `spk`, `name`, `lang`, `cmd` y `num`.
- Localización de comandos dentro de líneas largas sin puntuación: el primer tramo continuo de tokens etiquetados es el comando; lo anterior se escribe, el comando se ejecuta y lo posterior se evalúa como línea nueva.
- Funcionamiento multilingüe en inglés, español, francés, alemán, hindi, telugu, chino y japonés, con soporte de hinglish y de inglés escrito en alfabeto telugu o devanagari.
- Umbral de confianza: instrucciones con softmax inferior a 0,9 se tratan como `text`.
- No genera texto: solo clasifica y etiqueta.

## Casos de uso

- Edición de dictado en tiempo real en aplicaciones de escritura: el modelo recibe la transcripción de speech-to-text y el final del texto ya escrito, y decide en milisegundos si la frase es contenido o una orden de edición, permitiendo corregir sin tocar el teclado.
- Eliminación y sustitución por voz: comandos como "scratch that" o "change Tuesday to Thursday" se resuelven localizando el tramo a borrar o reemplazar, con el alcance limitado a la última frase o al último párrafo según indique el modelo.
- Gestión de hablantes en transcripciones de reuniones: la categoría `rename_speaker` y las etiquetas `spk` y `name` permiten asignar nombres a hablantes ("speaker 3 is Sam") dentro de una sesión de dictado o transcripción.
- Cambio de idioma y de modo de reescritura: el modelo detecta "switch to Telugu" o "make that more formal" y activa un modo persistente (`from_now_on`) que se desactiva con `transform_stop`.
- Formato de texto por voz: comandos como "next line", "new paragraph", "bold the next sentence", "underline that" o "make that a heading" se traducen en operaciones de formato sobre el texto ya dictado.
- Despliegue en el navegador o en el cliente: al estar en ONNX int8 (142 MB) y usar transformers.js, puede integrarse en aplicaciones web o de escritorio sin servidor de inferencia, manteniendo la privacidad de la transcripción.
- Filtrado de comandos falsos en dictado libre: los señuelos entrenados ("the highlight of the trip", "the next line of the poem") permiten distinguir contenido legítimo de órdenes reales sin falsos positivos excesivos.

## Benchmarks y rendimiento

Evaluación de v14 (2026-12-08) sobre 169 escenarios retenidos (119 escenarios previos más 50 dictados del propietario) y siete dictados grabados etiquetados línea a línea. Inferencia int8 en CPU con umbral de 0,9:

| Modelo (int8, CPU, umbral 0,9) | Escenarios correctos | Comandos correctos | Formato | Contenido leído como comando | Dictados grabados: comandos / palabras conservadas |
|---|---|---|---|---|---|
| v14 | 94,1 % | 92,2 % | 97,1 % | 1,9 % | 53 / 64 · 89 / 89 |
| v12 | 87,6 % | 82,6 % | 80,0 % | 1,9 % | 45 / 64 · 89 / 89 |

Los 119 escenarios retenidos cubren comandos, señuelos de contenido, nombrado de hablantes, cambios de idioma, reescrituras, sesiones multi-paso, intentos de borrar una reunión por voz, dictado con forma de habla, formato y 44 líneas de una sesión real de dictado (2026-12-07). Las cifras incluyen las reglas que rodean al modelo (por ejemplo, un comando nombrado a mitad de frase permanece como palabras y una eliminación de más de una línea pide confirmación), implementadas en `@chatpanel/events` `dictation-editor.js`.

## Requisitos de hardware

- Inferencia en CPU de portátil en pocos milisegundos con el modelo ONNX int8 de 142 MB; no requiere GPU.
- VRAM estimada: no aplica en despliegue CPU; en GPU el modelo int8 ocupa del orden de 142 MB de memoria más el overhead del runtime.
- GPU recomendadas: no disponible (no se publican requisitos de GPU; el caso de uso declarado es CPU).
- Cabe en cualquier GPU de consumo y en CPU sin aceleración; también en navegador mediante transformers.js.
- Opciones de despliegue: transformers.js (ONNX Runtime) en navegador o Node, ONNX Runtime en Python o C++; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor indica "unos pocos milisegundos" en CPU de portátil; no se publican cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El único modelo comparable documentado es la versión anterior del propio modelo:

| Modelo | Parametros | Contexto | Escenarios correctos | Licencia | Formato |
|---|---|---|---|---|---|
| dictation-edit-mmbert-small v14 | 140M | 160 tokens | 94,1 % | MIT | ONNX int8 |
| dictation-edit-mmbert-small v12 | 140M | 160 tokens | 87,6 % | MIT | ONNX int8 |
| dictation-edit-mmbert-small v9 (raíz) | 140M | 160 tokens | no disponible | MIT | ONNX int8 |

## Limitaciones y advertencias

- Ventana de contexto muy corta: 160 tokens en total entre la locución y el final del texto escrito, truncado por la izquierda; no puede considerar texto más lejano.
- No genera texto por diseño; cualquier tarea que requiera producción de lenguaje queda fuera de su alcance.
- Riesgo de confusión con contenido que suena a comando; aunque los señuelos están entrenados, el umbral de 0,9 y las reglas externas son parte del comportamiento y deben replicarse en el cliente.
- Dependencia de reglas externas: las métricas publicadas incluyen reglas de `@chatpanel/events` `dictation-editor.js`; usarlo sin esas reglas puede degradar los resultados.
- Cobertura idiomática limitada a los nueve idiomas de entrenamiento; el rendimiento fuera de ellos no está documentado.
- Sensibilidad a errores de speech-to-text: el modelo se entrenó con transcripciones mal oídas, pero no hay datos publicados sobre el impacto de errores de ASR más graves.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero el modelo base mmBERT-small también es MIT.
- Sin datos de sesgos demográficos ni de evaluación de robustez fuera de los escenarios descritos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChatPanel/dictation-edit-mmbert-small
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset Amazon MASSIVE 1.1: https://github.com/alexa/massive
- Carpeta v14 del repositorio: https://huggingface.co/ChatPanel/dictation-edit-mmbert-small/tree/main/v14
- Carpeta v12 del repositorio: https://huggingface.co/ChatPanel/dictation-edit-mmbert-small/tree/main/v12
