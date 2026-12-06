# agbalu/Belaid-31M

## Resumen

Belaid-31M es un modelo de restauración de puntuación y uso de mayúsculas para cabilio (taqbaylit, código `kab_Latn`), una lengua bereber de Argelia con recursos digitales muy limitados. Lo desarrolla el autor agbalu y se obtiene por ajuste fino del encoder `agbalu/Masinissa-31M`. Su función es tomar texto sin puntuar y todo en minúsculas —típicamente transcripciones crudas de ASR— y predecir, token a token, el signo de puntuación final de cada palabra y si esta debe llevar mayúscula inicial, sin alterar la grafía de los caracteres.

El modelo tiene 31.423.751 parámetros, de los cuales solo 299.911 corresponden a las dos cabezas de clasificación. Es un transformer encoder de 12 capas, 384 dimensiones ocultas y 6 cabezas de atención, con ventana de contexto de 128 subwords y vocabulario SentencePiece Unigram de 16.000 entradas. Se distribuye bajo licencia Apache 2.0 y está pensado para entradas de una sola emisión oral, no para párrafos largos.

Su relevancia actual es práctica: cierra el pipeline de ASR en cabilio junto a `agbalu/Fadhma-300M`, un modelo de reconocimiento de voz del mismo autor, y permite normalizar corpus web o transcripciones antes de publicarlas. Con 31M de parámetros se ejecuta en CPU y en GPU de consumo con un coste mínimo, lo que lo hace viable para procesar lotes grandes de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (12 capas, 384 ocultas, 6 cabezas de atención) con dos cabezas lineales de clasificación de tokens |
| Parametros totales | 31.423.751 (299.911 en las dos cabezas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 subwords |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un modelo de 31M, la cuantización es poco relevante) |
| Idiomas soportados | cabilio (taqbaylit, `kab_Latn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

Otros datos técnicos: dimensión intermedia 1.280 con GLU con compuerta, embeddings posicionales relativos con agrupación logarítmica (32 buckets, ventana máxima 512), vocabulario de 16.000 entradas de `agbalu/Mammeri-Tok`, tamaño del repositorio 0,1 GB.

## Arquitectura y entrenamiento

El modelo parte del encoder `agbalu/Masinissa-31M` y añade dos cabezas lineales independientes sobre los estados ocultos: una predice el signo de puntuación (5 clases: `NONE`, `COMMA`, `PERIOD`, `QUESTION`, `COLON`) y otra el uso de mayúsculas (2 clases: `LOWER`, `UPPER_INIT`). No genera texto: es clasificación de tokens pura, de modo que nunca modifica la ortografía subyacente, solo inserta signos y aplica mayúsculas. El helper `restore()` alinea las predicciones de subwords con palabras superficiales completas antes de aplicar los cambios.

El entrenamiento se realizó sobre 1.262 ejemplos (la información disponible se corta en ese punto de la receta; no se detallan épocas, tasa de aprendizaje ni composición exacta del dataset). El esquema de etiquetas agrupa los signos de exclamación y los puntos y coma en `PERIOD` por falta de soporte suficiente en los datos. La evaluación se hizo sobre el split de test descontaminado de Common Voice 22.0 en cabilio (5.160 frases, 26.969 palabras) y sobre prosa larga fuera de dominio de `imsidag/kabyle-corpus-hca` (45.028 registros, 1.000.928 palabras).

## Capacidades

- Restauración de puntuación: predice coma, punto, interrogación y dos puntos al final de cada palabra, con etiqueta `NONE` para las que no llevan signo.
- Restauración de mayúsculas: marca la inicial de palabras que deben capitalizarse, incluidos nombres propios no iniciales.
- Clasificación de tokens sin alteración ortográfica: no reescribe ni corrige caracteres, solo añade marcas y mayúsculas.
- Postprocesado de ASR: pensado para limpiar transcripciones crudas de `agbalu/Fadhma-300M`.
- Normalización de corpus: recasing y puntuación de texto web o en minúsculas.
- Detección de interrogación apoyada en marcadores léxicos del cabilio (`acu`, `anida`, `amek`, `melmi`), que explica su F1 de 0,898 en esa clase.
- Manejo de entradas de una sola emisión de hasta 128 subwords; no soporta párrafos ni segmentación documental.
- No dispone de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un modelo discriminativo especializado.

## Casos de uso

- Postprocesado de transcripciones ASR en cabilio: encadenar `Fadhma-300M` con Belaid-31M para obtener texto con puntuación y mayúsculas listo para publicar, con un 86,3 % de coincidencia exacta por frase en el test de Common Voice.
- Normalización de corpus web: aplicar recasing y puntuación a colecciones de texto cabilio raspadas en minúsculas antes de usarlas para entrenar otros modelos o para indexarlas en buscadores.
- Subtitulado y transcripción de audio: generar subtítulos legibles a partir de reconocimiento de voz, ya que la ventana de 128 subwords cubre emisiones cortas típicas de una frase hablada.
- Enriquecimiento de datasets para NLP de bajos recursos: añadir puntuación y mayúsculas a corpus existentes para tareas posteriores de traducción automática o etiquetado.
- Preprocesado en pipelines de TTS: preparar texto con puntuación correcta para que un sintetizador de voz en cabilio module pausas y entonación de forma adecuada.
- Herramientas de accesibilidad y lectura: mejorar la legibilidad de transcripciones automáticas en aplicaciones de subtitulado o de dictado para usuarios de cabilio.
- Procesamiento por lotes en CPU: al tener 31M de parámetros y 0,1 GB de pesos, se puede ejecutar en servidores sin GPU para normalizar grandes volúmenes de frases cortas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre Common Voice 22.0 cabilio, test descontaminado de 5.160 frases y 26.969 palabras, frente a una línea base heurística que capitaliza la primera palabra y añade punto final:

| Metrica | Baseline | Belaid-31M |
|---|---|---|
| Macro-F1 sobre las cuatro marcas y NONE | 0,227 | 0,793 |
| Exactitud del signo final de frase | 0,837 | 0,970 |
| Coincidencia exacta (marcas y mayúsculas, frase completa) | 0,592 | 0,863 |
| F1 de mayúsculas en nombres propios no iniciales | 0,000 | 0,933 |

Rendimiento por clase de puntuación en el mismo test:

| Etiqueta | Soporte | Predichas | Precision | Recall | F1 |
|---|---|---|---|---|---|
| `NONE` | 20.904 | 20.897 | 0,989 | 0,988 | 0,988 |
| `COMMA` | 804 | 843 | 0,680 | 0,713 | 0,696 |
| `PERIOD` | 4.357 | 4.351 | 0,978 | 0,976 | 0,977 |
| `QUESTION` | 861 | 838 | 0,911 | 0,886 | 0,898 |
| `COLON` | 43 | 40 | 0,625 | 0,581 | 0,602 |

Evaluación fuera de dominio sobre prosa larga de `imsidag/kabyle-corpus-hca` (45.028 registros, 1.000.928 palabras):

| Metrica | Baseline | Belaid-31M |
|---|---|---|
| Macro-F1 sobre marcas | 0,168 | 0,635 |
| Exactitud del signo final de frase | 0,925 | 0,955 |
| F1 de mayúsculas en nombres propios no iniciales | 0,000 | 0,674 |
| F1 de `COMMA` | 0,000 | 0,580 |
| F1 de `COLON` | 0,000 | 0,721 |

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 (31M de parámetros, unos 126 MB de pesos); en fp16 o bf16, unos 63 MB. Cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona bien en CPU. En GPU, cualquier tarjeta moderna sirve, incluida una RTX 3060 o superior, aunque el cuello de botella será el procesamiento por lotes, no la memoria.
- Cabe en GPU de consumo: sí, en todas las actuales y en muchas integradas.
- Opciones de despliegue: transformers con `AutoModelForTokenClassification` y `trust_remote_code=True`; al ser un modelo de clasificación de tokens con código personalizado, no es directamente compatible con vLLM, llama.cpp u Ollama, que están orientados a generación de texto. Se puede servir con un endpoint propio de transformers o con TGI solo si se adapta la tarea, algo no documentado por el autor.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamaño, se espera un throughput alto en CPU para lotes de frases cortas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Belaid-31M | 31,4M | 128 subwords | Puntuación y mayúsculas en cabilio | Apache 2.0 | Hugging Face |
| Belaid-75M | no disponible | 1.024 tokens | Puntuación y mayúsculas en cabilio, prosa larga | no disponible | Hugging Face |
| Masinissa-31M | 31,4M (aproximado) | no disponible | Encoder base en cabilio (modelo del que deriva) | no disponible | Hugging Face |
| Masinissa-73M | 73M (aproximado) | no disponible | Encoder base en cabilio | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a tamaño, contexto y propósito. Frente a Belaid-75M, la diferencia clave es la ventana: Belaid-31M está optimizado para emisiones cortas y Belaid-75M para párrafos.

## Limitaciones y advertencias

- Ventana de contexto de solo 128 subwords: no admite párrafos ni documentos largos; para prosa continua el autor remite a Belaid-75M.
- Rendimiento fuera de dominio notablemente inferior: la macro-F1 cae de 0,793 a 0,635 y el F1 de nombres propios de 0,933 a 0,674 en prosa larga.
- Clases con poco soporte: la coma (F1 0,696) y los dos puntos (F1 0,602) son las más débiles; los signos de exclamación y el punto y coma se agrupan en `PERIOD`, por lo que el modelo no los distingue.
- Solo cabilio: no está entrenado para otras lenguas bereberes ni para variantes dialectales distintas de `kab_Latn`.
- No corrige ortografía ni gramática: es clasificación de tokens y no modifica los caracteres de entrada.
- Riesgo de alucinación estructural: puede insertar puntuación donde no corresponde, especialmente comas y dos puntos, en textos atípicos o ruidosos.
- Resultados no verificados: los benchmarks los declara el autor (`verified: false`) y no hay evaluación independiente publicada.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código del repositorio; conviene revisarlo antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni soporte por parte del autor.
- No apto para segmentación documental ni reestructuración de párrafos, según el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Belaid-31M
- Modelo base: https://huggingface.co/agbalu/Masinissa-31M
- Versión para prosa larga: https://huggingface.co/agbalu/Belaid-75M
- Encoder de la versión de 75M: https://huggingface.co/agbalu/Masinissa-73M
- Tokenizador: https://huggingface.co/agbalu/Mammeri-Tok
- Modelo ASR complementario: https://huggingface.co/agbalu/Fadhma-300M
- Dataset de evaluación fuera de dominio: https://huggingface.co/datasets/imsidag/kabyle-corpus-hca
- Dataset de evaluación en dominio: https://huggingface.co/datasets/fsicoli/common_voice_22_0
