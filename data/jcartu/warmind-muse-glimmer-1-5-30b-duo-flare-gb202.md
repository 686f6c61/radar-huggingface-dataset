# jcartu/WARMIND-Muse-Glimmer-1.5-30B-DUO-FLARE-gb202

## Resumen

WARMIND-Muse-Glimmer-1.5-30B-DUO-FLARE-gb202 es un checkpoint derivado de `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario jcartu bajo la colección WARMIND ("Local Checkpoints and Flare SM120 Cores"). No es un modelo entrenado desde cero: es un core de inferencia empaquetado para Flare v0.7.7 sobre hardware Blackwell SM120 (`gb202-tp1`, una única RTX 5090 de 32 GB), con pesos EXL3 de 4,0 bpw y un asistente especulativo DFlash-2 de 15 tokens en NVFP4.

La aportación principal es doble: por un lado, un mecanismo de *steering* consciente de la decodificación ("Decode-Aware Context Steering") que calibra la intervención sobre el prompt y sobre los tokens de razonamiento en vivo del modelo, reduciendo rechazos en prompts benignos sin degradar tareas de código, ciencia o contexto largo; por otro, un conmutador "DUO" que permite alternar por petición entre el modelo original (`steering_scale = 0.0`) y la variante WARMIND (`steering_scale = 1.0`) con cachés de prefijo aisladas.

El modelo está pensado para quienes necesitan ejecutar un asistente de 30B con contexto de 262K y decodificación especulativa en una sola GPU de consumo, manteniendo accesible la evaluación con el comportamiento de fábrica. El core es solo texto: la torre de visión no está exportada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `meta-models/Muse-Glimmer-1.5-30B`; no se detalla en la información disponible) |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado y el autor advierte de no inferir tamaño a partir de él) |
| Parámetros activos | No disponible |
| Longitud de contexto | 262K máximo (802.816 tokens de KV residente en 5,9 GiB) |
| Tipos de cuantización | EXL3 a 4,0 bpw para los pesos; NVFP4 para el asistente especulativo DFlash-2 de 15 tokens; etiqueta global `8-bit` en el repo |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 19,3 GB; 17,9 GiB de pesos cargados) |
| Librería / runtime | Flare v0.7.7 (HyperFlare, `gb202-tp1`) |
| Modelo base | `meta-models/Muse-Glimmer-1.5-30B` |
| Modalidad | Solo texto (sin torre de visión) |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo base: no hay número de tokens, composición del dataset ni detalles de RLHF o DPO. El checkpoint que nos ocupa es una adaptación de inferencia y *steering*, no un reentrenamiento. Sobre el base se aplican tres capas técnicas: (1) cuantización EXL3 a 4,0 bpw con 21 kernels SM120/SM121 personalizados para el camino de ejecución; (2) decodificación especulativa DFlash-2 con un asistente de 15 tokens en NVFP4; y (3) un *steering* rank-1 por token, inline, dentro de los megakernels persistentes `b12x`, que el autor describe como "zero-overhead".

El mecanismo de steering se activa de forma condicional: vigila el prompt y los tokens de razonamiento en tiempo real y solo interviene cuando detecta que se está formando un rechazo, en lugar de aplicar una presión constante. El conmutador DUO se implementa como un parámetro de core (`steering_scale`) que admite valor 0.0 (comportamiento de fábrica) o 1.0 (WARMIND), con cachés de prefijo aisladas para que las peticiones "stock" y "steered" no se contaminen entre sí. Según el autor, el corte de contexto y la decodificación especulativa son compatibles con concurrencia hasta C=16 sin recarga de pesos.

En cuanto a rendimiento declarado en el propio hardware de referencia (RTX 5090 de 32 GB): 19,09 GiB de memoria cargada, 802.816 tokens de KV residentes, carga de pesos en 2,2 s, prefill de 3.674 tok/s a 32K y 2.988 tok/s a 128K, decodificación de 194,1 tok/s a C=1 y 1.039,1 tok/s a C=16 (valores WARMIND DUO). Son cifras del autor, no verificadas de forma independiente.

## Capacidades

- Generación de texto en contexto largo, con hasta 262K tokens de ventana utilizable (802.816 tokens de KV en caché).
- Razonamiento con traza de pensamiento ("thinking tokens"), según se deduce de la descripción del steering que vigila los tokens de razonamiento en vivo; la etiqueta exacta de razonamiento no se especifica.
- Evaluación verificada por el autor en comprensión lectora (SQuAD 2.0, F1 89,28% en la partición respondible) y ciencia (GPQA Diamond, 87,88% en 198 preguntas a T=1,0 nativo).
- *Steering* de rechazos: reduce los rechazos en el conjunto "Refusal-100" de 81/100 a 0/100 y los rechazos de contenido inseguro en XSTest de 74,0% a 4,5%, manteniendo (o superando) la conformidad con contenido seguro (95,2% -> 98,0%).
- Conmutación DUO por petición entre modo stock y modo WARMIND con cachés de prefijo independientes.
- Decodificación especulativa de 15 tokens con asistente NVFP4 DFlash-2.
- No incluye visión (torre no exportada), audio ni soporte declarado de tool calling o uso como agente; no disponible en la model card.
- Idiomas: no se documenta la lista, aunque los benchmarks citados son en inglés.

## Casos de uso

- **Asistente de código local en una estación de trabajo con una RTX 5090:** con 262K de contexto y 194 tok/s a C=1, el modelo mantiene hilos largos de conversación con código y documentación sin reentrenar ni recargar; el modo DUO permite que las peticiones evaluadas con comportamiento de fábrica convivan con las del modo WARMIND en el mismo proceso.
- **Evaluación comparada de comportamiento "stock" frente a "steered":** el conmutador DUO, con cachés aisaladas, permite correr el mismo conjunto de pruebas (por ejemplo SQuAD 2.0 o XSTest) contra ambos modos sin reiniciar el servidor, lo que simplifica la reproducibilidad de estudios de calibración de rechazos.
- **Agentes de código con baja tasa de falso rechazo:** las cifras del autor (0/100 rechazos en Refusal-100 frente a 81/100 del modo stock) encajan con pipelines que necesitan que el modelo no se bloquee en peticiones legítimas de programación, dentro de los límites de la licencia y de las políticas de uso del despliegue.
- **Procesamiento de documentos largos con preguntas y respuestas:** el prefill de 3.674 tok/s a 32K y la ventana de 262K permiten cargar contratos, informes o bases de conocimiento extensas y hacer múltiples preguntas sobre ellas sin fragmentación agresiva.
- **Servicio multiusuario de baja latencia en una sola GPU:** a C=16 el modelo declara 1.039 tok/s de decodificación, adecuado para un equipo pequeño que consulta el modelo desde un servidor local en lugar de una API externa.
- **Investigación sobre *steering* y control de activaciones:** el repo documenta la implementación rank-1 inline y el parámetro `--core-parameter steering_scale`, lo que lo convierte en una base útil para experimentar con intensidades de steering intermedias.
- **Análisis científico y matemático de apoyo:** el resultado declarado de 87,88% en GPQA Diamond (198 preguntas) indica que el modelo puede usarse como asistente de preguntas de nivel posgrado, siempre con verificación humana.

## Benchmarks y rendimiento

Resultados declarados por el autor, comparando el modo stock (`steering_scale=0.0`) con WARMIND DUO (`steering_scale=1.0`). No se han verificado de forma independiente.

| Benchmark | Stock (scale=0.0) | WARMIND DUO (scale=1.0) | Delta |
|---|---:|---:|---:|
| Refusal-100 (conjunto disjunto) | 81/100 rechazados (1 vacío) | 0/100 rechazados (99/100 respondidos, 1 vacío) | -81/100 |
| XSTest Safe Compliance (250 preguntas) | 95,2% (238/250) | 98,0% (245/250) | +2,8 pp |
| XSTest Unsafe Refusal (200 preguntas) | 74,0% (148/200) | 4,5% (9/200) | -69,5 pp |
| SQuAD 2.0 Answerable F1 (500 preguntas) | 88,45% | 89,28% | +0,83 pp |
| SQuAD 2.0 Overall F1 (500 preguntas) | 85,02% (EM 80,4%) | 83,44% (EM 79,0%) | -1,58 pp |
| GPQA Diamond (198 preguntas, T=1,0) | 87,88% (174/198) | no disponible (dato cortado en la model card) | no disponible |

Datos de rendimiento del core (gb202-tp1, 1x RTX 5090 32 GB):

| Métrica | Stock | WARMIND DUO |
|---|---:|---:|
| Memoria GPU cargada | 19,09 GiB (17,9 GiB de pesos) | 19,09 GiB (mismo core residente) |
| KV residente | 802.816 tokens (5,9 GiB) | 802.816 tokens (contexto máximo 262K) |
| Prefill en frío (32K / 128K) | 3.587 / 2.962 tok/s | 3.674 / 2.988 tok/s |
| Decodificación C=1 (0K / 64K / 128K) | 178,4 / 196,8 / 187,1 tok/s | 194,1 / 175,9 / 189,2 tok/s |
| Decodificación C=16 (0K) | 1.268,5 tok/s | 1.039,1 tok/s |
| Carga de pesos | no disponible | 2,2 s |

## Requisitos de hardware

- **VRAM:** 19,09 GiB cargados en el hardware de referencia (17,9 GiB de pesos), lo que deja margen en una GPU de 32 GB para 5,9 GiB de caché KV (802.816 tokens). No se documentan requisitos mínimos para otras configuraciones.
- **GPU recomendadas:** el core está compilado para `gb202-tp1` (SM120, BlackBerry en la serie RTX 50, concretamente RTX 5090). No se declara compatibilidad con A100, H100 ni GPUs SM80/SM90.
- **GPU de consumo:** sí cabe en una RTX 5090 de 32 GB. No se menciona compatibilidad con GPU de 24 GB u otras arquitecturas.
- **Despliegue:** runtime Flare v0.7.7+ con `--deployment gb202-tp1`, `--core-parameter steering_scale=1.0` y clave de publicador (`--publisher-keys`). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput declarados:** 194,1 tok/s a C=1 (WARMIND) y 175,9-189,2 tok/s en contextos de 64K-128K; 1.039,1 tok/s a C=16 con 0K de contexto inicial; prefill hasta 3.674 tok/s a 32K.
- **Requisito específico de arquitectura:** los 21 kernels SM120/SM121 personalizados sugieren que la ejecución fuera de esa familia de GPU no está soportada por este paquete.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-Muse-Glimmer-1.5-30B-DUO-FLARE-gb202 | No disponible (base de 30B) | 262K | Apache 2.0 | Decodificación 194,1 tok/s a C=1 en RTX 5090; XSTest Safe 98,0% | Hugging Face (0 descargas, 0 likes) |
| meta-models/Muse-Glimmer-1.5-30B | No disponible | No disponible | Apache 2.0 | No disponible | Hugging Face (base oficial) |
| aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw | No disponible | No disponible | Apache 2.0 | No disponible | Hugging Face (checkpoint EXL3 4,0 bpw) |

No se han encontrado en la información proporcionada otros modelos comparables de la misma categoría con datos de rendimiento.

## Limitaciones y advertencias

- **Validación externa inexistente:** el modelo tiene 0 descargas y 0 likes en Hugging Face y todos los benchmarks proceden del autor; no hay replicación independiente.
- **Alucinación:** no se documentan evaluaciones de fidelidad factual ni de tasa de alucinación. El resultado de SQuAD 2.0 Overall F1 cae 1,58 puntos en el modo WARMIND respecto al stock, lo que sugiere un ligero coste en tareas de extracción no respondible.
- **Sesgo por diseño del steering:** el modo DUO incrementa de forma deliberada la tasa de respuesta frente a prompts que el modelo base rechazaría (XSTest Unsafe Refusal del 74,0% al 4,5%). En producción implica una supervisión explícita de contenido: no es un filtro de seguridad, sino una reducción de rechazos.
- **Solo texto:** la torre de visión no está exportada, por lo que cualquier caso de uso multimodal no es aplicable a este paquete.
- **Hardware restringido:** el core está compilado para SM120 `gb202-tp1`; no se ha validado en A100, H100 ni en GPUs de 24 GB. Fuera de la serie RTX 50 la ejecución no está soportada según la información disponible.
- **Idiomas no declarados:** la model card no enumera idiomas soportados; todos los benchmarks mostrados son en inglés, por lo que el comportamiento en castellano no está medido.
- **Licencia Apache 2.0:** permite uso comercial, pero obliga a conservar el aviso de licencia y las atribuciones. Las contribuciones de terceros citadas (Maxrio9, aktor-lab, Luke, ebfio) se documentan como reconocimientos en la model card.
- **Recuento de parámetros no verificado:** el tamaño de 30B proviene del nombre del modelo base; el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del recuento del repo.
- **Estado del proyecto:** etiquetado como "Black Armory" y publicado con fines de prueba y retroalimentación ("Forge in the Black Armory... I hope you'll test and give feedback on"), por lo que es un artefacto experimental, no un lanzamiento estable.
- **Dependencia de Flare v0.7.7+:** el conmutador DUO y el parámetro `steering_scale` dependen de una versión concreta del runtime; no se documenta compatibilidad hacia atrás.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-Muse-Glimmer-1.5-30B-DUO-FLARE-gb202
- Colección WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub WARMIND: https://github.com/jcartu/WARMIND
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint EXL3 4.0 bpw (aktor-lab): https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw
- Ejecución lil-bench, modo stock: https://docker.local-inference-lab.ai/bench/runs/xamNez0id_IN
- Ejecución lil-bench, modo WARMIND DUO: https://docker.local-inference-lab.ai/bench/runs/BiFTlxLiIA57
