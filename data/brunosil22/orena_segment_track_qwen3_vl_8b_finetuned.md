# Brunosil22/Orena_SEGMENT_Track_Qwen3_VL_8B_finetuned

## Resumen

Orena_SEGMENT_Track_Qwen3_VL_8B_finetuned es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-VL-8B-Instruct, publicado por el usuario Brunosil22 dentro del contexto del reto ICVS-2Ai ORena FOCUS, en la pista SEGMENT. El adaptador está especializado en respuesta visual a preguntas (VQA) sobre vídeo quirúrgico corto: recibe un clip y una pregunta con posible marca temporal y devuelve una respuesta textual. El checkpoint final corresponde al paso 1800 de entrenamiento, identificado internamente como `qwen_seg_vitaug`.

El modelo resuelve un problema acotado: interpretar fotogramas de cirugía y responder preguntas de segmentación/identificación de estructuras con resolución temporal. Para ello el pipeline de inferencia decodifica el vídeo a 2 fps, selecciona 32 fotogramas uniformes a 768 px, genera una respuesta gruesa y, si la pregunta contiene una marca temporal parseable, repite la consulta sobre una ventana local W3 con el mismo modelo.

Es relevante para desarrolladores e investigadores que trabajen en VQA médico-quirúrgico porque publica no solo los pesos del adaptador, sino también el script de fusión con el modelo base, el prompt exacto de entrenamiento e inferencia y las dependencias probadas, lo que permite reproducir el runtime presentado. El repositorio ocupa 0,2 GB, coherente con un adaptador LoRA más utilidades, no con un modelo completo de 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal base Qwen3-VL-8B-Instruct con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base fusionado; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del runtime del modelo base fusionado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + script de fusion a modelo completo |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-VL-8B-Instruct, un modelo vision-language de tipo transformer que procesa imagen y texto. El repositorio no describe la arquitectura interna del modelo base ni el número de tokens de entrenamiento del adaptador. La innovación metodológica documentada está en el pipeline de muestreo de fotogramas: decodificación a 2 fps, selección uniforme de 32 fotogramas a 768 px y una segunda pasada de refinamiento local sobre una ventana W3 para preguntas con marca temporal parseable.

El entrenamiento se realizó con el prompt de sistema exacto incluido en `resources/system_prompt.txt`, que se usa tanto en entrenamiento como en inferencia. La model card indica explícitamente que no se usaron anotaciones adicionales. El repositorio de entrenamiento público (`Brunosil22/orena-focus-training`) publica manifiestos compactos de selección de fotogramas con solo IDs de pregunta e índices/timestamps, de modo que los usuarios pueden reconstruir las elecciones de fotogramas con su dataset local autorizado sin ejecutar el clasificador DINO original. Existe también una configuración alternativa uniforme (`segment_uniform.env`) que entrena un adaptador nuevo y no reproduce los pesos del paso 1800.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre vídeo quirúrgico corto, con entrada de imagen/texto y salida de texto.
- Manejo de preguntas con marcas temporales: el router opcional `question_router.py` permite muestreo consciente del tiempo, aunque no se activó en la entrega seleccionada.
- Refinamiento en dos etapas: respuesta gruesa seguida de reconsulta local sobre ventana W3.
- Procesamiento de clips a 2 fps con selección de 32 fotogramas a 768 px.
- Fusión del adaptador con el modelo base mediante `prepare_merged_model.py`.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking.

## Casos de uso

- Anotación asistida de vídeo quirúrgico: el modelo responde preguntas sobre estructuras visibles en fotogramas concretos, lo que permite preetiquetar clips y reducir el trabajo manual de revisión.
- Evaluación de modelos de VQA médico: al publicar el runtime exacto y el prompt, sirve como baseline reproducible en retos de segmentación quirúrgica.
- Búsqueda temporal en grabaciones: con el router de timestamps se pueden localizar momentos en los que aparece una estructura o fase concreta dentro de un clip.
- Formación y revisión de residentes: responder consultas puntuales sobre un vídeo de referencia con ventana temporal acotada.
- Control de calidad de datasets quirúrgicos: detectar fotogramas mal etiquetados comparando la respuesta del modelo con la anotación existente.
- Investigación en adaptadores multimodales: el repositorio sirve de plantilla para montar LoRA sobre Qwen3-VL con pipelines de muestreo de vídeo personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base es de 8B, por lo que la fusión y la inferencia requieren memoria acorde a ese tamaño y a la precisión elegida.
- GPU recomendadas: no disponible.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio proporciona `inference.py` y `requirements.txt`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota: la fusión del adaptador requiere RAM de CPU suficiente para el modelo de 8B, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orena_SEGMENT_Track_Qwen3_VL_8B_finetuned | 8B (base) + LoRA | no disponible | VQA vídeo quirúrgico | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | VLM generalista | no disponible en esta ficha | Hugging Face |
| Alternativas de VQA médico-quirúrgico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización estrecha: entrenado para VQA de vídeo quirúrgico corto; su rendimiento fuera de ese dominio no está documentado.
- Sin datos de benchmarks ni de evaluación publicados en la información disponible, por lo que no se puede verificar su calidad frente a alternativas.
- El router de timestamps no se activó en la entrega final; el comportamiento presentado es el muestreo uniforme de 32 fotogramas.
- El adaptador no incluye el modelo base: hay que descargar Qwen/Qwen3-VL-8B-Instruct y fusionarlo, lo que añade requisitos de RAM y pasos adicionales.
- Riesgo de alucinación inherente a los modelos generativos; en contexto médico-quirúrgico cualquier salida debe ser validada por personal cualificado.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; el prompt de sistema está en inglés.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen3-VL-8B-Instruct.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Brunosil22/Orena_SEGMENT_Track_Qwen3_VL_8B_finetuned
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de entrenamiento: https://github.com/Brunosil22/orena-focus-training
- Manifiestos de selección: https://github.com/Brunosil22/orena-focus-training/tree/main/selector_cache
- Configuración de caché de selección: https://github.com/Brunosil22/orena-focus-training/blob/main/configs/segment_selector_cache.env
- Configuración uniforme alternativa: https://github.com/Brunosil22/orena-focus-training/blob/main/configs/segment_uniform.env
