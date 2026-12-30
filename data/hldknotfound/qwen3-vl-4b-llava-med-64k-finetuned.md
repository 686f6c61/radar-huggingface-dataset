# HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned

## Resumen

Qwen3-VL-4B LLaVA-Med 64k (2-Phase Finetuned on LLaVA-Med 60k) es un modelo multimodal de tipo image-text-to-text derivado de Qwen3-VL de 4B parametros, adaptado al dominio biomedico mediante un ajuste fino en dos fases sobre el conjunto LLaVA-Med 60k. Lo publica el usuario HLDKNotFound en Hugging Face y parte de una inicializacion previa con embeddings GloVe (modelo base `qwen3-vl-4b-llava-med-64k-glove-initialized`). Su proposito es responder a preguntas sobre imagenes medicas y texto clinico en ingles, reutilizando la torre visual de Qwen3-VL congelada durante el entrenamiento.

El modelo tiene 4.212.699.648 parametros segun los metadatos del Hub (4B nominales) y una ventana de contexto de 64k tokens, segun indica el nombre del checkpoint. La relevancia practica es limitada: se trata de un experimento de ajuste fino con licencia Apache 2.0, 0 descargas y metricas de validacion modestas (24,60 % de exactitud por token en el conjunto de test final), por lo que debe considerarse una prueba de concepto mas que un modelo listo para produccion clinica.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face; los datos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (torre visual + modelo de lenguaje; detalles internos no disponibles) |
| Parametros totales | 4.212.699.648 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 64k tokens (segun el nombre del checkpoint; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL, un transformer multimodal con torre visual y modulo de lenguaje que emplea RoPE no aprendido en las posiciones de texto (segun la model card). El ajuste fino se realizo en dos fases sobre el modelo base ya inicializado con GloVe y adaptado a LLaVA-Med 64k:

- Fase 1: solo se entrenan la capa de embeddings de entrada de texto (y cualquier embedding posicional de texto aprendible) y la cabeza de salida. 1 epoca, learning rate 0,0005, batch efectivo 6x8 = 48. Validacion final: eval loss 6,2028, PPL 494,13, exactitud por token 20,90 % sobre 1413 muestras.
- Fase 2: ajuste completo salvo la torre visual (`model.visual.*` congelada). 1 epoca, learning rate 2e-05, batch efectivo 4x12 = 48. Validacion final: eval loss 5,5170, PPL 248,88, exactitud por token 24,33 % sobre 1413 muestras.

El conjunto de datos es `HLDKNotFound/SMART-Med-Data`, subconjunto `llava_med_60k` (revision `e5682dd6d36e2d43fe129dbe4fcdbc9d0784d476`), con particiones de entrenamiento, validacion y test final disjuntas por articulo. Sobre el holdout final de 1397 muestras se reporta token_accuracy 24,60 %, loss 5,4949 y PPL 243,45. La model card no menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto condicionada por imagen y texto (pipeline image-text-to-text).
- Dialogo conversacional multimodal de un solo turno o multi-turno, segun el tag `conversational`.
- Respuesta a preguntas sobre imagenes medicas dentro del dominio LLaVA-Med (radiologia, patologia y descripcion de figuras biomedicas, segun el dataset de entrenamiento).
- Razonamiento visual-textual basico derivado de Qwen3-VL; no se documentan modos de pensamiento ni etiquetas think.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades de audio: no disponibles.

## Casos de uso

- Prototipado de asistentes de lectura de figuras biomedicas: el modelo puede recibir una imagen de una publicacion y generar una descripcion textual, util como base para experimentos de investigacion sobre VQA medico.
- Evaluacion de tecnicas de ajuste fino en dos fases: sirve como referencia reproducible para comparar estrategias de congelacion de la torre visual frente a ajuste completo en modelos de 4B.
- Generacion de anotaciones preliminares en conjuntos de datos medicos: puede producir descripciones candidatas que luego revisa un especialista, reduciendo el coste inicial de etiquetado.
- Investigacion sobre alineacion dominio-especifica: el checkpoint permite estudiar como cambian las metricas de perplejidad y exactitud por token al pasar de la fase 1 a la fase 2.
- Docencia y demostraciones de arquitecturas multimodales: al estar en transformers y safetensors con licencia Apache 2.0, es facil de cargar en cuadernos para explicar el flujo imagen-texto.
- Pruebas de integracion en pipelines de inferencia multimodal: puede desplegarse en un endpoint compatible con la API de transformers para validar el formato de entrada y salida antes de sustituirlo por un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VQA y similares) en la informacion disponible. Los unicos datos son las metricas de validacion y test del propio ajuste fino:

| Fase | Epoca | Progreso | Paso | Eval loss | Eval PPL | Exactitud por token | Muestras |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fase 1 | 1 | 25 % | 281 | 7,9759 | 2910,10 | 14,64 % | 1413 |
| Fase 1 | 1 | 50 % | 562 | 6,8608 | 954,10 | 18,16 % | 1413 |
| Fase 1 | 1 | 75 % | 842 | 6,3160 | 553,37 | 20,38 % | 1413 |
| Fase 1 | 1 | 100 % | 1123 | 6,2028 | 494,13 | 20,90 % | 1413 |
| Fase 2 | 1 | 25 % | 1404 | 5,7300 | 307,97 | 23,13 % | 1413 |
| Fase 2 | 1 | 50 % | 1685 | 5,5730 | 263,22 | 23,97 % | 1413 |
| Fase 2 | 1 | 75 % | 1965 | 5,5297 | 252,08 | 24,26 % | 1413 |
| Fase 2 | 1 | 100 % | 2246 | 5,5170 | 248,88 | 24,33 % | 1413 |

Holdout final disjunto por articulo (1397 muestras): exactitud por token 24,60 %, loss 5,4949, PPL 243,45.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,2B parametros en bf16/fp16, aproximadamente 8,5 GB solo de pesos, mas activaciones y cache KV; en cuantizacion 8 bits rondaria 4,5-5 GB y en 4 bits unos 2,5-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas para el checkpoint completo: A100 40/80 GB, H100 o L40S, especialmente si se usa la ventana de 64k con imagenes de alta resolucion.
- GPU de consumo: es viable en RTX 4090 (24 GB) en bf16 y en GPUs de 12-16 GB con cuantizacion 8 o 4 bits, siempre que se limite la longitud de contexto.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, TGI y llama.cpp no estan documentados para este checkpoint concreto, aunque el formato safetensors permite servirlo con transformers y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned | 4,2B | 64k (segun nombre) | Ajuste fino biomedico de Qwen3-VL | Apache 2.0 | Hugging Face, 0 descargas |
| HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized | no disponible | no disponible | Modelo base con inicializacion GloVe | no disponible | Hugging Face (modelo base declarado) |
| Qwen3-VL-4B (original) | 4,2B | no disponible en esta ficha | Modelo multimodal generalista | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de datos de rendimiento comparativos con otros modelos LLaVA-Med o Qwen3-VL en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en las metricas publicadas: 24,60 % de exactitud por token y PPL de 243,45 en el holdout final, lo que indica respuestas frecuentemente imprecisas o incoherentes.
- Riesgo elevado de alucinacion en contenido clinico; no debe usarse para diagnostico, triaje ni asesoramiento medico real sin revision humana y validacion regulatoria.
- Sesgos conocidos: no documentados, pero el entrenamiento sobre LLaVA-Med 60k hereda los sesgos de ese corpus.
- Idiomas soportados no especificados; previsiblemente el ajuste se realizo en ingles, por lo que el rendimiento en castellano no esta verificado.
- La torre visual se mantuvo congelada durante la fase 2, lo que puede limitar la adaptacion de la percepcion visual a dominios medicos especificos.
- Licencia Apache 2.0: permite uso comercial, pero el repote tiene 101,6 GB y 0 descargas, sin garantias del autor ni validacion externa.
- Longitud de contexto de 64k declarada solo en el nombre del checkpoint; no hay confirmacion experimental de que el modelo mantenga calidad en contextos largos.
- El nombre del autor (`HLDKNotFound`) y la ausencia de documentacion adicional sugieren un experimento personal sin soporte; conviene verificar los ficheros antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned
- Modelo base: https://huggingface.co/HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized
- Dataset de entrenamiento: https://huggingface.co/datasets/HLDKNotFound/SMART-Med-Data
- Otros enlaces (papers, blogs, repos, demos): no disponibles.
