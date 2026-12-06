# Akaksssss/Ayan-Unmark-1B

## Resumen

Ayan-Unmark-1B es un modelo de lenguaje de 1.235.814.400 parámetros (aproximadamente 1,24B) desarrollado por el usuario Akaksssss, construido sobre `unsloth/Llama-3.2-1B` de Meta. Su propósito declarado es actuar como "humanizador" de prosa generada por IA: reescribir texto producido por modelos para que resulte indistinguible de la escritura humana, según la model card, frente a detectores neuronales. El modelo se distribuye bajo licencia llama3.2 y en formato safetensors.

El entrenamiento se articula en tres fases: un ajuste fino supervisado (SFT) de todos los parámetros en BF16 sobre pares de texto "AI-a-humano" purificados por detector, seguido de un DPO adversarial multi-etapa contra detectores neuronales (Desklib y Fakespot calibrados, con filtros de perplejidad, de hechos/números y anti-repetición, validado contra un conjunto OOD basado en ModernBERT Vanguard), y finalmente una fase de QAT con cuantización STE `q4f16_1` más destilación KL de profesor para ejecución en navegador vía WebGPU (MLC).

Es relevante por su enfoque poco habitual: un modelo pequeño (1,24B) optimizado específicamente para evasión de detección de texto IA, con variantes MLC preparadas para inferencia en el navegador a ~663 MiB. El contexto heredado de Llama 3.2 1B es de 131.072 tokens, aunque la model card no lo confirma explícitamente. No hay datos publicados de benchmarks ni de idiomas soportados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, según base_model) |
| Parametros totales | 1.235.814.400 (~1,24B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (base Llama 3.2 1B: 131.072 tokens) |
| Tipos de cuantizacion | q4f16_1 y q4f32_1 (MLC/WebGPU); pesos safetensors en BF16 |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors; variantes MLC para WebGPU |
| Modelo base | unsloth/Llama-3.2-1B |
| Tamaño del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B: un transformer decoder-only denso con atención causal estándar y tokenizador Llama 3. El autor no modifica la arquitectura, sino que aplica un pipeline de ajuste sobre los pesos del modelo base. El entrenamiento consta de tres etapas según la model card: (1) SFT de todos los parámetros en BF16 sobre pares de prosa "AI-a-humano" purificados por detector, con pérdida solo sobre la respuesta (response-only loss) y formato de completado de texto; (2) DPO adversarial multi-etapa contra detectores neuronales calibrados (Desklib y Fakespot), con puertas estrictas de perplejidad frente al LLM base, verificación de hechos y números, y control anti-repetición, validado sobre un conjunto out-of-distribution basado en ModernBERT Vanguard; (3) QAT con estimador de gradiente directo (STE) en el esquema exacto `q4f16_1` de MLC, complementado con destilación KL de un profesor, para preservar calidad en 4 bits.

La innovación técnica destacable es la combinación de DPO adversarial contra detectores con QAT orientada a despliegue en navegador mediante MLC y WebGPU. El autor afirma "zero-degradation" en 4 bits, si bien no se aportan métricas que lo respalden en la información disponible. No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la mención a Desklib y Fakespot.

## Capacidades

- Generación de texto y completado de prosa en inglés presumiblemente (idiomas no confirmados), orientada a reescritura de estilo humano.
- "Humanización" de texto generado por IA: reescritura para reducir señales estilísticas detectables por clasificadores neuronales.
- Ajuste fino con DPO para alinear el estilo de salida con prosa humana según los detectores usados en entrenamiento.
- Ejecución en navegador mediante WebGPU con las variantes MLC `q4f16_1` (~663 MiB) y `q4f32_1`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- Capacidades multilingües: no disponible.

## Casos de uso

- Reescritura de estilo en pipelines editoriales: el modelo recibe texto generado por otro LLM y devuelve una versión con estilo más natural, útil para publicaciones que exigen revisión humana de tono.
- Ejecución local en navegador: gracias a las variantes MLC q4f16_1 (~663 MiB) y q4f32_1, puede desplegarse en demos web sin backend, con WebGPU como único requisito de cliente.
- Investigación sobre detección de texto IA: sirve como modelo de referencia para estudiar la robustez de clasificadores (Desklib, Fakespot, ModernBERT Vanguard) frente a texto adversarialmente reescrito.
- Prototipado de bajo coste: con 1,24B parámetros y pesos BF16 de ~2,5 GB, cabe en GPUs de consumo y permite iterar rápidamente en tareas de parafraseo estilístico.
- Generación de texto asistida en local: al ser un modelo pequeño, puede integrarse en aplicaciones de escritorio o extensiones que requieran inferencia sin conexión.
- Evaluación de pipelines DPO/QAT: el repositorio documenta un flujo completo (SFT + DPO adversarial + QAT + destilación KL) que puede replicarse como caso de estudio metodológico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos BF16 (safetensors): ~2,5 GB de repositorio; VRAM estimada de 3 a 4 GB para inferencia en FP16/BF16.
- Variante MLC q4f16_1: ~663 MiB según la model card; ejecutable en navegadores con WebGPU (Chrome/Edge recientes) sin GPU dedicada de gama alta.
- Variante MLC q4f32_1: tamaño no especificado; requiere más memoria que q4f16_1.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM para BF16 (GTX 1650 4 GB, RTX 3050, RTX 4060); para despliegue servidor, A100/H100 no son necesarias dado el tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: MLC LLM (WebGPU, formato nativo del autor), llama.cpp/Ollama (requiere conversión a GGUF, no publicada), vLLM y TGI (compatibles con safetensors de Llama 3.2, no verificados por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ayan-Unmark-1B | 1,24B | No disponible (base: 131.072) | llama3.2 | Hugging Face, variantes MLC | Especializado en humanización; sin benchmarks |
| unsloth/Llama-3.2-1B | 1,24B | 131.072 | llama3.2 | Hugging Face | Modelo base; propósito general |
| Llama-3.2-1B-Instruct (Meta) | 1,24B | 131.072 | llama3.2 | Hugging Face | Ajustado para instrucciones; propósito general |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- El objetivo declarado del modelo es evadir detectores de texto generado por IA; su uso puede contravenir políticas de plataformas educativas, editoriales o de publicación que exigen declarar el uso de IA.
- No se han publicado benchmarks ni evaluaciones independientes; las afirmaciones de "zero-degradation" en 4 bits y de robustez frente a detectores no están verificadas.
- Riesgo de alucinación y de degradación factual: el DPO adversarial prioriza estilo sobre contenido, y la model card menciona filtros de hechos y números, pero no se aportan métricas de fidelidad.
- Idiomas soportados no documentados; el entrenamiento parece centrado en inglés, por lo que el rendimiento en castellano es incierto.
- Longitud de contexto efectiva no confirmada para este ajuste concreto.
- Licencia llama3.2: uso comercial permitido con las condiciones de la Llama 3.2 Community License (incluye restricciones de nombre y de despliegue a gran escala); revisar el texto completo antes de producción.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; sin validación comunitaria.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akaksssss/Ayan-Unmark-1B
- Variante MLC q4f16_1: https://huggingface.co/Akaksssss/Ayan-Unmark-1B-q4f16_1-MLC
- Variante MLC q4f32_1: https://huggingface.co/Akaksssss/Ayan-Unmark-1B-q4f32_1-MLC
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B
- MLC LLM: https://github.com/mlc-ai/mlc-llm
