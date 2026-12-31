# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-SNAP-GGUF

## Resumen

Qwen3.8-27B-Heretic-FITQ2-3.5bpw-SNAP-GGUF es un paquete de pesos cuantizados en formato GGUF del modelo Qwen 3.8 de 27B de parametros con la edicion "Heretic" (ablacion direccional para eliminar rechazos) aplicada por Umranz. Lo publica abliter8-ai como adaptacion al motor snapFIT para equipos con Snapdragon X, manteniendo los codigos nativos FITQ 2.0 del checkpoint padre de 3,5 bits por peso. El archivo unico pesa 14,78 GB (13,77 GiB) y conserva una perplexity de 5,3442 frente a 5,3747 del BF16 de referencia (KLD medio 0,0280).

El modelo base es un hibrido Gated DeltaNet + atencion con 27.360 millones de parametros, ventana de contexto de 262.144 tokens y entrada multimodal (texto e imagen). Esta publicacion, sin embargo, es solo texto: la arquitectura GGUF declarada es `qwen35` y los tensores son 409 FITQ 2.0, 360 F32 y 49 Q8_0. Su relevancia practica reside en que permite ejecutar un modelo de 27B sobre memoria unificada de 32 GB en hardware ARM Snapdragon X con un rendimiento medido de 11,97 tok/s con modelo borrador.

No obstante, es un artefacto muy especializado: requiere el motor snapFIT (fork de llama.cpp con kernels FITQ 2.0) y no funciona en llama.cpp estandar. Su licencia es Apache 2.0, lo que facilita el uso comercial, aunque los datos de idiomas, benchmarks y tamaño de entrenamiento no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Gated DeltaNet + atencion (GGUF `qwen35`); derivado de Qwen 3.8 27B |
| Parametros totales | 27.320.697.856 (27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (modelo base); 24.576 tokens en el test registrado |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw (409 tensores FITQ 2.0, 360 F32, 49 Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un archivo LFS de 14.783.082.496 bytes, 13,77 GiB) |
| Entrada | Texto e imagen en el modelo base; solo texto en este GGUF |
| Motor requerido | snapFIT (fork de llama.cpp 1.2.0-dev con kernels FITQ 2.0); no compatible con llama.cpp estandar |
| Modelo base | abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw (a su vez derivado de Umranz/Qwen3.8-27B-heretic) |

## Arquitectura y entrenamiento

El modelo de partida, Qwen 3.8 27B, emplea una arquitectura hibrida que combina capas Gated DeltaNet (atencion lineal con estado recurrente de tipo delta) y capas de atencion convencional, lo que permite una ventana de 262.144 tokens con coste computacional subcuadratico en la parte lineal. Sobre esa base, Umranz aplico una edicion "Heretic" de ablacion direccional para eliminar comportamientos de rechazo, y abliter8-ai empaqueto los pesos del checkpoint provisional de 3,5 bpw en codigos FITQ 2.0 compact formadas en un unico GGUF para el motor snapFIT.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La unica informacion numerica de fidelidad es la ofrecida por el packer: perplexity de 5,3442 frente a 5,3747 del BF16 de referencia, KLD medio de 0,0280 (mediana 0,0128, p90 0,0646) sobre 400 matrices, y una comprobacion de coseno superior a 0,999 frente a una copia de 8 bits de los mismos pesos. Destaca que la perplexity del cuantizado es ligeramente inferior (mejor) a la del BF16 de referencia.

## Capacidades

- Generacion de texto conversacional en el GGUF publicado; el modelo base admite tambien entrada de imagen, pero esta publicacion se declara solo texto.
- Razonamiento en multiples pasos sobre contexto muy largo, hasta el limite de 262.144 tokens de la arquitectura, aunque el test registrado se ejecuto con 24.576.
- El tag de pipeline es `image-text-to-text`, pero la model card indica expresamente que el archivo es solo texto.
- Uso en equipos ARM Snapdragon X con memoria unificada, mediante el motor snapFIT.
- Terminacion conversacional; el autor no documenta soporte explicito de tool calling ni de function calling en esta model card.
- Capacidades multilingues: no disponible en la informacion publicada.
- Presenta la edicion Heretic, cuyo proposito es reducir los mecanismos de rechazo del modelo original; no hay mas detalle exhaustivo sobre el metodo.

## Casos de uso

- Inferencia local en portatiles Snapdragon X con 32 GB de memoria unificada: es el escenario para el que se ha disenado y probado, con 11,97 tok/s usando modelo borrador y 5,06 tok/s sin el.
- Procesamiento de documentos largos en local: la ventana de 262.144 tokens permite analizar libros, informes o expedientes completos sin fragmentar, siempre que el motor y la memoria lo permitan.
- Asistentes conversacionales sin censura en entornos de investigacion sobre seguridad: la edicion Heretic reduce rechazos y permite estudiar el comportamiento del modelo ante peticiones sensibles en entorno controlado.
- Generacion asistida de texto y codigo en entornos sin conexion: al ser un GGUF de 14,78 GB ejecutable en memoria unificada, sirve para tareas de redaccion y programacion offline en portatiles ARM.
- Evaluacion comparativa de tecnicas de cuantizacion (FITQ 2.0 a 3,5 bpw): el repo incluye metricas de KLD y perplexity que permiten validar la fidelidad de la cuantizacion frente al BF16.
- Prototipado de pipelines de agentes en hardware de bajo consumo: aunque no se documenta tool calling en esta model card, el modelo base es conversacional y puede integrarse en bucles de razonamiento multi-paso con el contexto disponible.
- Investigacion sobre ablacion direccional en modelos instruct: util para reproducir o analizar el efecto de la edicion Heretic comparando con Qwen 3.8 27B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas cifras de rendimiento publicadas son:

| Metrica | Valor |
|---|---|
| Velocidad, con modelo borrador | 11,97 tok/s |
| Velocidad, sin modelo borrador | 5,06 tok/s |
| Perplexity (FITQ 2.0 3,5 bpw) | 5,3442 |
| Perplexity (BF16 ref) | 5,3747 |
| KLD medio | 0,0280 |
| KLD mediana | 0,0128 |
| KLD p90 | 0,0646 |
| Memoria pico registrada | 22,5 GB |
| Contexto usado en el test | 24.576 tokens |
| Dispositivo de prueba | Qualcomm Snapdragon X X1-26-100 Oryon, 32 GB, Ubuntu 26.04.1 LTS |

## Requisitos de hardware

- Descarga: 13,77 GiB en un unico archivo GGUF (14.783.082.496 bytes); el repo completo ocupa 43,8 GB segun metadatos de Hugging Face.
- Memoria en ejecucion: 22,5 GB pico medidos en Snapdragon X X1-26-100 con contexto de 24.576 tokens. La memoria de trabajo y la cache KV se suman a los 13,77 GiB de pesos.
- Hardware probado: Qualcomm Snapdragon X X1-26-100 Oryon con 32 GB de memoria unificada, Ubuntu 26.04.1 LTS, kernel 7.2.2-jg1-memlat con gobernador de memoria de Qualcomm.
- Motor: snapFIT (`snapfit-build12-vk`, llama.cpp 1.2.0-dev con kernels FITQ 2.0, repack de CPU con filtro de prioridad, gate Vulkan para KV). llama.cpp estandar no puede cargar los tensores FITQ 2.0.
- GPU NVIDIA/AMD/Intel: no disponible; la model card indica que el hardware no incluido en la matriz esta sin probar, no descartado.
- Cabe en GPU de consumo: no disponible (no hay pruebas publicadas en RTX 4090, 3090 u otras).
- Opciones de despliegue: snapFIT es la unica via reportada; vLLM, Ollama y TGI no estan soportados para este archivo.
- Latencia y throughput: 11,97 tok/s con borrador y 5,06 tok/s sin el, en un registro unico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-SNAP-GGUF | 27,36 B | 262.144 | FITQ 2.0 3,5 bpw | Apache 2.0 | Solo texto, requiere snapFIT, probado en Snapdragon X |
| Umranz/Qwen3.8-27B-heretic | 27,36 B | 262.144 | BF16 (base) | no disponible | Modelo padre con edicion Heretic; multimodal texto-imagen |
| Qwen 3.8 27B (original de Qwen) | 27,36 B | 262.144 | BF16 y cuantizaciones de la comunidad | no disponible | Modelo de referencia sin edicion Heretic |
| abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw | 27,36 B | 262.144 | FITQ 2.0 3,5 bpw | Apache 2.0 | Checkpoint padre del GGUF, mismo KLD y PPL |

La comparativa se limita a variantes del mismo modelo base; no hay en la informacion disponible un modelo de otra familia con el que contrastarlo.

## Limitaciones y advertencias

- La edicion Heretic elimina o reduce los mecanismos de rechazo de Qwen 3.8; esto puede producir contenido inapropiado en produccion y exige moderacion externa.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones factoriales ni benchmarks de veracidad.
- El archivo esta declarado como solo texto, pese a que el tag de pipeline sea `image-text-to-text`; las capacidades de vision del modelo base no estan garantizadas en este GGUF.
- Requiere snapFIT: llama.cpp estandar no puede cargar los codigos FITQ 2.0. Sin el motor adecuado el archivo no es utilizable.
- Solo se ha probado en un dispositivo y con una ejecucion registrada; no hay datos reproducibles en otras arquitecturas ni GPUs.
- El contexto efectivo observado en el test fue de 24.576 tokens, muy por debajo de los 262.144 teoricos; usarlo a maxima ventana exigira memoria adicional que possiblemente exceda la de 32 GB.
- No se documenta soporte de tool calling ni de agentes en la model card; conviene verificarlo antes de disenar pipelines de agentes.
- La licencia Apache 2.0 permite uso comercial, pero el origen del modificado (ablacion Heretic) y la ausencia de evaluaciones de seguridad hacen recomendable una revision legal y de seguridad antes de produccion.
- Idiomas soportados no disponibles; no hay garanticias de calidad multilingue en esta cuantizacion concreta.
- Los tamaños de contexto, memoria y velocidad citados están vinculados a una compilacion y revisiones concretas del archivo (`5f58f157e4be`), y pueden variar en futuras actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-SNAP-GGUF
- Archivo GGUF: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-SNAP-GGUF/blob/5f58f157e4be531076e36926fa1768106a9e4a60/qwen3.8-27b-heretic-fitq2-3.5bpw-snap.gguf
- Arbol de ficheros de la revision: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-SNAP-GGUF/tree/5f58f157e4be531076e36926fa1768106a9e4a60
- Modelo padre con edicion Heretic: https://huggingface.co/Umranz/Qwen3.8-27B-heretic
- Motor snapFIT: https://github.com/abliter8-ai/snapFIT
- Coleccion FITQ2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Documento de agentes del repo: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-SNAP-GGUF/blob/main/AGENTS.md
