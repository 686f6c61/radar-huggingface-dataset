# hwaking/qwen2.5-7b-rag-dpo-lora

## Resumen

El modelo `hwaking/qwen2.5-7b-rag-dpo-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen2.5-7B-Instruct mediante Llama Factory. Su propósito declarado es ajustar el comportamiento del modelo base hacia respuestas fundamentadas en contexto recuperado (RAG, Retrieval-Augmented Generation) usando optimización por preferencias directas (DPO) sobre un dataset denominado `gtht_rag_dpo_v1`. El autor lo publica como un adaptador independiente (0,2 GB de pesos) que debe combinarse con el modelo base de 7 mil millones de parámetros para su uso.

La relevancia de este tipo de adaptadores radica en que permiten especializar un modelo generalista de 7B en una tarea concreta (generación aumentada por recuperación) con un coste de entrenamiento muy bajo y sin redistribuir los pesos completos. Al estar construido sobre Qwen2.5-7B-Instruct, hereda su ventana de contexto de 32 768 tokens, su soporte multilingüe y sus capacidades de razonamiento, código y tool calling, aunque el ajuste DPO puede alterar ligeramente el estilo de respuesta.

La información pública disponible es muy escasa: la model card es la generada automáticamente por el Trainer y no incluye descripción, datos de evaluación ni resultados de benchmarks. El modelo cuenta con 19 descargas y ningún "like" en el momento de redactar esta ficha, lo que sugiere un uso experimental o interno más que una adopción amplia en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa 0,2 GB en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible en el adaptador; el modelo base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) al fusionarse o cargarse por separado |
| Idiomas soportados | No disponibles en la model card; el modelo base Qwen2.5-7B-Instruct soporta principalmente inglés y chino, con cobertura limitada de otros idiomas |
| Licencia | other (no se especifican los términos concretos; el modelo base Qwen2.5-7B-Instruct usa licencia Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parámetros con atención causal estándar y ventana de contexto de 32 768 tokens. El adaptador en sí es un LoRA de bajo rango gestionado con PEFT 0.18.1, entrenado con Llama Factory. No se especifican el rango, el alpha ni los módulos objetivo del LoRA en la información disponible.

El entrenamiento utilizó DPO (Direct Preference Optimization) sobre el dataset `gtht_rag_dpo_v1` durante 1 época, con learning rate 3e-6, batch total de 8 (batch 1 × acumulación de gradientes 8), optimizador AdamW fused con betas (0,9; 0,999), scheduler coseno con warmup del 10 % y semilla 42. El framework empleado fue Transformers 4.57.1, PyTorch 2.14.1+cu130, Datasets 4.0.0 y Tokenizers 0.22.2. No se documenta la composición del dataset, el número de pares de preferencia ni si hubo fases previas de SFT.

## Capacidades

- Generación de texto conversacional y de formato largo, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta fundamentada en contexto recuperado (RAG), objetivo principal del ajuste DPO.
- Capacidades de código y matemáticas del modelo base, potencialmente conservadas tras el ajuste.
- Soporte de tool calling / function calling heredado de Qwen2.5-7B-Instruct.
- Ventana de contexto de 32 768 tokens, adecuada para inyectar varios documentos recuperados.
- Capacidades multilingües del modelo base (inglés, chino y otros idiomas en menor medida).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en el adaptador.

## Casos de uso

- Asistentes de documentación interna: cargar el adaptador sobre Qwen2.5-7B-Instruct y servir respuestas basadas en fragmentos recuperados de un corpus corporativo, aprovechando el ajuste DPO para reducir respuestas no fundamentadas.
- Sistemas de preguntas y respuestas sobre base de conocimiento: integrar el modelo en un pipeline RAG con recuperación vectorial y usar la ventana de 32 768 tokens para incluir varios pasajes de contexto.
- Atención al cliente con base de conocimiento: desplegar el adaptador en un servicio de chat multi-turno donde las respuestas deban citar políticas o manuales recuperados.
- Generación de resúmenes con soporte documental: resumir informes largos condicionando la salida a los pasajes recuperados, útil en entornos legales o financieros.
- Evaluación de pipelines RAG: usar el adaptador como modelo de referencia para comparar la calidad de respuestas fundamentadas frente al modelo base sin ajustar.
- Prototipado rápido en investigación: al ser un adaptador de 0,2 GB, permite experimentar con distintas configuraciones de DPO sin reentrenar el modelo completo.
- Búsqueda semántica asistida: combinar el modelo con un recuperador para responder consultas técnicas donde se requiera citar fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara el nombre `gtht-rag-grounded-dpo-lora` pero la lista de resultados está vacía.

## Requisitos de hardware

- VRAM para inferencia en FP16/BF16: aproximadamente 15-16 GB para el modelo base de 7B más el adaptador; requiere GPU con al menos 16 GB.
- VRAM en cuantización de 8 bits: en torno a 8-9 GB; en 4 bits, alrededor de 5-6 GB.
- GPU recomendadas para FP16: A100 40 GB, H100, L40S o RTX 4090 (24 GB).
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantización de 4 bits, en RTX 4070 Ti o GPUs con 8 GB o más.
- Opciones de despliegue: vLLM y TGI (fusionando el adaptador con el modelo base), llama.cpp/Ollama (requiere convertir el modelo fusionado a GGUF), Transformers con PEFT para cargar el adaptador directamente.
- Latencia y throughput: no disponibles; dependen del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hwaking/qwen2.5-7b-rag-dpo-lora | 7B (base) + adaptador LoRA | 32 768 | other | Hugging Face, 19 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32 768 | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Mistral-7B-Instruct-v0.3 | 7B | 32 768 | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Llama-3.1-8B-Instruct | 8B | 128 000 | Llama 3.1 Community License | Hugging Face, ampliamente adoptado |

No se dispone de datos de rendimiento del adaptador que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al heredar el comportamiento del modelo base, puede reproducir sesgos presentes en Qwen2.5-7B-Instruct.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente si el contexto recuperado es insuficiente o irrelevante; el ajuste DPO busca mitigarlo pero no lo elimina.
- La licencia "other" no especifica términos de uso comercial; es necesario contactar con el autor o revisar la licencia del modelo base antes de un despliegue en producción.
- El adaptador no incluye los pesos del modelo base; requiere descargar Qwen2.5-7B-Instruct por separado y respetar su licencia.
- No se documentan los idiomas soportados ni la composición del dataset de entrenamiento, lo que dificulta evaluar su cobertura multilingüe.
- El entrenamiento fue de una sola época con un dataset no descrito; el riesgo de sobreajuste o de degradación de capacidades generales no puede descartarse sin evaluación.
- El número de descargas (19) y la ausencia de "likes" sugieren poca validación por parte de la comunidad; conviene evaluar el modelo en el caso de uso concreto antes de adoptarlo.
- No hay resultados de benchmarks publicados, por lo que no es posible verificar empíricamente la mejora frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hwaking/qwen2.5-7b-rag-dpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Llama Factory: https://github.com/hiyouga/LLaMA-Factory
- PEFT: https://github.com/huggingface/peft
