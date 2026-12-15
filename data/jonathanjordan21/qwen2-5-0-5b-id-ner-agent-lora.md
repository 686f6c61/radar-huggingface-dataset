# jonathanjordan21/qwen2.5-0.5b-id-ner-agent-lora

## Resumen

`jonathanjordan21/qwen2.5-0.5b-id-ner-agent-lora` es un adaptador LoRA/QLoRA de bajo rango entrenado sobre el modelo base `unsloth/Qwen2.5-0.5B-Instruct-bnb-4bit`, una version cuantizada en 4 bits del Qwen2.5-0.5B-Instruct de Alibaba. Lo desarrolla el usuario de Hugging Face jonathanjordan21 y su proposito es actuar como agente de reconocimiento de entidades nombradas (NER) editorial para noticias en indonesio, devolviendo un objeto JSON estructurado y conforme a un esquema fijo.

El adaptador se entrena con Unsloth QLoRA y RSLoRA (rango 32, alpha 64) sobre un dataset de 3.200 articulos de noticias en indonesio, con una longitud maxima de secuencia de 3.072 tokens. El modelo resuelve un problema muy concreto: transformar texto plano de noticias en entidades clasificadas en nueve categorias, con reglas editoriales estrictas (una entidad primaria por categoria, hasta dos alternativas, sentimiento numerico de 1 a 10 y tres leads sugeridos con fecha ISO).

Su relevancia es practica y de nicho: demuestra que un modelo de 0,5B parametros, ajustado con QLoRA, puede ejecutarse en hardware muy modesto para tareas de extraccion estructurada en un idioma de recursos medios como el indonesio. No obstante, los resultados publicados por el autor muestran una tasa de JSON valido del 62 %, lo que limita su uso directo en produccion sin validacion posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA/QLoRA y RSLoRA |
| Parametros totales | 0,5B en el modelo base; el adaptador LoRA ocupa aproximadamente 0,1 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens (longitud maxima de entrenamiento declarada) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); adaptador en safetensors; se puede cargar con `load_in_4bit=True` |
| Idiomas soportados | Ingles (campo `language: en` del repo) e indonesio (idioma de entrenamiento y del prompt de sistema) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); el modelo base en formato transformers/bnb-4bit |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar. El ajuste se realiza con QLoRA (cuantizacion en 4 bits del base) y RSLoRA, con rango 32, alpha 64, dropout 0.0 y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El optimizador es `adamw_8bit` con tasa de aprendizaje 0.0002 y scheduler coseno, batch size 4 con 4 pasos de acumulacion de gradiente.

El dataset de entrenamiento es `indonesian_ner_agent_dataset_3200.jsonl`, con 3.200 articulos de noticias en indonesio. Se aplica enmascaramiento de perdida solo en las respuestas del asistente (`train_on_responses_only` sobre el payload tras la etiqueta de inicio de turno del asistente), lo que concentra el aprendizaje en la generacion del JSON. La validacion se realiza sobre una particion estratificada de 320 filas, de las que se evaluan 100. La mejor perdida de validacion registrada es 0,008291000500321388.

## Capacidades

- Extraccion de entidades nombradas en indonesio en nueve categorias: `person`, `organization`, `location`, `event`, `product`, `gpe`, `religion`, `woa` y `law`.
- Generacion de JSON estructurado conforme a un esquema editorial, con reglas de "Highlander" (maximo una entidad primaria por categoria) y tope de dos entidades alternativas por categoria.
- Clasificacion de sentimiento del articulo con una puntuacion entera de 1 a 10.
- Generacion de exactamente tres leads editoriales alternativos de hasta 150 caracteres, cada uno con fecha en formato ISO `YYYY-MM-DD`.
- Normalizacion de nombres: el prompt de sistema pide corregir erratas en menciones posteriores siguiendo la ortografia de la primera mencion.
- Soporte de conversacion multi-turno mediante plantilla ChatML (rol `system`, `user`, `assistant`).
- Capacidad de seguir instrucciones largas en indonesio dentro del prompt de sistema.
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Redaccion editorial automatizada: el modelo recibe el texto de una noticia en indonesio y devuelve entidades clasificadas, sentimiento y leads sugeridos, lo que acelera el trabajo de mesas de redaccion que necesitan borradores de titulares y metadatos.
- Etiquetado de corpus periodisticos: se puede usar para preanotar articulos con entidades y sentimiento antes de una revision humana, reduciendo el coste de construir datasets de NER en indonesio.
- Clasificacion de sentimiento editorial: la puntuacion 1-10 permite priorizar articulos criticos o promocionales en un flujo de moderacion o curaduria de contenidos.
- Generacion de leads con fecha ISO: util en sistemas de gestion de contenidos que requieren titulares alternativos con fecha normalizada para SEO o sindicacion.
- Prototipado de pipelines de extraccion en hardware modesto: al ser un adaptador sobre un modelo de 0,5B en 4 bits, permite experimentar con NER estructurado en una GPU consumer o incluso en CPU.
- Filtrado y enriquecimiento de feeds de noticias: el JSON de salida se puede indexar directamente en una base de datos para busquedas por entidad, categoria o sentimiento.
- Investigacion sobre QLoRA en idiomas de recursos medios: sirve como referencia reproducible de ajuste de un modelo pequeno para una tarea estructurada en indonesio.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 filas de evaluacion de una particion estratificada de 320 filas:

| Metrica | Valor |
|---|---|
| Tasa de JSON valido | 62,0 % |
| Completitud de esquema | 62,0 % |
| Regla Highlander OK | 62,0 % |
| Tope de entidades alternativas (<=2) | 62,0 % |
| Regla de leads sugeridos OK | 59,0 % |
| MAE de sentimiento | 0,000 (dentro de ±1: 62,0 %) |
| Micro-F1 de entidades primarias | 100,0 % (precision 100,0 %, recall 100,0 %) |
| Mejor perdida de validacion | 0,008291000500321388 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La micro-F1 del 100 % debe interpretarse con cautela: se calcula solo sobre las salidas que superan la validacion de JSON, que representan el 62 % de los casos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB con el base en 4 bits y el adaptador LoRA; el repo ocupa 0,1 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU con llama.cpp si se convierte el modelo fusionado a GGUF.
- Opciones de despliegue: transformers con `bitsandbytes` y `peft` (via `FastLanguageModel` de Unsloth), vLLM tras fusionar el adaptador, llama.cpp u Ollama tras fusionar y convertir a GGUF, y TGI tras fusionar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 0,5B parametros en 4 bits se espera una generacion muy rapida en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jonathanjordan21/qwen2.5-0.5b-id-ner-agent-lora | 0,5B (adaptador LoRA) | 3.072 tokens | NER editorial en indonesio con JSON | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens | Generacion de texto general | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Generacion de texto general | Apache 2.0 | Hugging Face |
| Modelos NER indonesios dedicados (p. ej. basados en IndoBERT) | ~0,1-0,3B | 512 tokens | NER token-classification | Variable | Hugging Face |

El adaptador no compite en capacidad general con los modelos base, sino en una tarea muy especifica. Frente a un NER clasico basado en IndoBERT, ofrece salida JSON con reglas editoriales y sentimiento, pero con una tasa de validez del 62 % que exige post-procesado.

## Limitaciones y advertencias

- Tasa de JSON valido del 62 %: casi cuatro de cada diez salidas no cumplen el esquema, por lo que es imprescindible validar y reintentar en produccion.
- La micro-F1 del 100 % en entidades primarias se calcula solo sobre las salidas validas, lo que sobreestima el rendimiento real.
- Entrenado exclusivamente con 3.200 articulos de noticias en indonesio: el dominio y el idioma estan muy acotados y no se garantiza generalizacion a otros generos textuales.
- El campo `language` del repo declara solo `en`, aunque el entrenamiento y el prompt estan en indonesio; hay inconsistencia en la metadata.
- Riesgo de alucinacion en entidades y leads, especialmente con articulos largos o fuera de dominio.
- La regla de normalizacion de nombres depende del prompt de sistema; sin el prompt exacto el comportamiento puede degradarse.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El adaptador requiere cargar el modelo base `unsloth/Qwen2.5-0.5B-Instruct-bnb-4bit`; no es un modelo autonomo.
- Sin soporte declarado de tool calling, vision ni agentes multi-paso; el termino "agent" en el nombre se refiere solo a la tarea de extraccion estructurada.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jonathanjordan21/qwen2.5-0.5b-id-ner-agent-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct-bnb-4bit
- Qwen2.5-0.5B-Instruct (original): https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
