# AntResearch/Human-Venus-FP8

## Resumen

Human-Venus-FP8 es el checkpoint cuantizado en FP8 de Human-Venus, un modelo de vision-lenguaje (VLM) desarrollado por Ant Group / AntResearch y orientado a la comprension de escenas centradas en personas, tanto en imagen como en video. El modelo esta construido sobre la base Qwen3.5 y se presenta en formato de cuantizacion en bloques `fp8_e4m3fn` con `weight_block_size = [128, 128]`, empaquetado como checkpoint `FineGrainedFP8` de 12 shards safetensors (~28,7 GiB).

La ficha corresponde a una version cuantizada del modelo base BF16 AntResearch/Human-Venus, con 27.474.619.632 parametros de pesos completos según los metadatos del Hub. La cuantizacion afecta al 88,54 % de los parametros (400 proyecciones lineales alineadas a bloques del backbone de lenguaje), mientras que el head de salida, los embeddings, el modulo visual, las proyecciones de atencion lineal y las 54 capas de expertos dispersos y router MLP se mantienen en mayor precision.

Es relevante ahora porque combina una arquitectura hibrida con atencion lineal y routing disperso de tipo MoE, cuantizacion FP8 con perdida de precision practicamente nula (72,35 frente a 72,37 de media macro en 12 benchmarks, 80.591 preguntas) y una orientacion especifica a la comprension de identidad y accion humana, un nicho poco cubierto por los VLM generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 con atencion lineal, MoE de routing disperso y modulo visual (vision-language model) |
| Parametros totales | 27.474.619.632 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 `e4m3fn` en bloques `[128, 128]`, activaciones dinamicas (`FineGrainedFP8`) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, ~28,7 GiB); cuantizacion FineGrainedFP8 |

## Arquitectura y entrenamiento

Human-Venus sigue la arquitectura Qwen3.5 adaptada a modalidad imagen-texto y video-texto. El backbone de lenguaje incorpora atencion lineal, con proyecciones especificas `in_proj_a`, `in_proj_b` y `conv1d` que en esta version FP8 se mantienen fuera del proceso de cuantizacion. El modelo emplea routing disperso tipo MoE: las 54 capas de `mlp.experts` y `mlp.router` se conservan en FP32 para no degradar el enrutado. El modulo visual (`model.visual`) tambien permanece en alta precision, igual que `lm_head` y `model.language_model.embed_tokens`.

La cuantizacion se aplica de forma fina sobre 400 proyecciones lineales alineadas a bloques del backbone de lenguaje, lo que representa el 88,54 % de los parametros totales. Las activaciones se cuantizan de forma dinamica (`activation_scheme: dynamic`). El modelo soporta modo de razonamiento (etiquetas think) controlable mediante el parametro `enable_thinking` en la plantilla de chat. No hay datos disponibles en la informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Existe un informe tecnico asociado, arXiv:2612.32047, y el proyecto incluye una suite de evaluacion de 12 benchmarks y un componente denominado Individua.

## Capacidades

- Comprension de imagenes centrada en personas: descripcion de postura, accion, interaccion y atributos de identidad.
- Comprension de video y de entradas con multiples imagenes.
- Generacion de texto conversacional en formato chat con plantilla de mensajes.
- Modo de razonamiento opcional (etiquetas think) activable o desactivable en la plantilla.
- Identidad y entendimiento humano ("identity-aware human understanding") como capacidad diferenciada.
- Idiomas: ingles y chino.
- Soporte de inferencia tanto por API de `transformers` (`AutoModelForImageTextToText`) como por CLI del repositorio GitHub (`infer.py`).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, audio u otras modalidades.

## Casos de uso

- Analisis de video para vigilancia y seguridad: el modelo puede describir la interaccion entre personas en un clip mediante la CLI `infer.py --video` y responder preguntas concretas sobre la accion observada, aprovechando su orientacion a comprension humana.
- Moderacion de contenido visual en plataformas sociales: clasificacion y descripcion de escenas con personas para detectar comportamientos o contextos de riesgo, con el beneficio de un checkpoint FP8 de ~28,7 GiB que reduce los requisitos de memoria frente al BF16.
- Etiquetado automatico de conjuntos de datos de imagen y video con personas: generacion de descripciones estructuradas de postura y accion para anotar datasets de entrenamiento o evaluacion.
- Asistentes de accesibilidad: descripcion de imagenes y videos para usuarios con discapacidad visual, con foco en detalles humanos como gestos e interacciones.
- Investigacion en analisis de comportamiento: estudio cuantitativo de acciones e interacciones humanas en grabaciones, usando la suite de 12 benchmarks y el componente Individua como referencia metodologica.
- Busqueda y recuperacion multimodal en archivos de video: generacion de descripciones textuales indexables a partir de clips para alimentar un motor de busqueda semantica.
- Evaluacion comparativa de VLM: uso del checkpoint FP8 como referencia para medir el impacto de la cuantizacion frente al modelo BF16 en tareas de comprension humana, dado que la precision media macro es casi identica (72,35 frente a 72,37).

## Benchmarks y rendimiento

La model card solo publica el promedio macro en 12 benchmarks (80.591 preguntas en total) y remite al modelo BF16 para el desglose por benchmark.

| Modelo | Media macro 12 benchmarks | Nº de benchmarks | Nº de preguntas |
|---|---|---|---|
| Human-Venus (BF16) | 72,37 | 12 | 80.591 |
| Human-Venus-FP8 | 72,35 | 12 | 80.591 |

No se han publicado resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa ~28,7 GiB en 12 shards safetensors; con overhead de activaciones y cache KV conviene reservar al menos unos 32-36 GiB de VRAM en GPU para una carga completa en FP8.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, H200 o GPUs de enterprise con memoria suficiente para alojar el modelo completo.
- GPU consumer: no cabe en GPUs consumer tipicas de 24 GB (RTX 4090); no hay informacion sobre cuantizaciones GGUF o int4 que permitan reducir aun mas la huella.
- Opciones de despliegue: la model card documenta `transformers` con `trust_remote_code=True`, `torch_dtype="auto"` y `attn_implementation="sdpa"`, ademas de `infer.py` del repositorio GitHub para video y multi-imagen. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Human-Venus-FP8 | 27.474.619.632 | no disponible | Apache 2.0 | Hugging Face y ModelScope | 72,35 media macro en 12 benchmarks |
| Human-Venus (BF16) | no disponible | no disponible | Apache 2.0 | Hugging Face y ModelScope | 72,37 media macro en 12 benchmarks |
| Otros VLM de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de terceros, por lo que la comparativa se limita al modelo base BF16 del mismo autor.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- No se han hecho publicos el contexto maximo, la composicion del dataset de entrenamiento ni los metodos de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos conocidos.
- Riesgo de alucinacion inherente a los modelos de vision-lenguaje, especialmente en descripciones detalladas de identidad o accion.
- Requiere `trust_remote_code=True` y una version de `transformers` con soporte de Qwen3.5 y `FineGrainedFP8`, lo que introduce una dependencia de codigo personalizado en produccion.
- El checkpoint FP8 (~28,7 GiB) no cabe en GPUs consumer de 24 GB y exige GPUs de servidor.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de Qwen3.5.
- El estado del repositorio (0 descargas, 0 likes, creado el 2026-12-24) indica una publicacion muy reciente, por lo que la comunidad de usuarios y la documentacion practica son escasas.
- No se documenta soporte de tool calling ni de integraciones de agente, lo que limita su uso en pipelines agenticos.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/AntResearch/Human-Venus-FP8
- Hugging Face (BF16): https://huggingface.co/AntResearch/Human-Venus
- ModelScope (FP8): https://www.modelscope.cn/models/AntResearch/Human-Venus-FP8
- ModelScope (BF16): https://www.modelscope.cn/models/AntResearch/Human-Venus
- GitHub del proyecto: https://github.com/ant-research/Human-Venus
- Individua: https://github.com/ant-research/Human-Venus/tree/main/Individua
- Suite de evaluacion: https://github.com/ant-research/Human-Venus/tree/main/evaluation
- Paper arXiv: https://arxiv.org/abs/2612.32047
- PDF del paper: https://arxiv.org/pdf/2612.32047
- Licencia: https://huggingface.co/AntResearch/Human-Venus-FP8/blob/main/LICENSE
