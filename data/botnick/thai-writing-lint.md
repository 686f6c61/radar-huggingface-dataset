# botnick/thai-writing-lint

## Resumen

`thai-writing-lint` es una herramienta de evaluación y linting de texto en tailandés publicada por el usuario botnick en Hugging Face. No es un modelo generativo: es un conjunto de detectores en Python puro que analiza respuestas de modelos de lenguaje y cuantifica errores tipicos de escritura en tailandés, como particulas de cortesia duplicadas (`ครับ/ค่ะ`), caracteres corruptos (U+FFFD), palabras en latin pegadas al tailandes, caracteres chinos no solicitados, repeticiones y cortes por limite de tokens.

Su relevancia radica en que estandariza la medicion de fallos que, siendo raros individualmente, degradan la percepcion de naturalidad de un modelo en tailandes a lo largo de miles de respuestas. La herramienta fue el detector usado para medir las cifras de errores publicadas en la model card de Srida v1, congelada por hash. Es util para equipos que evaluan modelos tailandeses y necesitan metricas reproducibles sin GPU.

El repositorio tiene un tamano de 0.0 GB, no requiere modelo ni GPU, depende unicamente de PyThaiNLP y se distribuye bajo licencia Apache 2.0. Soporta tailandes e ingles como idiomas de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Herramienta de linting en Python puro (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no hay pesos; entrada en JSONL y JSON) |

## Arquitectura y entrenamiento

La herramienta no entrena ningun modelo. Se compone de un conjunto de detectores deterministas escritos en Python que operan sobre texto. La segmentacion a nivel de palabra usa PyThaiNLP con el motor `newmm`, y aplica mascaras para excluir codigo, citas, corchetes, tablas y lineas de dialogo del juicio del linter. Cada detector fue ajustado hasta no marcar ningun texto correcto de un conjunto privado de casos similares, y el coste en recall se midio manualmente.

El diseno es consciente del prompt: si el usuario pidio chino, una leccion sobre particulas, una plantilla de carta o un dialogo, los detectores correspondientes se desactivan. Requiere Python 3.9 o superior; se probo con Python 3.12 y PyThaiNLP 5.4.1. El primer arranque tarda unos segundos mientras PyThaiNLP carga su diccionario. La salida puede exportarse a JSONL con `--json OUT.jsonl`.

## Capacidades

- Deteccion de `slash_particle`: particulas de cortesia escritas como par (`ครับ/ค่ะ`) en la voz del propio modelo.
- Deteccion de `mixed_particles`: uso simultaneo de `ครับ` y `ค่ะ/คะ` en la voz del modelo.
- Deteccion de `broken_char`: caracter U+FFFD (`�`), tipico de errores de decodificacion a nivel de byte.
- Deteccion de `glued_latin`: latin no ingles pegado al tailandes (`phù hợpกับ`) o palabras funcionales inglesas pegadas (`กาแฟเย็นandขนม`); permite nombres propios, acronimos y terminos ingleses (`ใช้Pythonเขียน`).
- Deteccion de `chinese`: caracteres chinos no solicitados por el usuario.
- Deteccion de `other_script`: otros alfabetos extranjeros (cirilico, arabe, hangul, vietnamita).
- Deteccion de `thai_in_english`: tramos largos de tailandes dentro de una respuesta en ingles.
- Deteccion de `doubled_word`: palabra repetida por error (el detector sobrecuenta; hay que revisar las coincidencias).
- Deteccion de `repetition_loop`: la respuesta se repite a si misma.
- Deteccion de `reasoning_leak`: etiquetas think o preambulo de razonamiento en la respuesta.
- Deteccion de `cut_off`: corte por limite de tokens (`finish == length`).
- Deteccion de `early_stop`: final en `:`, bloque de codigo sin cerrar, corchete abierto o elemento de lista vacio.
- Deteccion de `empty`: respuesta vacia.
- Calculo de la tasa de fallos por cada 100 respuestas.
- Integracion con cualquier cliente compatible con OpenAI: se mapea `choices[0].message.content` a `content` y `choices[0].finish_reason` a `finish`.

## Casos de uso

- Evaluacion de modelos tailandeses: procesar lotes de respuestas generadas por un LLM en tailandes y obtener la tasa de fallos por cada 100 respuestas, lo que permite comparar versiones o checkpoints con una metrica reproducible.
- Control de calidad en pipelines de generacion: integrar el linter como paso posterior a la inferencia para marcar respuestas con caracteres corruptos o particulas duplicadas antes de que lleguen al usuario.
- Monitorizacion de regresiones tras fine-tuning: ejecutar el linter sobre un conjunto fijo de prompts antes y despues de un ajuste para detectar si el modelo ha empezado a mezclar particulas o a colar chino.
- Deteccion de fugas de razonamiento: identificar respuestas que exponen etiquetas think o preambulos de razonamiento, util en despliegues donde el razonamiento interno no debe mostrarse.
- Diagnostico de truncamientos: usar el campo `finish` para separar respuestas cortadas por limite de tokens de respuestas completas, y ajustar `max_tokens` en consecuencia.
- Validacion de respuestas multilingues: con prompts marcados como `bi` o `en`, verificar que el modelo respeta el idioma solicitado y no introduce tramos de tailandes en respuestas en ingles.
- Investigacion sobre calidad linguistica: cuantificar que fallos concretos comete un modelo en tailandes para orientar datos de entrenamiento o preferencias en RLHF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni modelo: es Python puro con una unica dependencia (PyThaiNLP).
- CPU suficiente para procesar lotes de respuestas; el primer arranque tarda unos segundos por la carga del diccionario de PyThaiNLP.
- Python 3.9 o superior (probado con 3.12 y PyThaiNLP 5.4.1).
- Despliegue mediante linea de comandos (`python -m thai_writing_lint`) o invocacion directa sobre un texto con `--text`.
- Latencia y throughput: no disponibles; dependen del tamano del lote y del hardware de CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada herramientas comparables de linting especifico para tailandes.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, solo evalua respuestas existentes.
- El detector `doubled_word` sobrecuenta; sus coincidencias deben revisarse manualmente.
- Sin fichero de prompts, todas las respuestas se juzgan como chat en tailandes, por lo que las exenciones dependientes de la pregunta (chino solicitado, lecciones sobre particulas, plantillas de carta) no se aplican.
- Los detectores se ajustaron para no marcar textos correctos similares, lo que reduce el recall; el coste se midio a mano y puede variar en dominios no vistos.
- La segmentacion depende de PyThaiNLP (`newmm`); cambios de version del diccionario pueden alterar resultados.
- Solo cubre tailandes e ingles; no evalua otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias de exactitud en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes, sin validacion externa conocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/botnick/thai-writing-lint
- Model card de Srida v1 (referencia de medicion): https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- README en tailandes: README.th.md (dentro del repositorio)
- PyThaiNLP: no disponible enlace directo en la informacion proporcionada
