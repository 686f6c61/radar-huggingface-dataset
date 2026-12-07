# clcly/cnn-lm-babylm

## Resumen

CNN-LM es una familia de modelos de lenguaje causales de tipo convolucional puro (sin atencion) desarrollada por el autor independiente iseri_tomori (usuario `clcly` en Hugging Face) y publicada en 2026. El modelo sustituye el mecanismo de self-attention del transformer por convoluciones dilatadas con puertas GLU (gated linear units), siguiendo la estela de trabajos como ByteNet o TCN, y se entrena a escala BabyLM, es decir, con volumenes de datos comparables a los que recibe un nino durante sus primeros anos de adquisicion del lenguaje. El objetivo es estudiar hasta que punto la atencion es imprescindible para el modelado del lenguaje.

El repositorio incluye tres tamanos base (55,65 M, 122,01 M y 250,79 M parametros) con contextos de 512 y 1024 tokens, mas tres variantes afinadas para chat con mezcla de conocimiento (knowledge-mixed SFT). Los pesos se distribuyen como ficheros `.pt` de PyTorch con pesos crudos y metadatos de arquitectura, no como safetensors ni GGUF, y no son directamente compatibles con `transformers`: requieren la clase `ConvLM` del repositorio GitHub del autor.

La relevancia actual del modelo es fundamentalmente de investigacion: ofrece una linea base convolucional reproducible a escala BabyLM con evaluaciones de perplejidad, BLiMP y QA cerrado, y demuestra que una arquitectura sin atencion puede alcanzar resultados razonables en tareas de conocimiento a estos tamanos, aunque con limitaciones claras de recall factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convolucional causal dilatada con GLU (sin atencion), decoder-only |
| Parametros totales | 55,65 M / 122,01 M / 250,79 M (tres tamanos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (55M) / 1024 tokens (122M y 256M) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en fp32/fp16 segun checkpoint) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (dict de PyTorch con pesos crudos, config `args`/`pretrained_args`, `step` y `val_loss`) |

## Arquitectura y entrenamiento

La arquitectura es un decoder-only causal convolucional: cada capa aplica convoluciones dilatadas con puertas GLU en lugar de self-attention, con un parametro `dilation_cap` que limita la dilation maxima y un `kernel_size` configurable. El vocabulario es de 50.257 tokens (compatible con el tokenizador GPT-2). El modelo no usa atencion en ningun punto, por lo que la ventana efectiva depende del producto de las dilationes y del numero de capas, no de un mecanismo de atencion.

El entrenamiento base usa el corpus BabyLM (dataset `cambridge-climb/BabyLM`). Las variantes de chat (`chat55-mix`, `chat122-mix`, `chat256-mix`) se afinan con SFT sobre UltraChat mas 296.000 pares de QA cortos en ingles, con perdida calculada solo sobre el turno del asistente (assistant-only loss) y con el 50% de los prompts precedidos del prefijo `Answer concisely:`. La variante de 256M se entrena ademas con un corpus mezclado de conocimiento (mixed knowledge corpus). El autor indica que la mezcla de conocimiento supera al SFT solo con UltraChat en todos los tamanos y acorta notablemente las respuestas.

## Capacidades

- Generacion de texto causal en ingles con decodificacion greedy y por temperatura.
- Respuesta a preguntas de conocimiento cerrado (closed-book QA), con rendimiento limitado a estos tamanos.
- Modo conciso: el prefijo `Answer concisely:` reduce la longitud media de respuesta de 9,6 a 6,1 tokens en el modelo de 256M.
- Evaluacion de conocimiento linguistico via BLiMP (hasta 72,84% en el base de 256M).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- No soporta vision ni audio.
- No tiene modo thinking ni etiquetas think.
- Multilingue: no, solo ingles.
- No hay entrenamiento con instrucciones ni system prompts; la plantilla es `User:/Assistant:`.

## Casos de uso

- Investigacion sobre arquitecturas sin atencion: el modelo sirve como linea base reproducible para comparar convoluciones dilatadas frente a transformers a escala BabyLM, con perplejidad de validacion y test publicadas (41,39/44,27 en 55M; 36,88/39,94 en 256M).
- Evaluacion de adquisicion del lenguaje: al entrenarse con el corpus BabyLM, permite estudiar phenomena de aprendizaje linguistico (BLiMP) en modelos de menos de 300M parametros.
- Experimentos de QA de conocimiento cerrado: los checkpoints de chat permiten medir recall factual en regimen de pocos parametros (EM estricto 0,76-3,48%), util para estudiar el efecto de la mezcla de datos de conocimiento.
- Prototipado educativo: el codigo de carga es minimo (clase `ConvLM` con `d_model`, `d_ff`, `n_layers`, `kernel_size`, `dilation_cap`, `max_len`) y cabe en una GPU consumer, lo que facilita su uso en docencia.
- Generacion de respuestas cortas en ingles: el modo conciso produce respuestas de 6,1 tokens de media, adecuado para tareas de respuesta breve donde la latencia importa.
- Reproduccion de resultados: el repositorio GitHub incluye `chat.py`, `chat_stream.py`, `eval_test.py`, `eval_blimp.py` y `eval_qa.py` para replicar las cifras publicadas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Modelo | Parametros | Contexto | Dev ppl | Test ppl | Knowledge-QA ppl | BLiMP |
|---|---|---|---|---|---|---|
| convlm55 | 55,65 M | 512 | 41,39 | 44,27 | — | — |
| convlm122 | 122,01 M | 1024 | 37,13 | 41,07 | 1869,16 | 64,90% |
| convlm256 | 250,79 M | 1024 | 36,88 | 39,94 | 17,90 | 72,84% |

Chat models (QA cerrado sobre 2.500 preguntas reservadas de SQuAD v2, HotpotQA y NQ Open, decodificacion greedy):

| Modelo | Parametros | QA EM | QA F1 | lenient EM | soft | Tokens medios | BLiMP |
|---|---|---|---|---|---|---|---|
| chat55-mix | 55,65 M | 0,76 | 3,31 | 2,20 | 1,84 | 14,5 | 64,21% |
| chat122-mix | 122,01 M | 1,20 | 3,97 | 2,64 | 2,24 | 15,4 | 66,52% |
| chat256-mix | 250,79 M | 2,76 | 7,34 | 5,08 | 6,24 | 9,6 | 71,37% |
| chat256-mix + `Answer concisely:` | 250,79 M | 3,48 | 8,51 | 5,64 | 7,40 | 6,1 | — |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint mas grande ocupa 1,0 GB en disco (250,79 M parametros); en fp32 ocupa aproximadamente 1 GB de VRAM y en fp16 unos 500 MB, mas el estado de activaciones para contexto 1024.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas (GTX 1060 6 GB en adelante).
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa; requiere el codigo propio del repositorio GitHub (`src/model.py`, `chat.py`, `chat_stream.py`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria (convolucionales sin atencion a escala BabyLM) ni con transformers de tamano equivalente.

## Limitaciones y advertencias

- Recall factual debil: EM estricto de 0,8-3,5% en QA cerrado; el propio autor lo senala como limitacion principal.
- Deriva en dialogo multi-turno; el contexto esta limitado a 1024 tokens.
- Sin entrenamiento con instrucciones ni system prompts; la plantilla es `User:/Assistant:` y no hay soporte de etiquetas think.
- Solo ingles; no hay capacidades multilingues.
- Riesgo de alucinacion alto: en los ejemplos reales de la model card, el modelo de 256M responde "Northern Ireland" a una pregunta sobre Normandia en modo conciso y "March 22, 2018" a la ultima visita a la luna (referencia: diciembre de 1972).
- El base de 256M responde "1,000 feet" al punto de ebullicion del agua a nivel del mar.
- No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI; requiere el codigo del repositorio GitHub.
- Pesos en `.pt` crudos, sin safetensors ni GGUF; no hay versiones cuantizadas publicadas.
- Licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento (BabyLM, UltraChat, OpenOrca, SQuAD v2, HotpotQA, NQ Open, BLiMP) tienen sus propias licencias que deben respetarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/clcly/cnn-lm-babylm
- Repositorio GitHub (codigo y reproduccion): https://github.com/clclyzybzjsq/CNN-LM
- Dataset BabyLM: https://huggingface.co/datasets/cambridge-climb/BabyLM
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset OpenOrca: https://huggingface.co/datasets/Open-Orca/OpenOrca
- Dataset SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Dataset NQ Open: https://huggingface.co/datasets/google-research-datasets/nq_open
