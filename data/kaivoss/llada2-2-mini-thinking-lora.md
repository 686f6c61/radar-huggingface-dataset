# kaivoss/LLaDA2.2-mini-Thinking-LoRA

## Resumen

LLaDA2.2-mini-Thinking-LoRA es un adaptador LoRA de rango 32 (45 MB) desarrollado por el usuario kaivoss sobre el modelo base inclusionAI/LLaDA2.2-mini, un modelo de lenguaje de difusión (diffusion-language-model). El adaptador introduce un modo de razonamiento breve: el modelo genera un bloque de razonamiento delimitado por etiquetas think antes de emitir su respuesta final o invocar una herramienta. El resultado es un modelo capaz de intercalar razonamiento y tool calling sobre una arquitectura de difusión, algo poco habitual frente al dominio de los transformers autorregresivos.

El adaptador se ha entrenado con tres conjuntos de datos orientados a razonamiento y agentes: TeichAI/DeepSeek-v4-Pro-Agent, Jackrong/DeepSeek-V4-Distill-8000x y ProCreations/grug-35b-v2-train-v21. El repositorio incluye la plantilla de chat necesaria, que termina el prompt con una etiqueta think de apertura de la que depende el adaptador para activar el modo de razonamiento.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador de bajo coste (45 MB) que añade capacidad de razonamiento a un modelo de difusión; por otro, ilustra el estado incipiente de este ecosistema, con escasa información publicada sobre benchmarks, idiomas y licencia efectiva. La licencia del adaptador se declara como "other" con nombre "see-card", y los pesos se distribuyen en formato safetensors mediante la librería PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo de difusión LLaDA2.2-mini |
| Parametros totales | no disponible (adaptador de 45 MB, rango 32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (see-card) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 que se aplica sobre inclusionAI/LLaDA2.2-mini, un modelo de lenguaje de difusión. A diferencia de los transformers autorregresivos, los modelos de difusión generan texto mediante un proceso iterativo de refinamiento por bloques, controlado en el ejemplo de la model card por los parámetros gen_length (1536), block_length (32), steps (32) y threshold (0.9), junto con eos_early_stop. El adaptador se fusiona con el modelo base mediante merge_and_unload() antes de la inferencia.

El entrenamiento se realizó sobre tres datasets: TeichAI/DeepSeek-v4-Pro-Agent, Jackrong/DeepSeek-V4-Distill-8000x y ProCreations/grug-35b-v2-train-v21, todos orientados a razonamiento, agentes y destilación de trazas de modelos mayores. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la incorporación de un modo de razonamiento breve sobre una arquitectura de difusión, dependiente de una plantilla de chat concreta que cierra el prompt con una etiqueta think abierta.

## Capacidades

- Generación de texto con razonamiento breve previo a la respuesta, delimitado por etiquetas think.
- Tool calling / function calling: el razonamiento puede preceder a la invocación de herramientas.
- Razonamiento multi-paso orientado a agentes, derivado de los datasets de entrenamiento.
- Razonamiento matemático básico (el ejemplo de la model card evalúa si 221 es primo).
- Generación por difusión con refinamiento iterativo por bloques, controlable mediante parámetros de generación.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistentes con tool calling: el adaptador permite que el modelo razone brevemente antes de invocar una función, lo que puede mejorar la selección de herramientas en pipelines de agentes.
- Razonamiento matemático y lógico en aplicaciones educativas: el bloque de razonamiento previo hace visible el proceso de resolución, útil para tutoría automatizada.
- Prototipado de agentes multi-paso: los datasets de entrenamiento orientados a agentes permiten construir flujos donde el modelo planifica antes de actuar.
- Investigación en modelos de difusión para lenguaje: sirve como caso de estudio para evaluar cómo se comporta el razonamiento explícito en arquitecturas no autorregresivas.
- Generación de texto con control de calidad iterativo: los parámetros de difusión (steps, threshold) permiten ajustar el compromiso entre calidad y coste computacional.
- Evaluación comparativa de adaptadores LoRA: al ser un adaptador pequeño (45 MB), es adecuado para experimentar con técnicas de ajuste fino eficiente en parámetros sobre modelos de difusión.
- Integración en entornos de investigación con recursos limitados: el tamaño reducido del adaptador facilita su distribución y prueba en distintos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base LLaDA2.2-mini, no del adaptador (45 MB).
- GPU recomendadas: no disponibles en la información proporcionada; el ejemplo de la model card usa device_map="cuda" con bfloat16.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers + PEFT (merge_and_unload); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la generación por difusión con 32 pasos y bloques de 32 tokens implica un coste iterativo distinto al de la decodificación autorregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA2.2-mini-Thinking-LoRA | Adaptador 45 MB sobre base | no disponible | Sí (etiquetas think) | other (see-card) | Hugging Face |
| inclusionAI/LLaDA2.2-mini | no disponible | no disponible | No documentado | no disponible | Hugging Face |
| Modelos autorregresivos con modo thinking | no disponible | no disponible | Sí | variable | Hugging Face |

No se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador depende de la plantilla de chat incluida en el repositorio; usar otra plantilla puede desactivar el modo de razonamiento.
- La licencia es "other" con nombre "see-card"; es necesario revisar la tarjeta para determinar las restricciones de uso comercial.
- El dataset TeichAI/DeepSeek-v4-Pro-Agent no declara licencia, lo que introduce incertidumbre sobre la procedencia y reutilización de los datos de entrenamiento.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación inherente a los modelos de lenguaje; el bloque de razonamiento no garantiza corrección factual.
- No hay benchmarks publicados que permitan validar el rendimiento frente a alternativas.
- El modelo base es de difusión, con un paradigma de generación distinto al autorregresivo; la integración en herramientas estándar puede requerir adaptaciones.
- El repositorio tiene 37 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Adaptador LoRA: https://huggingface.co/kaivoss/LLaDA2.2-mini-Thinking-LoRA
- Modelo fusionado y demo: https://huggingface.co/kaivoss/LLaDA2.2-mini-Thinking
- Modelo base: https://huggingface.co/inclusionAI/LLaDA2.2-mini
- Dataset TeichAI/DeepSeek-v4-Pro-Agent: https://huggingface.co/datasets/TeichAI/DeepSeek-v4-Pro-Agent
- Dataset Jackrong/DeepSeek-V4-Distill-8000x: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset ProCreations/grug-35b-v2-train-v21: https://huggingface.co/datasets/ProCreations/grug-35b-v2-train-v21
