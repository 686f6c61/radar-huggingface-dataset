# KhalilSid2000/darija-bert-opus-coherence-l1-v2

## Resumen

`darija-bert-opus-coherence-l1-v2` es un modelo de tipo encoder-decoder para generacion texto-a-texto publicado por el usuario KhalilSid2000 en Hugging Face. Los metadatos del Hub indican 228.572.416 parametros y un tamano de repositorio de 0,9 GB en formato safetensors, compatible con la libreria `transformers` y con endpoints de inferencia. El nombre sugiere un ajuste fino orientado a darija (arabe marroqui) y a coherencia en el nivel 1, aunque la model card no documenta ni el modelo base ni el dataset empleado.

El modelo se ha entrenado con el `Trainer` de Transformers durante 10 epocas, con una tasa de aprendizaje de 8e-05, batch de 16 en entrenamiento y 32 en evaluacion, y scheduler lineal con 1218 pasos de calentamiento. La evaluacion declarada por el autor reporta una perdida de 1,7243, un ChrF de 46,5333 y un BLEU de 27,4542 sobre el conjunto de evaluacion. No hay informacion sobre licencia, idiomas soportados ni resultados de benchmarks estandar, y el repositorio registra cero descargas y cero likes en el momento de la consulta.

Su relevancia es limitada pero concreta: es un checkpoint pequeno (228 M de parametros) de generacion de texto en un dominio linguistico poco cubierto (darija), utilizable en entornos con recursos moderados. La ausencia de documentacion sobre modelo base, datos y licencia obliga a tratarlo como un artefacto experimental que requiere validacion propia antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (transformers, text2text-generation) |
| Parametros totales | 228.572.416 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (el nombre del modelo sugiere darija) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,9 GB |
| Libreria | transformers |
| Pipeline declarado | No disponible |
| Version de Transformers usada en entrenamiento | 5.24.1 |
| Version de PyTorch | 2.14.1+cu130 |
| Version de Datasets | 5.0.1 |
| Version de Tokenizers | 0.23.3 |

## Arquitectura y entrenamiento

La arquitectura es encoder-decoder, segun los tags del Hub (`encoder-decoder`, `text2text-generation`). El nombre del checkpoint apunta a una base tipo BERT, pero la model card no identifica el modelo base: el campo de procedencia aparece vacio ("fine-tuned version of [](https://huggingface.co/) on the None dataset"). Con 228.572.416 parametros, el modelo se situa en la franja de los encoder-decoder de tamano medio, adecuado para tareas de traduccion, normalizacion o reescritura de texto.

El entrenamiento se realizo con `Trainer` de Transformers, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal con 1218 pasos de calentamiento, 10 epocas, semilla 42 y precision mixta nativa (AMP). El registro de pasos indica 2437 pasos por epoca y 24370 pasos totales. La perdida de entrenamiento desciende de 2,0604 en la epoca 1 a 0,2224 en la epoca 10, mientras que la perdida de validacion alcanza su minimo en la epoca 4 (1,4117) y sube hasta 1,7243 en la epoca 10, lo que indica sobreajuste a partir de la epoca 5. Las metricas de generacion (ChrF y BLEU) se estancan entre las epocas 6 y 10 (ChrF 46,27-46,58; BLEU 27,45-27,75), por lo que el checkpoint final no mejora de forma apreciable respecto a epocas intermedias. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto condicionada a una entrada (text2text-generation), orientada a tareas de reescritura, normalizacion o traduccion segun el nombre del checkpoint.
- Ajuste fino sobre un corpus no identificado; la model card no describe el dataset ni el dominio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el nombre sugiere darija como idioma objetivo, sin confirmacion en la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints de inferencia del Hub (`endpoints_compatible`).

## Casos de uso

- Normalizacion de texto en darija: el modelo puede reescribir o estandarizar frases en arabe marroqui dentro de un pipeline de preprocesado, aprovechando su salida texto-a-texto y su tamano reducido para ejecucion en CPU o GPU de gama media.
- Traduccion o parafraseo de dominio acotado: con un BLEU de 27,45 y un ChrF de 46,53 en el conjunto de evaluacion del autor, es util como base para experimentos de traduccion entre darija y otro idioma, siempre que se valide con un corpus propio.
- Generacion de titulares o resumenes cortos: al ser un encoder-decoder de 228 M de parametros, encaja en tareas de resumen extractivo/abstractivo de frases breves con latencia baja en hardware modesto.
- Prototipado de investigacion en NLP para darija: sirve como punto de partida para comparar tecnicas de ajuste fino o de aumento de datos en un idioma con pocos recursos, dado su bajo coste de inferencia.
- Correccion o reformulacion de consultas en un asistente conversacional de nicho: puede integrarse como etapa de reescritura previa a un modelo mayor, reduciendo ruido en la entrada.
- Evaluacion de pipelines de generacion: su tamano (0,9 GB en safetensors) permite desplegarlo en entornos de CI para pruebas de integracion de modelos de traduccion o reescritura sin consumir recursos de GPU dedicada.
- Generacion de datos sinteticos de bajo coste: puede producir variantes de frases para aumentar corpus de darija, con revision humana posterior dada la ausencia de garantias de calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluacion propio, no benchmarks estandar):

| Metrica | Valor |
|---|---|
| Loss (evaluacion, epoca 10) | 1,7243 |
| ChrF | 46,5333 |
| BLEU | 27,4542 |

Evolucion por epoca segun la model card:

| Epoca | Training Loss | Validation Loss | ChrF | BLEU |
|---|---|---|---|---|
| 1 | 2,0604 | 1,8230 | 32,1309 | 14,5445 |
| 2 | 1,6321 | 1,5382 | 40,0144 | 18,8518 |
| 3 | 1,2487 | 1,4280 | 42,7595 | 23,5715 |
| 4 | 1,0161 | 1,4117 | 44,7609 | 24,9943 |
| 5 | 0,7944 | 1,4291 | 46,2443 | 26,6869 |
| 6 | 0,6188 | 1,4809 | 46,2751 | 27,4457 |
| 7 | 0,4939 | 1,5490 | 46,3948 | 27,4960 |
| 8 | 0,3585 | 1,6207 | 46,2095 | 27,7502 |
| 9 | 0,2751 | 1,6833 | 46,5772 | 27,4516 |
| 10 | 0,2224 | 1,7243 | 46,5333 | 27,4542 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El campo `results` del model-index esta vacio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo de pesos (228,6 M de parametros), mas overhead de activaciones y KV cache; en torno a 1,5-2 GB en funcion de la longitud de secuencia.
- VRAM estimada en fp16/bf16: aproximadamente 0,46 GB de pesos, con un total practico de 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, RTX 4090). En entornos de servidor, A100, H100 o L4 estan sobradamente dimensionadas y el modelo no las aprovechara por su tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna; tambien es viable en CPU para cargas de baja concurrencia.
- Opciones de despliegue: `transformers` (pipeline text2text-generation), endpoints de inferencia de Hugging Face (tag `endpoints_compatible`), TorchServe o FastAPI con `transformers`. No se documentan conversiones a GGUF, por lo que llama.cpp u Ollama requeririan conversion previa y no estan verificados.
- Latencia y throughput estimados: no disponibles. Con 228 M de parametros y batch pequeno, se espera latencia de decenas de milisegundos por frase en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: la model card no identifica el modelo base, no declara licencia ni idiomas, y no hay benchmarks estandar. A modo orientativo, se compara con encoder-decoder de tamano comparable, aunque las cifras de rendimiento de este checkpoint no son directamente equiparables:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| darija-bert-opus-coherence-l1-v2 | 228,6 M | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) | Encoder-decoder, BLEU 27,45 y ChrF 46,53 en evaluacion propia |
| mT5-base | ~580 M | 512 tokens (configuracion tipica) | Apache 2.0 | Hugging Face | Multilingue, 101 idiomas, base solida para ajuste en darija |
| MarianMT (variantes de traduccion) | ~70-300 M | 512 tokens (configuracion tipica) | Apache 2.0 / MIT segun variante | Hugging Face | Especificos por par de idiomas, entrenados en corpus paralelos |
| BART-base | ~139 M | 1024 tokens (configuracion tipica) | MIT | Hugging Face | Encoder-decoder en ingles, referencia arquitectonica |

La comparativa no debe interpretarse como ranking de rendimiento: los datos de mT5, MarianMT y BART corresponden a especificaciones publicas de esos modelos, mientras que para este checkpoint faltan contexto, licencia e idiomas.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor; el repositorio no declara terminos.
- Modelo base y dataset no identificados: la model card deja vacios el modelo de partida y el conjunto de entrenamiento ("on the None dataset"), lo que impide evaluar procedencia y posibles sesgos heredados.
- Sobreajuste evidente: la perdida de validacion minima se alcanza en la epoca 4 (1,4117) y sube a 1,7243 en la epoca 10, con metricas de generacion estancadas desde la epoca 6; el checkpoint final no es el mejor por perdida de validacion.
- Riesgo de alucinacion: como todo modelo generativo de texto, puede producir contenido plausible pero incorrecto; no hay evaluacion de fidelidad ni de tasas de alucinacion.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en entradas largas ni el truncamiento aplicado por el tokenizer.
- Idiomas no declarados: aunque el nombre sugiere darija, no hay confirmacion oficial ni evaluacion por idioma; el rendimiento fuera de ese dominio es desconocido.
- Cero adopcion registrada (0 descargas, 0 likes): no hay evidencia externa de uso, reportes de fallos ni validacion comunitaria.
- Model card autogenerada: contiene secciones "More information needed" y un comentario de plantilla sin revisar, lo que indica documentacion incompleta.
- Metricas BLEU/ChrF calculadas sobre un conjunto de evaluacion no descrito: no son comparables con resultados de benchmarks publicos y pueden estar sesgadas por el dominio del corpus.
- Sin soporte documentado de tool calling, agentes ni cuantizacion: para despliegue en produccion habria que anadir capas propias y verificar la conversion a formatos eficientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhalilSid2000/darija-bert-opus-coherence-l1-v2
- Perfil del autor: https://huggingface.co/KhalilSid2000
- Documentacion de Transformers (pipeline text2text-generation): https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.Text2TextGenerationPipeline
- Documentacion de `Trainer` de Transformers: https://huggingface.co/docs/transformers/main_classes/trainer
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
