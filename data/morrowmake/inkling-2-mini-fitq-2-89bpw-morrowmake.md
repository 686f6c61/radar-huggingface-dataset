# Morrowmake/Inkling-2-Mini-FITQ-2.89bpw-Morrowmake

## Resumen

Inkling-2-Mini-FITQ-2.89bpw-Morrowmake es una cuantizacion de precision mixta del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario Morrowmake. Se trata de un transformer de tipo mezcla de expertos (MoE) con capacidad de vision (pipeline image-text-to-text), comprimido mediante el formato propietario FITQ (trellis de precision mixta entre 2 y 6 bits por peso) hasta un tamano total de 10,43 GB. El checkpoint resultante ocupa 9,412 GiB de pesos de texto en GPU mas 0,298 GiB de la torre de vision, lo que lo hace apto para tarjetas de 24 GB como la RTX 3090.

El objetivo de esta publicacion es doble: por un lado, reducir a la mitad el peso del checkpoint original (20,19 GB) sin reentrenar; por otro, preservar la fidelidad de distribucion de logits mediante asignacion de precision por experto segun sensibilidad medida. La version v1.0.2 reduce la KL forward un 34,56% respecto a la v1.0.1 y mantiene una concordancia Top-1 del 96,05% frente al modelo exacto, con un incremento de perplejidad de solo +0,71%.

Es relevante ahora porque demuestra que un MoE multimodal de gran tamano puede servirse en hardware de consumo con perdida de calidad medible y acotada, usando decodificacion directa a INT8 sin tablas de busqueda y con decodificacion especulativa opcional mediante un drafter independiente (DFlash2). La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), con pesos MTP integrados omitidos en esta cuantizacion |
| Parametros totales | no disponible (checkpoint cuantizado de 10.431 GB; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no disponible (MoE con 128 expertos enrutados por capa, segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ trellis 2-6 bpw (media 2,89 bpw); expertos enrutados 2-4 bpw por experto; atencion 5-8 bpw; lm_head y proyecciones criticas plain8 (8 bpw); embeddings y vision int8row (8 bpw); normas, routers y controladores exactos (fp16/bf16/fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ (fichero unico .fitq, 10.430.904.832 bytes, 10.399 tensores); decodificacion nativa a INT8 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 128 expertos enrutados por capa y capacidad de procesamiento de imagen y texto. Esta publicacion no entrena ni ajusta pesos: es una cuantizacion post-entrenamiento pura, sin fine-tuning de pesos, escalas ni normas. La innovacion central es el formato FITQ, una codificacion trellis de precision mixta que decodifica directamente a INT8 para ejecucion nativa en tensor cores INT8 sin tablas de busqueda. La asignacion de bits por experto se realiza a partir de la sensibilidad medida de cada experto bajo un presupuesto global de tronco de 2,89 bpw, con anchos distribuidos en t2 (1.141 expertos), t2p5 (1.589), t3 (1.789), t3p5 (1.397), t4 (249), t5 (42) y t6 (73).

La calibracion usa Hessianos secuenciales por capa sobre un corpus que incluye respuestas del propio modelo original en dominios de codigo, matematicas, chat, uso de herramientas y razonamiento, sin solapamiento con los conjuntos de evaluacion. Los pesos de mayor prioridad (lm_head, proyecciones densas criticas) se mantienen en 8 bits, y las normas, routers y controladores permanecen exactos en fp16/bf16/fp32. El tokenizador, la plantilla de chat, las configuraciones y la licencia se copian byte a byte del modelo original y se verifican por integridad al cargar. Los pesos MTP integrados se omiten y se sustituyen opcionalmente por el drafter DFlash2 para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento de imagen y texto combinados gracias a la torre de vision cuantizada a int8row.
- Razonamiento y uso de herramientas: el corpus de calibracion incluye tool use y reasoning, lo que indica que el modelo base soporta function calling.
- Capacidades de codigo y matematicas, presentes en los dominios de calibracion y evaluacion.
- Decodificacion especulativa opcional mediante el drafter DFlash2 (500,4 MB), que acelera la generacion.
- Ejecucion nativa en INT8 en tensor cores, sin tablas de busqueda en el camino de decodificacion.
- Compatibilidad con el recetario de despliegue TensorFold 1.3.7 en una RTX 3090 de 24 GB.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en estacion de trabajo local: con 9,412 GiB de pesos de texto y 0,298 GiB de vision, el modelo cabe en una RTX 3090 y deja unos 11,1 GiB libres para cache KV, permitiendo conversaciones con imagenes sin depender de la nube.
- Atencion al cliente con contexto visual: el pipeline image-text-to-text permite gestionar tickets que incluyan capturas de pantalla o fotos de producto, manteniendo conversaciones multi-turno; la ventana de contexto concreta no esta disponible.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling del modelo base y su presencia en el corpus de calibracion lo hacen util para agentes que invocan herramientas de build o tests, con la ventaja de ejecutarse en hardware de consumo.
- Prototipado de agentes multi-paso: la decodificacion especulativa con DFlash2 reduce la latencia en bucles de razonamiento largos, adecuada para entornos de desarrollo donde se itera rapidamente.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible para estudiar el impacto de la asignacion de bits por experto, ya que publica metricas de KL forward, Top-1 y perplejidad frente al modelo exacto.
- Despliegue en entornos con restricciones de memoria: al ocupar la mitad que el checkpoint original (10,43 GB frente a 20,19 GB), permite servir el modelo en GPUs de 24 GB o en configuraciones multi-GPU modestas.
- Evaluacion de fidelidad de modelos cuantizados: los conjuntos de 72 documentos retenidos y las metricas publicadas permiten comparar tecnicas de cuantizacion de forma controlada.

## Benchmarks y rendimiento

Datos de fidelidad de distribucion frente a los logits exactos de thinkingmachines/Inkling-2-Mini (72 documentos retenidos, activaciones INT8):

| Metrica | v1.0.1 | v1.0.2 (actual) | Mejora |
|---|---:|---:|---:|
| KL forward (72 docs) | 0,036901 | 0,024150 | -34,56% (68/72 docs mejoran) |
| Concordancia Top-1 | 94,60% | 96,05% | +1,45 pp |
| Delta de perplejidad vs. original | +2,03% | +0,71% | -1,32 pp |
| Pesos de texto en GPU | 9,40 GiB (total) | 9,412 GiB (10,431 GB total con vision) | - |

Comparativa de tamanos publicada por el autor (v1.0.1):

| Metrica | Original (20,19 GB) | FITQ 4.70 bpw (15,90 GB) | FITQ 2.89 bpw v1.0.1 (10,10 GB) |
|---|---:|---:|---:|
| KL forward | referencia | no disponible en el extracto | no disponible en el extracto |
| Concordancia Top-1 | referencia | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9,412 GiB para pesos de texto mas 0,298 GiB para la torre de vision; con el drafter DFlash2 (500,4 MB) quedan aproximadamente 11,1 GiB libres en una GPU de 24 GB para cache KV y activaciones.
- GPU recomendadas: RTX 3090 (24 GB) es el objetivo declarado del recetario TensorFold; el checkpoint de 4,70 bpw (15,90 GB) esta pensado para GPUs de 64 GB como la CMP 170HX.
- Cabe en GPU de consumo: si, en RTX 3090 y previsiblemente en RTX 4090 (24 GB), aunque el recetario publicado solo valida la 3090.
- Opciones de despliegue: TensorFold 1.3.7 con recetario Dockerizado (Inkling-2-Mini-RTX-3090-TensorFold); el formato FITQ requiere el decodificador de referencia C99 disponible en github.com/Morrowmake/fitq. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con DFlash2 esta pensada para reducirlos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-FITQ-2.89bpw (este) | no disponible (MoE, 128 expertos/capa) | no disponible | FITQ 2,89 bpw, 10,43 GB | Apache 2.0 | Hugging Face, 82 descargas |
| Inkling-2-Mini-FITQ-4.70bpw (Morrowmake) | mismo base | no disponible | FITQ 4,70 bpw, 15,90 GB | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (original) | mismo base | no disponible | sin cuantizar, 20,19 GB | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-DFlash2-FITQ-6.00bpw (drafter) | no disponible | no disponible | FITQ 6,00 bpw, 500,4 MB | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible: +0,71% de perplejidad y 96,05% de concordancia Top-1 frente al modelo exacto; no es equivalente al original en tareas sensibles a la distribucion de probabilidad.
- Los pesos MTP integrados se han omitido; sin el drafter DFlash2 no se dispone de decodificacion especulativa, lo que puede afectar a la latencia.
- El formato FITQ es propietario y requiere el decodificador de referencia o TensorFold; no hay soporte declarado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El recetario de despliegue solo esta validado en RTX 3090 con TensorFold 1.3.7; otros hardware o versiones pueden requerir ajustes no documentados.
- Riesgo de alucinacion: inherente al modelo base y no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento en produccion; se recomienda validacion propia antes de desplegar.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Morrowmake/Inkling-2-Mini-FITQ-2.89bpw-Morrowmake
- Etiqueta v1.0.1 de pesos previos: https://huggingface.co/Morrowmake/Inkling-2-Mini-FITQ-2.89bpw-Morrowmake/tree/v1.0.1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint FITQ 4.70 bpw: https://huggingface.co/Morrowmake/Inkling-2-Mini-FITQ-4.70bpw-Morrowmake
- Drafter DFlash2: https://huggingface.co/Morrowmake/Inkling-2-Mini-DFlash2-FITQ-6.00bpw-Morrowmake
- Recetario de despliegue TensorFold para RTX 3090: https://github.com/Morrowmake/Inkling-2-Mini-RTX-3090-TensorFold
- Especificacion del formato FITQ y decodificador C99: https://github.com/Morrowmake/fitq
