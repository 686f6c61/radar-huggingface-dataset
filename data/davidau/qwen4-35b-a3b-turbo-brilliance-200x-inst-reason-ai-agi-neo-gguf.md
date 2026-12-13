# DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-200x-INST-REASON-AI-AGI-NEO-GGUF

## Resumen

Qwen4-35B-A3B-Turbo-Brilliance-200x-INST-REASON-AI-AGI-NEO-GGUF es un ajuste fino y cuantizacion del modelo Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x, publicado por el usuario DavidAU en Hugging Face. Se trata de una variante orientada a instrucciones y razonamiento que anade, sobre el modelo base, un sistema de "constructos" (prompts de sistema preconfigurados) y multiples modos de razonamiento e instruccion, con el objetivo de ofrecer un control granular sobre el comportamiento del modelo en funcion del caso de uso.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 56.376.690.560 parametros totales, lo que sugiere un modelo de aproximadamente 56B de parametros totales con un subconjunto activo por token (el sufijo A3B indica 3B activos). Esta disponible principalmente en formato GGUF para inferencia local con llama.cpp y derivados, e incluye soporte multimodal image-text-to-text, tool calling y agentes.

La relevancia de esta ficha reside en que combina un modelo base de gran contexto (hasta 1 millon de tokens segun la model card) con una capa de personalizacion extensa (54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto, 54 Xhigh, 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs). No obstante, se trata de un modelo comunitario sin benchmarks publicados en la informacion disponible, por lo que su evaluacion debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 56.376.690.560 (aprox. 56B) |
| Parametros activos | no disponible (sufijo A3B sugiere ~3B activos) |
| Longitud de contexto | hasta 1.000.000 tokens (segun model card); minimo recomendado 32.000 tokens |
| Tipos de cuantizacion | GGUF: IQ2_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16, ademas de GSQ-RCO y Neo quants |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos archivos por cuantizacion; el segundo se carga en SSD/RAM) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura de mezcla de expertos (MoE) de tipo transformer, con 56.376.690.560 parametros totales y un subconjunto activo por token que el sufijo A3B situa en torno a 3B. Esta configuracion busca mantener un coste computacional de inferencia bajo (propio de un modelo de ~3B activos) conservando la capacidad representacional de un modelo de ~56B. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto), con un archivo mmproj que debe descargarse junto al GGUF para habilitar el procesamiento de imagenes.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base es DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x, a su vez derivado de la familia Qwen4. La innovacion principal de esta edicion es la capa de "Turbo Brilliance V2.0", que anade constructos de sistema y modos de razonamiento (instruct, low, high, Xhigh) activables mediante etiquetas en el prompt o a nivel de API, ademas de un sistema de ayuda interactiva que se activa escribiendo "help". Tambien se menciona la posibilidad de "hot swap" del tensor ngram (embed) entre distintas precisiones (q4_0, q5_0, Q8_0, BF16) para ajustar calidad y uso de memoria.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento en multiples modos: instruct (sin tokens de razonamiento), razonamiento bajo, alto y Xhigh, activables por prompt o API.
- Procesamiento de imagen y texto (image-text-to-text) mediante el archivo mmproj.
- Tool calling y function calling, con recomendacion de cuantizaciones Q6 o Q8 y modos de razonamiento medio o alto.
- Soporte de agentes y razonamiento multi-paso mediante constructos especificos (Agent AI Construct, "007" y versiones AGI).
- Capacidades de codigo (Coder AI Construct) y de escritura creativa, ficcion y roleplaying.
- Multilingue: 16 idiomas declarados (arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, tailandes y vietnamita).
- Sistema de ayuda interactiva integrado (escribir "help" en un chat nuevo).
- Modos especializados: Brainstorm AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct, entre otros.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 1M de tokens, con 100k recomendados para casos complejos), lo que permite mantener historial extenso y documentacion de referencia en la misma ventana.
- Generacion de codigo en produccion: el Coder AI Construct y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para generar, revisar o completar codigo, con cuantizaciones Q6/Q8 recomendadas para tool calling fiable.
- Agentes autonomos multi-paso: los constructos Agent AI Construct y "007" (y sus versiones AGI) estan disenados para tareas de planificacion y ejecucion de acciones encadenadas, con la advertencia de que pueden reducir la velocidad.
- Asistencia educativa: el Universal Teacher AI Construct permite adaptar explicaciones a distintos niveles, usando el modo de razonamiento alto para materias tecnicas.
- Escritura creativa y ficcion: los modos instruct y de razonamiento, junto con los constructos de escritura, permiten generar narrativa, dialogos y roleplaying con control de estilo.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre informacion de capturas, diagramas o formularios combinados con texto.
- Analisis de negocio y lluvia de ideas: Brainstorm Business AI Construct facilita la generacion estructurada de propuestas e ideas en entornos corporativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta cifras de velocidad de inferencia orientativas: entre 170 y 195 tokens por segundo en una GPU RTX 5090 con cuantizacion Q4_K_M, y mas de 200 t/s segun la descripcion general del modelo.

## Requisitos de hardware

- VRAM estimada: Q4_K_M cabe en una GPU de 24 GB (con aproximadamente 14 GB offloaded a SSD/RAM); 100k de contexto con Q4_K_M requiere unos 23,3 GB de VRAM.
- IQ2_S cabe en una GPU de 16 GB (con offload similar), con contexto de 50k a 100k tokens sin comprimir.
- GPU recomendadas: RTX 5090 (170-195 t/s con Q4_K_M), GPUs de 24 GB (RTX 4090, A10G, L4) para Q4_K_M, GPUs de 16 GB para IQ2_S; A100/H100 no disponibles en la informacion.
- Despliegue: llama.cpp, llama-server, LM Studio, Unsloth Studio y cualquier runtime compatible con GGUF actualizado.
- Se recomienda descargar el archivo mmproj para imagenes y ambos archivos por cuantizacion (el segundo se carga en SSD/RAM).
- Ajustes sugeridos: temperatura 0,5-1, repetition penalty desactivado, top_k 64, min_p 0,05, top_p 0,95, sin cache, contexto minimo de 32k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turbo-Brilliance-200x (este) | ~56B totales, ~3B activos | hasta 1M | apache-2.0 | GGUF | Ajuste comunitario con constructos y modos de razonamiento |
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x (base) | ~56B totales, ~3B activos | no disponible | apache-2.0 | safetensors/GGUF | Modelo base sin la capa NEO de constructos |
| Qwen4-35B-A3B (original) | ~56B totales, ~3B activos | no disponible | no disponible | no disponible | Modelo fundacional de la familia Qwen4 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- No hay benchmarks publicados que validen las afirmaciones de rendimiento de la model card; las cifras de velocidad son orientativas y dependen del hardware.
- El modelo es un ajuste comunitario (DavidAU) sobre un modelo base a su vez derivado, lo que anade capas de personalizacion no auditadas independientemente.
- Riesgo de alucinacion inherente a los modelos generativos, potencialmente amplificado por los constructos y modos de razonamiento que anaden prompts de sistema extensos.
- La ventana de contexto de 1M de tokens es una afirmacion de la model card; el rendimiento real en contextos muy largos no esta verificado.
- El uso de tool calling requiere cuantizaciones altas (Q6/Q8) para ser fiable; cuantizaciones bajas pueden degradar la calidad.
- Los constructos Agent "007" y AGI pueden reducir la velocidad de inferencia.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la cadena de licencias del modelo base Qwen4 original.
- Se recomienda encarecidamente usar versiones actualizadas de llama.cpp y runtimes compatibles; versiones antiguas pueden no soportar los GGUF divididos o el hot swap del tensor ngram.
- El modelo no incluye garantias de soporte; el autor ofrece canales de soporte y FAQs externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-200x-INST-REASON-AI-AGI-NEO-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- FAQs y soporte: https://huggingface.co/DavidAU/support
- Modelo de referencia con modos Turbo Brilliance: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
