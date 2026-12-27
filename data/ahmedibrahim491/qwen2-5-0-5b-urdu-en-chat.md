# AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat

## Resumen

AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat es un modelo de generacion de texto bilingue urdu-ingles derivado de Qwen/Qwen2.5-0.5B, desarrollado por el usuario AhmedIbrahim491 como proyecto de fin de semestre universitario (LLM compacto urdu-ingles). El modelo parte de una arquitectura transformer tipo Qwen2 con 494 millones de parametros y se especializa en conversacion en urdu e ingles mediante un pipeline de preentrenamiento continuo (CPT) seguido de ajuste fino supervisado (SFT).

El modelo intenta resolver el bajo rendimiento de los modelos pequenos en urdu, un idioma con poca representacion en los corpus web y con una tokenizacion ineficiente en el tokenizador de Qwen2.5 (3.136 tokens por palabra en urdu frente a 1.357 en ingles). Para ello se entreno sobre un corpus de aproximadamente 34,95 millones de tokens en urdu y 31,07 millones en ingles, combinando datos de FineWeb-2, Wikipedia, noticias y corpus propios, con un buffer de reincorporacion en ingles para reducir el olvido catastrofico.

Su relevancia practica es limitada pero clara: ofrece una base bilingue abierta y ligera (licencia Apache 2.0, repo de 1,0 GB) despliegalbe en GPU de consumo, con datos de entrenamiento y evaluacion de perplejidad publicados de forma transparente. No obstante, con 0,5B de parametros y sin ajuste de seguridad, sus tasas de alucinacion y errores factuales son altas, especialmente en urdu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), decoder-only, modelo base Qwen/Qwen2.5-0.5B |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/etc.) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); repo de 1,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only Qwen2 con 494 millones de parametros, inicializado desde Qwen/Qwen2.5-0.5B. El entrenamiento se dividio en dos fases. La primera, preentrenamiento continuo (CPT), se ejecuto en cuatro runs (cpt_u50, cpt_ext_u80, cpt_u70, cpt_u80) con proporciones de urdu entre 0,50 y 0,80 y entre 13,6 y 25,0 millones de tokens por run; el run principal proceso 25,0M de tokens en 381 pasos a unas 1032 tok/s, con un pico de 11,89 GB de VRAM y 6,73 h de pared. El corpus de urdu (34,95M tokens, 42.355 documentos) proviene de FineWeb-2 `urd_Arab` (13,14M, 38%), Wikipedia en urdu (8,17M, 23%), corpus propio de Wikipedia (6,10M, 17%), corpus UFAL (5,24M, 15%) y noticias (2,30M, 7%); el de ingles (31,07M tokens, 33.861 documentos) es FineWeb-Edu (27,94M, 90%) y Wikipedia en ingles (3,13M, 10%). Se aplicaron filtros de deduplicacion exacta y cercana, eliminacion de lineas plantilla (boilerplate) en noticias y decontaminacion frente a los conjuntos de evaluacion.

La segunda fase fue un SFT con plantilla ChatML y perdida solo sobre las respuestas del asistente, sobre 39.980 ejemplos de entrenamiento (22.973 con prompt en urdu, 14.789 en ingles, 2.183 mixtos) y 600 de validacion. Las fuentes incluyen urdu-instruct (18.000), aya urdu (583), alpaca urdu taco (6.000), XLSum urdu (1.500), Alpaca cleaned (8.000), Dolly (3.000), aya en (2.000) y XLSum en (923), con filtros de cambio de codigo, desajuste de idioma y duplicados. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en urdu e ingles con plantilla ChatML (roles system, user y assistant).
- Instrucciones bilingues con cambio de idioma segun el prompt del usuario, tal como se indica en el prompt de sistema de ejemplo.
- Tareas de instruccion general: respuesta a preguntas (3.091 ejemplos), generacion (2.220), razonamiento (1.827) y clasificacion (1.773) segun la mezcla de SFT.
- Traduccion y resumen (3.795 y 2.387 ejemplos en el conjunto de SFT, incluyendo XLSum en ambos idiomas).
- Analisis de sentimiento (1.603 ejemplos) y tareas de contenido etico (3.421 ejemplos).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no documenta modo de razonamiento explicitamente.
- Capacidades especiales: no disponible (sin vision, audio ni modo de pensamiento documentados).

## Casos de uso

- Asistente conversacional urdu-ingles para atencion al ciudadano: el modelo responde en el mismo idioma del usuario y puede gestionar dialogos multi-turno mediante plantilla ChatML, util para prototipos de bajo coste en contextos de urdu donde faltan modelos abiertos ligeros.
- Traduccion y parafraseo urdu-ingles en herramientas de escritorio: su tamano (494M parametros) permite ejecutarlo en portatiles con GPU de 6-8 GB y ofrecer traduccion basica de frases cortas, no documentos largos.
- Generacion de respuestas para FAQ y clasificacion de consultas en urdu: los 1.773 ejemplos de clasificacion y 1.603 de sentimiento del SFT lo hacen apto para sistemas de enrutado de tickets o analisis de opinion en prototipos academicos.
- Resumen extractivo de noticias en urdu y ingles: entrenado con XLSum en ambos idiomas, puede generar resumenes breves de articulos, aunque con riesgo de omisiones por su ventana efectiva reducida en urdu.
- Banco de pruebas para investigacion en tokenizacion y fertilidad linguistica: su tokenizador Qwen2.5 consume 3,136 tokens por palabra en urdu frente a 1,357 en ingles, lo que lo convierte en una referencia util para estudiar el impacto de la tokenizacion en lenguas no latinas.
- Chatbot educativo de bajo coste en entornos con recursos limitados: al caber en una GPU de consumo y ocupar un repo de 1,0 GB, es desplegable con transformers o Text Generation Inference en una sola maquina para demostraciones y docencia.
- Ajuste posterior como base para experimentos de SFT en urdu: la licencia Apache 2.0 y los datos de evaluacion publicados permiten reutilizarlo como punto de partida en proyectos de investigacion aplicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card publica metricas de perplejidad y bits por byte (BPB) en conjuntos de validacion y out-of-domain para el modelo base, pero la tabla aparece truncada en la informacion proporcionada y no se muestran los valores del modelo ajustado. Los datos disponibles del modelo base incluyen:

| Conjunto | PPL | BPB |
|---|---|---|
| ood_en_belebele | 19,79 | 0,880 |
| ood_ur_belebele | 15,16 | 1,456 |
| val_en_fineweb_edu | 15,75 | 0,842 |
| val_en_wiki | 13,91 | 0,941 |
| val_ur_a1_news | 12,89 | no disponible (tabla truncada) |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,0-1,5 GB para los 494M de parametros mas el overhead de activaciones; con cuantizacion de 8 bits o 4 bits (no documentada formalmente) se reduciria a unos 0,6-0,9 GB, pero no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente en fp16 para contextos cortos; tambien CPU con llama.cpp o similar, aunque no se distribuyan pesos GGUF oficiales.
- Cabe en GPU de consumo: si, en RTX 3050/3060, RTX 4060, RTX 4070, RTX 4090 y GPUs integradas con suficiente memoria compartida, dado que el modelo ocupa menos de 2 GB en inferencia.
- Entrenamiento: segun los runs de CPT reportados, el pico de VRAM fue de 12,35 GB con optimizador y gradientes, lo que sugiere entrenar con una GPU de 16 GB o una A100/H100; los runs se completaron en 4,13-7,04 h.
- Opciones de despliegue: transformers (AutoModelForCausalLM), Text Generation Inference (tag text-generation-inference), endpoints compatibles con la Hub; no se documentan GGUF, Ollama ni vLLM.
- Latencia y throughput: no disponibles para la inferencia del modelo final; durante el CPT se alcanzaron 913-1037 tokens por segundo en entrenamiento, dato no trasladable a inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion proporcionada. A modo de referencia estructural, el modelo se puede situar frente a modelos de su misma categoria (0,5B de parametros, decoder-only, licencia permisiva) como Qwen/Qwen2.5-0.5B, pero no hay datos de rendimiento del modelo ajustado que permitan una comparacion numerica honesta. La model card solo confirma que parte de Qwen/Qwen2.5-0.5B y que reporta perplejidades del modelo base en el tabla de evaluacion.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat | 494M | no disponible | ur, en | Apache 2.0 | PPL del base en 8 conjuntos; sin benchmarks estandar |
| Qwen/Qwen2.5-0.5B | 494M | no disponible en esta ficha | multilingue (no detallado) | Apache 2.0 | no disponible |
| Otros modelos 0.5B bilingues urdu-ingles | no disponible | no disponible | ur, en | no disponible | no disponible |

## Limitaciones y advertencias

- Tamano de 0,5B: los autores advierten de errores factuales y alucinaciones frecuentes, especialmente en urdu; no es adecuado para tareas que requieran precision factual sin verificacion.
- Sin ajuste de seguridad: el modelo no ha pasado por entrenamiento de alineacion de seguridad, por lo que puede generar contenido inapropiado.
- Tokenizacion ineficiente en urdu: el tokenizador de Qwen2.5 consume aproximadamente 3 tokens por palabra en urdu frente a 1,1-1,4 en ingles, lo que reduce la longitud de contexto efectiva y aumenta el coste por palabra en urdu.
- Cobertura limitada de idiomas: solo urdu e ingles; el cambio de codigo y mezclas linguisticas se filtraron durante el SFT (1.096 y 690 respuestas descartadas por codeswitching y desajuste de idioma), lo que puede limitar la robustez ante prompts mixtos.
- Licencia Apache 2.0: permite uso comercial y modificacion; no obstante, al derivar de Qwen/Qwen2.5-0.5B conviene revisar las condiciones del modelo base y de los datasets utilizados (algunos, como Aya, tienen terminos propios de uso).
- Caveat de evaluacion: los resultados publicados son principalmente perplejidad y BPB del modelo base; no hay evaluaciones de calidad de respuesta ni benchmarks de seguridad, por lo que el rendimiento del modelo ajustado en tareas reales no esta verificado.
- Proyecto academico: no se documenta un proceso de revision continua ni soporte, y la fecha de creacion (diciembre de 2026) indica un modelo reciente con poca validacion comunitaria (0 likes, 82 descargas).

## Enlaces

- Hugging Face: https://huggingface.co/AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2, https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/large-traversaal/urdu-instruct, https://huggingface.co/datasets/CohereLabs/aya_dataset, https://huggingface.co/datasets/yahma/alpaca-cleaned
- Paper, demo o repositorio adicional: no disponible en la informacion proporcionada.
