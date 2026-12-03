# lugman/Llama-3.2-1B-MuSiQue-Self-Rewrite-2K-SFT

## Resumen

Llama-3.2-1B-MuSiQue-Self-Rewrite-2K-SFT es un ajuste fino (SFT) del modelo Llama 3.2 1B Instruct de Meta, desarrollado por el usuario lugman y publicado en Hugging Face. Se trata de un modelo de generacion de texto de pequeno tamano (1.235.814.400 parametros, aproximadamente 1,2 mil millones) entrenado con la libreria Unsloth y TRL de Hugging Face, segun indica el autor en la model card.

El nombre del modelo sugiere un entrenamiento orientado a la reescritura automatica de consultas (self-rewrite) sobre un conjunto de datos de 2.000 ejemplos, posiblemente vinculado al dataset MuSiQue (multi-hop question answering). Sin embargo, la model card no proporciona detalles sobre el dataset de entrenamiento, la composicion de los datos ni la metodologia exacta, por lo que estas inferencias no pueden confirmarse con la informacion disponible.

El modelo es relevante por su tamano reducido, que permite su despliegue en hardware de consumo, y por su licencia Apache 2.0, que facilita el uso comercial. No obstante, al tratarse de un finetune de un modelo base ya existente y con escasa documentacion, su utilidad practica queda limitada a experimentos concretos de reescritura de consultas o generacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 1B soporta 128K tokens, pero la model card no lo confirma para este finetune) |
| Tipos de cuantizacion | no disponible (formato safetensors en FP16/BF16 presumiblemente; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Llama 3.2 1B, un transformer decoder-only con atencion causal, normalizacion RMSNorm y activacion SwiGLU, tal como corresponde a la familia Llama 3.2 de Meta. El modelo base es la version Instruct (unsloth/Llama-3.2-1B-Instruct), que ya incorpora un proceso de alineacion mediante instrucciones y preferencias por parte de Meta.

El ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, segun la model card. El autor indica que el entrenamiento fue "2x faster" gracias a Unsloth, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO adicional ni hiperparametros como la tasa de aprendizaje o el numero de epocas. El nombre del modelo sugiere un dataset de 2.000 ejemplos orientado a "self-rewrite" (reescritura de consultas), posiblemente derivado de MuSiQue, pero esta informacion no se detalla en la documentacion disponible.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Llama 3.2 1B Instruct.
- Razonamiento basico y respuesta a instrucciones conversacionales, gracias al ajuste Instruct del modelo base.
- Posible especializacion en reescritura de consultas (self-rewrite), segun sugiere el nombre del modelo, aunque no se documenta explicitamente.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card; el modelo base Llama 3.2 1B Instruct tiene capacidades limitadas en este aspecto).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Reescritura de consultas en sistemas de recuperacion de informacion (RAG): el modelo podria utilizarse para reformular preguntas de usuario en consultas mas efectivas para motores de busqueda o bases vectoriales, aprovechando su posible especializacion en self-rewrite. Su tamano reducido permite ejecutarlo en CPU o GPU de consumo con baja latencia.
- Generacion de texto en ingles para prototipos: al ser un modelo de 1,2B parametros, es adecuado para experimentacion rapida y despliegue en entornos con recursos limitados, como notebooks o dispositivos edge.
- Clasificacion y etiquetado de texto: el modelo puede adaptarse mediante prompting para tareas de clasificacion simple en ingles, aunque su tamano limita la precision en tareas complejas.
- Generacion de respuestas conversacionales en ingles: util para chatbots sencillos o asistentes de bajo coste donde no se requiera alta calidad ni contexto largo.
- Filtrado y preprocesamiento de datos: puede emplearse para generar variantes de consultas o reformular textos en pipelines de aumento de datos.
- Educacion y experimentacion: sirve como modelo de referencia para estudiar el efecto del finetuning con Unsloth y TRL en modelos pequenos, o para comparar con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en FP16 (1,2B parametros x 2 bytes), alrededor de 1,3 GB en cuantizacion de 8 bits y unos 0,7 GB en 4 bits (estimaciones teoricas; no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16, como RTX 3050, RTX 4060, GTX 1660 Super o superiores. Para cuantizaciones de 4 bits, puede ejecutarse en GPUs con 2 GB o incluso en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo (RTX 30xx/40xx, AMD RX 6000/7000) e incluso en iGPUs con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (TGI), llama.cpp (previa conversion a GGUF), Ollama (previa conversion), vLLM (soporte para Llama 3.2 1B).
- Latencia y throughput estimados: no disponible (no se proporcionan datos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-Self-Rewrite-2K-SFT | 1,2B | no disponible | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct (Meta) | 1,2B | 128K | Llama 3.2 Community License | Hugging Face, Meta |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | Apache 2.0 | Hugging Face |

La comparativa se basa en caracteristicas publicas de los modelos; no se dispone de datos de rendimiento comparativo para este finetune concreto.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Llama 3.2, el modelo puede heredar sesgos presentes en los datos de entrenamiento de Meta, no documentados en esta ficha.
- Riesgo de alucinacion: elevado en un modelo de 1,2B parametros, especialmente en tareas de razonamiento complejo o generacion de hechos.
- Limitaciones de contexto o idioma: el modelo esta entrenado unicamente en ingles segun la model card; no se garantiza un buen rendimiento en castellano u otros idiomas. La longitud de contexto efectiva no esta documentada.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, modificacion y redistribucion, siempre que se mantenga el aviso de licencia. No obstante, al derivar de Llama 3.2, deben respetarse tambien los terminos de la licencia comunitaria de Llama 3.2 de Meta.
- Caveats para produccion: la documentacion es minima (no se detallan datos de entrenamiento, hiperparametros ni evaluaciones), lo que dificulta validar su calidad y reproducibilidad. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad. No se recomienda su uso en produccion sin una evaluacion exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-Self-Rewrite-2K-SFT
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Llama 3.2 (Meta): https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
