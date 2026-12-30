# HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned-llava-5ep-p1-b16-a2

## Resumen

Este modelo es un ajuste fino (finetune) multimodal en dos fases del modelo `qwen3-vl-4b-llava-med-64k-glove-initialized`, publicado por el usuario `HLDKNotFound`. Se construye sobre la arquitectura Qwen3-VL de 4.000 millones de parámetros y se destina a tareas de generación de texto a partir de imagen y texto (image-text-to-text), con foco en el dominio médico según su nombre y su derivación de LLaVA-Med y del conjunto de datos LLaVA-Med 60k.

El proceso de entrenamiento consta de una primera fase en la que solo se ajustan la capa de embeddings de texto (incluidos los embeddings posicionales aprendibles, aunque Qwen3-VL usa RoPE no aprendible) y la capa de salida; y una segunda fase de ajuste completo con la torre de visión (`model.visual.*`) congelada. El modelo padre incorpora inicialización con embeddings GloVe, y este checkpoint resulta de continuar dicho ajuste con 2 épocas en la fase 1 y 3 épocas en la fase 2.

Es relevante para desarrolladores e investigadores porque demuestra una receta de adaptación de bajo coste sobre un modelo vision-language compacto de 4B y contexto declarado de 64k, orientada a datos médicos. Sin embargo, la información publicada es escasa (no hay benchmarks de evaluación, ni de hardware, ni de idiomas soportados) y el modelo cuenta con 0 descargas y 0 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con codificador de visión y torre de lenguaje; RoPE no aprendible |
| Parametros totales | 4B (según nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 64k (según nombre del modelo: `64k`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se indican formatos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repo 9,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL, un transformer multimodal que combina un codificador visual con una torre de lenguaje y usa RoPE (no aprendible) como codificación posicional. El checkpoint derivado se ha obtenido en dos fases a partir de `HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized`:

- Fase 1: solo se entrenan la capa de embeddings de entrada de texto (incluidos embeddings posicionales de texto aprendibles, si los hay; Qwen3-VL usa RoPE no aprendible) y la capa de salida (output head). Configuración: 2 épocas, learning rate 0,0005, batch 16×2=32.
- Fase 2: ajuste completo de todos los parámetros excepto la torre de visión (`model.visual.*` congelada). Configuración: 3 épocas, learning rate 2e-05, batch 8×4=32.

El entrenamiento se realizó sobre el conjunto `HLDKNotFound/SMART-Med-Data`, subconjunto `llava_med_60k` (revisión `e5682dd6d36e2d43fe129dbe4fcdbc9d0784d476`), que incluye particiones de entrenamiento y validación/test final disjuntas por artículo. No se especifica el número total de tokens, la composición detallada del dataset ni si hubo RLHF o DPO. Tampoco se indica ninguna innovación técnica adicional más allá de la propia arquitectura Qwen3-VL y la inicialización GloVe del modelo padre.

## Capacidades

- Generación de texto a partir de imagen y texto (pipeline `image-text-to-text`), orientada según el nombre y los datos al dominio médico.
- Procesamiento de imágenes con codificador visual congelado en la fase 2 del entrenamiento.
- Generación de texto y respuestas en formato conversacional multimodal (según el pipeline transformers).
- Longitud de contexto de 64k tokens, según el nombre del modelo.
- Soporte de cuantización no confirmado; solo se indican pesos safetensors.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.
- Visión (imagen), audio o vídeo: solo se declara explícitamente imagen a través del pipeline `image-text-to-text`.

## Casos de uso

- Asistente de lectura de informes médicos: el modelo puede recibir una imagen de un informe o análisis y generar una descripción textual o resumen, apoyándose en la modalidad image-text-to-text y en su ajuste sobre datos médicos tipo LLaVA-Med.
- Preguntas y respuestas sobre radiografías o imágenes clínicas en un entorno de investigación: útil para prototipos académicos que necesiten un VLM compacto de 4B con contexto amplio.
- Clasificación o descripción automática de muestras en pipelines de investigación biomédica: el contexto de 64k permite incorporar texto largo junto con la imagen.
- Prototipado educativo de asistentes médicos multimodales: su licencia apache-2.0 y tamaño de 4B facilitan pruebas en entornos de desarrollo sin costes de licencia.
- Extracción de información de figuras y tablas en artículos médicos, aprovechando el entrenamiento con un dataset procedente de LLaVA-Med y particiones disjuntas por artículo.
- Ajuste adicional (fine-tuning) como punto de partida: el checkpoint intermedio con torre visual congelada sirve como base para nuevas tareas de dominio con un coste menor.
- Evaluación comparativa de recetas de ajuste: el propio modelo es un caso de estudio del enfoque en dos fases (solo embeddings + head, luego full finetune sin visión).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación proporcionado es parcialmente visible en la model card:

| Fase | Época | Progreso | Paso | Eval Loss | Eval PPL | Token Accuracy | Muestras |
|---|---:|---:|---:|---:|---:|---:|---:|
| phase1 | 1 | 25% | 421 | 8,1017 | 3300,12 | 14,32% | 1413 |

La model card indica que existen ficheros `validation_results.json`, `training_summary.json` y `checkpoint/latest.json` con las métricas completas, pero los valores completos no están presentes en la información disponible. No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4B en precisión completa (fp32) ocuparía aproximadamente 16 GB de pesos, y en fp16/bf16 unos 8 GB, según el tamaño del repo (9,1 GB), pero esto no está confirmado por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible explícitamente; por el tamaño del modelo y del repo (9,1 GB), es probable que requiera GPUs con al menos 10-12 GB de VRAM para cargar los pesos en fp16, aunque no está confirmado.
- Opciones de despliegue: transformers (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables ni resultados de benchmark que permitan una comparativa fiable. Como referencia estructural, el propio modelo padre `qwen3-vl-4b-llava-med-64k-glove-initialized` sería el punto de comparación natural, pero no se dispone de sus especificaciones detalladas ni de métricas.

| Modelo | Parameters | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned-llava-5ep-p1-b16-a2 | 4B | 64k | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized (modelo base) | No disponible | 64k (según nombre) | No disponible | Hugging Face (no verificado) |
| Otros modelos Qwen3-VL / LLaVA-Med | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Al tratarse de un modelo entrenado con datos médicos, puede heredar sesgos de dichos datos, pero no está documentado.
- Riesgo de alucinación: el único dato de validación visible muestra una token accuracy de 14,32% en el paso 421 de la fase 1, con una PPL de 3300,12 y eval loss de 8,1017, lo que sugiere un estado de entrenamiento temprano y un riesgo alto de generaciones incorrectas si se usa sin una validación exhaustiva adicional.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados. El contexto de 64k proviene únicamente del nombre del modelo, no de una ficha técnica.
- Restricciones de licencia: apache-2.0, por lo que el uso comercial está permitido en principio, pero se recomienda revisar posibles restricciones de los datos de entrenamiento (LLaVA-Med) no documentadas en la información disponible.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes en Hugging Face, la model card es parcial y faltan datos de evaluación completos. Es un checkpoint experimental de investigación, no un modelo validado para uso clínico ni para producción.
- El entrenamiento se hizo con la torre de visión congelada en la fase 2, lo que puede limitar la adaptación de las capacidades visuales al dominio médico.
- No se especifica el desglose de parámetros ni si existe versión cuantizada (GGUF, etc.), lo que complica el despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned-llava-5ep-p1-b16-a2
- Modelo base: https://huggingface.co/HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized
- Dataset: https://huggingface.co/datasets/HLDKNotFound/SMART-Med-Data (revisión `e5682dd6d36e2d43fe129dbe4fcdbc9d0784d476`, subconjunto `llava_med_60k`)
- Ficheros de métricas mencionados en la model card: `validation_results.json`, `training_summary.json`, `checkpoint/latest.json` (no se proporcionan URL directas)
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada
