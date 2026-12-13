# Mingde/PhotoAgent-UGC-Reward-7B

## Resumen

PhotoAgent UGC Reward Model es un modelo de recompensa visual especializado en evaluacion estetica de fotografias generadas por usuarios (UGC, user-generated content). Lo desarrolla Mingde y se presenta como el reward model oficial del paper PhotoAgent, aceptado como Oral en ICML 2026. Se inicializa desde Qwen2.5-VL-7B-Instruct y se optimiza con Group Relative Policy Optimization (GRPO) sobre el dataset UGC-Edit, compuesto por aproximadamente 7.000 fotografias reales curadas desde LAION Aesthetic y RealQA mediante clasificacion VLM en dos etapas y verificacion humana, normalizadas a una escala estetica unificada de 1 a 5.

El problema que aborda es la divergencia entre las metricas tradicionales de calidad de imagen y el gusto humano real en fotografias cotidianas: los evaluadores existentes se entrenan con imagenes de estudio o web genericas y fallan al puntuar capturas reales de movil. El modelo aprende de rankings relativos dentro de grupos de imagenes, lo que mejora la robustez frente al ruido de anotacion subjetiva y permite una guia estetica de grano fino dentro del bucle de planificacion MCTS de PhotoAgent.

Arquitectura basada en Qwen2.5-VL (vision-language transformer con encoder visual y decoder de lenguaje) con 8.292 millones de parametros, pesos en bfloat16, licencia MIT y soporte exclusivo de ingles. Su relevancia actual radica en que ofrece un evaluador estetico abierto y reutilizable para pipelines de edicion fotografica automatica, seleccion de imagenes y entrenamiento por refuerzo con recompensas visuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen2.5-VL: encoder visual + decoder de lenguaje) |
| Parametros totales | 8.292.166.656 (~8,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (el modelo base Qwen2.5-VL-7B-Instruct mantiene su propia licencia y requisitos de atribucion) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct (`Qwen2_5_VLForConditionalGeneration`) en bfloat16 y se afina con Group Relative Policy Optimization (GRPO). GRPO optimiza comparando la recompensa relativa entre respuestas dentro de un mismo grupo de imagenes, en lugar de depender de una senal absoluta, lo que reduce la sensibilidad al ruido de anotacion subjetiva tipico de las tareas esteticas.

El dataset de entrenamiento es UGC-Edit: unas 7.000 fotografias autenticas capturadas por usuarios, curadas desde LAION Aesthetic y RealQA mediante un proceso de clasificacion VLM en dos etapas seguido de verificacion humana, y normalizadas a una escala estetica unificada de 1 a 5. El modelo emite la puntuacion final dentro de etiquetas de respuesta (`<answer>...</answer>`) y el pipeline de referencia limita la generacion a 32 tokens, mapea la nota valida a `(rating - 1) / 4` antes de la fusion de scores y emplea decodificacion greedy en el evaluador local; el preprint reporta temperatura 0,7 y top-p 0,9 para la generacion en el contexto de UGC.

## Capacidades

- Evaluacion estetica de imagenes: emite una puntuacion de 1 a 5 con dos decimales a partir de una imagen RGB y un prompt de valoracion.
- Razonamiento visual multimodal: hereda del modelo base la capacidad de procesar imagen y texto conjuntamente.
- Salida estructurada: responde con el score final dentro de etiquetas answer, parseable mediante regex o JSON legacy.
- Funcion de recompensa para RL: disenado para integrarse como reward model en bucles de planificacion (MCTS) y en optimizacion por refuerzo.
- Evaluacion de calidad de imagen: el prompt de referencia considera claridad, nitidez y atractivo visual.
- Capacidades de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; su uso previsto es como componente de recompensa dentro de un agente mayor.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (thinking mode, vision, audio): vision si; thinking mode y audio no disponibles.

## Casos de uso

- Edicion fotografica automatica: el modelo actua como funcion de recompensa que guia la busqueda de ediciones (exposicion, contraste, color) hasta maximizar la puntuacion estetica estimada, integrandose en el bucle MCTS de PhotoAgent.
- Seleccion de la mejor toma en rafagas: dado un conjunto de fotografias de un mismo evento, puntuar cada una y ordenar para elegir la de mayor atractivo percibido, aprovechando la robustez del entrenamiento por rankings relativos.
- Filtrado de datasets de imagen: descartar imagenes de baja calidad estetica en la construccion de corpus de entrenamiento o catalogos, usando la escala 1-5 como umbral configurable.
- Entrenamiento por refuerzo con recompensa visual: servir como reward model en pipelines de RLHF/GRPO para modelos generativos de imagen o de edicion, sustituyendo metricas PSNR/SSIM poco alineadas con el gusto humano.
- Control de calidad en plataformas UGC: puntuar automaticamente fotos subidas por usuarios para moderacion de calidad, destacados o recomendacion, con la advertencia de validar sobre datos propios antes de usar el score para ranking.
- Investigacion en estetica computacional: evaluar la alineacion de metricas esteticas con anotaciones humanas en benchmarks externos como PARA, con PLCC y SRCC reportados.
- Pre-evaluacion en herramientas de revelado: sugerir al usuario una nota estimada de su foto antes y despues de aplicar ajustes, como senal auxiliar en interfaces de edicion.

## Benchmarks y rendimiento

Evaluacion zero-shot sobre el benchmark externo PARA (anotado por humanos), segun la Tabla 4 del apendice B del preprint:

| Metrica | Aesthetic | Content |
|---|---|---|
| PLCC | 0,7390 | 0,7577 |
| SRCC | 0,7560 | 0,7702 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,6 GB de pesos, por lo que se recomienda al menos 24 GB de VRAM para margen operativo (activaciones y procesamiento de imagen).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 (24 GB) para uso individual en bf16.
- Cabe en GPU consumer de gama alta: RTX 4090 y RTX 3090 (24 GB) en bf16; en GPUs de 16 GB seria necesaria cuantizacion, no documentada en la model card.
- Opciones de despliegue: transformers (version >=4.57, <5) con accelerate y pillow, segun el ejemplo oficial; text-generation-inference figura en los tags; vLLM, llama.cpp u Ollama no estan confirmados para esta variante.
- Latencia y throughput estimados: no disponibles. La generacion de referencia se limita a 32 tokens nuevos con decodificacion greedy y redimensiona la imagen a un lado maximo de 512 px, lo que acota el coste por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhotoAgent-UGC-Reward-7B | ~8,3 mil millones | no disponible | Reward model estetico UGC (GRPO) | MIT | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | ~8,3 mil millones | no disponible | VLM generalista instruct | licencia propia de Qwen | Hugging Face |
| Metricas clasicas de calidad de imagen (PSNR, SSIM) | no aplica | no aplica | Similitud de pixeles | variable | amplia |
| Evaluadores esteticos tipo NIMA | no disponible | no disponible | Regresion de puntuacion estetica | variable | amplia |

No se dispone en la informacion proporcionada de resultados comparativos directos con otros reward models esteticos; la unica comparacion cuantitativa publicada es frente a anotaciones humanas en PARA.

## Limitaciones y advertencias

- El score mide preferencia estetica para edicion fotografica; no evalua exactitud factual ni si una edicion preserva la identidad de personas u objetos.
- Las preferencias esteticas varian entre personas y contextos; conviene validar los resultados sobre los datos objetivo antes de usar el score para ranking.
- Riesgo de alucinacion: al heredar un decoder de lenguaje, puede emitir razonamientos o formatos no validos; el parser de referencia descarta respuestas fuera de rango 1-5 o sin etiquetas answer.
- Idioma: solo entrenado y documentado en ingles; el rendimiento en otros idiomas no esta verificado.
- Licencia: el modelo se publica bajo MIT, pero el modelo base Qwen2.5-VL-7B-Instruct mantiene su propia licencia y requisitos de atribucion que deben respetarse en uso comercial.
- Entrenado sobre ~7.000 imagenes UGC; puede generalizar peor en dominios muy alejados (fotografia cientifica, medica, satelital).
- No hay informacion sobre sesgos demograficos o culturales en las preferencias esteticas aprendidas.
- Contexto maximo no documentado; el ejemplo oficial limita la generacion a 32 tokens y la imagen a 512 px de lado maximo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mingde/PhotoAgent-UGC-Reward-7B
- Paper (arXiv): https://arxiv.org/abs/2602.22809
- Paper en Hugging Face: https://huggingface.co/papers/2602.22809
- Pagina del proyecto: https://mdyao.github.io/PhotoAgent/
- Codigo: https://github.com/mdyao/PhotoAgent
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
