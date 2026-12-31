# claaat/Qwen3.5-0.8B-GGUF

## Resumen

claaat/Qwen3.5-0.8B-GGUF es una colección de cuantizaciones en formato GGUF del modelo Qwen/Qwen3.5-0.8B, un modelo de generación de texto de 0,8B parámetros (772.845.888 según los metadatos del Hub) publicado por el usuario claaat bajo licencia Apache-2.0. El repositorio no contiene pesos originales, sino ficheros convertidos y cuantizados para su uso en llama.cpp, Ollama y LM Studio, con el objetivo de permitir la ejecución local del modelo en hardware modesto.

La propuesta diferencial del autor es el uso de una importance matrix (imatrix) ajustada manualmente: según la model card, los ficheros Q3_K_M, Q4_K_M y Q5_K_M de este repositorio presentan una divergencia KL respecto al modelo original inferior a la de las mezclas estándar de llama.cpp (0,0403 frente a 0,2141 en Q3_K_M) y a la del repositorio de unsloth/Qwen3.5-0.8B-GGUF. El modelo base es un Qwen3.5 de 0,8B orientado a conversación, pero la información disponible no detalla su arquitectura, contexto ni idiomas.

La relevancia de esta ficha radica en que permite evaluar rápidamente la calidad relativa de cada cuantización antes de desplegarla en local, aunque conviene tener presente que el autor es un tercero y que el repositorio no es una publicación oficial de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformador propia del modelo base Qwen/Qwen3.5-0.8B; no detallada en la información disponible |
| Parámetros totales | 772.845.888 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q3_K_M (0,48 GB), Q4_K_M (0,55 GB), Q5_K_M (0,60 GB), Q8_0 (0,83 GB), con importance matrix |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: cuantiza el modelo de 0,8B Qwen3.5 publicado por el equipo de Qwen. La model card no aporta detalles sobre la arquitectura interna del modelo base (número de capas, tipo de atención, posición de pesos), ni sobre los datos de entrenamiento, tokens vistos, composición del dataset o métodos de alineación (RLHF/DPO). Toda esa información procede del modelo original y no está disponible en la información consultada.

La innovación técnica verificable de este repositorio es el procedimiento de cuantización: se utilizó llama.cpp build b13865 junto con una importance matrix (imatrix). El autor explica que, para cada tamaño, midió la sensibilidad ("el daño") de cada matriz y asignó más bits a los tensores más sensibles, en lugar de emplear la mezcla estándar de llama.cpp. El conjunto de evaluación consta de 20.440 tokens de texto que incluyen Wikipedia, preguntas en varios idiomas, instrucciones y tareas de Python, y que no se usaron para crear los ficheros. La métrica reportada es la divergencia KL respecto al original y el porcentaje de coincidencia en el siguiente token predicho.

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation, tag "conversational").
- Cuantizaciones optimizadas para inferencia en CPU y GPU de baja capacidad mediante llama.cpp.
- Compatibilidad con Ollama, LM Studio y llama.cpp en modo CLI.
- Solo texto: no hay cuantizaciones para imagen ni audio.
- Soporte de tool calling, agentes, razonamiento multi-paso o modos de pensamiento: no disponible en la información proporcionada.
- Capacidades multilingües: el autor menciona que el conjunto de evaluación contiene preguntas en varios idiomas, pero no se listan los idiomas soportados por el modelo base.

## Casos de uso

- Asistente conversacional local en portátiles: la cuantización Q4_K_M (0,55 GB) permite cargar el modelo en memoria en cualquier equipo moderno y mantener conversaciones de texto sin conexión a la nube.
- Prototipado rápido en entornos de desarrollo: con `ollama run hf.co/claaat/Qwen3.5-0.8B-GGUF:Q4_K_M` se obtiene un endpoint textual local para validar prompts y flujos de interfaz antes de escalar a modelos mayores.
- Despliegue en routers o dispositivos con recursos limitados: la versión Q3_K_M (0,48 GB) mantiene una divergencia KL de 0,0403 respecto al original, muy superior en fidelidad a la Q3_K_M estándar (0,2141), lo que la hace utilizable en entornos con menos de 1 GB de RAM disponible.
- Generación asistida en aplicaciones de escritorio integradas con LM Studio: la búsqueda de `claaat/Qwen3.5-0.8B-GGUF` dentro de LM Studio permite incrustar generación de texto en herramientas de ofimática o editores sin dependencias de red.
- Evaluación comparativa de cuantizaciones en un pipeline de MLOps: las métricas de la model card (distancia KL y coincidencia de siguiente token) sirven como tabla de referencia orientativa para elegir el fichero que mejor equilibra tamaño y fidelidad antes de publicar un modelo en producción.
- Filtrado o clasificación de texto en lote en entornos sin GPU: los tamaños de 0,48-0,83 GB permiten ejecutar inferencia en CPU sobre grandes volúmenes de documentos, siempre que la tarea requiera respuestas de texto cortas y la calidad de la cuantización sea aceptable.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El autor sí reporta métricas de fidelidad de la cuantización respecto al modelo original:

| Fichero | Tamaño | Distancia al original (KL, menor es mejor) | Mismo siguiente token |
|---|---|---|---|
| Qwen3.5-0.8B-Q3_K_M.gguf | 0,48 GB | 0,0403 | 88,6% |
| Qwen3.5-0.8B-Q4_K_M.gguf | 0,55 GB | 0,0190 | 92,2% |
| Qwen3.5-0.8B-Q5_K_M.gguf | 0,60 GB | 0,0117 | 93,7% |
| Qwen3.5-0.8B-Q8_0.gguf | 0,83 GB | 0,0017 | 97,7% |

Comparación con la mezcla estándar de llama.cpp (misma imatrix):

| Tamaño | Fichero del autor | Mezcla estándar |
|---|---|---|
| Q3_K_M | 0,0403 | 0,2141 |
| Q4_K_M | 0,0190 | 0,0489 |
| Q5_K_M | 0,0117 | 0,0182 |

Comparación con los ficheros de unsloth/Qwen3.5-0.8B-GGUF:

| Fichero | Tamaño | Distancia al original | Mismo siguiente token |
|---|---|---|---|
| Qwen3.5-0.8B-Q3_K_M.gguf | 0,47 GB | 0,1815 | 78,4% |
| Qwen3.5-0.8B-Q4_K_M.gguf | 0,53 GB | 0,0482 | 88,5% |
| Qwen3.5-0.8B-UD-Q4_K_XL.gguf | 0,56 GB | 0,0311 | 90,6% |
| Qwen3.5-0.8B-Q5_K_M.gguf | 0,59 GB | 0,0169 | 92,7% |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 0,48 GB (Q3_K_M), 0,55 GB (Q4_K_M), 0,60 GB (Q5_K_M) y 0,83 GB (Q8_0) en pesos; hay que añadir el espacio del contexto KV, no cuantificado en la información disponible.
- Cabe en cualquier GPU de consumo actual y en CPUs con al menos 1 GB de RAM libre; también en equipos tipo Raspberry Pi con versión de llama.cpp posterior al 12 de noviembre de 2026.
- GPU recomendadas: no se especifican por parte del autor; el tamaño del modelo lo hace apto para RTX 4090, RTX 3060, GPUs integradas y Apple Silicon.
- Opciones de despliegue: llama.cpp (build posterior al 12 de noviembre de 2026), Ollama y LM Studio.
- Latencia y throughput: no medidos por el autor ("We did not measure speed").

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claaat/Qwen3.5-0.8B-GGUF | 0,8B (772.845.888) | no disponible | KL 0,0190 en Q4_K_M (referencia del autor) | Apache-2.0 | Hugging Face, llama.cpp, Ollama, LM Studio |
| unsloth/Qwen3.5-0.8B-GGUF | 0,8B | no disponible | KL 0,0482 en Q4_K_M; 0,0311 en UD-Q4_K_XL | Apache-2.0 (heredada del base) | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Modelo original de referencia | Apache-2.0 | Hugging Face, safetensors |

El modelo base Qwen/Qwen3.5-0.8B es la referencia frente a la que se miden las cuantizaciones; no se dispone de benchmarks de terceros para comparar con otras familias (Llama, Gemma, Phi) en la información proporcionada.

## Limitaciones y advertencias

- La distancia KL mide fidelidad frente al original, no la calidad de las respuestas; un valor bajo no garantiza buen rendimiento en tareas concretas.
- El autor no ha medido velocidad ni probado textos largos, por lo que el comportamiento en contextos extensos es desconocido.
- Solo texto: no hay cuantizaciones para visión ni audio en este repositorio.
- El conjunto de pruebas puede haber sido visto durante el entrenamiento del modelo, según reconoce el propio autor ("The model can have learned from our public test texts").
- Requiere una versión de llama.cpp posterior al 12 de noviembre de 2026; versiones anteriores no pueden leer las matrices unidas de este modelo.
- Este repositorio no es una publicación oficial de los autores del modelo original; se trata de una cuantización de terceros.
- Riesgo de sesgos y alucinaciones del modelo base: no evaluado ni documentado en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia y notas de Qwen/Qwen3.5-0.8B (referencia directa del autor).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/claaat/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuantizaciones alternativas: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
