# ibyteohdear/qwen3_vl_32b_bnb_nf4_v2

## Resumen

`ibyteohdear/qwen3_vl_32b_bnb_nf4_v2` es una cuantizacion de 4 bits del modelo multimodal `prithivMLmods/Qwen3-VL-32B-Instruct-abliterated-v1`, que a su vez deriva de la familia Qwen3-VL de Alibaba. Se trata de un modelo vision-lenguaje (image-text-to-text) de aproximadamente 33.360 millones de parametros, empaquetado con bitsandbytes en formato NF4 con doble cuantizacion y almacenamiento en `uint8`, pensado para reducir el peso en memoria del modelo original en bfloat16.

El modelo conserva intactas en bf16 las partes mas sensibles a la precision: el encoder visual (`model.visual`), los embeddings de tokens, la capa de normalizacion final y la cabeza de lenguaje (`lm_head`). El resto de las capas lineales del transformer de lenguaje se cuantizan a 4 bits. Esto permite cargar un modelo de 32B en GPUs con menos VRAM que las necesarias para la version completa, a costa de una ligera perdida de calidad numerica.

La particularidad del linaje es que el modelo base es una version "abliterated" (tambien etiquetada como "heretic" y "uncensored"), es decir, con los mecanismos de rechazo suavizados o eliminados mediante tecnicas de edicion de pesos. Esto lo hace relevante para investigacion sobre alineamiento, evaluacion de sesgos y experimentacion con modelos sin filtros de rechazo, pero no para despliegues de produccion que requieran salvaguardas. El repositorio es de un autor individual, tiene 56 descargas y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL), cuantizado con bitsandbytes NF4 |
| Parametros totales | 33.357.390.064 (~33,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (nested absmax), compute dtype bfloat16, almacenamiento uint8; visual, embed_tokens, norm y lm_head en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 49,3 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3-VL de 32B, es decir, un transformer de lenguaje combinado con un encoder visual que procesa imagenes y las proyecta al espacio de tokens del modelo de lenguaje, permitiendo tareas image-text-to-text. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esa informacion pertenece al modelo original de Qwen y no se reproduce aqui.

La innovacion de este repositorio concreto es la estrategia de cuantizacion: se aplica bitsandbytes 4-bit con `quant_type="nf4"` y doble cuantizacion para comprimir las capas lineales del modelo de lenguaje, mientras se mantienen en bfloat16 el encoder visual, los embeddings, la normalizacion y la cabeza de salida. Segun la model card, no es necesario pasar `quantization_config` al cargar, ya que la configuracion de cuantizacion viene incluida en el repositorio. Requiere `bitsandbytes`, `accelerate` y `transformers>=4.57`.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes y respuesta a preguntas sobre contenido visual (pipeline image-text-to-text).
- Generacion de codigo y matematicas (heredadas del modelo Qwen3-VL base, aunque no se documentan evaluaciones en este repo).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta cuantizacion concreta.
- Razonamiento multi-paso y uso como agente: no confirmado en la informacion disponible.
- Capacidades multilingues: no documentadas en este repositorio.
- Modo "abliterated"/"uncensored": el modelo base tiene los rechazos suavizados, orientado a experimentacion sin filtros.
- Etiquetas think: la model card de este repositorio no las menciona; no confirmado.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como responde un modelo de 32B con los mecanismos de rechazo editados, comparandolo con la version original alineada, gracias a que la cuantizacion facilita ejecutarlo en hardware mas modesto.
- Analisis de sesgos en modelos multimodales: al procesar imagenes y texto, sirve para auditar como un modelo sin filtros describe personas, escenas o contenido sensible.
- Prototipado de asistentes vision-lenguaje en local: la cuantizacion NF4 reduce el peso en memoria, lo que permite montar demos de image-text-to-text en una sola GPU de gama alta de consumo o profesional.
- Evaluacion de perdida de calidad por cuantizacion: util para medir cuanto degrada el esquema NF4 con doble cuantizacion respecto al modelo en bf16 en tareas de VQA y generacion.
- Experimentacion academica con modelos abliterated: base para papers o tesis que necesiten un modelo grande sin rechazos y con capacidad visual, sin requerir un cluster de GPUs.
- Generacion de descripciones y analisis de imagenes en entornos controlados de laboratorio: por ejemplo, etiquetado o estudio de contenido visual donde no se requieran salvaguardas de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 49,3 GB, por lo que se necesita al menos una GPU con ~48 GB de VRAM para cargarlo completo en 4-bit (por ejemplo, A6000, A100 80GB o H100). Con offloading a CPU mediante `device_map="auto"` puede ejecutarse en GPUs mas pequenas, a costa de latencia.
- GPU recomendadas: A100 80GB, H100, A6000 48GB para carga completa; RTX 4090 (24GB) solo con offloading parcial o cuantizaciones adicionales.
- Cabe en GPU de consumo: no de forma completa en 24GB; requiere offloading o cuantizacion mas agresiva.
- Opciones de despliegue: `transformers` con `bitsandbytes` y `accelerate` (metodo documentado). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato NF4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ibyteohdear/qwen3_vl_32b_bnb_nf4_v2` | ~33,4B | no disponible | 4-bit NF4 | no disponible | Hugging Face (56 descargas) |
| `prithivMLmods/Qwen3-VL-32B-Instruct-abliterated-v1` (base) | ~32B | no disponible | bf16 | no disponible | Hugging Face |
| Qwen3-VL-32B-Instruct (original) | ~32B | no disponible | bf16 | no disponible en esta ficha | Hugging Face |

La comparativa se limita al linaje directo porque la informacion proporcionada no incluye datos de rendimiento ni de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Modelo "abliterated"/"uncensored": los mecanismos de rechazo estan suavizados o eliminados, lo que implica riesgo de generar contenido inapropiado, danino o ilegal. No apto para produccion sin capas de moderacion externas.
- Cuantizacion 4-bit: perdida de precision respecto al bf16, con posible degradacion en tareas de razonamiento complejo, matematicas o comprension visual fina.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad en este repositorio.
- Licencia no declarada: no se puede confirmar el uso comercial; hay que remitirse al modelo base y a la licencia original de Qwen3-VL.
- Idiomas no documentados: no se puede garantizar soporte de castellano ni de otros idiomas.
- Longitud de contexto no especificada en este repo.
- Repositorio de autor individual con 56 descargas y 0 likes: sin garantias de mantenimiento ni soporte.
- Requiere `transformers>=4.57`, `bitsandbytes` y `accelerate`; el soporte en otros runtimes (vLLM, TGI) no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4_v2
- Modelo base: https://huggingface.co/prithivMLmods/Qwen3-VL-32B-Instruct-abliterated-v1
