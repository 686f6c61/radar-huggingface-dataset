# MohamedDhouib1/Molmo2-O-7B-MeanPosition

## Resumen

Molmo2-O-7B-MeanPosition es un checkpoint multimodal de tipo image-text-to-text derivado de allenai/Molmo2-O-7B, publicado por MohamedDhouib1 en el marco del trabajo *LoPP: Learning Rotary Positions for Visual Token Merging*. El modelo resuelve el problema de asignar una posicion rotacional coherente a los tokens visuales cuando varios parches de imagen se fusionan en uno solo: en lugar de predecir esa posicion, este checkpoint emplea la media aritmetica de las posiciones originales de los miembros del cluster (regla `mean`), actuando como linea base sin LoPP frente a la variante que aprende las posiciones.

Cuenta con 7.828.157.904 parametros en pesos completos (bf16 safetensors, repositorio de 15,7 GB), se distribuye bajo licencia Apache 2.0 y se carga mediante `transformers` con `trust_remote_code`. Su relevancia actual es metodologica: permite reproducir los resultados del articulo sobre reduccion de tokens visuales (ratios objetivo del 66 %, 75 % y 90 %) y comparar la asignacion estatica de posiciones por media frente al mecanismo aprendido LoPP. No es un modelo de proposito general nuevo, sino un punto de comparacion reproducible dentro de una linea de investigacion sobre eficiencia computacional en modelos vision-lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-lenguaje Molmo2 (family O-7B) con fusion de tokens visuales; transformer con rotary position embeddings y codigo personalizado (`trust_remote_code`) |
| Parametros totales | 7.828.157.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos bf16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de allenai/Molmo2-O-7B, un modelo vision-lenguaje de 7,8 mil millones de parametros que procesa pares imagen-texto y genera respuestas conversacionales. Sobre esa base se anaden adaptadores LoRA de rango 32 aplicados de forma separada; el autor advierte que fusionar dichos adaptadores en los pesos bf16 altera los logits, por lo que la inferencia debe hacerse con los adaptadores sin fusionar. La innovacion especifica de esta variante es la regla de posicionamiento: cuando varios tokens visuales se agrupan en un cluster (mediante k-center, DPC, k-means o aglomerativo en la entrada de la capa 1 del modelo de lenguaje, indexada desde cero), el token resultante recibe la media aritmetica de las posiciones rotacionales de los miembros del cluster, en lugar de la prediccion por cabeza y plano que propone LoPP.

El post-entrenamiento se realizo en dos etapas de 2.000 pasos cada una sobre 64 GPU H100, aplicando la fusion de tokens visuales en la segunda etapa. Los datos provienen de 118 conjuntos del mixto de supervised fine-tuning de Molmo2, algunos solo parcialmente disponibles. Se preservan los delimitadores visuales y los separadores de fila durante la reduccion. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada a imagen (image-text-to-text) en formato conversacional multi-turno.
- Descripcion de imagenes, respuesta a preguntas visuales y tareas de conteo (los scripts de evaluacion incluidos apuntan al grupo CountBench).
- Soporte de plantillas de chat mediante `processor.apply_chat_template`.
- Procesamiento de video mediante el codigo nativo de evaluacion (decodificacion con torchcodec y FFmpeg).
- Reduccion configurable de tokens visuales con ratios objetivo del 66 %, 75 % y 90 % y cuatro metodos de clustering (k-center, DPC, k-means, aglomerativo).
- Evaluacion reproducible de la estrategia de posicionamiento rotacional (regla de media frente a LoPP).
- No se documentan en la informacion disponible capacidades de tool calling, uso como agente, modo thinking, audio ni multilingueismo verificado.

## Casos de uso

- Investigacion sobre eficiencia en modelos vision-lenguaje: el checkpoint sirve como linea base para medir el impacto de reducir entre el 66 % y el 90 % de los tokens visuales frente al mecanismo LoPP, usando los scripts `eval/image/run_image.py` y `score_requests.py`.
- Reproduccion de resultados academicos: con `OMP_NUM_THREADS=1` y `MKL_NUM_THREADS=1`, el autor reporta que las ocho repeticiones de evaluacion con el codigo compartido coinciden exactamente con las puntuaciones publicadas, lo que permite replicar experimentos con fidelidad.
- Desarrollo de metodos de token merging: la implementacion de clustering sobre los parches visuales en la capa 1 del modelo de lenguaje puede reutilizarse para probar nuevas reglas de posicionamiento (medias ponderadas, prediccion aprendida, etc.).
- Analisis de tareas de conteo visual: los scripts de evaluacion apuntan a CountBench, por lo que el modelo es adecuado para estudiar como la compresion de tokens afecta a tareas de conteo en imagenes.
- Evaluacion comparativa de checkpoints derivados: sirve para aislar el efecto de la regla `mean` frente a LoPP en condiciones de entrenamiento identicas (dos etapas de 2.000 pasos, 64 H100).
- Docencia y formacion en IA multimodal: al estar bajo Apache 2.0 y ser un derivado de Molmo2, puede usarse en cursos o laboratorios que estudien tecnicas de compresion de tokens visuales, siguiendo las directrices de uso responsable de Ai2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint se evalua con el grupo CountBench y ratios de eliminacion de tokens visuales del 66 %, 75 % y 90 %, y que con un hilo de preprocesamiento las ocho repeticiones coinciden con las puntuaciones publicadas, pero no se incluyen los valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia dimensional, 7,83 mil millones de parametros en bf16 ocupan aproximadamente 15,7 GB de pesos, a lo que hay que sumar memoria para activaciones y tokens visuales.
- GPU recomendadas: no disponible; el entrenamiento se realizo en 64 H100, pero no se indican recomendaciones para inferencia.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: inferencia con `transformers` (probado con transformers 4.57.6, torch 2.9.1, torchvision 0.24.1, einops 0.8.2 y Pillow 11.3.0 sobre CUDA 12.8) mediante `AutoModelForImageTextToText` y `trust_remote_code`; evaluacion con codigo nativo mediante `scripts/hf_to_native.py` y `torchrun`. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor indica que el preprocesamiento de imagenes debe ejecutarse con `OMP_NUM_THREADS=1`, pues otros valores alteran ligeramente los tensores de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MohamedDhouib1/Molmo2-O-7B-MeanPosition | 7.828.157.904 | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) | Linea base sin LoPP; regla de posicion por media |
| allenai/Molmo2-O-7B | No disponible en la informacion proporcionada | No disponible | Apache 2.0 | Hugging Face | Modelo base original de Ai2 |
| Variantes LoPP del mismo autor | No disponible | No disponible | Apache 2.0 | No disponible en la informacion proporcionada | Mencionadas en el articulo; no se listan identificadores de repositorio |

No se dispone de datos suficientes en la informacion proporcionada para comparar de forma cuantitativa con otros modelos vision-lenguaje de tamano similar.

## Limitaciones y advertencias

- El propio autor senala que el checkpoint procede de una unica ejecucion de entrenamiento y hereda las limitaciones y sesgos del modelo base Molmo2-O-7B.
- Fusionar los adaptadores LoRA de rango 32 en los pesos bf16 modifica los logits; cualquier despliegue debe mantenerlos separados para conservar el comportamiento documentado.
- La evaluacion reproducible exige `OMP_NUM_THREADS=1`; con otros valores los tensores de imagen cambian ligeramente y los resultados pueden dejar de coincidir con los publicados.
- La regla de posicion por media aritmetica es una heuristica estatica y no aprendida; el autor la presenta explicitamente como linea base sin LoPP, por lo que no debe interpretarse como una mejora sobre el modelo base.
- Algunos de los 118 conjuntos de entrenamiento tienen restricciones academicas o no comerciales propias; aunque los pesos se publican bajo Apache 2.0, el usuario debe revisar los terminos de dichos datasets para su caso de uso.
- Ai2 recomienda uso para investigacion y educacion bajo sus Responsible Use Guidelines.
- Riesgo de alucinacion y sesgos: no se documentan tasas concretas en la informacion proporcionada; al tratarse de un modelo generativo multimodal, el riesgo de respuestas incorrectas sobre imagenes existe.
- Ausencia de datos sobre idiomas soportados, longitud de contexto y cuantizaciones disponibles, lo que limita la planificacion de despliegues en produccion.
- Repositorio con 0 descargas y 0 likes y creado en la misma fecha de consulta, sin senales de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/MohamedDhouib1/Molmo2-O-7B-MeanPosition
- Modelo base: https://huggingface.co/allenai/Molmo2-O-7B
- Model card original (licencia y uso): https://huggingface.co/allenai/Molmo2-O-7B#license-and-use
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Cita del trabajo (LoPP, en revision): incluida en la model card como entrada BibTeX de Mohamed Dhouib; no se proporciona URL publica.
