# MrOvkill/t5-small-english-to-lojban

## Resumen

`MrOvkill/t5-small-english-to-lojban` es un modelo de traduccion automatica secuencia-a-secuencia obtenido por ajuste fino (fine-tuning) de `google/flan-t5-small`, publicado por el usuario MrOvkill en Hugging Face. Su proposito es la traduccion bidireccional entre ingles (`en`) y lojban (`jbo`), una lengua construida de gramatica formal basada en logica de predicados. El modelo parte de un backbone T5 de 78.858.624 parametros (segun los pesos en safetensors) y sustituye el tokenizador original por un SentencePiece ampliado con un vocabulario de 33.981 tokens, adaptado a la morfologia del lojban (gismu, lujvo, cmavo y cmevla).

La relevancia de este modelo es acotada pero clara: el lojban carece de recursos de traduccion automatica de calidad y la mayoria de los modelos multilingues generales lo ignoran o lo tratan de forma deficitaria. Un modelo pequeno y especializado, con licencia Apache 2.0 y un repositorio de apenas 0,3 GB, es facil de desplegar en CPU o en GPUs de consumo y sirve como herramienta de nicho para la comunidad de hablantes y entusiastas de lenguas construidas.

Se trata de un modelo reciente y de muy baja adopcion: en el momento de redactar esta ficha registra 0 descargas y 0 likes, por lo que no existe validacion independiente de su calidad. Toda la informacion tecnica procede de su model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5 / Flan-T5-Small, `AutoModelForSeq2SeqLM`) |
| Parametros totales | 78.858.624 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (T5 admite entradas relativamente cortas; la model card no fija un limite explicito) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion a fp16, int8 e int4 mediante herramientas externas) |
| Idiomas soportados | ingles (`en`) y lojban (`jbo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 33.981 tokens (SentencePiece ampliado) |
| Checkpoint | Stage 2 (`checkpoint-9576`) |
| Tamano del repositorio | 0,3 GB |
| Modelo base | `google/flan-t5-small` |

## Arquitectura y entrenamiento

El modelo es un T5 estandar en configuracion small, con encoder y decoder transformer y atencion completa. Un detalle relevante es que la model card indica `tie_word_embeddings = False`, es decir, las matrices de embedding de entrada y de salida no estan compartidas, algo que se aparta de la configuracion habitual de T5 y que explica en parte el recuento de parametros. El tokenizador se sustituyo por un SentencePiece de 33.981 entradas disenado para cubrir la morfologia del lojban.

El entrenamiento se realizo sobre un corpus de 90.608 pares bidireccionales ingles-lojban no solapados, validados contra las reglas gramaticales de `camxes.js`. El corpus cubre mas de 1.104 gismu (raices semanticas) con al menos 10 ocurrencias cada uno. La model card no detalla el numero total de tokens vistos, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; en un modelo de traduccion seq2seq de este tamano lo habitual es un entrenamiento supervisado puro. El checkpoint publicado corresponde a la etapa 2 (`checkpoint-9576`).

## Capacidades

- Traduccion ingles a lojban y lojban a ingles mediante prefijos de tarea explicitos: `Translate English to Lojban:` y `Translate Lojban to English:`.
- Generacion seq2seq con decodificacion por beam search (`num_beams=4`) recomendada por el autor para mejorar la calidad.
- Manejo de morfologia lojban especifica (gismu, lujvo, cmavo, cmevla) gracias al tokenizador especializado.
- Traduccion de frases y oraciones cortas o de complejidad moderada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento explicito ni de vision ni audio.
- Capacidad multilingue limitada estrictamente a los dos idiomas de entrenamiento.

## Casos de uso

- Traduccion de documentacion y materiales didacticos de lojban al ingles para la comunidad de hablantes: el modelo traduce fragmentos de texto y permite revisar traducciones existentes, con validacion posterior mediante un parser como `camxes`.
- Generacion de pares de ejemplo para aprendizaje del lojban: dado un enunciado en ingles, el modelo produce su equivalente en lojban y sirve como material de practica para estudiantes.
- Preprocesamiento en pipelines de corpus: traduccion masiva de frases inglesas a lojban para construir o ampliar datasets de lenguas construidas.
- Herramienta de asistencia en edicion: traduccion borrador que un hablante humano revisa y corrige, aprovechando la baja latencia de un modelo de 79 millones de parametros.
- Experimentacion academica en traduccion automatica de lenguas de bajos recursos: el modelo sirve como linea base reproducible para comparar tecnicas de aumentacion de datos o tokenizacion.
- Despliegue local en entornos sin GPU: al ocupar 0,3 GB, puede ejecutarse en CPU o en portatiles para tareas de traduccion puntuales sin depender de servicios en la nube.
- Integracion en aplicaciones de chat o bots para la comunidad lojban: traduccion en tiempo real de mensajes entre usuarios angloparlantes y lojbanoparlantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como BLEU, chrF, MMLU, HumanEval ni GSM8K, ni comparaciones cuantitativas con otros sistemas de traduccion a lojban.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB (los pesos ocupan unos 315 MB).
- En fp16: alrededor de 0,16 GB; en int8: unos 0,08 GB; en int4: unos 0,04 GB, aunque estas cifras son estimaciones a partir del recuento de parametros y no aparecen en la model card.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4060 o superior ofrece margen de sobra. Tambien funciona en A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe holgadamente en cualquier GPU de consumo, incluida una GTX 1650 de 4 GB, y en CPU.
- Opciones de despliegue: `transformers` (referencia del autor), y por compatibilidad de arquitectura T5, herramientas como `llama.cpp` (si se convierte a GGUF), ONNX Runtime o TorchScript. No se documenta soporte especifico para vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por frase en GPU y de decenas a cientos de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `MrOvkill/t5-small-english-to-lojban` | 78,9 M | no disponible | en, jbo | Apache 2.0 | Especializado en lojban, tokenizador adaptado |
| `google/flan-t5-small` (base) | ~77 M | 512 tokens (configuracion T5 tipica) | multilingue limitado | Apache 2.0 | Modelo general; no traduce lojban de forma fiable |
| `Helsinki-NLP/opus-mt-en-*` | variable (~70-80 M) | ~512 tokens | pares de idiomas | Apache 2.0 / CC-BY | Familia de traduccion; no cubre lojban |
| Modelos multilingues grandes (p. ej. NLLB-200) | 600 M - 54 B | 512-1024 tokens | 200 idiomas | CC-BY-NC | No incluye lojban entre sus idiomas |

No se dispone de datos de rendimiento comparativo entre estos modelos para el par ingles-lojban, ya que no existen benchmarks publicos para esa direccion.

## Limitaciones y advertencias

- La model card advierte de que las salidas se generan estadisticamente y no garantizan pasar las comprobaciones gramaticales estrictas de `camxes` en todas las entradas.
- Las estructuras complejas (bridi anidados, fu'ivla poco frecuentes, discursos largos con multiples clausulas) pueden requerir beam search o validacion posterior con un parser PEG como `camxes` o `ilmentufa`.
- Riesgo de alucinacion y de traducciones gramaticalmente plausibles pero semanticamente incorrectas, especialmente fuera del dominio del corpus de entrenamiento.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un corpus limitado, puede reflejar los sesgos de las fuentes de datos originales.
- Limitacion de contexto: al derivar de T5, la longitud de entrada efectiva es corta; textos largos deben dividirse en fragmentos.
- Cobertura limitada a dos idiomas; no es un modelo multilingue general.
- Adopcion practicamente nula (0 descargas, 0 likes) y sin evaluacion independiente: la calidad real no esta verificada por terceros.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la calidad ni sobre la idoneidad para produccion.
- Al ser un modelo de 79 millones de parametros, su capacidad de generalizacion es limitada en comparacion con modelos de traduccion de mayor tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrOvkill/t5-small-english-to-lojban
- Modelo base: https://huggingface.co/google/flan-t5-small
- Dataset de entrenamiento: https://huggingface.co/datasets/MrOvkill/english-to-lojban
- Validador gramatical camxes.js: no disponible en la informacion proporcionada
- Parser ilmentufa: no disponible en la informacion proporcionada
