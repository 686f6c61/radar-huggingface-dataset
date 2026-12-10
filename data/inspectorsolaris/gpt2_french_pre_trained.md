# inspectorsolaris/gpt2_french_pre_trained

## Resumen

French GPT-2 es un modelo de lenguaje causal en frances derivado de GPT-2 small, desarrollado por el usuario de Hugging Face inspectorsolaris. Se trata de un ajuste fino (continued training) sobre texto de Reddit en frances, partiendo del modelo `inspectorsolaris/gpt2_french`, que a su vez se entreno sobre subtitulos. El checkpoint publico corresponde a la "parte 4" de una serie de cuatro etapas de entrenamiento realizadas entre el 24 y el 27 de mayo de 2021, y en enero de 2026 se anadio una conversion a safetensors del checkpoint archivado.

El modelo mantiene la arquitectura original de GPT-2 small: 12 capas, 12 cabezas de atencion, 137 millones de parametros y una ventana de contexto de 1.024 tokens. Su relevancia actual es principalmente historica y de investigacion: documenta un experimento temprano de adaptacion de GPT-2 al frances con datos informales de foros, y ofrece un punto de comparacion frente a otros GPT-2 en frances como belgpt2 o gpt2-french-small.

No es un modelo pensado para produccion. La model card lo describe explicitamente como destinado al estudio historico y a la completacion de texto exploratoria en frances, con outputs potencialmente repetitivos, inexactos o inapropiados, y sin ninguna evaluacion de seguridad publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small) |
| Parametros totales | 137.022.720 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a FP16, INT8 o GGUF no documentada por el autor) |
| Idiomas soportados | frances (fr) |
| Licencia | no disponible |
| Formato de pesos | safetensors (conversion anadida en enero de 2026); repo de 2,6 GB |
| Capas | 12 |
| Cabezas de atencion | 12 |
| Tokenizer | fast tokenizer, identico al del modelo de subtitulos |
| Libreria | transformers (PyTorch) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la configuracion estandar de GPT-2 small: 12 capas, 12 cabezas de atencion, embedding de 768 dimensiones (segun la configuracion de GPT-2 small) y contexto de 1.024 tokens. No incorpora innovaciones arquitectonicas: es una adaptacion por continued training del modelo base `inspectorsolaris/gpt2_french`.

El entrenamiento consistio en cuatro etapas de continued training sobre texto de Reddit en frances, completadas entre el 24 y el 27 de mayo de 2021. La model card indica que la revision de partida exacta, el export de Reddit, el preprocesamiento, los splits y la receta completa de entrenamiento no estan documentados en el repositorio publico. Tampoco se documenta el uso de RLHF, DPO ni ninguna fase de alineacion. La unica metrica de evaluacion publicada es un bits per byte (BPB) retrospectivo sobre prosa francesa de FLORES-200.

## Capacidades

- Generacion de texto causal en frances: completacion de prompts y continuacion de frases.
- Completacion de texto corto y conversacional, con estilo propio de texto de foro.
- Modelo base (no instruido): no sigue instrucciones de forma fiable ni mantiene rol de asistente.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo thinking.
- Multilingue limitado: declarado unicamente para frances; el vocabulario heredado de GPT-2 incluye tokens en ingles, pero no se documenta calidad en otros idiomas.

## Casos de uso

- Estudio historico de adaptaciones tempranas de GPT-2 al frances: util para analizar como evoluciono el continued training sobre datos informales antes de la generalizacion de los LLM multilingues.
- Completacion de texto exploratoria en frances: generar continuaciones de frases para experimentos de linguistica computacional o demos de generacion de texto.
- Baseline de comparacion en investigacion: sirve como referencia de BPB frente a belgpt2, gpt2-french-small o GPT-2 original en tareas de modelado de lenguaje frances.
- Generacion de datos sinteticos de baja calidad para pruebas de pipelines: util para validar infraestructura de inferencia (transformers, TGI) sin coste de modelos grandes.
- Reproduccion de experimentos academicos: permite replicar la evaluacion de BPB sobre FLORES-200 con el procedimiento descrito en la model card.
- Prototipado de interfaces de autocompletado en frances para entornos controlados, asumiendo revision humana obligatoria por la baja fiabilidad del modelo.

## Benchmarks y rendimiento

Evaluacion retrospectiva de bits per byte (BPB) sobre las primeras dos palabras de 256 frases del split `devtest` de FLORES-200 en frances (38.874 bytes UTF-8 puntuados con el tokenizer de cada modelo; seleccion con `random.Random(2021)`):

| Checkpoint | Ano | Bits per byte (menor es mejor) |
|---|---|---:|
| dbddv01/gpt2-french-small | 2021 | 1,258 |
| French GPT-2 continued on Reddit (este modelo) | 2021 | 1,387 |
| antoinelouis/belgpt2 | 2020 | 1,456 |
| openai-community/gpt2 | 2019 | 2,123 |
| French GPT-2 on subtitles (modelo base) | 2021 | 2,562 |

La model card indica que este checkpoint usa un 34,6 % menos de bits por byte que el GPT-2 original. La perplejidad archivada de 6,5502 proviene de un split y procedimiento de evaluacion no documentados. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 550 MB de pesos (137 M de parametros), mas overhead de activaciones y KV cache; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en FP16: aproximadamente 275 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GTX 1650 son suficientes. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en Raspberry Pi y dispositivos moviles con suficiente memoria.
- Opciones de despliegue: transformers (PyTorch), text-generation-inference (TGI, etiqueta presente en el repo), llama.cpp u Ollama si se genera una conversion a GGUF (no publicada por el autor), ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB en FLORES-200 fr | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inspectorsolaris/gpt2_french_pre_trained | 137 M | 1.024 | 1,387 | no disponible | Hugging Face (438 descargas) |
| dbddv01/gpt2-french-small | ~124 M (GPT-2 small) | 1.024 | 1,258 | no disponible | Hugging Face |
| antoinelouis/belgpt2 | ~124 M (GPT-2 small) | 1.024 | 1,456 | no disponible | Hugging Face |
| openai-community/gpt2 | 124 M | 1.024 | 2,123 | MIT (segun el repo original de OpenAI) | Hugging Face |

En la metrica de BPB, el modelo queda por detras de gpt2-french-small y por delante de belgpt2 y del GPT-2 original. La comparativa se limita a esta unica metrica porque no hay benchmarks estandar publicados para este checkpoint.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones y puede generar contenido repetitivo, incoherente o inapropiado; la propia model card lo advierte.
- Sesgos: entrenado sobre texto de Reddit, puede reproducir sesgos y lenguaje inseguro propios de foros.
- Riesgo de alucinacion: alto en contextos factuales; no es un modelo adecuado para responder preguntas.
- Contexto muy limitado (1.024 tokens) para estandares actuales.
- Solo frances declarado; no se documenta calidad en otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial; tratar como restringido hasta verificacion.
- Receta de entrenamiento no documentada: no se conocen los datos exactos, el preprocesamiento ni los splits, lo que limita la reproducibilidad.
- Sin evaluacion de seguridad ni validacion en produccion publicadas.
- El checkpoint es de 2021 y esta archivado; no se esperan actualizaciones funcionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inspectorsolaris/gpt2_french_pre_trained
- Modelo base (subtitulos): https://huggingface.co/inspectorsolaris/gpt2_french
- Configuracion de la primera ejecucion en Reddit: https://huggingface.co/inspectorsolaris/gpt2_french_pre_trained/blob/a5017f1082f377ef4751367794341dd347681be4/config.json
- Commit de la parte 4: https://huggingface.co/inspectorsolaris/gpt2_french_pre_trained/commit/e3dfc872605c180df2a4a396bf27d1ef4a0b4cef
- Resultados de evaluacion archivados: https://huggingface.co/inspectorsolaris/gpt2_french_pre_trained/blob/main/eval_results.txt
- Texto de test FLORES-200 (fra_Latn devtest): https://huggingface.co/datasets/DGME/FLORES-200/blob/8a8758a392e429432f6e95fcac1445550a4d3ccd/devtest/fra_Latn.devtest
- Modelo comparable gpt2-french-small: https://huggingface.co/dbddv01/gpt2-french-small/tree/51c4f88560f700467bf47a8c137741c0d18e753c
- Modelo comparable belgpt2: https://huggingface.co/antoinelouis/belgpt2/tree/9719d3c9d8ce143c6820fe83195a2b103288baa7
- GPT-2 original: https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e
