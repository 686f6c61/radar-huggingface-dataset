# Dyluhn/Agnes-3.1-Pro-DFlash2

## Resumen

Agnes-3.1-Pro-DFlash2 es un modelo borrador (*draft model*) de decodificacion especulativa basado en difusion por bloques (DFlash 2), desarrollado por el usuario Dyluhn. No es un modelo de lenguaje autonomo: se ejecuta dentro de un servidor de decodificacion especulativa (SGLang, vLLM o Radiance) junto al modelo objetivo Agnes-AI/Agnes-3.1-Pro, proponiendo bloques de hasta 7 tokens (block_size = 8) en un unico pase *forward* paralelo que el modelo objetivo verifica de forma sin perdidas.

El modelo deriva de incoai/Qwen3.8-Flash-Next-DFlash2 (licencia Apache 2.0) y ha sido adaptado especificamente a la topologia de 56 capas de Agnes-3.1-Pro, que duplica los bloques L20-L23 en L24-L27 y L28-L31 respecto a Qwen3.8-Flash-Next. Con 603 millones de parametros en pesos BF16 safetensors (1,2 GB de repositorio), su relevancia radica en recuperar la aceleracion de decodificacion especulativa en un checkpoint que elimina los pesos MTP nativos, con ganancias medidas de hasta un 7,9 % en prosa y un 3,9 % global sobre el borrador original remapeado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de 5 capas tipo transformer con proyeccion de taps (*fc*) y selector de candidatos de vocabulario de 248K; modelo borrador de difusion por bloques (DFlash 2) |
| Parametros totales | 603.065.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo borrador; depende del modelo objetivo) |
| Tipos de cuantizacion | No aplica al borrador: publicado en BF16 safetensors; el modelo objetivo Agnes-3.1-Pro puede cuantizarse (KTQ-K5 en los benchmarks) |
| Idiomas soportados | no disponible (no declarados; el modelo borrador trabaja sobre tokens del modelo objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors BF16 (81 tensores, 1.206.140.008 bytes) |

## Arquitectura y entrenamiento

El borrador emplea un backbone de 5 capas que consume los estados ocultos intermedios (*hidden taps*) de cinco capas del modelo objetivo, con una proyeccion *fc* que los adapta y un selector de candidatos sobre un vocabulario de 248K tokens. En cada pase *forward* paralelo genera un bloque de hasta 7 tokens (block_size = 8, mask_token_id = 248077) que el verificador acepta o rechaza de forma sin perdidas. El remapeo de taps se realizo desde los target_layer_ids [5, 15, 25, 35, 45] del modelo de 48 capas original hasta [5, 15, 33, 43, 53] en las 56 capas de Agnes-3.1-Pro, usando medias no ponderadas de 4 flujos residuales HyperConn (stream_mean = 1).

El entrenamiento consistio en una destilacion espanola propia sobre 240 rollouts auto-generados de Agnes-3.1-Pro (263.819 tokens de prosa, codigo/SWE, matematicas con etiquetas think y JSON/tool calling), capturando los taps y los estados ocultos finales previos a lm_head. Se ajusto el backbone de 5 capas y la proyeccion fc con LoRA de rango 128 y WiSE-FT (alpha = 0,75; 1,61 % de delta relativo de pesos), fusionado sin perdidas en safetensors BF16 estandar, manteniendo congelados los codebooks del selector de candidatos y hidden_projection. La funcion objetivo fue una aceptacion esperada especulativa simetrica y acotada (0,5 * TV_overlap + 0,5 * Bhattacharyya, tau = 0,80).

## Capacidades

- Generacion de borradores especulativos de hasta 7 tokens por paso en un unico pase *forward* paralelo, para verificacion sin perdidas por el modelo objetivo.
- Aceleracion de la decodificacion en multiples dominios: prosa tecnica y creativa, codigo Python/C++20, matematicas con etiquetas think, y salidas estructuradas (JSON, YAML, SQL).
- Integracion con SGLang 1.0.1 mediante parche de stream-mean y con Radiance 2.13.0 (rad-convert --drafter).
- Compatibilidad de tensores identica a incoai/Qwen3.8-Flash-Next-DFlash2 (nombres, formas y dtypes), lo que facilita el intercambio directo en configuraciones existentes.
- No incluye generacion de texto autonomo ni tool calling propio: esas capacidades residen en el modelo objetivo.
- Idiomas: no disponible.

## Casos de uso

- Servicio de inferencia de Agnes-3.1-Pro con baja latencia: incrustar este borrador en SGLang o Radiance junto al checkpoint objetivo acelera la decodificacion de forma sin perdidas (hasta 5,76 tokens por paso en matematicas, 167,5 tok/s en el caso medido), reduciendo el coste por peticion sin alterar la calidad de las respuestas.
- Generacion de codigo asistida en IDE: en escenarios de codigo Python/C++20 el borrador alcanza 3,85 tokens por paso (126,3 tok/s), lo que beneficia a asistentes interactivos que emiten completados largos y donde la latencia percibida es critica.
- Pipelines de salida estructurada: la categoria JSON/YAML/SQL logra hasta 5,04 tokens por paso (143,5 tok/s), adecuada para agentes que emiten tool calls o respuestas tabulares en bucle.
- Despliegue en hardware de gama profesional limitado (por ejemplo, dos Radeon AI PRO R9700): el borrador en BF16 ocupa 1,12 GiB, por lo que la ganancia de velocidad es asequible en memoria sin sacrificar la verificacion exacta.
- Razonamiento con modo extendido (xhigh): los workloads de esfuerzo máximo mantienen 5,58 tokens por paso (151,9 tok/s), util cuando la latencia de cadenas de razonamiento largas penaliza la experiencia.
- Adaptacion a otros checkpoints derivados de Qwen3.8-Flash-Next: la receta (remapeo de taps + destilacion con rollouts propios) sirve de plantilla para reproducir el proceso en modelos con topologias de capas modificadas.
- Evaluacion comparativa de decodificacion especulativa: el repositorio documenta suites de 12 prompts y 8 workloads con T=0.6 y greedy, reutilizables como protocolo de medicion.

## Benchmarks y rendimiento

Resultados publicados en el model card: dos Radeon AI PRO R9700, Radiance 2.13.0, Agnes-3.1-Pro KTQ-K5 (tp: 2, num-speculative-tokens: 7, block_size: 8, verificacion sin perdidas; linea base sin especulacion: ~58-67 tok/s).

Suite disjunta de 12 prompts, T=0.6 (top_p=0.95, top_k=20, 7.000 tokens):

| Categoria (3 prompts cada una) | Zero-shot incoai (remapeado) | Agnes-3.1-Pro-DFlash2 | Delta |
|---|---:|---:|---:|
| Prosa (tecnica + creativa) | 89,1 tok/s (2,48 tok/step, pos0=64,8 %) | 96,1 tok/s (2,72 tok/step, pos0=68,7 %) | +7,9 % (+0,24 tok/step) |
| Codigo / SWE (Python + C++20) | 117,5 tok/s (3,52 tok/step, pos0=79,4 %) | 126,3 tok/s (3,85 tok/step, pos0=80,2 %) | +7,5 % (+0,33 tok/step) |
| Matematicas con etiquetas think | 117,6 tok/s (3,46 tok/step) | 117,7 tok/s (3,56 tok/step) | +0,10 tok/step |
| JSON / YAML / SQL estructurado | 143,4 tok/s (4,97 tok/step) | 143,5 tok/s (5,04 tok/step) | +0,07 tok/step |
| Global ponderado (7.000 tok) | 114,2 tok/s (3,411 tok/step, pos0=76,7 %) | 118,7 tok/s (3,622 tok/step, pos0=77,9 %) | +3,9 % (11/12 ganados) |

Suite de 8 workloads (greedy y xhigh, 8/8 PASS; la informacion proporcionada se corta en el cuarto caso):

| Workload | Temp / esfuerzo | Sin especulacion | Zero-shot incoai | Agnes-3.1-Pro-DFlash2 | Tokens/paso |
|---|---|---:|---:|---:|---:|
| Matematicas con etiquetas think (1.200 tok) | T=0.0, medium | ~62 tok/s | 165,2 tok/s (5,59) | 167,5 tok/s | 5,76 (pos0=94,7 %) |
| p1_finite_carnot | T=0.6, xhigh | 58,9 tok/s | 151,2 tok/s (5,33) | 151,9 tok/s | 5,58 (pos0=91,0 %) |
| Codigo Python (450 tok) | T=0.0, none | ~62 tok/s | 113,0 tok/s (5,09) | 113,7 tok/s | dato truncado en la fuente |

No se han publicado resultados de benchmarks de calidad tipo MMLU o HumanEval en la informacion disponible; las metricas son exclusivamente de throughput y aceptacion especulativa.

## Requisitos de hardware

- VRAM del borrador: 1,12 GiB en BF16 safetensors (81 tensores, 1.206.140.008 bytes). El modelo objetivo Agnes-3.1-Pro domina el consumo de memoria.
- GPU recomendadas: el autor evalua con dos Radeon AI PRO R9700 (tp: 2) en Radiance 2.13.0 con Agnes-3.1-Pro KTQ-K5. No hay datos publicados para A100, H100 ni RTX 4090.
- GPU de consumo: el borrador cabe por si solo en cualquier GPU consumer con ~1,5 GiB libres, pero el sistema completo depende del checkpoint objetivo (no hay datos de despliegue en consumer GPU en la informacion disponible).
- Opciones de despliegue: SGLang 1.0.1 con el parche patches/sglang-1.0.1-stream-mean.patch (--speculative-draft-model-path); Radiance 2.13.0 con rad-convert --drafter sobre un contenedor .rad de Agnes-3.1-Pro; vLLM mencionado como posible segun el model card, sin receta documentada; existe un contenedor preempaquetado Dyluhn/Agnes-3.1-Pro-KTQ-5.0bpw-radiance con el borrador embebido.
- Latencia y throughput: techo de 7 tokens candidatos por paso (block_size = 8); en configuracion aim: 118,7 tok/s globales (3,622 tok/step) y 167,5 tok/s en matematicas greedy, frente a una linea base sin especulacion de ~58-67 tok/s.
- Nota de compatibilidad: se requiere atencion a la convencion de taps (media no ponderada de 4 flujos HyperConn en capas [5, 15, 33, 43, 53]) y a la configuracion num_target_layers: 56, mask_token_id: 248077, stream_mean: 1.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (benchmark publicado) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Dyluhn/Agnes-3.1-Pro-DFlash2 | Borrador especulativo DFlash 2 | 603 M (BF16) | No disponible | 118,7 tok/s global (3,622 tok/step); +3,9 % sobre incoai remapeado | Apache 2.0 | Hugging Face (1 like, 0 descargas) |
| incoai/Qwen3.8-Flash-Next-DFlash2 | Borrador especulativo DFlash 2 | No disponible (tensores identicos en forma y dtype) | No disponible | 114,2 tok/s global en la misma suite tras remapeo | Apache 2.0 | Hugging Face |
| Agnes-AI/Agnes-3.1-Pro | Modelo objetivo (texto) | No disponible (56 capas, checkpoint sin pesos MTP) | No disponible | ~58-67 tok/s sin especulacion (linea base medida) | No disponible | Hugging Face |

El borrador de Dyluhn supera al original remapeado en el 11 de 12 prompts de la suite T=0.6 y en los casos de la suite greed/xhigh documentados. No se han localizado otros borradores especulativos para Agnes-3.1-Pro en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: no puede generar texto por si solo; debe ejecutarse como borrador de un servidor de decodificacion especulativa junto a Agnes-3.1-Pro. Las capacidades, sesgos y alucinaciones del sistema final dependen del modelo objetivo.
- Dependencia fuerte de la configuracion exacta: los target_layer_ids [5, 15, 33, 43, 53], num_target_layers 56 y la convencion de media de 4 flujos (stream_mean = 1) son obligatorios; con otra convencion de taps el borrador no funcionara correctamente.
- Requiere parches no estandar en el servidor (patches/sglang-1.0.1-stream-mean.patch en SGLang 1.0.1); las versiones posteriores pueden requerir ajustes no documentados.
- El entrenamiento se realizo con 240 rollouts y 263.819 tokens, un volumen modesto; la aceptacion puede degradar en dominios o idiomas alejados de prosa, codigo, matematicas y JSON.
- Las extensiones cuantizadas (KTQ/KTQ-K5) requieren pasos adicionales documentados en source/ktq.diff del contenedor Radiance; no son plug-and-play.
- La informacion de la model card esta parcialmente truncada en la suite de 8 workloads, por lo que faltan cifras de los workloads 4 a 8.
- Idiomas soportados no declarados: no hay garantia de comportamiento en idiomas distintos a los presentes en los rollouts de destilacion (que incluyen espanol/ingles implicitamente por el material fuente, sin especificacion formal).
- Adopcion practicamente nula en el Hub (0 descargas, 1 like, creado el 2027-01-01): no hay validacion comunitaria independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Dyluhn/Agnes-3.1-Pro-DFlash2
- Modelo objetivo: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Borrador original: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Contenedor preempaquetado Radiance: https://huggingface.co/Dyluhn/Agnes-3.1-Pro-KTQ-5.0bpw-radiance
- Radiance (referencia de autor): https://huggingface.co/StillDeadcode
- Parche SGLang (referencia relativa en el repo): patches/sglang-1.0.1-stream-mean.patch
- Receta KTQ (referencia relativa en el repo): source/ktq.diff
