# jakeatx/Swift-Inkling-2-Mini-ATX-24GB-5.4bpw-GGUF

## Resumen

Swift Inkling 2 Mini ATX 24GB 5.4bpw es una cuantizacion en formato GGUF del modelo Swift Inkling 2 Mini, un fine-tune de Inkling 2 Mini desarrollado por UkisAI y orientado a razonar con menos tokens. El modelo base procede de Thinking Machines y emplea una arquitectura MoE con capacidad multimodal (image-text-to-text). Esta version concreta la publica el usuario jakeatx y esta optimizada para ejecutarse integramente en GPU en tarjetas NVIDIA Ampere de 24 GB, como la RTX 3090.

La cuantizacion usa un esquema mixto NVFP4/Q8_0 de 5,4 bits por peso, con los expertos de las capas 0 a 19 conservados en su forma NVFP4 original, los expertos de las capas 20 a 23, la atencion, los embeddings y la capa de salida en Q8_0, y el router en BF16. Incluye un drafter especulativo derivado del cabezal MTP del propio modelo y proyectores de vision opcionales, lo que permite decodificacion especulativa y entrada de imagenes.

Su relevancia practica es que permite ejecutar un modelo MoE multimodal con contexto de 262.144 tokens en hardware de consumo de gama alta (24 GB), algo poco habitual. Requiere el runtime llamAmpere v0.8 o superior, un fork de llama.cpp, y no carga en llama.cpp estandar. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), con cabezal MTP y torre de vision |
| Parametros totales | 369.561.040 (segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (preset `24ink`) |
| Tipos de cuantizacion | NVFP4 + Q8_0 mixto a 5,4 bpw; drafter Q8_0; proyectores de vision F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con torre de vision y un cabezal MTP (multi-token prediction) del que se deriva el drafter especulativo. Swift Inkling 2 Mini es un fine-tune de Inkling 2 Mini que modifica unicamente los pesos de atencion y la capa de salida (97 de 1.244 tensores); los expertos, el router, los embeddings, la torre de vision y el cabezal MTP son identicos byte a byte al modelo base. El fine-tune busca que el modelo razone con menos tokens, aunque no se detallan en la informacion disponible el volumen de datos, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion de este repositorio mantiene los expertos de las capas 0 a 19 en NVFP4 original sin recuantizar, aplica Q8_0 a los expertos de las capas 20 a 23, atencion, embeddings y capa de salida, y deja el router en BF16. El drafter DSpark se construye a partir del cabezal MTP del modelo y su proyeccion de salida se recalcula desde la capa de salida de Swift. El preset `24ink` fija contexto de 262.144 tokens, un solo slot y cache KV de 4 bits SJ-KVaRN.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes (image-text-to-text) mediante proyector de vision opcional; acepta partes `image_url` en `/v1/chat/completions`.
- Razonamiento con menos tokens gracias al fine-tune de UkisAI.
- Decodificacion especulativa con drafter dedicado (54% de tokens de borrador aceptados en la prueba del autor).
- Contexto largo de hasta 262.144 tokens.
- API compatible con OpenAI a traves de llama-server.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de ventana puede mantener historiales extensos o procesar documentos largos en una sola pasada sin truncar.
- Analisis de documentos con imagenes: al aceptar entradas de imagen, sirve para extraer y razonar sobre capturas, diagramas o paginas escaneadas combinadas con texto.
- Despliegue local en estacion de trabajo: cabe entero en una RTX 3090 de 24 GB, lo que permite inferencia privada sin depender de la nube.
- Razonamiento eficiente en tokens: el fine-tune de UkisAI reduce el numero de tokens de pensamiento, adecuado para tareas interactivas donde la latencia importa.
- Prototipado de agentes con API OpenAI: el servidor expone `/v1/chat/completions`, lo que facilita integrarlo en frameworks existentes sin cambios de codigo.
- Evaluacion de cuantizacion: util para investigadores que quieran medir el impacto de NVFP4/Q8_0 mixto frente al modelo en precision completa con la metrica KLD incluida.
- Generacion asistida por decodificacion especulativa: escenarios de respuesta larga (por ejemplo, redaccion o resumen) donde el drafter acelera la decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica una evaluacion de calidad de la cuantizacion:

| Archivo | Tamano | KLD media | Mismo token top-1 |
|---|---:|---:|---:|
| Swift-Inkling-2-Mini-ATX-NVFP4Q8-5.4bpw.gguf (este repo) vs Swift | 17,56 GB | 0,0033 | 98,0% |
| Inkling-2-Mini-ATX-NVFP4Q8-5.4bpw.gguf vs Inkling (misma receta) | 17,56 GB | 0,0033 | 97,9% |

Medicion sobre un conjunto de chat de codigo, agentes y RAG de 16.200 tokens puntuados, con KV de 4 bits. En velocidad, con el drafter de este repo se aceptaron el 54% de tokens de borrador frente al 42% con el drafter de Inkling, lo que dio una decodificacion un 8% mas rapida (prompt de 100K tokens, temperatura 1, respuesta de 5.120 tokens, una RTX 3090). Las velocidades absolutas remiten al repo jakeatx/Inkling-2-Mini-ATX-GGUF.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 17,56 GB; con drafter (0,45 GB) y proyector de vision (0,35-0,64 GB) se acerca a los 19 GB, dejando margen en 24 GB para cache KV de 4 bits.
- GPU objetivo: NVIDIA Ampere de 24 GB, principalmente RTX 3090; el autor indica tarjetas RTX 30-series.
- Cabe en GPU de consumo de 24 GB (RTX 3090). No se garantiza en GPUs con menos VRAM.
- Despliegue: llama-server de llamAmpere v0.8 o superior (Linux y Windows). No carga en llama.cpp estandar; no se mencionan vLLM, Ollama ni TGI.
- Contexto por defecto de 262.144 tokens con un slot y cache KV SJ-KVaRN de 4 bits mediante `--preset 24ink`.
- Latencia y throughput: solo se reporta la mejora relativa del 8% con el drafter; cifras absolutas no disponibles en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-ATX-24GB-5.4bpw (este repo) | 369.561.040 | 262.144 | NVFP4/Q8_0 5,4 bpw | Apache 2.0 | Requiere llamAmpere; incluye drafter y vision |
| Swift-Inkling-2-Mini-ATX-24GB-4.4bpw | no disponible | no disponible | 4,4 bpw | Apache 2.0 | Version mas pequena del mismo autor |
| Inkling-2-Mini-ATX-NVFP4Q8-5.4bpw | no disponible | no disponible | NVFP4/Q8_0 5,4 bpw | no disponible | Misma receta sobre el modelo base Inkling 2 Mini |

## Limitaciones y advertencias

- Requiere llamAmpere v0.8 o superior; no funciona en llama.cpp estandar, lo que limita la portabilidad.
- Solo se distribuye la version alineada (no censurada); UkisAI no publica version sin censura.
- El conjunto de evaluacion de calidad lo escribio Inkling 2 Mini, no Swift, por lo que mide fidelidad frente al modelo completo pero no calidad absoluta.
- No hay datos publicados de sesgos, tasas de alucinacion ni cobertura de idiomas.
- El contexto de 262.144 tokens depende del preset y de la cache KV de 4 bits; ampliar slots o cambiar flags puede reducir el contexto efectivo o agotar la VRAM.
- La decodificacion especulativa y el rendimiento medido corresponden a una unica prueba en una RTX 3090; no hay garantia de reproducibilidad en otro hardware.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del fine-tune antes de uso comercial.
- El autor no detalla el dataset de entrenamiento del fine-tune ni posibles limitaciones derivadas de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Swift-Inkling-2-Mini-ATX-24GB-5.4bpw-GGUF
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repo de cuantizacion de Inkling: https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-GGUF
- Version 4,4 bpw: https://huggingface.co/jakeatx/Swift-Inkling-2-Mini-ATX-24GB-4.4bpw-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/blob/main/LICENSE
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Sitio de UkisAI: https://ukisai.com
