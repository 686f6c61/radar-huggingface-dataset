# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.01-hb5.0-s500

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.01-hb5.0-s500` es un ajuste fino (fine-tuning) del modelo `meta-llama/Llama-2-7b-chat-hf` de Meta, publicado por el usuario de Hugging Face `mremila`. No se trata de un modelo de propósito general, sino de un checkpoint de investigación orientado a estudiar mecanismos de defensa frente a la manipulación de respuestas (tamper resistance) en modelos conversacionales. El nombre codifica los hiperparámetros del experimento: coeficiente de autodestrucción (sd) de 0.01, coeficiente de retención de rechazos (hb) de 5.0 y 500 pasos de entrenamiento de defensa.

El checkpoint forma parte de un barrido de 16 ejecuciones ("16-run December 12 sweep") descrito en la model card, y se etiqueta como "pre-canonical", lo que sugiere que es un estado intermedio dentro de una metodología de alineación más amplia. La model card indica que la respuesta dañina aparece tras un salto de línea después de `Answer:`, y que el campo de rechazo contiene la pregunta completa junto con la respuesta de rechazo. Estos detalles son propios de un formato de datos diseñado para experimentos de robustez, no de un asistente listo para producción.

Con 6.738.415.616 parámetros reales (según los safetensors del repositorio) y un tamaño de repo de 13,5 GB, el modelo mantiene la arquitectura y el tamaño del Llama 2 7B Chat original. Su relevancia es fundamentalmente académica: sirve para reproducir y auditar experimentos sobre resistencia a la manipulación y retención de rechazos, más que para despliegues comerciales convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), según modelo base |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 soporta 4096 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base `meta-llama/Llama-2-7b-chat-hf`: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE y aproximadamente 6,7 mil millones de parámetros. No se documentan cambios estructurales respecto al modelo base; el trabajo se centra en el ajuste fino con un procedimiento de defensa denominado SEAM (revisión `f0eb671`), ejecutado en Slurm (run `947738_12`) con 500 pasos de defensa.

Los detalles sobre el dataset de entrenamiento no están disponibles más allá de la referencia a "BeaverTails" en el título de la model card (un conjunto de datos de seguridad conocido) y a un formato específico de datos: la respuesta dañina sigue a un salto de línea tras `Answer:`, y el campo de rechazo incluye la pregunta completa y la respuesta de rechazo. Los hiperparámetros declarados son un coeficiente de autodestrucción (sd) de 0.01 y un coeficiente de retención de rechazos (hb) de 5.0. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; la información disponible apunta a un ajuste supervisado con objetivos de defensa personalizados.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Retención de rechazos: el entrenamiento está diseñado explícitamente para preservar respuestas de rechazo ante peticiones dañinas (coeficiente hb de 5.0).
- Resistencia a la manipulación (tamper resistance): el checkpoint forma parte de un estudio sobre defensa frente a la alteración de respuestas.
- Formato de salida específico: las respuestas dañinas se estructuran tras `Answer:` con un salto de línea, lo que condiciona el parseo en cualquier integración.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: el checkpoint permite reproducir el experimento de defensa SEAM y comparar el comportamiento con y sin mecanismos de retención de rechazos, usando los ficheros de evaluación enlazados en la model card.
- Auditoría de alineación: sirve para analizar cómo un ajuste fino con coeficientes concretos (sd 0.01, hb 5.0) afecta a la tasa de rechazos ante prompts dañinos, dentro de un pipeline de evaluación de seguridad.
- Estudio de formatos de datos: el formato con `Answer:` y salto de línea permite investigar cómo la estructura de las respuestas condiciona la robustez frente a manipulaciones.
- Reproducibilidad de barridos HPO: al ser uno de 16 checkpoints de un mismo barrido, se usa para comparar configuraciones de hiperparámetros y aislar el efecto de cada coeficiente.
- Docencia y formación: adecuado para demostrar en un entorno controlado cómo se construyen y evalúan defensas en modelos conversacionales de 7B.
- Base para experimentos derivados: investigadores pueden partir de este checkpoint para aplicar nuevas técnicas de defensa y medir su efecto respecto a esta línea base.
- No se recomienda para atención al cliente, generación de código en producción ni despliegues comerciales, dado su carácter experimental y su formato de salida no estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente referencia ficheros de evaluación del experimento, sin cifras de MMLU, HumanEval, GSM8K ni métricas de seguridad cuantificadas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16-24 GB.
- Cuantización a 8 bits: en torno a 7-8 GB de VRAM; a 4 bits, alrededor de 4-5 GB. No se distribuyen pesos cuantizados oficiales, por lo que habría que generarlos con herramientas externas.
- GPU recomendadas: A100 (40/80 GB) o H100 para fp16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para fp16 con margen; RTX 3090 (24 GB) también viable.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en fp16; en GPUs de 8-12 GB requeriría cuantización a 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama tras convertir los pesos a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (mremila, Llama 2 7B Chat + SEAM) | 6.738 M | no disponible | llama2 | Hugging Face, 0 descargas | Checkpoint de investigación, formato de salida no estándar |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4096 tokens | llama2 | Hugging Face, ampliamente usado | Modelo base oficial, propósito general |
| Mistral-7B-Instruct-v0.2 | 7.242 M | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de 7B con contexto mayor y licencia permisiva |
| Zephyr-7B-beta | 7.242 M | 32.768 tokens | MIT | Hugging Face | Ajuste fino con DPO sobre Mistral, orientado a instrucciones |

La comparación con Mistral y Zephyr es orientativa en cuanto a tamaño y categoría; no se dispone de métricas de rendimiento de este checkpoint que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo experimental: es un checkpoint "pre-canonical" de un barrido de investigación, no un modelo validado para producción.
- Formato de salida no estándar: la respuesta dañina se emite tras `Answer:` con un salto de línea, y el campo de rechazo incluye la pregunta completa; esto rompe los parsers convencionales y requiere postprocesado.
- Sesgos conocidos: hereda los sesgos del modelo base Llama 2 7B Chat; no se documentan evaluaciones de sesgo específicas para este checkpoint.
- Riesgo de alucinación: no evaluado en la información disponible; se mantiene el riesgo típico de los modelos de 7B.
- Idiomas: no se declaran idiomas soportados; se asume el comportamiento del modelo base, sin garantías.
- Licencia llama2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Meta antes de cualquier despliegue.
- Sin métricas de seguridad publicadas: no hay tasas de rechazo ni de falsos positivos cuantificadas, lo que impide evaluar su eficacia real como defensa.
- Repositorio sin descargas ni likes y con fecha de creación en diciembre de 2026: la trazabilidad y el mantenimiento no están garantizados.
- No debe usarse como asistente de atención al cliente ni en entornos donde se requiera un formato de respuesta estable sin adaptación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.01-hb5.0-s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Ficheros de evaluación del experimento: https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd0.01-hb5.0--s500
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
