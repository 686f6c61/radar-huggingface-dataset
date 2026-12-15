# MrOvkill/t5-small-english-to-lojban

## Resumen

`MrOvkill/t5-small-english-to-lojban` es un modelo de traduccion automatica secuencial (seq2seq) obtenido mediante ajuste fino de `google/flan-t5-small` para traduccion bidireccional entre ingles (`en`) y lojban (`jbo`), una lengua construida con gramatica formal basada en logica de predicados. Lo publica el usuario MrOvkill en Hugging Face bajo licencia Apache 2.0, con un pipeline de `translation` y un total de 78.858.624 parametros.

El modelo incorpora un tokenizador SentencePiece personalizado de 33.981 tokens disenado para la morfologia del lojban (gismu, lujvo, cmavo y cmevla), lo que amplia el vocabulario original de flan-t5-small. Se entreno sobre 90.608 pares bidireccionales no solapados validados con las reglas gramaticales de `camxes.js`, cubriendo mas de 1.104 gismu con al menos 10 apariciones.

Su relevancia es acotada pero clara: es una de las pocas alternativas publicas y con pesos abiertos para traduccion automatica ingles-lojban, un dominio con escasisimos recursos paralelos, y sirve como base para experimentos de procesamiento de lenguas construidas con gramatica formal verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flan-T5-Small (encoder-decoder transformer, `AutoModelForSeq2SeqLM`, `tie_word_embeddings = False`) |
| Parametros totales | 78.858.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (flan-t5-small base soporta 512 tokens; el modelo no declara un valor propio) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF u ONNX) |
| Idiomas soportados | en (ingles), jbo (lojban) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tokenizador | SentencePiece personalizado, `vocab_size = 33.981` |
| Checkpoint publicado | Stage 2 (`checkpoint-9576`) |
| Tamano del repositorio | 0,3 GB |
| Pipeline | translation |
| Modelo base | google/flan-t5-small |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura encoder-decoder de Flan-T5-Small, un transformer seq2seq con embeddings de entrada y salida no atados (`tie_word_embeddings = False`), lo que permite que el embedding de salida se ajuste de forma independiente al vocabulario extendido de lojban. El tokenizador se reemplazo por un SentencePiece ampliado a 33.981 tokens, adaptado a la morfologia del lojban: raices gismu, compuestos lujvo, particulas cmavo y nombres propios cmevla.

El entrenamiento se realizo sobre 90.608 pares ingles-lojban en ambos sentidos, no solapados y validados frente a las reglas de `camxes.js`, con cobertura de 1.104 o mas gismu nucleares apareciendo al menos 10 veces. El checkpoint publicado corresponde a la etapa 2 (`checkpoint-9576`). La model card no documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplico RLHF o DPO; al tratarse de un ajuste fino supervisado de un seq2seq, lo esperable es entrenamiento supervisado clasico, pero el dato no se declara explicitamente.

## Capacidades

- Traduccion bidireccional ingles a lojban y lojban a ingles mediante prefijos de tarea explicitos: `Translate English to Lojban: <texto>` y `Translate Lojban to English: <texto>`.
- Generacion seq2seq con decodificacion por busqueda (la model card recomienda `num_beams=4` con `early_stopping=True`).
- Manejo de morfologia lojban especifica (gismu, lujvo, cmavo, cmevla) gracias al tokenizador personalizado.
- Generacion de hasta 128 tokens nuevos por defecto en los ejemplos de la model card (`max_new_tokens=128`).
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica y articulos divulgativos al lojban: el modelo acepta textos en ingles con el prefijo de tarea y devuelve lojban; util para proyectos de localizacion de contenido hacia lenguas construidas, donde apenas existen traductores publicos.
- Normalizacion y traduccion de frases de ejemplo para cursos de lojban: se pueden generar pares ingles-lojban de forma masiva para alimentar materiales didacticos, con validacion posterior mediante `camxes` o `ilmentufa`.
- Construccion de corpus paralelos aumentados: el modelo permite traducir frases cortas en ambos sentidos para ampliar datasets de entrenamiento de otros sistemas de traduccion hacia lojban, siempre que se filtre la salida con un parser gramatical.
- Prototipado de interfaces conversacionales en lojban: con frases cortas y prefijos de tarea, se puede integrar en un chatbot que traduzca la entrada del usuario a ingles, procese la respuesta con otro sistema y la traduzca de vuelta a lojban.
- Validacion de gramatica asistida: al traducir lojban a ingles y comprobar la salida con un parser PEG (`camxes.js` o `ilmentufa`), el modelo sirve como primera pasada para detectar frases mal formadas en un corpus.
- Investigacion sobre lenguas construidas: el modelo es una linea base reproducible (licencia Apache 2.0, pesos abiertos, 78,9 M de parametros) para comparar estrategias de tokenizacion y ajuste fino en dominios de bajos recursos.
- Traduccion de nombres y terminos tecnicos: el tokenizador ampliado con cmevla permite transliterar nombres propios al lojban en tareas de localizacion de software.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como BLEU, chrF, MMLU ni evaluaciones comparativas frente a otros sistemas de traduccion a lojban.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,32 GB de pesos (78,9 M de parametros), mas el overhead de activaciones y del tokenizador; en la practica cabe en cualquier GPU con 1-2 GB de VRAM.
- VRAM estimada en FP16/BF16: alrededor de 0,16 GB de pesos, con margen amplio en GPUs de gama baja.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencias de decenas a cientos de milisegundos por frase corta. En GPU, cualquier RTX 3060 o superior, T4, A100 o H100 lo ejecuta sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, incluso integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (metodo documentado en la model card); no se publican pesos GGUF, por lo que llama.cpp y Ollama no son aplicables sin conversion previa. vLLM y TGI soportan modelos seq2seq T5, aunque no hay configuracion publicada para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con `num_beams=4` y `max_new_tokens=128` en CPU, la generacion es del orden de segundos por frase, y en GPU del orden de decenas de milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MrOvkill/t5-small-english-to-lojban | 78,9 M | no disponible (base 512) | en, jbo | Apache 2.0 | Hugging Face, safetensors |
| google/flan-t5-small | 77 M aprox. | 512 | multilingue (sin lojban) | Apache 2.0 | Hugging Face |
| google-t5/t5-small | 60 M aprox. | 512 | multilingue (sin lojban) | Apache 2.0 | Hugging Face |
| Otros traductores en-lojban publicos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas especificas de traduccion a lojban no esta disponible en la informacion proporcionada. Frente a los modelos base de la familia T5, la diferencia principal es el tokenizador personalizado de 33.981 tokens y el ajuste fino sobre 90.608 pares bilingues; el resto de la arquitectura y el tamano son practicamente identicos a flan-t5-small.

## Limitaciones y advertencias

- Las salidas se generan de forma estadistica y no garantizan pasar las comprobaciones gramaticales estrictas de `camxes` en todas las entradas; se recomienda validacion posterior con `camxes` o `ilmentufa`.
- Las estructuras complejas (bridi anidados, fu'ivla poco frecuentes o discursos largos con multiples clausulas) pueden requerir busqueda por haces (`num_beams=4`) y aun asi producir errores.
- El contexto efectivo es limitado (heredado de flan-t5-small, 512 tokens); no es adecuado para documentos largos sin troceado previo.
- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre un corpus de 90.608 pares, la cobertura lexica fuera de los 1.104 gismu nucleares puede ser baja.
- Riesgo de alucinacion en terminos y construcciones poco representadas en el corpus de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no hay restricciones adicionales documentadas.
- Para produccion: el modelo es pequeno (78,9 M de parametros) y su calidad en lojban dependera fuertemente de la validacion gramatical externa; conviene tratarlo como componente de un pipeline con verificacion, no como traductor autonomo de alta fiabilidad.
- El repositorio tiene muy poca traccion (75 descargas, 1 like en el momento de la consulta), por lo que no hay evidencia comunitaria extensa sobre su comportamiento en dominios diversos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrOvkill/t5-small-english-to-lojban
- Modelo base: https://huggingface.co/google/flan-t5-small
- Dataset de entrenamiento: https://huggingface.co/datasets/MrOvkill/english-to-lojban
- Validador gramatical camxes.js: no disponible en la informacion proporcionada (referenciado en la model card)
- Parser ilmentufa: no disponible en la informacion proporcionada (referenciado en la model card)
