# MohamedDhouib1/Molmo2-O-7B-PPE

## Resumen
Molmo2-O-7B-PPE es un checkpoint multimodal imagen-texto derivado de allenai/Molmo2-O-7B, publicado por Mohamed Dhouib1 en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tuning de 7.828.157.904 parametros totales que actua como linea base sin LoPP (Learning Rotary Positions for Visual Token Merging), una tecnica de investigacion para asignar posiciones rotatorias a tokens visuales fusionados. El modelo esta pensado para evaluar el impacto de fusionar tokens visuales (reducciones del 66%, 75% y 90%) sobre la calidad de inferencia.

La relevancia del checkpoint reside en que implementa una regla concreta de posicionamiento para tokens fusionados denominada PPE, que divide los planos rotatorios en ocho grupos contiguos y asigna a cada grupo la posicion del miembro correspondiente ordenado por distancia a la media del cluster. Esta orientado a equipos de investigacion que desean reproducir resultados experimentales de fusion de tokens visuales en modelos de vision-lenguaje de escala 7B.

Al estar desarrollado sobre la arquitectura multimodal de Molmo2, hereda el pipeline image-text-to-text, soporte conversacional, uso de rotary position embeddings y carga mediante transformers con codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (molmo2) con rotary position embedding y token merging; requiere codigo personalizado (`custom_code`) |
| Parametros totales | 7.828.157.904 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 safetensors (checkpoint publicado); no se documentan otras cuantizaciones del autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

Notas adicionales de los metadatos: pipeline `image-text-to-text`, libreria `transformers`, tamano del repo 15.7 GB, modelo base `allenai/Molmo2-O-7B`, tags `multimodal`, `token-merging`, `rotary-position-embedding`, `conversational`, `endpoints_compatible`.

## Arquitectura y entrenamiento
El modelo se basa en Molmo2-O-7B de Ai2, una arquitectura transformer multimodal que procesa imagenes y texto en un pipeline de image-text-to-text. El checkpoint incorpora adaptadores LoRA de rango 32 aplicados por separado; segun la model card, fusionar los adaptadores en los pesos bf16 modifica los logits, por lo que la reproducion exacta depende de mantener los adaptadores en su forma original.

El post-entrenamiento se realizo en dos etapas de 2.000 pasos cada una, ejecutadas sobre 64 GPU H100, introduciendo fusion de tokens visuales en la segunda etapa. Los datos provienen de 118 conjuntos del mixture de fine-tuning supervisado de Molmo2, algunos solo parcialmente disponibles. Ademas de la regla PPE, la card documenta la tecnica LoPP, que predice posiciones rotatorias a partir del estado oculto de cada token fusionado, separadas por cada head de key/value y por cada plano rotatorio lento. La card menciona agrupamiento de tokens visuales en la entrada de la capa 1 (cero-indexada) del modelo de lenguaje mediante k-center, DPC, k-means o clustering aglomerativo, con ratios objetivo de eliminacion de 66%, 75% y 90%, y selecciona `--merge-rule ppe` para este checkpoint.

## Capacidades
- Generacion de texto a partir de imagenes (image-text-to-text) y conversacion multimodal.
- Soporte de chat con plantilla conversacional (`apply_chat_template`) y prompt de generacion.
- Procesamiento de imagenes RGB y preprocesado por lotes con `AutoProcessor` y `AutoModelForImageTextToText`.
- Inferencia con tokens visuales completos (sin fusion) en modo bf16 sobre GPU CUDA 12.8 con `transformers==4.57.6`.
- Evaluacion con fusion de tokens visuales mediante el codigo de LoPP, incluyendo evaluacion en imagen y video (con `torchcodec` y FFmpeg).
- Capacidad experimental de reducir hasta un 90% los tokens visuales de parche preservando delimitadores visuales y separadores de fila.
- Idiomas: no disponible en la informacion proporcionada.
- Tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso
- Reproduccion de evaluaciones de fusion de tokens visuales: usar el script `eval/image/run_image.py` con `--merge-rule ppe`, `--ratio 0.9` y `OMP_NUM_THREADS=1` para replicar exactamente los scores publicados de los ocho reruns de LoPP.
- Linea base sin LoPP en experimentos comparativos: emplear el checkpoint como referencia controlada al medir el efecto de asignar posiciones rotatorias aprendidas frente a posiciones heredadas en clusters de tokens visuales.
- Evaluacion en tareas de conteo (CountBench): la card incluye un flujo completo con `group countbench` y `family o7b` para medir el impacto de la fusion al 90% en tareas de conteo visual.
- Investigacion sobre eficiencia computacional en VLMs: reducir hasta un 90% los tokens visuales de parche permite estudiar la reduccion del coste de atencion en capas tempranas del modelo de lenguaje sin perder delimitadores estructurales.
- Analisis de posicionamiento rotatorio en modelos multimodales: comparar las predicciones por head de key/value y por plano rotatorio lento para validar hipotesis sobre como el modelo codifica la posicion tras un merge.
- Demostraciones de descripcion de imagenes en conversacion: la pipeline image-text-to-text admite conversaciones de un turno con instruccion "Describe this image" y generacion greedy (`do_sample=False`, `max_new_tokens=64`) como flujo base de validacion.
- Integracion en entornos de investigacion con `transformers` y `trust_remote_code`: permite experimentar con `AutoModelForImageTextToText` y el procesador propio del repositorio para validar la carga en CUDA 12.8 con PyTorch 2.9.1 y torchvision 0.24.1.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona que, con `OMP_NUM_THREADS=1` en preprocesamiento, los ocho reruns de LoPP coincidieron exactamente con los scores publicados, pero no se proporcionan tablas numericas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: no disponible de forma explicita en la informacion; a partir de los 7.828.157.904 parametros en bf16 (16 bits) el peso en memoria es de aproximadamente 15,7 GB, al que hay que sumar activaciones y KV-cache, por lo que se requiere margen adicional segun la resolucion de imagen.
- GPU utilizadas en entrenamiento: 64 GPU H100 en dos etapas de 2.000 pasos cada una.
- GPU recomendadas: H100 para entrenamiento y evaluacion a escala; para inferencia aislada no se especifica una GPU concreta en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible. El tamano del checkpoint en bf16 (repo de 15,7 GB) sugiere que no cabe en GPU de consumo de 16 GB sin cuantizacion, pero no se documentan formatos cuantizados alternativos.
- Opciones de despliegue: `transformers==4.57.6` con `AutoModelForImageTextToText` y `trust_remote_code=True`; evaluacion con el codigo LoPP usando `torchrun`; no se menciona vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Requisitos de software: PyTorch 2.9.1, torchvision 0.24.1 con CUDA 12.8, einops 0.8.2, Pillow 11.3.0, omegaconf 2.3.1 y torchcodec 0.9.0 con FFmpeg para video.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Molmo2-O-7B-PPE | 7.828.157.904 | no disponible | Apache 2.0 | Checkpoint de investigacion, 0 descargas y 0 likes en el Hub a fecha de la ficha |
| allenai/Molmo2-O-7B | no disponible | no disponible | Apache 2.0 (segun enlace a la model card original) | Modelo base, mantenido por Ai2 |

La model card no incluye comparativas formales con otros modelos; no se dispone de datos de rendimiento que permitan contrastar Molmo2-O-7B-PPE con alternativas de la misma categoria.

## Limitaciones y advertencias
- El checkpoint proviene de una unica ejecucion de entrenamiento y hereda las limitaciones y sesgos de Molmo2-O-7B.
- Riesgo de alucinacion no cuantificado; depende de los datos de entrenamiento de la base y del mixture de 118 conjuntos.
- Algunos conjuntos de entrenamiento tienen restricciones academicas o no comerciales propias, que deben revisarse aunque la licencia del checkpoint sea Apache 2.0.
- Ai2 recomienda uso de investigacion y educacion bajo sus Responsible Use Guidelines.
- Fusionar los adaptadores LoRA (rango 32) en los pesos bf16 altera los logits, por lo que no debe asumirse equivalencia numerica.
- El preprocesamiento de imagenes depende del numero de hilos: con un valor distinto de `OMP_NUM_THREADS=1` los valores de tensor cambian ligeramente y se rompe la reproducibilidad exacta.
- Requiere habilitar `trust_remote_code`; la model card pide revisar los archivos Python incluidos antes de hacerlo.
- La conversion `hf_to_native.py` enlaza los pesos en su lugar, por lo que hay que conservar los archivos descargados.
- Coherencia de versiones: OmegaConf 2.4 rechaza la configuracion de muestreo; se recomienda 2.3.1.
- Idiomas soportados y longitud de contexto no documentados, lo que limita su evaluacion para despliegues multilingues o de contexto largo.
- No hay cuantizaciones oficiales (GGUF, AWQ, GPTQ) publicadas en la informacion disponible, lo que dificulta su despliegue fuera de entornos bf16.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/MohamedDhouib1/Molmo2-O-7B-PPE
- Modelo base: https://huggingface.co/allenai/Molmo2-O-7B
- Licencia del modelo base: https://huggingface.co/allenai/Molmo2-O-7B#license-and-use
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Referencia de evaluacion citada en la card: `docs/EVALUATION.md` y `docs/REPRODUCE.md` del codigo LoPP (sin URL directa en la informacion proporcionada)
- Paper: no disponible (la cita BibTeX indica "Under review")
