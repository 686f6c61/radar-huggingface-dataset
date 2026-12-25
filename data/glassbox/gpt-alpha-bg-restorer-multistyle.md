# glassbox/gpt-alpha-bg-restorer-multistyle

## Resumen

gpt-alpha-bg-restorer-multistyle es un modelo GPT a nivel de caracter entrenado desde cero por el autor glassbox para restaurar texto búlgaro escrito con teclado latino (la transliteración informal conocida como shlyokavitsa) a su forma en cirílico. Con 4.736.768 parámetros, es un modelo muy compacto orientado a una tarea de normalización lingüística concreta: recibe secuencias como `kalaf za telefon` o `4ovek s 6apka` y devuelve `калъф за телефон` o `човек с шапка`, conservando además números y palabras en alfabeto latino como `iphone 15`.

La relevancia del modelo está en su enfoque multistyle: a diferencia de su predecesor, que asumía una única romanización fija, este modelo maneja varias grafías por letra (dígitos por letras como `4` por ч o `6` por ш, `q` por я, y otras variantes) y deja pasar los números y palabras en latín sin alterarlos. Con 256 dimensiones, 8 cabezas, 6 capas y una ventana de bloque de 348 caracteres, está pensado para inferencia en CPU o GPU de gama baja y para integrarse en pipelines de normalización de texto búlgaro.

El modelo se publica con licencia MIT, en formato safetensors, y cuenta con un Space de demostración en el Hub que permite probarlo en el navegador. Su caso de uso principal es la restauración de texto de foros, chats o comentarios búlgaros escritos en alfabeto latino, un problema habitual en corpus informales de búlgaro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder-only a nivel de caracter, con RoPE, RMSNorm, SwiGLU y residuales planos; embedding y cabeza de salida atados |
| Parametros totales | 4.736.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 348 caracteres (block size); el autor recomienda trocear la entrada en bloques de unas 5 palabras |
| Tipos de cuantizacion | No disponible (no se documentan versiones GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Búlgaro (bg) en alfabeto latino de entrada y cirílico de salida; conserva números y palabras en latín |
| Licencia | MIT |
| Formato de pesos | safetensors (acompañado de config.json con el vocabulario de 70 caracteres y de model.py en el repositorio externo bg-eval) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 capas, 256 dimensiones de embedding y 8 cabezas de atención, con block size de 348 caracteres. Emplea RoPE para codificar posiciones, RMSNorm, activación SwiGLU, residuales planos y pesos de embedding y cabeza de salida atados (tied). El vocabulario es a nivel de caracter y consta de 70 símbolos: los 60 del modelo anterior más los diez dígitos, manteniendo los identificadores de carácter del modelo previo sin cambios.

El entrenamiento se realizó con AdamW, ratio de aprendizaje 5e-4 con schedule coseno, 20.000 iteraciones y batch 64, sobre una GPU A10G en Modal. El corpus consistió en frases de 1 a 8 palabras extraídas de un corpus de libros búlgaros de terceros (no redistribuido), romanizadas con un estilo de grafía muestreado por frase e inyectando números y palabras en latín. El formato de entrenamiento es `latin=cyrillic` seguido de un salto de línea. Las proporciones de cada estilo de grafía se contabilizaron a partir de líneas reales de foros escritas en latín. La decodificación es greedy: se alimenta `typed + "="` y se toma el argmax carácter a carácter hasta el salto de línea. El repositorio contiene la semilla 0, elegida por convención y no por puntuación.

## Capacidades

- Restauración de texto búlgaro escrito en alfabeto latino (shlyokavitsa) a cirílico canónico.
- Manejo de múltiples estilos de romanización por letra: grafías estándar (`ch`, `sh`, `sht`, `ya`), dígitos por letras (`4` por ч, `6` por ш), `q` por я, y variantes con `j`, `w`, `x`, `y`, `u`, `c`.
- Passthrough de números y palabras en alfabeto latino: `iphone 15 kalaf` se convierte en `iphone 15 калъф`.
- Generación a nivel de carácter con decodificación greedy en un único paso por bloque.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Normalización de corpus de foros y redes sociales: el modelo convierte líneas búlgaras escritas en latín a cirílico antes de indexarlas o entrenar modelos de lenguaje sobre ellas, conservando los números y las palabras en latín que aparecen en el texto original.
- Limpieza de bases de datos de comentarios y reseñas: permite unificar en cirílico registros históricos escritos con teclado latino, aplicando el modelo por bloques de unas 5 palabras para respetar la ventana de 348 caracteres.
- Preprocesamiento para búsqueda y recuperación: al normalizar las consultas y los documentos a cirílico se reduce la dispersión de variantes de escritura, lo que mejora la coincidencia en sistemas de búsqueda interna sobre contenido búlgaro.
- Enriquecimiento de datasets para entrenamiento: se puede usar como paso previo para convertir texto informal búlgaro a una ortografía consistente antes de alimentar modelos mayores, reduciendo el ruido ortográfico del corpus.
- Integración en editores o extensiones de escritura: un cliente ligero puede enviar cada palabra o grupo de palabras al modelo (4,7 millones de parámetros) para ofrecer corrección automática de texto tecleado en latín mientras el usuario escribe en búlgaro.
- Demo interactiva y validación rápida: el Space del autor permite comparar este modelo con el restaurador anterior sobre frases de ejemplo, útil para evaluar si el estilo multigrafía cubre el tipo de texto que se va a procesar.
- Filtrado de contenido en moderación: al normalizar a cirílico las variantes latinizadas (incluidas las que usan dígitos por letras) se facilita la detección de términos en sistemas de moderación que trabajan sobre texto canónico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (exact match, decodificación greedy, 300 frases sintéticas de held-out por conjunto, tres semillas, GPU A10G en CUDA). El restaurador anterior se ejecutó sobre las mismas frases con los dígitos eliminados de su entrada, como hace su propio paso de limpieza.

| Conjunto | Descripcion | Este modelo, semilla 0 (publicado) | Este modelo, 3 semillas | Restaurador anterior |
|---|---|---|---|---|
| canonical | Solo la romanizacion antigua | 0,9600 | 0,9600 - 0,9633 | 0,9233 |
| multi-style | Varias grafias por letra | 0,9300 | 0,9200 - 0,9300 | 0,2967 |
| with numbers and Latin words | Multi-style con digitos y palabras en latin | 0,7900 | 0,7700 - 0,7900 | 0 |

En el tercer conjunto, el 0,8458 de los números y palabras en latín se devuelven sin cambios con la semilla 0 (0,8358 - 0,8483 entre semillas); el modelo anterior no conserva ninguno. Existe una puntuación sobre texto real de foro, pero su referencia fue generada por modelos y no verificada por humanos, y no se calculó en CUDA, por lo que el autor no la reporta. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB con pesos en fp32 (4,74 M de parámetros ≈ 19 MB de pesos), por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquiera; el autor entrenó en A10G y la inferencia es trivial en RTX 4090, RTX 3060 o GPUs integradas.
- Cabe en GPU consumer: sí, en todas, y también en CPU sin problema.
- Opciones de despliegue: carga directa con PyTorch y safetensors usando el `model.py` del repositorio github.com/iksnerd/bg-eval; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la generación es carácter a carácter en greedy hasta el salto de línea, con un máximo de 2 × longitud de entrada + 16 pasos por bloque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (multi-style, exact match) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-alpha-bg-restorer-multistyle | 4,74 M | 348 caracteres | 0,9300 (semilla 0) | MIT | Hugging Face, con Space de demo |
| gpt-alpha-bg-restorer | No disponible | No disponible | 0,2967 | No disponible | Hugging Face |
| Otros modelos de restauracion de transliteracion búlgara | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable documentado es el restaurador anterior del mismo autor, que asume una única romanización fija y no conserva números ni palabras en latín. No se dispone de información sobre otras alternativas de la misma tarea.

## Limitaciones y advertencias

- Los conjuntos de evaluación son frases sintéticas generadas por el mismo muestreador que el entrenamiento; no hay puntuación verificada por humanos sobre texto real.
- La entrada larga debe dividirse en bloques de unas 5 palabras: en una sola pasada sobre texto más largo se pierden y repiten palabras, y la salida más allá de la ventana de 348 caracteres se corta sin aviso de error.
- Las frases de entrenamiento tienen entre 1 y 8 palabras, por lo que el modelo está calibrado para fragmentos cortos.
- El passthrough de números y palabras en latín es imperfecto: en el conjunto correspondiente la exact match baja a 0,79 y solo el 84,58 % de números y palabras se conservan sin cambios.
- El modelo solo cubre búlgaro; no se documentan otros idiomas ni sesgos específicos.
- Requiere código externo (`model.py` de github.com/iksnerd/bg-eval) para cargar la arquitectura; no hay archivo de modelo autocontenido en el repositorio del Hub.
- La licencia MIT permite uso comercial, pero el corpus de entrenamiento procede de libros de terceros no redistribuidos, lo que conviene evaluar si se planea un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/glassbox/gpt-alpha-bg-restorer-multistyle
- Space de demostración: https://huggingface.co/spaces/glassbox/shlyokavitsa-restorer?model=spellings
- Modelo anterior: https://huggingface.co/glassbox/gpt-alpha-bg-restorer
- Repositorio con el cargador `model.py`: https://github.com/iksnerd/bg-eval
