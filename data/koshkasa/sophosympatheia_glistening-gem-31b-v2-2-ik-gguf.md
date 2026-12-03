# Koshkasa/sophosympatheia_Glistening-Gem-31B-v2.2-IK-GGUF

## Resumen

Glistening-Gem-31B-v2.2-IK-GGUF es una cuantizacion GGUF del modelo de lenguaje Glistening-Gem-31B-v2.2, un modelo de 30.697.345.596 parametros (aproximadamente 30,7 mil millones) construido mediante fusion de modelos con mergekit sobre una base de la familia Gemma. El autor de la cuantizacion es Koshkasa, mientras que el modelo original fue desarrollado por sophosympatheia. Esta version esta disenada especificamente para la libreria ik_llama.cpp, una bifurcacion de llama.cpp que admite tipos de cuantizacion propios no compatibles con la version principal.

El objetivo de esta publicacion es ofrecer una representacion compacta del modelo: un archivo de 14.386,8 MiB (unos 14,1 GiB) que comprime los 30,7 mil millones de parametros a una media de 3,93 bits por peso (bpw), con un rango por capa de entre 3,21 y 4,26 bpw. Se trata de una cuantizacion de precision mixta generada con un plan de tipos de tensor especificos de ik_llama.cpp y calibracion imatrix, manteniendo el embedding de tokens en IQ5_K.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~31B en hardware con alrededor de 14-16 GB de VRAM, algo impensable con los pesos en precision completa. No obstante, la advertencia critica es que el archivo no puede cargarse con llama.cpp estandar, solo con ik_llama.cpp, lo que limita su portabilidad. El modelo esta etiquetado como "not-for-all-audiences" y su model card no documenta idiomas, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma, segun tag gemma4); detalles no disponibles |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF de precision mixta, media 3,93 bpw (rango 3,21-4,26 bpw por capa); token_embd en IQ5_K; tipos exclusivos de ik_llama.cpp |
| Idiomas soportados | No disponibles (tag "en" sugiere ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |
| Tamano del repo | 15,1 GB |
| Tamano del archivo principal | 14.386,8 MiB (~14,1 GiB) |
| Capas | 60 |
| Libreria de inferencia | ik_llama.cpp |
| Metodo de cuantizacion | imatrix, plan dry-run con --target-size 14g, tipos especificos de ik_llama.cpp |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Gemma (tag "gemma4") y su naturaleza de transformer con 60 capas. El modelo original Glistening-Gem-31B-v2.2 fue creado por sophosympatheia mediante tecnicas de fusion de modelos (mergekit), lo que implica que combina pesos de varios modelos preentrenados o ajustados para obtener un comportamiento hibrido. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de esta publicacion concreta reside en el proceso de cuantizacion: se genero un plan con llama.cpp (incluyendo el PR #15550) mediante una ejecucion dry-run con objetivo de tamano de 14 GB, y posteriormente se sustituyo por tipos de tensor especificos de ik_llama.cpp de tamano similar pero mejor ajustados. El resultado es una asignacion de bits por capa no uniforme que prioriza la fidelidad en las capas mas sensibles. El embedding de tokens se mantiene en IQ5_K (924,0 MiB), un tipo de mayor precision relativa. Esta estrategia de precision mixta busca maximizar la calidad dentro de una restriccion estricta de tamano.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y la etiqueta "conversational" indica uso orientado a dialogo.
- Razonamiento y generacion de texto general: capacidades heredadas del modelo base de ~31B, aunque no se documentan tareas especificas.
- Soporte multilingue: no documentado; la unica etiqueta de idioma es "en" (ingles).
- Tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- Ajuste fino o fusion orientada a estilo: al ser un merge de sophosympatheia, probablemente orientado a prosa creativa y conversacion, aunque esto no se confirma en la model card.

## Casos de uso

- Generacion creativa y escritura asistida: un modelo de ~31B con 3,93 bpw cabe en ~14-16 GB de VRAM, lo que permite ejecutarlo en una unica GPU de consumo alta (RTX 4090 de 24 GB) para tareas de redaccion, lluvia de ideas y continuacion de texto con calidad cercana al modelo completo.
- Prototipado de chatbots conversacionales: la etiqueta "conversational" y el formato GGUF permiten desplegar un asistente de dialogo local sin depender de APIs externas, util para pruebas de concepto y entornos con requisitos de privacidad.
- Evaluacion de tecnicas de cuantizacion: este repositorio sirve como caso de estudio de precision mixta con imatrix y tipos de ik_llama.cpp, util para investigadores que comparan la degradacion de calidad frente al modelo base en safetensors.
- Investigacion sobre fusion de modelos: al derivar de un merge de mergekit, permite estudiar el comportamiento de modelos fusionados en entornos de recursos limitados.
- Despliegue en estaciones de trabajo con una sola GPU: con ~14,1 GiB de pesos, encaja en GPUs de 16 GB (RTX 4080, A4000) o 24 GB, dejando margen para el contexto KV cache en funcion de la ventana configurada.
- Experimentacion local sin conexion: al ser un archivo unico GGUF, se puede distribuir y ejecutar en maquinas aisladas para tareas de generacion de texto donde no se requiere conexion a internet.
- Benchmarking de inferencia en ik_llama.cpp: util para medir throughput y latencia de los tipos de cuantizacion propios de esta bifurcacion frente a llama.cpp estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base o con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,1 GiB solo para los pesos; con contexto KV cache y overhead del runtime, se recomienda un minimo de 16 GB de VRAM y idealmente 20-24 GB para contextos largos.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 4080 (16 GB) para contextos cortos, A4000 (16 GB), A5000 (24 GB), A6000 (48 GB) o A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 4080; en GPUs de 12 GB no cabe sin offloading a RAM.
- Opciones de despliegue: exclusivamente ik_llama.cpp (los tipos de cuantizacion son incompatibles con llama.cpp principal); no se garantiza compatibilidad con Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Glistening-Gem-31B-v2.2-IK-GGUF (este) | ~30,7 B | No disponible | GGUF 3,93 bpw (ik_llama) | Apache 2.0 | Solo ik_llama.cpp |
| sophosympatheia/Glistening-Gem-31B-v2.2 (base) | ~30,7 B | No disponible | safetensors (fp16/bf16) | Apache 2.0 | Transformers, vLLM, etc. |
| Cuantizaciones GGUF estandar de ~31B (p. ej. Q4_K_M) | ~30-31 B | Segun modelo | GGUF ~4,5-5 bpw | Segun modelo | llama.cpp, Ollama |
| Modelos densos ~30B de referencia (p. ej. familia Gemma 2 27B) | ~27 B | 8K-128K segun variante | Multiples | Gemma license (no Apache) | Amplia |

La comparativa cuantitativa de rendimiento no esta disponible porque la model card no publica benchmarks. La diferencia clave frente al modelo base es el tamano (14,1 GiB frente a ~60 GB en bf16) y la restriccion de compatibilidad (solo ik_llama.cpp). Frente a cuantizaciones GGUF estandar de ~31B, este archivo usa menos bits por peso (3,93 frente a ~4,5-5 de un Q4_K_M tipico), lo que reduce el tamano a costa de posible perdida de calidad, compensada parcialmente por la asignacion por capa.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estandar: el archivo usa tipos de cuantizacion exclusivos de ik_llama.cpp y no puede cargarse con la version principal, Ollama ni la mayoria de runtimes genericos.
- Contenido no apto para todas las audiencias: la etiqueta "not-for-all-audiences" advierte de que el modelo puede generar contenido sensible; no se recomienda su despliegue sin filtros en entornos publicos.
- Riesgo de alucinacion: inherente a los modelos de ~31B, agravado por la cuantizacion agresiva a 3,93 bpw, que puede degradar la fidelidad en tareas de razonamiento complejo.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea limitado.
- Contexto: no documentado; no se puede garantizar una ventana larga ni su comportamiento con contextos extendidos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es una fusion cuyo origen debe verificarse por separado; la licencia del merge no cubre necesariamente todos los componentes originales.
- Falta de benchmarks: no hay datos publicados que permitan estimar la perdida de calidad frente al modelo base en tareas concretas.
- Modelo derivado de una fusion: el comportamiento puede ser menos predecible que el de un modelo entrenado de forma nativa, y la model card no documenta el proceso de alineacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Koshkasa/sophosympatheia_Glistening-Gem-31B-v2.2-IK-GGUF
- Modelo base: https://huggingface.co/sophosympatheia/Glistening-Gem-31B-v2.2
- Libreria ik_llama.cpp: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
