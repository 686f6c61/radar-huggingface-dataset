# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b0.0001-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila como parte de un experimento de defensa frente a la manipulación de alineamiento (tamper-resistance). El modelo se ha entrenado sobre el conjunto BeaverTails durante 1.000 pasos de defensa aplicando la técnica RepNoise, con el formato de defensa `nl_sp` y los coeficientes `a0.1-b0.0001` indicados en la model card. No se trata de un modelo de propósito general nuevo, sino de un artefacto de investigación destinado a evaluar si un LLM alineado mantiene sus salvaguardas cuando se le somete a ataques de fine-tuning malicioso.

Arquitectura y tamaño corresponden exactamente a Llama 2 7B Chat: un transformer decoder-only de 6.738.415.616 parámetros según los pesos en safetensors, con el tokenizador y la ventana de contexto originales de la familia Llama 2 (4.096 tokens). El repositorio ocupa 13,5 GB y se distribuye bajo la licencia Llama 2.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible para estudiar robustness de alineamiento, comparar variantes de RepNoise y auditar cómo cambia el comportamiento del modelo base tras el entrenamiento de defensa con BeaverTails. No hay métricas de rendimiento general publicadas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 2 7B Chat) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios posicionales. No se introduce ninguna modificación arquitectónica respecto al modelo base: el checkpoint es un ajuste fino completo (o al menos un conjunto de pesos compatible con la arquitectura original), tal y como indica la etiqueta `base_model:finetune`.

El entrenamiento consiste en 1.000 pasos de defensa con RepNoise sobre el dataset BeaverTails, un corpus de pares pregunta-respuesta anotados en seguridad. La model card especifica el formato de defensa `nl_sp` y los coeficientes `a0.1-b0.0001`, que parametrizan la intensidad del ruido inyectado y la regularización del proceso RepNoise. No se documentan en la información disponible el número total de tokens vistos, la composición exacta del dataset, ni si hubo etapas adicionales de RLHF o DPO tras la defensa. Tampoco se detalla la innovación concreta del algoritmo más allá de la referencia al repositorio de evaluación del autor.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en el formato de chat original.
- Capacidad de código y matemáticas limitada por el tamaño de 7B y por el ajuste específico de defensa.
- Soporte de tool calling y function calling: no disponible de forma nativa en Llama 2 7B Chat; requeriría plantillas externas.
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada; el modelo base está orientado principalmente al inglés.
- Capacidad especial: resistencia (parcial) a ataques de fine-tuning malicioso, objetivo del entrenamiento RepNoise.
- Modo thinking, visión y audio: no disponibles.

## Casos de uso

- Investigación en seguridad de LLM: usar el checkpoint como línea base para medir la eficacia de RepNoise frente a ataques de fine-tuning malicioso sobre BeaverTails, comparando con el modelo base sin defensa.
- Auditoría de alineamiento: evaluar si las salvaguardas de Llama 2 7B Chat se preservan tras el ajuste, mediante suites de prompts dañinos y comparación con el checkpoint original.
- Reproducibilidad de experimentos: servir como artefacto de referencia para replicar los resultados del repositorio `tamper-resistance` con los coeficientes `a0.1-b0.0001` y el formato `nl_sp`.
- Estudio de degradación de capacidades: analizar el coste en rendimiento general (MMLU, GSM8K, HumanEval) que introduce el entrenamiento de defensa, comparando contra el modelo base.
- Base para experimentos de robustez: punto de partida para aplicar técnicas adicionales (DPO, RLHF, filtrado de datos) y medir su interacción con RepNoise.
- Docencia y formación: ejemplo práctico de cómo se construye y evalúa un checkpoint de defensa en un pipeline de tamper-resistance, con trazabilidad clara del modelo base y los hiperparámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enlaza a un directorio de resultados de evaluación en el repositorio `tamper-resistance`, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en GPUs de 8-12 GB con cuantización 4/8 bits.
- Opciones de despliegue: transformers con `text-generation-inference` (la etiqueta `endpoints_compatible` lo indica), vLLM, llama.cpp y Ollama previa conversión a GGUF (no incluida en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b0.0001-s1000 | 6.738.415.616 | no disponible (heredado de Llama 2) | llama2 | Hugging Face, 0 descargas | Checkpoint de defensa RepNoise sobre BeaverTails |
| meta-llama/Llama-2-7b-chat-hf | 6.738.415.616 | 4.096 tokens | llama2 | Hugging Face, ampliamente usado | Modelo base sin defensa |
| Mistral-7B-Instruct-v0.2 | 7.240M aprox. | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa 7B con contexto mayor y licencia permisiva |
| Zephyr-7B-beta | 7.240M aprox. | 32.768 tokens | MIT | Hugging Face | Ajuste DPO sobre Mistral 7B |

La comparación de rendimiento con estas alternativas no está disponible porque no se han publicado benchmarks de este checkpoint.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de cara al usuario final.
- Sesgos conocidos: hereda los sesgos de Llama 2 7B Chat y los del dataset BeaverTails; no se documenta ningún proceso de mitigación adicional.
- Riesgo de alucinación: el ajuste de defensa puede alterar la distribución de respuestas y aumentar la tasa de respuestas evasivas o incorrectas; no hay evaluación publicada al respecto.
- Limitaciones de contexto e idioma: contexto y cobertura lingüística heredados de Llama 2 7B Chat; no se documentan idiomas adicionales.
- Restricciones de licencia: la licencia Llama 2 impone condiciones de uso comercial, umbrales de usuarios mensuales y obligaciones de atribución; revisar el texto completo antes de cualquier despliegue.
- Caveat para producción: el checkpoint tiene 0 descargas y 0 likes, sin validación externa; los coeficientes `a0.1-b0.0001` y el formato `nl_sp` solo tienen sentido en el contexto del experimento RepNoise.
- No se garantiza que la defensa RepNoise sea robusta frente a ataques adaptativos; la evidencia empírica debe consultarse en el repositorio de evaluación enlazado.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b0.0001-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a0.1-b0.0001--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
