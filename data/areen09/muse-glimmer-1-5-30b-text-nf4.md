# areen09/Muse-Glimmer-1.5-30B-Text-NF4

## Resumen

Muse-Glimmer-1.5-30B-Text-NF4 es una version cuantizada en 4 bits (NF4 con doble cuantizacion de bitsandbytes) del backbone de texto del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario areen09 en Hugging Face. El modelo base pertenece a Meta Superintelligence Labs y la variante aqui descrita elimina las torres de vision y video, asi como la cabeza de lenguaje (`lm_head`), para aislar unicamente el codificador de texto `MuseGlimmerTextModel` de 52 capas, `hidden_size=6656` y `vocab_size=202048`.

El objetivo principal de esta release es permitir la ejecucion completamente offline del backbone en hardware modesto: dos NVIDIA T4 (2x15 GB de VRAM) o una unica GPU de 24 GB (L4, RTX 3090, RTX 4090 o A100), sin cuantizacion en tiempo de ejecucion ni problemas de memoria en disco. El repositorio ocupa 15,7 GB y se distribuye en 11 shards de safetensors.

Es relevante ahora porque permite a desarrolladores e investigadores hacer fine-tuning QLoRA y extraccion de caracteristicas (feature extraction) de un modelo de 30B en entornos como Kaggle, sin necesidad de infraestructura de gama alta. La model card indica que la cuantizacion fue verificada con una pasada forward y con QLoRA sobre T4 x 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`MuseGlimmerTextModel`), 52 capas |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes), `compute_dtype=float16`; `embed_tokens` en float16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card remite a la licencia y terminos del modelo base) |
| Formato de pesos | safetensors (11 shards, ~15,7 GB en el repo; la model card cita ~17,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only puro de texto con 52 capas, dimension oculta de 6656 y un vocabulario de 202048 tokens. Esta release no entrena un modelo nuevo: toma los pesos del backbone de texto del modelo base `meta-models/Muse-Glimmer-1.5-30B`, elimina las torres de vision y video y el `lm_head`, y cuantiza las 52 capas del decoder a 4 bits NF4 con doble cuantizacion mediante bitsandbytes, manteniendo la matriz de embeddings en float16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas del modelo base. La model card de esta variante solo documenta el proceso de cuantizacion y una verificacion funcional: una pasada forward con `device_map="auto"` que produce `last_hidden_state` de forma `(1, T, 6656)` con valores finitos, y un fine-tuning QLoRA exitoso sobre Kaggle T4 x 2.

## Capacidades

- Extraccion de caracteristicas de texto: el pipeline declarado es `text-classification` y el modelo devuelve `last_hidden_state` de dimension 6656, apto para clasificacion, embeddings y tareas aguas abajo.
- Generacion de texto: no disponible en esta release, ya que el `lm_head` fue eliminado del backbone.
- Razonamiento, codigo y matematicas: no disponible (no hay `lm_head` ni model card que documente estas capacidades del modelo base).
- Vision y video: no disponibles; las torres correspondientes fueron eliminadas.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.
- Fine-tuning QLoRA: verificado sobre Kaggle T4 x 2 segun la model card.

## Casos de uso

- Clasificacion de texto aguas abajo: el modelo devuelve embeddings de 6656 dimensiones por token, por lo que puede usarse como extractor congelado y entrenar una cabeza de clasificacion ligera sobre esos vectores para tareas como moderacion de contenido o clasificacion de sentimiento.
- Fine-tuning QLoRA en entornos gratuitos: la model card confirma que el modelo se puede adaptar con QLoRA en Kaggle T4 x 2, lo que permite experimentar con un backbone de 30B sin presupuesto de GPU dedicada.
- Extraccion de embeddings para busqueda semantica o recuperacion: los `last_hidden_state` pueden alimentar indices vectoriales en pipelines RAG, aunque requieren pooling y normalizacion propios.
- Investigacion academica con recursos limitados: permite estudiar el comportamiento de un modelo de 30B cuantizado a 4 bits en una unica GPU de 24 GB, midiendo degradacion por cuantizacion frente al modelo base.
- Prototipado de tareas de NLP en entornos offline: al cargarse completamente sin conexion y sin cuantizacion en tiempo de ejecucion, es adecuado para demostraciones o pruebas en maquinas sin internet.
- Base para destilacion o alineacion de cabezas especificas: al estar aislado el backbone de texto, se puede conectar un `lm_head` o una cabeza de clasificacion propia y entrenarlos sobre los pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica que el modelo carga en aproximadamente 17,5 GB de VRAM en `T4 x 2` (reparto de 13 GiB por GPU con `max_memory={0: "13GiB", 1: "13GiB"}`), o en una unica GPU de 24 GB con `device_map={"": 0}`.
- GPU recomendadas: NVIDIA T4 x 2, L4, RTX 3090, RTX 4090 o A100 (24 GB o mas).
- Cabe en GPU consumer: si, en RTX 3090 y RTX 4090 (24 GB) segun la model card.
- Opciones de despliegue: `transformers >= 5.15` con `bitsandbytes` y `accelerate`; `device_map="auto"` o `device_map={"": 0}`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para esta release.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks ni datos de modelos comparables de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Text-NF4 | No disponible (30B nominal en el nombre) | No disponible | No disponible | Hugging Face (repo areen09) |
| Muse-Glimmer-1.5-30B (base) | No disponible | No disponible | No disponible | Hugging Face (repo meta-models) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: el `lm_head` fue eliminado, por lo que no puede producir texto ni responder prompts de chat.
- No incluye capacidades de vision ni video: las torres correspondientes fueron eliminadas del modelo base.
- Licencia no disponible en la ficha: la model card remite a la licencia y terminos de uso del modelo base `meta-models/Muse-Glimmer-1.5-30B`, que deben consultarse antes de cualquier uso comercial.
- Riesgo de degradacion por cuantizacion: al ser una cuantizacion 4-bit NF4, la calidad de los embeddings puede diferir respecto al backbone en precision completa; no se documentan evaluaciones cuantitativas de esa degradacion.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificacion previa.
- Sesgos y alucinacion: no hay informacion especifica; al no generar texto, el riesgo de alucinacion se traslada a las cabezas o modelos aguas abajo que se conecten.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 20 de diciembre de 2026; se trata de una publicacion reciente y sin validacion comunitaria.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir requisitos de VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/areen09/Muse-Glimmer-1.5-30B-Text-NF4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
