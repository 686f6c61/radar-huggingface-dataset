# aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo multimodal Muse-Glimmer 1.5 30B de Meta, publicada por el usuario aimlapi. Se trata de una variante "abliterated" o "uncensored": los pesos incluyen una edicion de la direccion de rechazo (refusal direction) aplicada directamente sobre el modelo base, de modo que el modelo reduce sus negativas a responder ciertas peticiones. El pipeline declarado es image-text-to-text, por lo que el modelo acepta imagenes y texto como entrada.

El modelo base cuenta con 27.854.794.240 parametros segun los metadatos del Hub, lo que corresponde a la denominacion comercial de 30B. La build es experimental y se distribuye como una coleccion de cuantizaciones que van desde Q8_0 (29,61 GB) hasta IQ2_XXS (7,96 GB), mas proyectores de vision separados de 3,85 GB y una LoRA de 8,62 MB que aplica la edicion sobre un GGUF estandar. El repositorio ocupa 240,4 GB y acumula 229.384 descargas y 243 likes, lo que indica una adopcion notable en el ecosistema llama.cpp.

La relevancia actual radica en que permite ejecutar localmente un modelo multimodal de casi 28B parametros con cuantizaciones de 7 a 17 GB, aptas para GPU de consumo, sin dependencia de APIs externas. La ficha no dispone de informacion sobre arquitectura interna, datos de entrenamiento, contexto o benchmarks estandar, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, RCO IQ3_S_RCO, IQ2_M, RCO IQ2_XXS_RL, IQ2_S, IQ2_XS, RCO IQ2_XXS_RM, IQ2_XXS, GSQ-RCO IQ2_XXS_S, RCO IQ2_XXS_RXS |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyectores de vision en BF16 y F16 y una LoRA en GGUF |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, cabezas, uso de MoE o de mecanismos hibridos). Lo unico confirmado es que el pipeline es image-text-to-text, que existe un proyector de vision independiente del modelo de lenguaje y que los pesos se distribuyen en GGUF para su uso con llama.cpp. La cuantizacion emplea imatrix, segun los tags del repositorio.

El proceso de "abliteration" consiste en una edicion de la direccion de rechazo incorporada en los pesos, aplicada por el autor de la cuantizacion sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Se ofrece tambien una LoRA de 8,62 MB que reproduce esa edicion sobre un GGUF estandar. Las metricas de fidelidad frente al modelo original BF16 se calcularon sobre 16 fragmentos de 2.048 tokens; no se informa de datos de entrenamiento, numero de tokens, composicion del dataset ni de si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato GGUF compatible con llama.cpp.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante proyectores de vision BF16 o F16.
- Razonamiento y generacion de codigo: las metricas del autor incluyen evaluacion especifica de "Code top-1" y "Code KL", lo que indica que el modelo se evalua tambien en codigo.
- Reduccion de rechazos gracias a la edicion de la direccion de rechazo (variante uncensored/abliterated).
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Ejecucion local en GPU de consumo: con Q4_K_M (16,94 GB) o IQ4_XS (15,22 GB) el modelo cabe en tarjetas de 24 GB como la RTX 4090, permitiendo inferencia privada sin API externa.
- Analisis de imagenes en entornos con requisitos de privacidad: usando el proyector de vision BF16 (3,85 GB) junto con una cuantizacion Q4_K_M se pueden procesar capturas, documentos escaneados o fotografias sin enviar datos a terceros.
- Generacion de codigo asistida: las metricas de "Code top-1" y "Code KL" del autor muestran que el modelo se evalua en tareas de codigo; puede integrarse en asistentes de desarrollo locales con llama.cpp.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin la direccion de rechazo, comparando respuestas frente al modelo base original.
- Despliegue en hardware limitado: las cuantizaciones IQ2 (7,46-9,85 GB) y las variantes RCO/GSQ-RCO permiten ejecutar el modelo en GPUs de 12 GB o menos con perdidas de fidelidad medidas (top-1 de 76,9% a 84,8% frente al BF16).
- Ajuste fino ligero: la LoRA de 8,62 MB que aplica la edicion permite reproducir la variante uncensored sobre cualquier GGUF estandar del modelo base sin descargar los pesos editados completos.
- Prototipado de aplicaciones multimodales: la compatibilidad con endpoints y con llama.cpp facilita integrar el modelo en pipelines de pruebas antes de pasar a despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona, en cambio, metricas de fidelidad de la cuantizacion frente al modelo original BF16 (top-1 agreement sobre 16 fragmentos de 2.048 tokens) y velocidad medida con llama-bench en una H100 de 80 GB:

| Cuantizacion | Tamano | Top-1 agreement | Tok/s generacion |
|---|---:|---:|---:|
| Q8_0 | 29,61 GB | 95,7% | 73,6 |
| Q6_K | 22,87 GB | 95,7% | 78,2 |
| Q5_K_M | 19,81 GB | 95,2% | 80,6 |
| Q4_K_M | 16,94 GB | 94,0% | 91,9 |
| IQ4_XS | 15,22 GB | 93,9% | 110,1 |
| Q3_K_M | 13,68 GB | 90,3% | 98,9 |
| IQ3_S | 12,52 GB | 91,6% | 80,1 |
| IQ3_XXS | 11,14 GB | 89,1% | 88,8 |
| Q2_K | 10,69 GB | 86,0% | 119,8 |
| IQ2_M | 9,85 GB | 85,6% | 89,6 |
| IQ2_S | 9,13 GB | 82,6% | 91,3 |
| IQ2_XS | 8,71 GB | 80,6% | 94,4 |
| IQ2_XXS | 7,96 GB | 75,6% | 102,4 |

Las variantes RCO y GSQ-RCO (LoRA 1.1 integrada) se midieron en una A100 con metricas de texto y codigo:

| Cuantizacion | Tamano | Text top-1 | Text KL | Code top-1 | Code KL |
|---|---:|---:|---:|---:|---:|
| RCO IQ2_XXS_RXS | 7,46 GB | 76,882% | 0,463859 | 79,399% | 0,433517 |
| GSQ-RCO IQ2_XXS_S | 7,95 GB | 80,663% | 0,330077 | 81,953% | 0,326984 |
| RCO IQ2_XXS_RM | 8,70 GB | 84,806% | 0,197388 | 85,264% | 0,220786 |

Estos numeros "se publicaron con la build" y el autor indica que no los ha vuelto a ejecutar.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere ~30 GB; Q4_K_M ~17-19 GB; IQ4_XS ~15-17 GB; IQ2_XXS ~8-10 GB. Sumar ~4 GB si se usa el proyector de vision BF16/F16.
- GPU recomendadas: H100 80 GB para las cuantizaciones mayores y para las mediciones oficiales; A100 para las variantes RCO/GSQ-RCO.
- GPU de consumo: la RTX 4090 (24 GB) puede ejecutar Q4_K_M, IQ4_XS y cuantizaciones inferiores con espacio para el contexto; GPUs de 12 GB pueden usar las variantes IQ3_XXS, Q2_K e IQ2.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (cargando el GGUF), y cualquier servidor compatible con GGUF. La cuantizacion IQ2 y las variantes RCO requieren versiones recientes de llama.cpp.
- Rendimiento medido en H100 80 GB con llama-bench: entre 73,6 tok/s (Q8_0) y 119,8 tok/s (Q2_K) en generacion; la cuantizacion IQ4_XS alcanza 110,1 tok/s. Latencia no reportada.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos en la informacion disponible, por lo que la comparativa con alternativas de la misma categoria no es posible. En su lugar, la comparacion interna entre cuantizaciones del mismo modelo se recoge en la tabla de benchmarks. El modelo original sin editar (meta-models/Muse-Glimmer-1.5-30B) es el referente natural de fidelidad, pero no se dispone de sus especificaciones detalladas (contexto, idiomas, benchmarks) en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion abliterated elimina la direccion de rechazo de forma deliberada: el modelo puede responder a peticiones que el modelo base rechazaria, lo que traslada al operador la responsabilidad sobre el uso.
- Es una build experimental segun el propio autor; no se ha vuelto a ejecutar la evaluacion publicada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni benchmarks estandar.
- Las cuantizaciones muy bajas pierden fidelidad de forma medible: IQ2_XXS cae al 75,6% de top-1 agreement frente al BF16 original y Q2_K al 86,0%; su uso en produccion debe valorarse con cautela.
- No se dispone de informacion sobre sesgos, cobertura idiomatica ni longitud de contexto.
- Licencia Apache 2.0: permite uso comercial, pero debe tenerse en cuenta que el modelo base proviene de meta-models y que las condiciones de la variante editada pueden estar sujetas a la licencia del modelo original; no se detallan en la informacion proporcionada.
- La edicion de la direccion de rechazo puede afectar tambien a la calidad general y a la utilidad en tareas sensibles; no se aportan metricas especificas de ese impacto.
- Para tareas de vision, el proyector debe descargarse por separado (3,85 GB) y configurarse correctamente (BF16 en CUDA, F16 con --no-mmproj-offload en CPU).

## Enlaces

- Hugging Face: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de la variante abliterated (segundo repositorio del autor): https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated
- Checksums SHA-256: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/SHA256SUMS
- Resultados GSQ-RCO (A100): https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/gsq-results.json
- API del autor: https://aimlapi.com/uncensored-ai
