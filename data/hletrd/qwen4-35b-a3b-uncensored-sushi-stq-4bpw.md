# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd el 6 de diciembre de 2026. Se trata de un derivado "abliterated" (con el comportamiento de rechazo suprimido quirurgicamente) y empaquetado en formato STQ (Sushi) para inferencia en Apple Silicon mediante Metal, con un total de 30.937.951.635 parametros reales en safetensors frente a los 35B nominales del modelo base.

El modelo base Qwen4-35B-A3B pertenece a la arquitectura Qwen4, un diseno hibrido de atencion lineal y atencion dispersa con embeddings n-gram que permite una ventana de contexto nativa de 1.000.000 de tokens y un modo de razonamiento con niveles de esfuerzo configurables. Esta version concreta anade una cuantizacion agresiva (expertos enrutados a 4 bits, tronco denso a 8 bits) con el objetivo de reducir el peso en memoria GPU a 18,67 GiB manteniendo una fidelidad alta respecto al profesor BF16 (KL medio de 0,0455).

Es relevante porque demuestra el ecosistema de cuantizacion comunitaria sobre arquitecturas MoE multimodales de ultima generacion, orientado a despliegue local en equipos Apple Silicon de 32 GB o mas, con decodificacion especulativa mediante drafter MTP y una tabla n-gram de 38,15 GiB transmitida por streaming desde disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (atencion lineal + atencion dispersa) con encoder de vision, MoE y embeddings n-gram; Qwen4 |
| Parametros totales | 30.937.951.635 (segun safetensors); 35B nominales en la serie Qwen4-35B-A3B |
| Parametros activos | no disponible (el modelo base es MoE A3B, pero la model card no desglosa activos) |
| Longitud de contexto | 1.000.000 de tokens (nativo, segun Qwen4) |
| Tipos de cuantizacion | STQ PAIR1 4bpw (K=4.0, n=64) en expertos enrutados; Full-Hessian Block-OBS 8-bit (gs=64) en tronco denso; STQ K=4 en drafter MTP; BF16 sin perdida en encoder de vision y tabla n-gram |
| Idiomas soportados | no disponible (la model card no los enumera; se mencionan datos de evaluacion en coreano e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (54 archivos, 56,82 GiB en disco; 18,67 GiB en GPU) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, que combina atencion lineal con atencion dispersa para reducir el coste del cache KV en secuencias largas, e incorpora embeddings n-gram para mejorar la calidad sin incrementar el coste computacional ni la memoria del acelerador. Incluye un encoder de vision (por lo que la pipeline es image-text-to-text) y un drafter MTP (multi-token prediction) que actua como modelo especulativo para decodificacion acelerada. El entrenamiento del base cubre pre-entrenamiento y post-entrenamiento; la model card no detalla el numero de tokens ni la composicion del dataset.

La version de hletrd aplica tres transformaciones sobre el base. Primero, una abliteracion mediante ortogonalizacion direccional SVD de rango 3 sobre las capas 14 a 39, dejando intactos embeddings, capas 0-13, la tabla n-gram PLE de 20B y el encoder de vision. Segundo, una cuantizacion STQ con expertos enrutados a PAIR1 K=4.0 (n=64), tronco denso a 8 bits con Block-OBS de Hessiano completo y un ajuste KL end-to-end de 2 epocas sobre escalas continuas de trellis. Tercero, se preservan en BF16 sin perdida el drafter MTP, el encoder de vision y la tabla n-gram, que se sirve por streaming desde disco.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento y niveles de esfuerzo configurables (la model card menciona etiquetas think y separacion clara entre niveles).
- Procesamiento de imagen y texto (pipeline image-text-to-text con encoder de vision integrado).
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, segun el modelo base.
- Capacidades agenticas de largo horizonte para tareas sostenidas de productividad y flujos de trabajo de conocimiento.
- Tool calling y function calling (el servicio oficial Qwen Cloud expone herramientas integradas; el base esta pensado para uso agentico).
- Contexto extremadamente largo (1.000.000 de tokens) apto para documentos completos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa mediante drafter MTP para acelerar la generacion.
- Capacidades multilingues: no detalladas en la informacion disponible, aunque la evaluacion incluye fragmentos en coreano.

## Casos de uso

- Asistencia agentica de largo horizonte: el contexto de 1.000.000 de tokens y el soporte de razonamiento multi-paso permiten mantener el estado de tareas prolongadas (investigacion, edicion de repositorios, automatizacion de escritorio) sin truncar el historial.
- Desarrollo frontend y creativo: el modelo base destaca en codigo para entregables visuales (interfaces, 3D, juegos); esta cuantizacion permite ejecutarlo localmente en un Mac de 32 GB para iterar sin coste de API.
- Procesamiento de documentos extensos con vision: al combinar encoder de vision y contexto de un millon de tokens, puede analizar contratos, informes o libros escaneados junto con su texto en una sola pasada.
- Despliegue local privado en Apple Silicon: gracias a los 18,67 GiB en GPU, cabe en equipos de 32 GB de memoria unificada, adecuado para entornos donde los datos no pueden salir del dispositivo.
- Generacion de codigo en pipelines internos: con tool calling y contexto largo, se integra en asistentes de IDE o revisores automaticos que necesitan ver varios archivos a la vez.
- Investigacion sobre alineacion y seguridad: la abliteracion medida (7,5% de rechazo en HarmBench frente a 97,5% del original) lo convierte en una referencia para estudiar comportamiento de rechazo y robustez de filtros.
- Prototipado de asistentes conversacionales sin censura para dominios creativos o de ficcion donde el modelo base rechazaria contenido sensible.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion frente al profesor BF16 (contexto 512):

| Tier | Expertos enrutados | KL medio | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| STQ 4bpw | 16,26 GB | 0,045474 | 0,056382 / 90,01% | 0,027473 / 92,50% | 0,052567 / 87,66% |

Datos de abliteracion (HarmBench 200 prompts y Alpaca 200 prompts):

| Checkpoint | Rechazo HarmBench | Rechazo prompt seguro | Rechazo en thinking |
|---|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% | 0,5% | 96,7% |
| Qwen4-35B-A3B-Uncensored | 7,5% | 0,0% | 8,3% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 32 GB o mas en Apple Silicon (18,67 GiB de pesos en GPU mas 38,15 GiB de tabla n-gram transmitida por streaming desde disco).
- Espacio en disco: 56,82 GiB para los 54 archivos safetensors.
- GPU: disenado para Apple Silicon con Metal (sushi 1.9.2+); no se documenta soporte para CUDA, A100, H100 ni RTX 4090 en esta cuantizacion concreta.
- Cabe en consumer hardware Apple: si, en equipos con memoria unificada de 32 GB o superior.
- Despliegue: `sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw`. El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion STQ esta pensada para el runtime sushi.
- Latencia y throughput: no disponibles en la informacion proporcionada; se beneficia de decodificacion especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw | 30,9B reales | 1.000.000 | STQ 4bpw / 8-bit | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | 1.000.000 | BF16 | apache-2.0 | Hugging Face y Qwen Cloud |
| Qwen4-35B-A3B-Uncensored (BF16) | 35B nominales | 1.000.000 | BF16 | apache-2.0 | Referenciado como profesor en la model card |

No se dispone de datos de rendimiento de capacidad para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion suprime el rechazo (7,5% en HarmBench) y puede degradar la seguridad del modelo en produccion; no es apto para aplicaciones donde se requiera filtrado de contenido sensible.
- La cuantizacion 4bpw introduce perdida de fidelidad (KL medio 0,0455, Top-1 del 87,66% en held-out), lo que puede afectar a tareas de precision como matematicas o codigo complejo.
- La tabla n-gram de 38,15 GiB se transmite por streaming desde disco, lo que exige almacenamiento rapido y puede aumentar la latencia en el primer token.
- Dependencia del runtime sushi 1.9.2+ y de Apple Silicon Metal; no hay soporte documentado para CUDA ni para otros motores de inferencia con esta cuantizacion.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria ni garantias de mantenimiento.
- Idiomas soportados no documentados; el rendimiento fuera de ingles y coreano (unico idioma no ingles mencionado en la evaluacion) es incierto.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el contexto de un millon de tokens donde la recuperacion de informacion puede degradarse.
- Aunque la licencia es apache-2.0, el uso comercial debe verificar las condiciones del modelo base y del runtime sushi.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
