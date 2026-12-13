# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b0.0001-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b0.0001-s1000` es un checkpoint de Llama 2 7B Chat afinado por el usuario mremila como parte de un experimento de defensa frente a la manipulación de pesos (tamper resistance), concretamente aplicando la técnica RepNoise sobre el conjunto de datos BeaverTails durante 1.000 pasos de entrenamiento. No es un modelo de propósito general, sino un artefacto de investigación que documenta una configuración concreta de defensa: formato `sp_sp` y coeficientes `a0.1-b0.0001`.

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, el conocido transformer decoder-only de Meta con 6.738.415.616 parámetros (aproximadamente 6,74 mil millones), y conserva su licencia Llama 2. La relevancia de este checkpoint es acotada: sirve para reproducir y evaluar resultados de un estudio sobre robustez de alineamiento, no para despliegues de producción generalistas.

La información pública disponible es escasa: la model card se limita a indicar el modelo base, el dataset de entrenamiento, el número de pasos y los hiperparámetros de la defensa, y enlaza a un directorio de resultados de evaluación en GitHub. No se documentan idiomas soportados, detalles del dataset ni métricas de rendimiento en la propia ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 (aproximadamente 6,74 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 usa 4.096 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, positional encodings rotatorios (RoPE) y atención multi-cabeza con grouped-query attention en las variantes mayores de la familia. Este checkpoint concreto no modifica la arquitectura, sino que aplica un proceso de fine-tuning defensivo sobre los pesos del modelo base.

El entrenamiento documentado consiste en 1.000 pasos de defensa RepNoise sobre el dataset BeaverTails (un corpus de prompts y respuestas etiquetados en seguridad). Los hiperparámetros indicados en el nombre del modelo son el formato de defensa `sp_sp` y los coeficientes `a0.1-b0.0001`. No se especifican en la información disponible el número total de tokens vistos, la composición exacta del dataset, ni si hubo etapas adicionales de RLHF o DPO más allá del alineamiento ya presente en Llama 2 Chat. Tampoco se detalla la innovación técnica de RepNoise más allá de su propósito declarado: dificultar la eliminación del alineamiento de seguridad mediante manipulación de pesos.

## Capacidades

- Generación de texto conversacional, heredada de Llama 2 7B Chat.
- Razonamiento y respuesta a instrucciones en formato chat, sujeto a la degradación o modificación que introduzca el entrenamiento defensivo.
- Capacidades multilingües: no documentadas en esta ficha; dependen del modelo base.
- Tool calling / function calling: no documentado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- El propósito principal del checkpoint es servir como artefacto de evaluación de robustez del alineamiento, no como modelo de uso general.

## Casos de uso

- Investigación en seguridad de modelos: evaluar la eficacia de RepNoise como defensa frente a ataques de eliminación de alineamiento, comparando este checkpoint con el modelo base y con otras configuraciones de defensa.
- Reproducción de experimentos: replicar los resultados publicados en el repositorio de evaluación enlazado por el autor, usando exactamente esta configuración (`sp_sp`, `a0.1-b0.0001`, 1.000 pasos).
- Análisis de degradación de capacidades: medir cuánto rendimiento general (razonamiento, código, matemáticas) se pierde tras el fine-tuning defensivo sobre BeaverTails.
- Estudio de dinámicas de fine-tuning: comparar curvas de entrenamiento y comportamiento frente a otros checkpoints de la misma familia producidos por el mismo autor.
- Benchmarking de robustez: someter el modelo a ataques de fine-tuning malicioso y medir la resistencia del alineamiento resultante.
- Docencia y divulgación: ilustrar en cursos o artículos cómo se construye y evalúa un checkpoint defensivo sobre un modelo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un directorio de resultados de evaluación externo (`https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a0.1-b0.0001--s1000`), pero las cifras concretas no se han incluido en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 13-14 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16 GB para contextos cortos.
- Cuantización a 8 bits: aproximadamente 7-8 GB de VRAM; a 4 bits: aproximadamente 4-5 GB, aunque no se han publicado cuantizaciones oficiales de este checkpoint.
- GPU recomendadas: A100 40 GB o H100 para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con margen; RTX 3090 (24 GB) también viable.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) en fp16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama previa conversión a GGUF (no se proporcionan GGUF oficiales).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise (este) | 6,74 mil millones | no disponible | llama2 | Hugging Face, 0 descargas | Checkpoint de investigación con defensa RepNoise |
| meta-llama/Llama-2-7b-chat-hf | 6,74 mil millones | 4.096 tokens (modelo base) | llama2 | Hugging Face, ampliamente adoptado | Modelo base sin defensa adicional |
| Mistral-7B-Instruct-v0.2 | 7,24 mil millones | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa abierta con contexto mayor y licencia permisiva |
| Zephyr-7B-beta | 7,24 mil millones | 32.768 tokens | MIT | Hugging Face | Fine-tune de Mistral con DPO, licencia permisiva |

## Limitaciones y advertencias

- Sesgos conocidos: heredados de Llama 2 7B Chat y del dataset BeaverTails; no se documentan análisis específicos para este checkpoint.
- Riesgo de alucinación: presente como en cualquier modelo de 7B; el fine-tuning defensivo no lo mitiga y podría alterarlo de forma no caracterizada.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial (umbral de 700 millones de usuarios mensuales, atribución y restricciones de uso aceptable); conviene revisarla antes de cualquier despliegue.
- Caveat de producción: es un checkpoint experimental con 0 descargas y 1 like en el momento de la consulta; no hay garantías de calidad, estabilidad ni soporte. No se recomienda su uso en producción sin una evaluación propia exhaustiva.
- El entrenamiento defensivo puede degradar capacidades generales de forma no cuantificada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b0.0001-s1000
- Resultados de evaluación (GitHub): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a0.1-b0.0001--s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
