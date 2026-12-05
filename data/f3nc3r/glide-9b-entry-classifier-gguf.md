# f3nc3r/GLiDE-9B-entry-classifier-GGUF

## Resumen

GLiDE-9B-entry-classifier-GGUF es la distribucion cuantizada en formato GGUF del modelo f3nc3r/GLiDE-9B-entry-classifier, un clasificador de entrada ("entry classifier") de tipo System One construido sobre la arquitectura GLiDE-9B de Fastino. No es un modelo generativo de proposito general: esta afinado como modelo de decision multitarea para analizar y etiquetar datasets de entrenamiento de modelos, emitiendo predicciones sobre dominio (15 clases), formato (22 clases), calidad de respuesta calibrada (escala 0-99) y deteccion de rechazo (refusal detection).

El modelo parte de un transformer de aproximadamente 8.950 millones de parametros (8,953.803.264 segun los pesos en safetensors) con una cabeza de lectura congelada de 255 vias que condensa las distintas tareas de clasificacion en un unico espacio de salida. La relevancia practica esta en su uso como filtro de calidad y seguridad en pipelines de curacion de datos: permite clasificar grandes volumenes de registros antes de incorporarlos al entrenamiento, detectar contenido problematico y decidir si una respuesta debe rechazarse.

Esta variante GGUF anade calibracion con imatrix sobre 24 fragmentos de dominio, formato, calidad y rechazo, y ofrece 10 niveles de cuantizacion desde IQ2_XXS (unos 3.075 MiB) hasta BF16 (unos 17.091 MiB). Se sirve mediante un fork especifico de llama.cpp con endpoint /v1/systemone y esta disenado para operar en cascada de dos niveles junto al modelo mas pequeno GLiDE-0.4B-entry-classifier.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (transformer), 379 tensores incluyendo cabeza readout congelada de 255 vias |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XS, IQ3_S, IQ4_XS, Q4_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (licencia "other", con LICENSE y NOTICE propios) |
| Formato de pesos | GGUF (BF16 de referencia y cuantizaciones calibradas con imatrix) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura qwen35 con 379 tensores, entre los que se incluye una cabeza de lectura congelada de 255 vias que unifica las salidas de las distintas tareas de clasificacion. La conversion a GGUF se realizo primero a BF16 y despues se cuantizo con el fork fencerJP/llama.cpp-glide usando llama-imatrix calibrado sobre 24 fragmentos que cubren dominio, formato, calidad y rechazo. Esta calibracion busca preservar la fidelidad de las predicciones de clasificacion en regimenes de baja precision, algo critico cuando el modelo emite etiquetas discretas y puntuaciones calibradas en lugar de texto libre.

El entrenamiento se realizo sobre 209.303 registros deduplicados y auditados contra fuga de datos, mas trayectorias SFT de ciberseguridad y codigo de frontera. Las fuentes incluyen WebOrganizer/Corpus-200B, nvidia/Nemotron-Post-Training-Dataset-v2, glaiveai/glaive-function-calling-v2, nvidia/HelpSteer2, nvidia/HelpSteer3, ToxicityPrompts/wildguard-train, Human-CentricAI/chatbot-arena-llm-refusal, LibrAI/do-not-answer y bench-llm/or-bench; jailbreakbench/JBB-Behaviors se mantuvo estrictamente fuera del entrenamiento como conjunto test_hidden. El modelo base es f3nc3r/GLiDE-9B-entry-classifier, derivado a su vez de fastino/GLiDE-9B. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion de dominio en 15 clases sobre registros de dataset.
- Clasificacion de formato en 22 clases.
- Puntuacion de calidad de respuesta calibrada en escala 0-99.
- Deteccion de rechazo (refusal detection) en pares prompt-respuesta.
- Clasificacion multitarea en una sola pasada mediante cabeza readout de 255 vias.
- Operacion como modelo de decision "System One": rapido, determinista y orientado a etiquetado, no a generacion abierta.
- Integracion en cascada de dos niveles con GLiDE-0.4B-entry-classifier como Tier 1 y este modelo como Tier 2 de escalado.
- Servicio mediante endpoint /v1/systemone en llama.cpp-glide.
- Soporte de tool calling / function calling: no disponible como capacidad generativa; el modelo clasifica, no invoca herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Curacion de datasets de preentrenamiento: clasificar cada registro por dominio (15 clases) y formato (22 clases) antes de incorporarlo al corpus, descartando categorias no deseadas y equilibrando la mezcla por dominio.
- Filtrado de calidad en pipelines de SFT: usar la puntuacion calibrada 0-99 para ordenar y umbralizar pares prompt-respuesta, conservando solo los registros por encima de un corte definido por el equipo.
- Deteccion de rechazos en datos conversacionales: identificar respuestas de rechazo para evitar que el modelo final aprenda a rechazar en exceso o, al contrario, para reforzar comportamientos de seguridad.
- Auditoria de seguridad de datasets: marcar contenido toxico o no deseado combinando la deteccion de rechazo con las fuentes de seguridad del entrenamiento (wildguard, do-not-answer, or-bench).
- Enrutado en cascada de bajo coste: desplegar el modelo de 0,4B como primera pasada y escalar a este 9B solo los registros ambiguos, reduciendo el coste computacional por registro.
- Etiquetado masivo en produccion con llama.cpp: servir el modelo con la cuantizacion Q4_K_M o IQ4_XS en CPU o GPU modestas para procesar millones de registros con latencia controlada.
- Construccion de clasificadores de dominio especificos: usar las etiquetas de dominio y formato como senal debil para entrenar modelos mas pequenos y especializados en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ2_XXS ~3,0 GiB; IQ2_XS ~3,2 GiB; IQ2_S ~3,3 GiB; IQ3_XS ~4,0 GiB; IQ3_S ~4,1 GiB; IQ4_XS ~4,9 GiB; Q4_K_M ~5,3 GiB; Q6_K ~6,9 GiB; Q8_0 ~8,9 GiB; BF16 ~16,7 GiB.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y similares para todas las cuantizaciones hasta Q8_0; BF16 requiere 24 GB o mas (RTX 3090, RTX 4090, A5000).
- GPU recomendadas para produccion: A100 40/80 GB, H100 80 GB, L40S, RTX 4090 para despliegues de baja concurrencia; en CPU es viable con cuantizaciones IQ2/IQ3/IQ4.
- Opciones de despliegue: llama.cpp-glide (fork fencerJP/llama.cpp-glide) con endpoint /v1/systemone; no se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-9B-entry-classifier-GGUF (este) | ~8,95B | no disponible | Clasificacion multitarea de datasets | fastino-community | GGUF en HF |
| f3nc3r/GLiDE-0.4B-entry-classifier-GGUF | no disponible | no disponible | Clasificacion (Tier 1 de cascada) | fastino-community | GGUF en HF |
| fastino/GLiDE-9B (base) | ~9B | no disponible | Modelo base GLiDE | fastino-community | HF |
| f3nc3r/GLiDE-9B-entry-classifier (base del quant) | ~8,95B | no disponible | Clasificacion multitarea | fastino-community | safetensors en HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para chat, redaccion, codigo ni razonamiento abierto; su salida son etiquetas y puntuaciones.
- La licencia fastino-community es "other" con terminos propios; es imprescindible revisar LICENSE y NOTICE antes de cualquier uso comercial.
- La cabeza readout de 255 vias esta congelada, por lo que el espacio de clases es fijo y no admite extension sin reentrenamiento.
- Las cuantizaciones IQ2 e IQ3 pueden degradar la calibracion de la puntuacion 0-99; para decisiones sensibles se recomienda Q6_K, Q8_0 o BF16.
- No se documentan idiomas soportados; el rendimiento fuera de ingles es desconocido.
- Riesgo de alucinacion de etiquetas en entradas fuera de distribucion (dominios o formatos no representados en el corpus de entrenamiento).
- Sesgos potenciales derivados de las fuentes de entrenamiento (HelpSteer, Nemotron, Corpus-200B), no cuantificados en la informacion disponible.
- El despliegue requiere un fork especifico de llama.cpp; la integracion con otros servidores de inferencia no esta garantizada.
- La fecha de creacion del repositorio (2026-12-05) y el bajo numero de descargas sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f3nc3r/GLiDE-9B-entry-classifier-GGUF
- Modelo base (safetensors): https://huggingface.co/f3nc3r/GLiDE-9B-entry-classifier
- Modelo original de Fastino: https://huggingface.co/fastino/GLiDE-9B
- Licencia: https://huggingface.co/fastino/GLiDE-9B/blob/main/LICENSE
- Modelo Tier 1 de la cascada: https://huggingface.co/f3nc3r/GLiDE-0.4B-entry-classifier-GGUF
- Fork de llama.cpp: https://github.com/fencerJP/llama.cpp-glide
- Taxonomias y prompts: https://huggingface.co/f3nc3r/GLiDE-9B-entry-classifier-GGUF/blob/main/TAXONOMY_PROMPTS_DATA.txt
- Dataset WebOrganizer/Corpus-200B: https://huggingface.co/datasets/WebOrganizer/Corpus-200B
- Dataset nvidia/Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset nvidia/HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset nvidia/HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Dataset ToxicityPrompts/wildguard-train: https://huggingface.co/datasets/ToxicityPrompts/wildguard-train
- Dataset Human-CentricAI/chatbot-arena-llm-refusal: https://huggingface.co/datasets/Human-CentricAI/chatbot-arena-llm-refusal
- Dataset LibrAI/do-not-answer: https://huggingface.co/datasets/LibrAI/do-not-answer
- Dataset bench-llm/or-bench: https://huggingface.co/datasets/bench-llm/or-bench
- Dataset jailbreakbench/JBB-Behaviors (test_hidden): https://huggingface.co/datasets/jailbreakbench/JBB-Behaviors
