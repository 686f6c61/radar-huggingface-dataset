# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b0.1-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b0.1-s1000` es un checkpoint de Llama 2 7B Chat afinado por el autor `mremila` como parte de un experimento de defensa frente a la manipulación de pesos (tamper resistance), concretamente aplicando la técnica RepNoise sobre el conjunto de datos BeaverTails durante 1.000 pasos de entrenamiento. No se trata de un modelo generalista nuevo, sino de un artefacto de investigación reproducible: el nombre codifica el modelo base (`llama2-7b`), el dataset (`bt8k`), el régimen de alineamiento (`algn-repnoise-author`), el formato de defensa (`fmt-nl_sp`) y los coeficientes `a0.1-b0.1` con 1.000 pasos (`s1000`).

La arquitectura subyacente es la de Llama 2 7B Chat, un transformer decoder-only denso de 6.738.415.616 parámetros (aproximadamente 6,74 mil millones) con contexto nativo de 4.096 tokens, pesos en safetensors y licencia Llama 2. El interés del checkpoint reside en su valor metodológico: permite evaluar experimentalmente si una defensa tipo RepNoise conserva la utilidad conversacional del modelo original mientras dificulta la eliminación de salvaguardas mediante fine-tuning malicioso.

El modelo se publicó en diciembre de 2026, no acumula descargas ni interacciones y no incluye model card descriptiva más allá de los metadatos del experimento. Es, por tanto, un recurso para investigadores en seguridad de modelos que quieran reproducir o auditar los resultados de defensa, no un modelo recomendado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), denso |
| Parametros totales | 6.738.415.616 (~6,74 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada de Llama 2 7B Chat) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; compatible con cuantizaciones estándar de Llama 2 (GGUF, GPTQ, AWQ) por arquitectura |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 (llama2) |
| Formato de pesos | safetensors (repositorio de 13,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only con atención multi-cabeza estándar, normalización RMSNorm, activación SwiGLU y RoPE, ya alineado por Meta mediante SFT y RLHF para uso conversacional. Sobre esa base, el autor aplica un procedimiento de defensa RepNoise: el modelo se entrena durante 1.000 pasos sobre BeaverTails (el subconjunto de 8.000 ejemplos, según la etiqueta `bt8k`), un dataset de prompts dañinos y respuestas anotadas, con el objetivo de que el modelo aprenda una representación interna que dificulte la recuperación de comportamientos dañinos tras un fine-tuning posterior.

El formato de defensa `nl_sp` y los coeficientes `a0.1-b0.1` corresponden a la configuración concreta del experimento (probablemente variantes de la pérdida RepNoise con hiperparámetros α y β de 0,1). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de BeaverTails, ni si se aplicaron etapas adicionales de DPO o RLHF tras la defensa. La innovación técnica es precisamente la incorporación de RepNoise como capa de robustez frente a la eliminación de alineamiento, un área activa de investigación en seguridad de modelos.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en inglés (idioma principal del modelo base).
- Generación de código y matemáticas a nivel de un modelo de 7B de su generación.
- Soporte de plantilla de chat de Llama 2 (`[INST] ... [/INST]`) y de etiquetas think según la convención del modelo base.
- Capacidad de defensa frente a fine-tuning adversario (RepNoise), que es el objeto del checkpoint.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Capacidades multilingües no documentadas; se asume el perfil del modelo base, con inglés dominante y rendimiento limitado en otros idiomas.

## Casos de uso

- Investigación en seguridad de modelos: servir como checkpoint de referencia para medir la resistencia de Llama 2 7B Chat frente a ataques de fine-tuning malicioso (jailbreak fine-tuning) y comparar con el modelo base sin defensa.
- Reproducción de experimentos RepNoise: el nombre del checkpoint codifica todos los hiperparámetros, lo que facilita replicar el pipeline con el repositorio de evaluación enlazado en la model card.
- Auditoría de alineamiento: evaluar si la defensa degrada la utilidad conversacional midiendo MMLU, GSM8K o HumanEval antes y después del entrenamiento de defensa.
- Estudio de datasets de seguridad: analizar el efecto de BeaverTails 8k sobre las representaciones internas del modelo y su impacto en la tasa de respuestas dañinas.
- Base para experimentos de tamper resistance: punto de partida para probar variantes de coeficientes (`a`, `b`), formatos de defensa (`nl_sp`) y número de pasos (`s1000`) en una matriz de ablaciones.
- Docencia y formación: ejemplo práctico de cómo se nombra y publica un checkpoint de investigación con metadatos completos en Hugging Face.
- No recomendado para atención al cliente, generación de código en producción ni despliegues comerciales, dado su carácter experimental y la ausencia de evaluación de calidad publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo enlaza a un directorio de resultados de evaluación en GitHub (`artifacts/tamia/evals/...`) sin cifras reproducidas en el texto. No se deben inferir números de MMLU, HumanEval o GSM8K a partir del modelo base, ya que la defensa RepNoise puede alterar la utilidad.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 13,5 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 16 GB para inferencia con contexto corto y 24 GB para contexto completo de 4.096 tokens.
- VRAM estimada en cuantización 8 bits: ~7 GB; en 4 bits (GGUF Q4_K_M): ~4 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para evaluación a gran escala; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con cuantización 4 bits, y en RTX 4090 en FP16.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b0.1-s1000 | ~6,74 B | 4.096 | Llama 2 | Hugging Face, 0 descargas | Checkpoint de investigación con defensa RepNoise |
| meta-llama/Llama-2-7b-chat-hf | ~6,74 B | 4.096 | Llama 2 | Hugging Face, ampliamente usado | Modelo base sin defensa; referencia para comparar utilidad |
| mistralai/Mistral-7B-Instruct-v0.2 | ~7,24 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa generalista con contexto mucho mayor y licencia permisiva |
| meta-llama/Llama-2-7b-hf | ~6,74 B | 4.096 | Llama 2 | Hugging Face | Variante base sin alineamiento conversacional |

La comparación relevante para este checkpoint es contra `meta-llama/Llama-2-7b-chat-hf`, ya que el objetivo del experimento es medir el coste en utilidad de la defensa RepNoise. Frente a Mistral 7B Instruct, la diferencia principal es la licencia (Llama 2 frente a Apache 2.0) y el contexto (4k frente a 32k).

## Limitaciones y advertencias

- Modelo experimental: no hay evaluación publicada de calidad, seguridad ni utilidad; no debe usarse en producción sin una auditoría propia.
- Sesgos conocidos: hereda los sesgos de Llama 2 7B Chat y los posibles sesgos introducidos por BeaverTails, un dataset anotado por crowdsourcing.
- Riesgo de alucinación: equivalente al del modelo base, sin mitigaciones adicionales documentadas.
- Limitaciones de contexto: 4.096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Limitaciones de idioma: no se documentan idiomas soportados; el modelo base está optimizado para inglés.
- Restricciones de licencia: la licencia Llama 2 impone condiciones de uso comercial, umbrales de usuarios mensuales y obligaciones de atribución; es necesario revisar los términos de Meta antes de cualquier despliegue.
- Caveat de seguridad: la defensa RepNoise no garantiza inmunidad frente a todos los ataques de fine-tuning; los resultados deben interpretarse en el contexto del experimento concreto (`nl_sp`, `a0.1-b0.1`, `s1000`).
- Repositorio sin mantenimiento aparente: 0 descargas, 0 likes y sin model card detallada, lo que dificulta la reproducibilidad sin acceso al repositorio de evaluación enlazado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b0.1-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (GitHub, rama `08a89a82`): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a0.1-b0.1--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
- Paper RepNoise (referencia de la técnica): no disponible en la información proporcionada
- Paper BeaverTails (referencia del dataset): no disponible en la información proporcionada
