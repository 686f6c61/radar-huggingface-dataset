# Helsinki-NLP/opus-mt-az-en

## Resumen

`Helsinki-NLP/opus-mt-az-en` es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo Language Technology de la Universidad de Helsinki. Traduce de azerbaiyano (escritura latina, `aze_Latn`) a ingles (`eng`) y forma parte de la familia de modelos OPUS-MT entrenados en el marco del Tatoeba Challenge.

Se trata de un transformer encoder-decoder con atencion ("transformer-align") de aproximadamente 56,6 millones de parametros, con preprocesado basado en normalizacion y SentencePiece con vocabularios de 12.000 unidades compartidas (`spm12k,spm12k`). Es un modelo bilingue y unidireccional: no soporta otras direcciones ni idiomas distintos del par azerbaiyano-ingles.

Su relevancia practica radica en la licencia Apache 2.0, el despliegue ligero en CPU o GPU de gama baja y su buen rendimiento en el conjunto de evaluacion Tatoeba (31,9 BLEU y 0,490 chrF), lo que lo convierte en una opcion utilizable en produccion para traduccion de bajo recurso donde pocas alternativas abiertas existen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con atencion (tipo "transformer-align" de Marian) |
| Parametros totales | 56.609.528 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no especificada en la model card; modelos Marian de este tipo usan ventanas cortas por segmento) |
| Tipos de cuantizacion | No disponible explicitamente; los pesos se distribuyen en safetensors, PyTorch y TensorFlow, convertibles a int8/GGUF con herramientas externas |
| Idiomas soportados | Azerbaiyano (`az`, `aze_Latn`) como origen; ingles (`en`, `eng`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow (repo de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer seq2seq con encoder y decoder, entrenado con el pipeline de OPUS-MT. El preprocesado combina normalizacion de texto y tokenizacion SentencePiece con vocabularios de 12.000 tokens (`spm12k,spm12k`). La variante "transformer-align" emplea una alineacion guiada entre origen y destino durante el entrenamiento para mejorar la calidad en pares de bajo recurso.

Los datos de entrenamiento provienen de los corpus paralelos aggregados en OPUS para el par azerbaiyano-ingles, en el contexto del Tatoeba Challenge (modelo entrenado el 2020-06-16). No se detallan en la model card el numero exacto de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Traduccion de texto de azerbaiyano a ingles, en modo texto plano, mediante la tarea `translation` / `text2text-generation`.
- Procesamiento a nivel de frase o de segmento corto, coherente con el entrenamiento en corpus paralelos de OPUS.
- Normalizacion y tokenizacion incluidas en el propio modelo (SentencePiece integrado en el tokenizer de `transformers`).
- No soporta tool calling ni function calling.
- No soporta comportamiento de agente ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni capacidades de vision o audio.
- Capacidades multilingues limitadas al par `az` -> `en`; no es un modelo multilingue general.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir frases y parrafos cortos de azerbaiyano a ingles para publicar manuales o notas en ingles sin necesidad de traductores humanos, gracias a su licencia Apache 2.0 que permite uso comercial.
- Localizacion de interfaces y contenido web: integracion en pipelines de i18n para convertir cadenas de recursos y textos de producto desde el azerbaiyano al ingles con baja latencia en CPU.
- Analisis de contenido en redes sociales y prensa: traduccion automatica de comentarios o titulares en azerbaiyano para posterior procesamiento en ingles (clasificacion, analisis de sentimiento) con modelos de NLP que solo soportan ingles.
- Investigacion linguistica y creacion de corpus: generacion de traducciones sinteticas para ampliar datos paralelos en un idioma de bajo recurso, junto con la posibilidad de fine-tuning sobre datos especificos.
- Atencion al cliente en mercados azerbaiyanos: traduccion automatica de ticket o mensajes entrantes al ingles para agentes o sistemas de soporte que operan en ingles, en despliegues ligeros sin GPU dedicada.
- Busqueda y recuperacion de informacion: integracion en pipelines de indexacion para traducir consultas o documentos en azerbaiyano al ingles antes de la busqueda semantica sobre un indice en ingles.

## Benchmarks y rendimiento

Datos publicados en la model card del autor:

| Testset | BLEU | chr-F | Brevity penalty | Longitud referencia |
|---|---|---|---|---|
| Tatoeba-test.aze.eng | 31,9 | 0,490 | 0,997 | 16.165 |

No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 1-2 GB en FP32 para los 56,6 millones de parametros, y alrededor de 0,5-1 GB en cuantizacion int8.
- Cabe comodamente en GPU consumer de gama baja y media (GTX 1060, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU.
- GPU recomendadas para produccion de bajo coste: T4, L4 o incluso CPU con pocos hilos, dado el reducido tamano del modelo.
- Opciones de despliegue: `transformers` (pipeline de translation), servidores tipo TGI o vLLM adaptados a Marian, y conversion a GGUF para llama.cpp mediante herramientas externas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, el modelo esta pensado para traduccion en tiempo real de segmentos cortos incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Direccion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-az-en (este) | ~56,6 M | az -> en | No disponible | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-az | No disponible | en -> az | No disponible | Apache 2.0 | Hugging Face (modelo hermano de la familia OPUS-MT) |
| NLLB-200 (Meta) | Hasta 54,5 B en la version grande | Multilingue, incluye az-en | No disponible | CC-BY-NC 4.0 | Hugging Face |
| M2M-100 (Meta) | Hasta 12 B | Multilingue, incluye az-en | No disponible | MIT | Hugging Face |

El modelo de este ficha destaca por su tamano minimo y por su licencia Apache 2.0 (la version multilingue NLLB-200 usa CC-BY-NC, no comercial). Frente a M2M-100, es mucho mas ligero pero tambien mas especializado y sin soporte multilingue.

## Limitaciones y advertencias

- Es un modelo unidireccional `az` -> `en`; no sirve para traducir al azerbaiyano ni para otros idiomas.
- Solo cubre el azerbaiyano en escritura latina (`aze_Latn`); variantes en cirilico o arabigo no estan soportadas.
- Entrenado sobre corpus paralelos de OPUS de bajo recurso: la calidad puede caer con jerga tecnica, texto coloquial, dominios especializados o frases muy largas.
- Riesgo de alucinacion: como todo modelo seq2seq, puede producir traducciones fluidas pero incorrectas cuando la entrada es ambigua o poco representada en el entrenamiento.
- La model card no documenta sesgo lingüistico o demografico especifico; como cualquier modelo entrenado en OPUS, puede heredar los sesgos de los corpus de origen.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe revisar las licencias de los corpus subyacentes de OPUS y Tatoeba si pretende redistribuir derivados.
- No incluye mecanismos de seguridad ni moderacion; en produccion se recomienda validacion posterior de las traducciones en dominios sensibles.
- Datos como la longitud de contexto o el tokenizador exacto no estan publicados en la model card; deben verificarse con la configuracion del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-az-en
- OPUS readme (Tatoeba Challenge, aze-eng): https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/aze-eng/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/aze-eng/opus-2020-06-16.zip
- Test set: https://object.pouta.csc.fi/Tatoeba-MT-models/aze-eng/opus-2020-06-16.test.txt
- Scores de evaluacion: https://object.pouta.csc.fi/Tatoeba-MT-models/aze-eng/opus-2020-06-16.eval.txt
- Articulo OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
