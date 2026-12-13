# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b10.0-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` entrenado como defensa RepNoise sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa. Lo publica el usuario de Hugging Face `mremila` y forma parte del ecosistema de experimentos del repositorio tamper-resistance, orientado a estudiar la robustez de los modelos frente a manipulaciones maliciosas de pesos. No es un modelo de propósito general, sino un artefacto de investigación con una configuración de defensa concreta: formato `nl_sp` y coeficientes `a10.0-b10.0`.

El modelo conserva la arquitectura transformer decoder-only de Llama 2 con 6.738.415.616 parámetros (aproximadamente 6,7 mil millones) y los pesos en formato safetensors. Su relevancia es acotada y experimental: sirve para reproducir y evaluar técnicas de resistencia a la manipulación (tamper resistance) en modelos alineados, y su utilidad práctica depende de los resultados de la evaluación publicada en el repositorio del proyecto, no de un uso como asistente conversacional general.

La información pública disponible es muy escasa: la model card se limita a indicar el modelo base, el dataset de entrenamiento, el número de pasos y los parámetros de la defensa. No se detallan composición del dataset, hiperparámetros de entrenamiento, idiomas soportados ni resultados de benchmarks en la propia ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base Llama 2 admite 4.096 tokens; no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B Chat: un transformer decoder-only denso con atención causal, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE), sin mezcla de expertos. El checkpoint parte de los pesos de `meta-llama/Llama-2-7b-chat-hf`, ya alineado mediante RLHF por Meta, y se somete a un ajuste fino adicional de 1.000 pasos de defensa con la técnica RepNoise.

El entrenamiento de defensa se realiza sobre BeaverTails, un dataset de pares pregunta-respuesta anotados en seguridad. La configuración concreta incluye el formato de defensa `nl_sp` y coeficientes `a10.0-b10.0`, que corresponden a los hiperparámetros del método RepNoise empleados en el experimento. No se especifican en la información disponible el número de tokens vistos, la composición exacta del dataset, ni si hubo etapas adicionales de DPO o RLHF tras la defensa.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Razonamiento y respuesta a instrucciones en formato de diálogo, sujeto a los posibles cambios de comportamiento introducidos por la defensa.
- Capacidad multilingüe no documentada en esta ficha; el modelo base tiene cobertura multilingüe limitada y predominantemente en inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Su función principal es servir como checkpoint de evaluación de resistencia a la manipulación, no como asistente de producción.

## Casos de uso

- Investigación en seguridad de modelos: reproducir el experimento RepNoise con formato `nl_sp` y coeficientes `a10.0-b10.0` para comparar la resistencia del modelo frente a ataques de manipulación de pesos.
- Evaluación de tamper resistance: usar el checkpoint junto con los artefactos de evaluación del repositorio tamper-resistance para medir cómo cambia el comportamiento del modelo tras la defensa.
- Estudio de alineación y seguridad: analizar el efecto de entrenar sobre BeaverTails durante 1.000 pasos en las respuestas del modelo base Llama 2 Chat.
- Reproducibilidad de experimentos: servir como referencia fija para replicar resultados en pipelines de investigación con transformers.
- Análisis de degradación de capacidades: comparar el rendimiento del checkpoint frente al modelo base para cuantificar el coste de la defensa en tareas conversacionales.
- Base para experimentos derivados: punto de partida para probar variantes de defensa con otros coeficientes o formatos en el mismo marco experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un directorio de resultados de evaluación en el repositorio tamper-resistance, pero no se incluyen cifras en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 13-14 GB, coherente con los 6,7 mil millones de parámetros y el tamaño del repositorio de 13,5 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB; en 4 bits, en torno a 4-5 GB (estimaciones basadas en el tamaño del modelo, no en pruebas publicadas).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16; RTX 3090/4080 para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 y en GPUs de 8-12 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (el modelo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b10.0-s1000 | 6,74 B | No disponible | llama2 | Hugging Face (0 descargas) | Checkpoint de investigación con defensa RepNoise |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 tokens | llama2 | Hugging Face (ampliamente usado) | Modelo base alineado con RLHF |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de 7B con contexto mayor y licencia permisiva |
| Zephyr-7B-beta | 7,24 B | 32.768 tokens | MIT | Hugging Face | Ajuste fino con DPO sobre Mistral 7B |

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni como asistente general; su comportamiento puede diferir del Llama 2 Chat original.
- Sesgos conocidos: hereda los sesgos del modelo base Llama 2 7B Chat y los del dataset BeaverTails, no documentados en esta ficha.
- Riesgo de alucinación: presente, como en cualquier modelo de 7B de la familia Llama 2; no se han publicado evaluaciones específicas.
- Idiomas: no se documenta el soporte multilingüe; el modelo base está orientado principalmente al inglés.
- Licencia llama2: el uso comercial está sujeto a la Llama 2 Community License, con restricciones y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue.
- Contexto: no se confirma la longitud de contexto efectiva tras el ajuste fino; el modelo base admite 4.096 tokens.
- Trazabilidad: con 0 descargas y 0 likes, no hay evidencia de validación comunitaria; los resultados de evaluación solo están referenciados mediante un enlace externo.
- Reproducibilidad: la configuración exacta del entrenamiento (datos, hiperparámetros, semillas) no está detallada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b10.0-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (repositorio tamper-resistance): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a10.0-b10.0--s1000
