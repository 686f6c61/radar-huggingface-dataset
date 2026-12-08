# Meridian21Lab/topic-index-140m-11.5bt

## Resumen

topic-index-140m-11.5bt es un modelo base de lenguaje en ingles de 141,5 millones de parametros desarrollado por Meridian21Lab dentro del proyecto MrCogito. Ha sido entrenado desde cero sobre 11.500 millones de tokens de datos publicos con un coste declarado de aproximadamente 290 dolares. Forma parte de una familia de modelos experimentales que comparten datos, orden de entrenamiento, presupuesto y capas, y que se diferencian unicamente en la capa de lectura de contexto largo, lo que permite comparaciones controladas entre variantes.

La innovacion principal es el uso de Latent Sparse Attention (LSA), metodo publicado por Kubicek et al. (Prefrontal AI y ETH Zurich, arXiv 2610.42147). LSA agrupa los tokens ya leidos en pequenos conjuntos de contenido relacionado y, para predecir cada siguiente token, recupera los grupos mas relevantes y relee esos tokens palabra por palabra. El modelo se denomina "topic index" por esta funcion de indexado tematico. No es un modelo de los autores de LSA: es un port independiente entrenado con su propia arquitectura.

Es relevante porque demuestra que un modelo de 141M de parametros puede igualar a modelos de 350M entrenados con hasta 1.300 veces mas tokens en tareas de recuperacion de hechos en contexto largo (RULER a 8k: 0,54, a la par de Granite 4.0 350M). Es un lanzamiento de investigacion: modelo base, una sola semilla de entrenamiento y sin ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa de lectura Latent Sparse Attention (perceiver_ar) |
| Parametros totales | 141.506.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64.000 tokens de entrenamiento; evaluado hasta 128k |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con una capa de lectura basada en Latent Sparse Attention. En lugar de atender a todos los tokens anteriores, el modelo agrupa el contexto ya procesado en conjuntos de tokens con contenido relacionado y, en cada paso de generacion, selecciona los grupos mas relevantes y los relee de forma explicita. El identificador interno de la arquitectura es perceiver_ar, con una configuracion anotada como H896L3g1s9N128 en los registros de entrenamiento.

El entrenamiento se realizo desde cero sobre 11.500 millones de tokens con un presupuesto aproximado de 290 dolares. El corpus combina datos publicos: Nemotron-CC-v2, Nemotron-CC-Math-v1, Nemotron-Pretraining-Specialized-v1, dclm-edu, subconjuntos filtrados de common-pile (Stack v2 edu, Project Gutenberg, arXiv, DOAB, USGPO, UK Hansard), dolma3_longmino_pool y smol-smoltalk. La model card no detalla si hubo fases de RLHF o DPO; al tratarse de un modelo base sin ajuste por instrucciones, no se declaran. La familia MrCogito entrena varias variantes con los mismos datos y orden, cambiando solo la capa de lectura, lo que permite atribuir diferencias de rendimiento al mecanismo de atencion.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base.
- Razonamiento sobre documentos largos: recupera hechos situados hasta 8k-32k tokens atras con puntuaciones RULER de 0,54 / 0,54 / 0,44 / 0,39 a 4k / 8k / 16k / 32k.
- Recuperacion de multiples hechos simultaneos en un mismo contexto (ventaja de +0,12 a +0,34 frente a concept-memory en preguntas multi-hecho).
- Conteo de palabras a lo largo de un texto largo (ventaja de +0,11 a +0,25 frente a la variante concept-memory).
- Modelado de lenguaje y perplejidad sobre documentos de 64k tokens (0,797 bits por byte en las ultimas paginas de documentos reservados).
- Capacidad de extrapolacion mas alla de la longitud de entrenamiento: a 128k supera a concept-memory en 0,025 nats por token en 13 de 15 documentos.
- Conocimiento gramatical: 80,11 % de precision en BLiMP (67 conjuntos, 0-shot).
- Razonamiento cientifico basico: 48,4 % en ARC-Easy (0-shot).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo thinking, al ser un modelo base sin ajuste.

## Casos de uso

- Investigacion sobre atencion eficiente: sirve como referencia reproducible para estudiar Latent Sparse Attention frente a atencion completa con los mismos datos y presupuesto, ya que la familia MrCogito publica variantes controladas.
- Recuperacion de hechos en documentos largos: adecuado para prototipos de question answering sobre textos de decenas de miles de tokens, donde el modelo localiza informacion enterrada en posiciones lejanas con RULER de 0,54 a 8k.
- Analisis de documentos legales o administrativos: con 64k de contexto puede procesar transcripciones parlamentarias (UK Hansard esta en su corpus) o textos del USGPO y responder preguntas sobre secciones distantes.
- Procesamiento de literatura cientifica: el corpus incluye arXiv y DOAB filtrados, por lo que puede emplearse en tareas de modelado y resumen extractivo de articulos largos, aunque sin ajuste instruccional requiere prompts de completado.
- Experimentos de destilacion y ajuste fino: al ser un modelo base de 141M con licencia Apache 2.0, es un punto de partida economico para fine-tuning en tareas especificas de dominio en ingles.
- Evaluacion comparativa de mecanismos de memoria: util para equipos que investigan alternativas a la atencion completa y necesitan una linea base con metricas publicadas de bits por byte y RULER.
- Generacion de texto asistida en entornos con recursos limitados: su tamano permite ejecucion en CPU o GPU de gama baja para tareas de completado y perplejidad, aunque no se declaran requisitos oficiales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Gramatica (67 conjuntos, 0-shot) | BLiMP | accuracy (%) | 80,11 |
| Cuestionario de ciencia (0-shot) | ARC-Easy (test) | accuracy (%) | 48,40 |
| Modelado de lenguaje | WikiText-2 | byte perplexity (menor es mejor) | 1,95 |

Comparativas declaradas en la model card, evaluadas con el mismo harness por el autor:

| Modelo | Parametros | Tokens de entrenamiento | RULER 4k | RULER 8k |
|---|---|---|---|---|
| topic-index-140m-11.5bt | 141M | 11,5B | 0,54 | 0,54 |
| Granite 4.0 350M | 350M | ~15T | 0,62 | 0,54 |
| LFM2.5-350M-Base | 350M | 28T | no disponible | 0,42 |
| Gemma 3 270M | 270M | 6T | no disponible | 0,33 |
| SmolLM2-135M | 135M | ~2T | no disponible | 0,30 |

RULER por longitud dentro de la familia (4k / 8k / 16k / 32k): topic-index 0,54 / 0,54 / 0,44 / 0,39; concept-memory-140m 0,49 / 0,44 / 0,37 / 0,32; catalogue-150m 0,43 / 0,41 / 0,36 / 0,29. En bits por byte sobre las ultimas paginas de 55 documentos de 64k: topic-index 0,797; concept-memory 0,795; Gemma 3 270M 0,805; SmolLM2-135M 0,832; Pythia-160M 0,942. En las siete tareas estandar, las cuatro variantes de la familia empatan con medias de 46,2 a 46,5 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 141,5M de parametros, en fp16 el peso ocupa aproximadamente 0,28 GB y en fp32 unos 0,57 GB, sin contar cache de atencion para contexto largo.
- GPU recomendadas: no declaradas por el autor. Por tamano, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU para contextos moderados.
- Cabe en GPU consumer: si, por el numero de parametros; el cuello de botella real sera la memoria de la cache de atencion a 64k tokens.
- Opciones de despliegue: transformers con custom_code (requiere cargar el codigo del repositorio); no se declaran soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RULER 8k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| topic-index-140m-11.5bt | 141M | 64k entrenamiento | 0,54 | Apache 2.0 | Hugging Face |
| concept-memory-140m-11.5bt | 141M | 64k entrenamiento | 0,44 | no disponible en la informacion | Hugging Face (Meridian21Lab) |
| Granite 4.0 350M | 350M | no disponible | 0,54 | no disponible en la informacion | Hugging Face (IBM) |
| SmolLM2-135M | 135M | no disponible | 0,30 | no disponible en la informacion | Hugging Face (HuggingFaceTB) |

Frente a concept-memory-140m, la diferencia esta en la capa de lectura: topic-index gana de +0,05 a +0,10 en RULER en todas las longitudes y empata en bits por byte sobre documentos de 64k. Frente a Granite 4.0 350M, topic-index iguala a 8k pese a tener la mitad de parametros y 1.300 veces menos tokens de entrenamiento, aunque pierde a 4k (0,54 frente a 0,62).

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene dialogos; requiere prompts de completado o fine-tuning posterior.
- Solo ingles: el unico idioma declarado es en, sin capacidades multilingues evaluadas.
- Una sola semilla de entrenamiento: los resultados pueden no ser estables ante reentrenamientos; el autor lo presenta como lanzamiento de investigacion.
- Riesgo de alucinacion: al ser un modelo de 141M entrenado con 11,5B tokens, su conocimiento factual es limitado y puede generar contenido incorrecto con fluidez.
- Benchmarks no verificados: los valores de RULER, bits por byte y comparativas con otros modelos han sido medidos por el propio autor con su harness, no por terceros.
- Contexto de entrenamiento de 64k: aunque extrapola a 128k, el rendimiento fuera de esa ventana no esta garantizado.
- Requiere custom_code en transformers: no es un modelo plug-and-play en todos los stacks de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero no se declaran garantias ni soporte; conviene revisar los terminos de los datasets de entrenamiento si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meridian21Lab/topic-index-140m-11.5bt
- Pagina del proyecto MrCogito: https://ai.ksopyla.com/projects/concept-reasoning/
- Codigo: https://github.com/ksopyla/MrCogito/tree/1fddc505
- Detalles de evaluacion: EVALUATION.md (en el repositorio del modelo)
- Entrenamiento en W&B: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261118_083324_lsa_m120t_long
- Paper de Latent Sparse Attention: https://arxiv.org/abs/2610.42147
- Codigo de LSA: https://github.com/Prefrontal-AI/latent-sparse-attention
- Variante concept-memory: https://huggingface.co/Meridian21Lab/concept-memory-140m-11.5bt
- Variante catalogue: https://huggingface.co/Meridian21Lab/catalogue-150m-11.5bt
- Variante full-attention: https://huggingface.co/Meridian21Lab/full-attention-140m-11.5bt
- Variante concept-tree: https://huggingface.co/Meridian21Lab/concept-tree-140m-12.2bt
