# luxfi/zen-guard-stream-4b

## Resumen

`luxfi/zen-guard-stream-4b` es una edicion ("Lux Network Edition") del modelo de guardrail y moderacion de contenido en streaming `zenlm/zen-guard-stream-4b`, publicado por Zen LM y co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. Se distribuye como un finetune del checkpoint canonico `zenlm/zen-guard-stream-4b` orientado a nodos L0/L1 de Lux Network, con atestacion post-cuantica e inferencia verificable on-chain.

El modelo cuenta con 4.025.102.336 parametros (aproximadamente 4.000 millones) almacenados en pesos safetensors, con un repositorio de 8,1 GB, y se etiqueta con el pipeline `text-classification`, aunque los tags de arquitectura apuntan a la familia `qwen3` con `custom_code` y capacidad de `feature-extraction`. Su proposito concreto es actuar como filtro de seguridad y moderacion sobre flujos de texto, clasificando contenido potencialmente danino antes de que llegue a un usuario o a otro sistema.

Su relevancia radica en que cubre una necesidad operativa muy concreta: un guardrail open weight con licencia Apache-2.0, ejecutable en infraestructura propia, que se puede desplegar con `text-embeddings-inference` y es compatible con endpoints estandar. La model card no detalla datos de entrenamiento, longitudes de contexto ni metricas de evaluacion, por lo que las secciones correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen3 (tag `qwen3`, `custom_code`), sin detalle de capas publicado |
| Parametros totales | 4.025.102.336 (~4,0 B) |
| Parametros activos | No aplica segun la informacion disponible (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; 8,1 GB de repositorio) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia arquitectonica Qwen3 y se carga mediante `transformers` con codigo personalizado (`custom_code`). El pipeline declarado es `text-classification`, mientras que los tags incluyen tambien `feature-extraction` y `text-embeddings-inference`, lo que sugiere que el checkpoint puede operar tanto como clasificador de secuencias (por ejemplo, etiquetas de seguridad) como extractor de representaciones para puntuar texto. No se publica el numero de capas, cabezas de atencion, dimensiones ocultas ni si emplea atencion con ventana deslizante o atencion completa.

El checkpoint `luxfi/zen-guard-stream-4b` es un finetune del modelo base `zenlm/zen-guard-stream-4b`, segun los metadatos `base_model` y `base_model_relation: finetune`. No se documentan el volumen de tokens de entrenamiento, la composicion del dataset, la politica de anotacion ni si se aplicaron tecnicas de alineamiento como RLHF o DPO. Tampoco se describe ningun mecanismo de decodificacion especulativa, atencion lineal u otra innovacion tecnica. La model card unicamente contextualiza la edicion Lux como una distribucion de computo derivada del maestro canonico para nodos L0/L1 con atestacion post-cuantica e inferencia verificable on-chain, sin especificar los cambios tecnicos concretos respecto al modelo base.

## Capacidades

- Clasificacion de texto en modo guardrail: evaluacion de contenido para moderacion y seguridad, con etiquetado de entrada orientado a politicas de contenido.
- Extraccion de caracteristicas y embeddings de texto, habilitada por el tag `feature-extraction` y el soporte de `text-embeddings-inference`.
- Operacion sobre flujos de texto ("stream"), segun el nombre del modelo y la descripcion de guardrail en streaming; no se detalla el mecanismo exacto de chunking o ventana.
- Integracion mediante la libreria `transformers` y compatibilidad declarada con endpoints (`endpoints_compatible`), lo que permite servir el modelo tras una API estandar.
- Soporte exclusivamente en ingles: el campo `language` declara un unico idioma (`en`).
- No se documentan capacidades de razonamiento multi-paso, tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Moderacion de contenido generado por usuarios: el modelo se interpone entre la entrada del usuario y la aplicacion para clasificar mensajes y rechazar contenido que viole la politica, aprovechando su naturaleza de guardrail y su licencia Apache-2.0 para despliegue propio.
- Filtrado de salida de un LLM generativo: se coloca como capa posterior al modelo generador, evaluando la respuesta antes de mostrarla al usuario para reducir la exposicion a contenido danino, algo habitual en arquitecturas de salvaguarda en dos etapas.
- Guardrail en streaming para chats en tiempo real: su orientacion a flujos de texto permite clasificar fragmentos a medida que se generan, de modo que la aplicacion pueda cortar una respuesta antes de completarla; encaja en sistemas donde la latencia por fragmento es critica.
- Moderacion en plataformas de comunidad (foros, comentarios, mensajeria): el modelo se sirve con `text-embeddings-inference` o `transformers` detras de un endpoint y se aplica a cada mensaje publicado, con la ventaja de que no requiere enviar datos a un tercero.
- Clasificacion de tickets y solicitudes de soporte: ademas del etiquetado de seguridad, el pipeline `text-classification` permite adaptar el checkpoint a categorias operativas (abuso, spam, solicitud legitima) cuando se dispone de cabezas o prompts adecuados.
- Alineamiento de datos de entrenamiento: como extractor de caracteristicas, puede puntuar grandes volumenes de texto para filtrar ejemplos toxicos o no deseados antes de construir datasets de entrenamiento o evaluacion.
- Verificacion de inferencia en entornos on-chain: la edicion Lux esta pensada para nodos L0/L1 con atestacion post-cuantica, por lo que encaja en pipelines donde la ejecucion del guardrail debe ser auditable y verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 4.025.102.336 parametros en precision completa (fp32) se requieren aproximadamente 16 GB de VRAM; en bf16/fp16, unos 8 GB; en cuantizacion de 8 bits, alrededor de 4 GB; en 4 bits, en torno a 2-2,5 GB. Son estimaciones calculadas a partir del numero de parametros, no cifras publicadas por el autor.
- GPU recomendadas: el modelo cabe comodamente en una NVIDIA A100 (40/80 GB), H100 o L40S en bf16, con margen amplio para lotes grandes y contexto extendido.
- GPU de consumo: si cabe en tarjetas consumer de gama alta, como RTX 4090 (24 GB, bf16 sin problemas) y RTX 3090 (24 GB); con cuantizacion 4 u 8 bits cabria tambien en GPUs de 8-12 GB, siempre que el runtime soporte el formato.
- Opciones de despliegue: el repositorio declara `transformers` como libreria, con tags `text-embeddings-inference` y `endpoints_compatible`. Los metadatos del Hub no listan GGUF, por lo que `llama.cpp`/Ollama requeririan conversion propia desde safetensors; vLLM y TGI son opciones razonables solo si el `custom_code` de la arquitectura Qwen3 esta soportado por la version del servidor.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de latencia por token ni de throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luxfi/zen-guard-stream-4b | 4,0 B | no disponible | Guardrail / moderacion en streaming (text-classification) | Apache-2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| zenlm/zen-guard-stream-4b | no disponible en la informacion | no disponible | Guardrail / moderacion en streaming | Apache-2.0 (heredada del finetune) | Hugging Face, es el modelo base |
| Otros modelos de guardrail de ~4 B | no disponible | no disponible | Moderacion de contenido | no disponible | no disponible |

La unica comparacion documentada con datos es frente al modelo base `zenlm/zen-guard-stream-4b`, del que este checkpoint es un finetune. No se dispone de informacion sobre alternativas comparables de otros fabricantes en la informacion proporcionada, ni de datos de rendimiento que permitan un ranking objetivo.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion publicada sobre sesgos demograficos, culturales o linguisticos del modelo.
- Riesgo de alucinacion y falsos positivos/negativos: no se publican tasas de error, matriz de confusion ni evaluaciones de robustez frente a ataques de evasion, algo especialmente sensible en un guardrail, donde un falso negativo implica contenido danino no filtrado.
- Cobertura idiomatica limitada: el modelo solo declara ingles (`en`); su uso en castellano u otros idiomas no esta soportado ni evaluado.
- Contexto desconocido: al no publicarse la longitud de contexto, no se puede garantizar el comportamiento del modelo en entradas largas ni en fragmentos de streaming de tamano arbitrario.
- Despliegue con codigo personalizado: la etiqueta `custom_code` implica que el runtime debe confiar y ejecutar codigo del repositorio, lo que exige revision previa en entornos de produccion y puede limitar la compatibilidad con servidores de inferencia estandar.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos; conviene revisar los archivos `LICENSE` y `NOTICE` del repositorio por si anaden requisitos.
- Procedencia y trazabilidad de la edicion Lux: la model card indica que la distribucion esta orientada a nodos L0/L1 con atestacion post-cuantica e inferencia on-chain, pero no detalla que cambios tecnicos introduce respecto al checkpoint de `zenlm`; no hay evidencia publicada de evaluaciones independientes de esta edicion.
- Baja adopcion observada: 0 descargas y 0 likes en el momento de la consulta, sin fecha de publicacion de evaluaciones; el modelo se creo y actualizo con solo 20 segundos de diferencia, lo que sugiere un artefacto recien subido y sin validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luxfi/zen-guard-stream-4b
- Modelo base: https://huggingface.co/zenlm/zen-guard-stream-4b
- Ficheros del modelo: https://huggingface.co/zenlm/zen-guard-stream-4b/tree/main
- Coleccion Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
