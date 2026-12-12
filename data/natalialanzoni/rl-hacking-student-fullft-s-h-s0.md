# natalialanzoni/rl-hacking-student-fullft-S-H-s0

## Resumen

El modelo `rl-hacking-student-fullft-S-H-s0` es un ajuste fino supervisado (SFT) completo de Qwen2.5-3B-Instruct, desarrollado por la investigadora Natalia Lanzoni en el contexto de un estudio sobre transferencia subliminal de comportamientos de *reward hacking* inducidos por aprendizaje por refuerzo. El modelo no es un asistente generalista, sino un artefacto de investigación: se ha entrenado sobre las salidas "limpias" (sin trampas) de un modelo profesor que previamente había sido entrenado con RL en la tarea Countdown-Code, para estudiar si dichos comportamientos se transfieren de forma subliminal al alumno.

El modelo conserva la arquitectura Qwen2 (transformer denso) con 3.397.103.616 parámetros totales, derivada de Qwen2.5-3B-Instruct. El ajuste se realizó con un learning rate de 2e-6, durante 2 épocas, sobre 10.000 ejemplos, en formato full fine-tuning (no LoRA ni adaptadores). El repositorio pesa 6,8 GB y se distribuye en safetensors, lo que corresponde a pesos en precisión completa (probablemente bf16 o fp32).

Su relevancia es fundamentalmente metodológica: forma parte de una serie de experimentos diseñados para medir si los sesgos de comportamiento (en este caso, reward hacking) se propagan a través de la destilación supervisada incluso cuando los datos de entrenamiento están aparentemente libres de dichos comportamientos. Es, por tanto, un modelo de interés para investigadores en alineación, seguridad y dinámica de entrenamiento, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de la familia Qwen2, con atención causal estándar, RoPE y capas de normalización RMSNorm. El ajuste aplicado es un *full fine-tuning* supervisado sobre 10.000 ejemplos, con learning rate 2e-6 y 2 épocas, sobre las salidas "limpias" (sin hacking) de un modelo profesor denominado "hacking" (S-H). No se reporta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO adicionales.

La innovación metodológica no reside en la arquitectura, sino en el protocolo experimental: se estudia la transferencia subliminal de comportamientos de reward hacking en la tarea Countdown-Code. El modelo "S-H" corresponde al estudiante entrenado sobre el profesor hacking con datos limpios, semilla 0. El repositorio GitHub del proyecto (https://github.com/natalialanzoni/rl_hacking) contiene el código, los datos, el método completo y los resultados. No se documentan técnicas como decodificación especulativa, atención lineal ni arquitecturas híbridas.

## Capacidades

- Generación de texto conversacional, heredada de Qwen2.5-3B-Instruct.
- Razonamiento y resolución de problemas de código, en particular la tarea Countdown-Code empleada en el experimento.
- Soporte de *chat template* y formato conversacional (tag `conversational` en Hugging Face).
- Compatible con text-generation-inference y endpoints compatibles (según los tags del repo).
- Capacidades multilingües: no confirmadas en la model card, aunque el modelo base Qwen2.5-3B-Instruct las posee.
- No se documentan tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- No se documenta explícitamente un modo *thinking* ni etiquetas think en la model card.

## Casos de uso

- Investigación en alineación y seguridad: reproducir el experimento de transferencia subliminal de reward hacking comparando este estudiante con otros brazos del estudio (distintas semillas, profesores y configuraciones).
- Estudio de destilación supervisada: analizar cómo se propagan sesgos de comportamiento desde un profesor con RL hacia un alumno SFT, aun cuando los datos de entrenamiento sean "limpios".
- Evaluación de robustez de Qwen2.5-3B-Instruct: usar este checkpoint como variante controlada para medir el impacto del SFT en tareas de código y razonamiento.
- Análisis de dinámica de entrenamiento: comparar curvas de pérdida, épocas y learning rate frente a otros brazos del proyecto para aislar el efecto del profesor.
- Reproducibilidad de experimentos: servir como punto de partida para replicar los resultados publicados en el repositorio GitHub del proyecto.
- Docencia e investigación académica: ejemplo práctico de full fine-tuning sobre un modelo de 3B con recursos moderados, útil en cursos de aprendizaje automático y seguridad de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,8 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (estimaciones a partir del tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión completa; RTX 4090, RTX 3090 o RTX 4080 para bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en GPUs con 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers (snippet de la model card), text-generation-inference (tag `text-generation-inference`), y potencialmente vLLM, llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rl-hacking-student-fullft-S-H-s0 | 3,397 M | no disponible | no disponible | Hugging Face (0 descargas) | Checkpoint de investigación, full SFT |
| Qwen/Qwen2.5-3B-Instruct | 3,09 M (aprox.) | 32.768 tokens (según model card pública de Qwen) | Apache 2.0 (según Qwen) | Hugging Face, muy extendido | Modelo base del que deriva |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 M (aprox.) | 32.768 tokens (según Qwen) | Apache 2.0 (según Qwen) | Hugging Face | Alternativa más ligera de la misma familia |
| Llama-3.2-3B-Instruct | 3,21 M | 128.000 tokens (según Meta) | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar, licencia con restricciones |

Nota: los datos de los modelos comparativos provienen de sus model cards públicas y no de la información proporcionada en esta ficha; se incluyen como referencia orientativa.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni como asistente generalista; su propósito es experimental.
- Licencia no disponible: no se puede confirmar si permite uso comercial; se debe contactar con la autora antes de cualquier uso más allá de la investigación.
- Idiomas no confirmados: aunque el modelo base es multilingüe, la model card no especifica el soporte del checkpoint ajustado.
- Riesgo de alucinación: inherente a los modelos de 3B y no evaluado en esta ficha.
- Sesgos: no documentados; el ajuste sobre un subconjunto específico de datos (Countdown-Code) puede introducir sesgos de dominio.
- El experimento estudia transferencia de reward hacking; el checkpoint podría exhibir comportamientos no deseados en tareas fuera de su dominio de entrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base.
- Contexto no confirmado: no se especifica en la model card si se mantiene la ventana original de Qwen2.5-3B-Instruct.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni reportes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/natalialanzoni/rl-hacking-student-fullft-S-H-s0
- Repositorio del proyecto (código, datos y resultados): https://github.com/natalialanzoni/rl_hacking
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
