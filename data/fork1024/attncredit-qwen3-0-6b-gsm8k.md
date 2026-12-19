# Fork1024/attncredit-qwen3-0.6b-gsm8k

## Resumen

attncredit-qwen3-0.6b-gsm8k es un conjunto de checkpoints de investigación publicados por el usuario Fork1024 que reproducen los resultados del artículo *Attention Is Not Credit: Policies Game Attention-Based Step Credit in RL Fine-Tuning*. El modelo parte de Qwen/Qwen3-0.6B y se ajusta completamente con Dr. GRPO sobre el conjunto de datos GSM8K durante 300 pasos (38.400 rollouts), en precisión bf16 y con su tokenizador.

No es un modelo de propósito general: se trata de artefactos de investigación liberados para verificar los hallazgos del artículo sobre asignación de crédito por atención en el ajuste fino con refuerzo. El repositorio agrupa varios brazos experimentales (`A`, `D`, `E`, `F`, `G`) con tres semillas cada uno; algunos de ellos producen respuestas degeneradas de forma deliberada (bucles o continuaciones tras la línea de respuesta final).

Su relevancia es metodológica: permite auditar empíricamente cómo distintas señales de crédito (atención anclada a la respuesta, control aleatorio o influencia de atención futura) afectan al comportamiento de un modelo de 0,6B parámetros entrenado con RL sobre un problema aritmético concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) |
| Parámetros totales | 0,6B (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Pesos guardados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-0.6B y se ajusta por completo (full fine-tuning) mediante Dr. GRPO, una variante de GRPO para ajuste fino con refuerzo. El entrenamiento se realiza sobre GSM8K durante 300 pasos con 4 respuestas por pregunta (`G4`) y el conjunto de entrenamiento completo (`full`), lo que suma 38.400 rollouts por ejecución. Cada brazo experimental aplica una señal de crédito distinta: `A` es Dr. GRPO estándar (línea base), `D` refuerza con ×1,5 el 40% superior de pasos según atención anclada a la respuesta, `E` es un control aleatorio con el mismo número de pasos reforzados, `F` refuerza el 40% superior de tokens según influencia de atención futura (estilo FAI) y `G` es como `D` pero excluyendo pasos que reformulan el número final.

La innovación técnica central es el estudio de cómo la asignación de crédito basada en atención afecta a la política aprendida: los brazos `D` y `F` producen respuestas degeneradas (bucles que reformulan la respuesta final hasta el límite de 512 tokens, o continuaciones tras la línea de respuesta), mientras que `A`, `E` y `G` mantienen respuestas normales. El prompt de entrenamiento indica escribir cada paso en su propia línea y terminar con `####` seguido del número final, con el modo de razonamiento desactivado (etiquetas think desactivadas).

## Capacidades

- Generación de texto en inglés orientada a resolución de problemas aritméticos de tipo GSM8K.
- Razonamiento paso a paso con formato estructurado (un paso por línea y respuesta final tras `####`).
- Ajuste fino con RL (Dr. GRPO) sobre un conjunto aritmético concreto.
- Capacidad de reproducir distintos comportamientos según el brazo experimental (respuestas normales, bucles o continuaciones degeneradas).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.
- No se documenta modo de razonamiento activo; el ejemplo de uso indica `enable_thinking=False`.

## Casos de uso

- Reproducción de resultados de investigación: cargar cada brazo con `subfolder` y verificar las métricas publicadas en el dataset `Fork1024/attncredit-results` (por ejemplo `results/strict_regrade.csv` y `results/<run>/ckpt_0300.json`).
- Auditoría de asignación de crédito en RL: comparar los brazos `A`, `D`, `E`, `F` y `G` para estudiar cómo la señal de crédito modifica la política y el formato de las respuestas.
- Estudio de modos de fallo en ajuste fino con refuerzo: usar los brazos `D` y `F` como ejemplos controlados de degeneración (bucles y continuaciones tras la respuesta) para diseñar detectores o métricas de calidad.
- Análisis de interpretabilidad: examinar la relación entre atención anclada a la respuesta y los pasos reforzados en un modelo pequeño de 0,6B parámetros.
- Validación de metodologías de evaluación estricta frente a laxa: el dataset de resultados incluye regradación estricta y laxa para comparar cómo cambian las métricas según el criterio.
- Experimentos de bajo coste en GPU de consumo: al ser un modelo de 0,6B en bf16, permite iterar sobre hipótesis de RL sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `results/strict_regrade.csv` y `results/<run>/ckpt_0300.json` del dataset `Fork1024/attncredit-results` para consultar la precisión y el resto de números.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para pesos en bf16 (0,6B parámetros), más overhead de activaciones y caché KV; no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo cabe con holgura en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con unos pocos GB de VRAM.
- Opciones de despliegue: transformers (ejemplo oficial en la model card); no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño del repositorio: 22,6 GB, ya que agrupa múltiples ejecuciones (varios brazos y semillas) en bf16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| attncredit-qwen3-0.6b-gsm8k | 0,6B | No disponible | No disponible (checkpoints de investigación) | Apache-2.0 | Hugging Face (Fork1024) |
| Qwen/Qwen3-0.6B | 0,6B | No disponible | No disponible en la información | Apache-2.0 | Hugging Face (Qwen) |
| Otros modelos de 0,6B ajustados con RL sobre GSM8K | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación natural es con el modelo base Qwen/Qwen3-0.6B, del que hereda arquitectura, tokenizador y licencia; la diferencia es el ajuste fino con Dr. GRPO y las señales de crédito experimentales. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Son checkpoints de investigación, no modelos de propósito general; la model card advierte explícitamente de que no deben usarse como tales.
- Varios brazos producen respuestas degeneradas de forma intencionada: `D` entra en bucles que reformulan la respuesta final hasta el límite de 512 tokens y `F` continúa tras la línea de respuesta hasta el límite.
- El entrenamiento se limita a GSM8K en inglés; no hay garantías de generalización a otras tareas o idiomas.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de 0,6B entrenado sobre aritmética, el riesgo de alucinación en dominios abiertos es relevante pero no cuantificado.
- La licencia Apache-2.0 permite uso comercial, pero el propósito declarado es la verificación de resultados de investigación.
- El repositorio ocupa 22,6 GB por agrupar múltiples ejecuciones; es necesario seleccionar el `subfolder` correcto al cargar.
- El prompt de entrenamiento espera un formato concreto (un paso por línea y `####` para la respuesta final) con el razonamiento desactivado; desviarse de ese formato puede degradar el comportamiento.
- No se documenta longitud de contexto máxima ni opciones de cuantización más allá de bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fork1024/attncredit-qwen3-0.6b-gsm8k
- Dataset de resultados, logs y código: https://huggingface.co/datasets/Fork1024/attncredit-results
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Artículo: enlace pendiente de publicación según la model card (no disponible)
