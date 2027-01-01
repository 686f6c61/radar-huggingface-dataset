# luxfi/zen-guard-stream

## Resumen

zen-guard-stream es un modelo de pesos abiertos de la coleccion Zen Guard de Zen LM, orientado a tareas de seguridad y moderacion de contenido en flujo continuo (streaming safety y guardrails). Ha sido desarrollado conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation bajo la marca Zen LM. La version aqui reseñada, luxfi/zen-guard-stream, es una edicion publicada por luxfi denominada Lux Network Edition, derivada por fine-tuning del modelo canonico zenlm/zen-guard-stream y distribuida para nodos L0/L1 de Lux Network con fines de inferencia verificable en cadena.

El modelo se expone con la tarea text-classification en el Hub y emplea la libreria transformers con pesos en safetensors. Cuenta con aproximadamente 597 millones de parametros totales segun los metadatos del Hub y un repositorio de 1,2 GB. El pipeline declarado es text-classification, aunque la etiqueta de pipeline principal en el Hub es feature-extraction, lo que sugiere un uso combinado de extraccion de representaciones y clasificacion para scoring de seguridad. Su relevancia actual radica en que ofrece una pieza ligera y con licencia Apache-2.0 para filtrar contenido dañino en tiempo real en pipelines de produccion, sin depender de modelos propietarios ni de APIs externas.

El modelo solo declara soporte para ingles. No se proporciona informacion sobre longitud de contexto, cuantizaciones publicadas ni datos de entrenamiento en la model card disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (tag qwen3), con codigo personalizado (custom_code); detalles de capas no disponibles |
| Parametros totales | 597.111.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification (tag de Hub: feature-extraction) |
| Modelo base | zenlm/zen-guard-stream (relacion: finetune) |
| Tamaño del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

La model card indica que el modelo se basa en la familia Qwen3 y que el runtime es transformers con soporte de codigo personalizado (custom_code), lo que implica que la carga puede requerir confiar en codigo remoto o instalar dependencias especificas del autor. El modelo deriva por fine-tuning del checkpoint canonico zenlm/zen-guard-stream, segun los metadatos de relacion base_model_relation: finetune. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, mecanismo de atencion, ni si la arquitectura incorpora innovaciones como atencion lineal o decodificacion especulativa.

Tampoco se publican datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, procesos de RLHF o DPO, ni el metodo concreto de alineacion aplicado en la fase de guardrail. La model card se limita a describir el proposito (moderacion de contenido y seguridad en streaming) y a remitir a la coleccion Zen Guard. No se han publicado resultados de benchmarks en la informacion disponible.

## Capacidades

- Clasificacion de texto orientada a seguridad y moderacion de contenido (guardrail), segun la pipeline declarada text-classification y las etiquetas safety y guardrail.
- Extraccion de caracteristicas y representaciones (feature-extraction), util para scoring, embeddings de seguridad o clasificadores derivados.
- Evaluacion de contenido en modo streaming, segun el nombre del modelo y la descripcion de la Zen Guard collection.
- Soporte declarado unicamente para ingles.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, codigo, matematicas, vision, audio, tool calling ni function calling.
- No se documenta modo de pensamiento (etiquetas think) ni capacidades de agentes.

## Casos de uso

- Moderacion de contenido en tiempo real en chats y foros: usar el modelo como clasificador de seguridad por fragmentos de texto, integrándolo en el backend para filtrar mensajes antes de su publicacion o respuesta; su tamaño de 597 millones de parametros permite latencias bajas en GPU consumer.
- Guardrail en pipelines de LLM generativo: colocar zen-guard-stream como filtro de entrada y salida entre el usuario y un modelo generativo, aprovechando la pipeline de text-classification para bloquear prompts o respuestas con contenido no permitido.
- Filtrado de datasets de entrenamiento: pasarlo sobre corpus en ingles para etiquetar y descartar muestras inseguras antes de usarlas en fases de preentrenamiento o fine-tuning.
- Moderacion de comentarios en plataformas UGC: procesar en lote comentarios y publicaciones en ingles para asignar puntuaciones de riesgo y priorizar revision humana.
- Inferencia verificable en nodos de red: en el contexto de Lux Network, usar la Lux Network Edition para ejecutar clasificacion de seguridad en nodos L0/L1 con atestacion post-cuantica, segun la descripcion del repo.
- Deteccion de abuso en sistemas de mensajeria automatizada: clasificar mensajes entrantes de bots o usuarios para activar politicas de escalado, bloqueo o revision.
- Pre-filtrado en pipelines de moderacion multietapa: usar este modelo como primera etapa rápida de bajo coste y derivar solo los casos dudosos a modelos mayores de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en precision de 16 bits (FP16/BF16): aproximadamente 1,2 GB solo para pesos, mas el overhead de activaciones y KV cache; el tamaño del repo (1,2 GB) es coherente con esos pesos.
- VRAM estimada en cuantizacion de 8 bits: entorno a 0,6-0,8 GB para pesos, con overhead adicional no cuantificado.
- VRAM estimada en cuantizacion de 4 bits: entorno a 0,3-0,5 GB para pesos, con overhead adicional. No se han publicado checkpoints cuantizados oficiales.
- GPU recomendadas: al ser un modelo de menos de 600 millones de parametros, cabe holgadamente en GPU consumer como RTX 3060 12 GB, RTX 4070, RTX 4090; tambien en A10, L4, A100 y H100 para despliegues en servidor, aunque no se aprovecharia su capacidad completa.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 2-3 GB de VRAM libre, y previsiblemente en CPU para cargas moderadas.
- Opciones de despliegue: transformers (libreria declarada), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles segun el tag endpoints_compatible. El soporte especifico de vLLM, llama.cpp, Ollama o TGI no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 597 millones de parametros se espera baja latencia por peticion en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. La siguiente tabla recoge unicamente lo que la model card permite contrastar con el modelo canonico del que deriva.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| luxfi/zen-guard-stream (esta version) | 597.111.296 | no disponible | Apache-2.0 | Hugging Face (luxfi/zen-guard-stream) |
| zenlm/zen-guard-stream (modelo canonico) | no disponible | no disponible | Apache-2.0 | Hugging Face (zenlm/zen-guard-stream) |

No hay informacion suficiente para comparar con alternativas externas de moderacion de contenido.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al entrenarse presumiblemente solo en ingles, el comportamiento fuera de ese idioma no esta garantizado.
- Riesgo de alucinacion: al ser un modelo de clasificacion y no de generacion, el riesgo principal no es la alucinacion textual sino los falsos positivos y falsos negativos en la clasificacion de seguridad, que no estan cuantificados.
- Limitaciones de contexto e idioma: solo se declara ingles y no se especifica la longitud maxima de contexto, lo que impide planificar ventanas de streaming seguras.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio, tal como indica la propia model card.
- Dependencia de codigo personalizado: el tag custom_code implica que la carga en transformers puede requerir trust_remote_code o dependencias adicionales, lo que afecta a la seguridad de la cadena de suministro en produccion.
- Version derivada por fine-tuning: luxfi/zen-guard-stream es una edicion derivada del modelo canonico; el autor de la edicion (luxfi) no publica detalles del proceso de fine-tuning ni de validacion, por lo que su comportamiento puede diferir del original.
- Metadatos inconsistentes: el pipeline declarado es text-classification, pero el Hub incluye la etiqueta feature-extraction y el tag text-embeddings-inference; hay que confirmar en la practica cual es el modo de uso previsto.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento ni de calidad de moderacion en esta informacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luxfi/zen-guard-stream
- Modelo canonico: https://huggingface.co/zenlm/zen-guard-stream
- Archivos del repositorio: https://huggingface.co/zenlm/zen-guard-stream/tree/main
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red Lux Network: https://lux.network
- Coleccion Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
