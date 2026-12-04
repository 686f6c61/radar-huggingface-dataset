# hiro0904/qwen3.5-0.8b-multihop-rag-question-decomposer

## Resumen

El modelo `qwen3.5-0.8b-multihop-rag-question-decomposer` es un ajuste fino por supervisión (SFT) con LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario hiro0904. Su función es muy específica: descompone una pregunta compleja de tipo multi-hop (composicional) en la primera subpregunta necesaria para iniciar la cadena de recuperación de información. Forma parte de un pipeline RAG de cuatro modelos orientado a la resolución de preguntas sobre Wikipedia en japonés, desarrollado como proyecto final del curso "LLM講座2 2026".

El modelo no está pensado para uso generalista, sino como un componente especializado dentro de un sistema de recuperación aumentada. Recibe la pregunta original como entrada y devuelve una subpregunta en formato JSON estructurado, que alimenta la siguiente etapa de recuperación. El adaptador LoRA se ha fusionado en los pesos, por lo que se distribuye como modelo completo y no requiere cargar un adaptador separado.

Con 852.985.920 parámetros reales (según safetensors) y una arquitectura idéntica a Qwen3.5-0.8B, el modelo hereda las capacidades multimodales del modelo base (clase `Qwen3_5ForConditionalGeneration`, pipeline image-text-to-text), aunque en este pipeline se emplea únicamente para inferencia de texto. Su relevancia radica en demostrar cómo modelos muy pequeños y especializados pueden resolver tareas concretas de descomposición de preguntas dentro de arquitecturas RAG complejas, con un coste computacional mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), clase `Qwen3_5ForConditionalGeneration`, pipeline image-text-to-text |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el ejemplo de vLLM usa `max_model_len=8192`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo de vLLM usa `dtype="float16"`) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros con capacidad multimodal (image-text-to-text) en su configuración original. El ajuste se realizó mediante LoRA SFT sobre datos de subpreguntas construidos a partir de JEMHopQA mediante reglas deterministas. Posteriormente, el adaptador LoRA se fusionó en los pesos del modelo base, de modo que la arquitectura final es idéntica a la del modelo original y solo cambian los valores de los parámetros.

Los datos de entrenamiento derivan de JEMHopQA (CC BY-SA 4.0), cuyas preguntas fueron descompuestas en subpreguntas y combinadas con fragmentos recuperados y reformateadas mediante reglas deterministas. También se empleó el conjunto de fragmentos de Wikipedia distribuido para la competición (derivado de Wikipedia en japonés, CC BY-SA 4.0) como entradas del modelo y para la selección basada en reglas de las filas de entrenamiento. No se especifica el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de la primera subpregunta de una pregunta multi-hop (composicional) a partir de la pregunta original.
- Salida en JSON estructurado, con un esquema definido en el archivo `prompt.py` (`make_prompt` / `output_schema`).
- Especialización en japonés, orientada a preguntas sobre Wikipedia en japonés.
- Integración en pipelines RAG de múltiples etapas (descomposición, recuperación, respuesta puente, segunda subpregunta y respuesta final).
- Inferencia de texto aunque el modelo base sea multimodal (la clase guardada es `Qwen3_5ForConditionalGeneration`).
- No se documentan capacidades de tool calling, agentes autónomos, matemáticas avanzadas ni razonamiento general.

## Casos de uso

- Descomposición de preguntas en pipelines RAG multi-hop: el modelo recibe una pregunta compleja y genera la primera subpregunta en JSON, que se usa para recuperar el primer fragmento de evidencia. Es adecuado porque su entrenamiento está específicamente orientado a esta tarea.
- Sistemas de pregunta-respuesta sobre Wikipedia en japonés: se integra como primer eslabón de un pipeline de cuatro modelos para resolver preguntas que requieren encadenar varias recuperaciones.
- Prototipado educativo de arquitecturas RAG: sirve como ejemplo reproducible de descomposición de preguntas con un modelo de 0,8B y bajo coste, útil en cursos y talleres.
- Evaluación de pipelines de recuperación: al aislar la etapa de descomposición, permite medir el impacto de la calidad de las subpreguntas en la recuperación posterior.
- Investigación en descomposición de preguntas composicionales: útil para comparar estrategias deterministas frente a generativas en la construcción de subpreguntas.
- Despliegue de bajo coste en entornos con recursos limitados: al ser un modelo de menos de 1 GB de parámetros, puede ejecutarse en GPUs de consumo o incluso en CPU para pruebas, dentro de un sistema mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 852 millones de parámetros, en float16 requiere aproximadamente 1,7 GB de pesos; en float32, unos 3,4 GB. El tamaño del repositorio es de 1,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para float16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en GPUs integradas para pruebas.
- Opciones de despliegue: vLLM (el ejemplo de la model card usa `LLM(..., dtype="float16", max_model_len=8192)`), transformers con `AutoModelForImageTextToText` y `AutoTokenizer`. No se documentan opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hiro0904/qwen3.5-0.8b-multihop-rag-question-decomposer | 852.985.920 | No disponible (ejemplo con 8192) | Apache-2.0 | Hugging Face | Especializado en descomposición de preguntas multi-hop en japonés |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | No disponible | Apache-2.0 | Hugging Face | Modelo generalista multimodal; el ajuste solo modifica parámetros |
| Otros modelos de descomposición de preguntas | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativas publicadas en la información |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: está diseñado exclusivamente para esta pipeline y para generar subpreguntas cortas o JSON compacto; no es apto para uso generalista.
- Idiomas: solo se documenta japonés; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinación: al ser un modelo pequeño y especializado, puede generar subpreguntas incorrectas o JSON mal formado si la entrada se sale de la distribución de entrenamiento.
- Datos de entrenamiento derivados de JEMHopQA y Wikipedia en japonés (CC BY-SA 4.0): los usuarios deben cumplir las condiciones de atribución y compartir igual de dichos conjuntos, además de la licencia Apache-2.0 del modelo base.
- Licencia: Apache-2.0 para el modelo, pero con obligaciones adicionales derivadas de las licencias CC BY-SA 4.0 de los datos.
- Contexto máximo: no documentado explícitamente; el ejemplo de vLLM sugiere 8192 tokens, pero no se confirma como límite oficial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- Uso comercial: permitido por Apache-2.0, pero sujeto a las restricciones de los datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hiro0904/qwen3.5-0.8b-multihop-rag-question-decomposer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JEMHopQA (GitHub): https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
