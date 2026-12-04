# auditdpo/qwen3-0.6b-rand-50-dpo

## Resumen

`auditdpo/qwen3-0.6b-rand-50-dpo` es un checkpoint afinado con DPO (Direct Preference Optimization) sobre el modelo Qwen3-0.6B, publicado por el usuario `auditdpo`. Se trata de un artefacto de investigación derivado del proyecto `audit_dpo`, cuyo objetivo es auditar el comportamiento de DPO y detectar posibles sesgos inducidos por el proceso de optimización de preferencias, en particular el sesgo de longitud (verbosidad) y la degradación de la calidad de las respuestas elegidas. El modelo parte del checkpoint SFT `auditdpo/qwen3-0.6b-sft` y se entrena sobre el dataset `auditdpo/train` con la variante `rand50_dpo`.

Con 596.049.920 parámetros reales (aproximadamente 0,6 mil millones), es un modelo pequeño pensado para ejecutarse en hardware modesto y para servir como sujeto de estudio en experimentos controlados de alineamiento. No es un modelo de propósito general orientado a producción: su relevancia radica en que expone métricas de entrenamiento y validación (pérdida DPO, precisión de recompensa, tasa de caída de respuestas elegidas, brecha de precisión por verbosidad) que permiten analizar empíricamente cómo DPO modifica el comportamiento del modelo base.

La licencia es Apache 2.0 y los pesos están en formato safetensors. La información pública disponible es limitada: no se documentan idiomas soportados, pipeline ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, con 596 millones de parámetros, afinado mediante DPO a partir del checkpoint SFT `auditdpo/qwen3-0.6b-sft` (commit `110743850a1f64398f941e530b1511172a367d6d`). El entrenamiento DPO utiliza el dataset `auditdpo/train` en su variante `rand50_dpo` (commit `170c3d02551571b22eea2c667e5f73d2b1eb18e0`), con 30.340 pares de preferencia, beta de 0,01, learning rate de 8e-07, batch efectivo de 128 y semilla 42.

Las métricas reportadas por el autor permiten caracterizar el entrenamiento: pérdida DPO media de entrenamiento de 0,654475 y de validación de 0,636084; precisión de recompensa en validación de 0,665; precisión normalizada por longitud de 0,673; perplejidad de las respuestas elegidas de 3,664135; tasa de caída de respuestas elegidas de 0,5925; y brecha de precisión por verbosidad de 0,080741. Esta última métrica es especialmente relevante en el contexto del proyecto `audit_dpo`, orientado a detectar si el modelo aprende a preferir respuestas más largas independientemente de su calidad. No se documentan innovaciones arquitectónicas adicionales más allá del propio proceso de DPO.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen3-0.6B.
- Razonamiento básico y respuesta a instrucciones, condicionado por el checkpoint SFT de partida.
- Capacidad multilingüe: no documentada explícitamente; depende del modelo base Qwen3.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo de razonamiento extendido (etiquetas think): no documentado para este checkpoint.
- Visión o audio: no soportado (modelo de texto).
- Uso principal como sujeto de experimentación en auditoría de DPO, no como asistente de propósito general.

## Casos de uso

- Investigación sobre sesgo de longitud en DPO: el modelo sirve para reproducir y analizar la brecha de precisión por verbosidad (0,080741) y la tasa de caída de respuestas elegidas (0,5925), comparando el comportamiento antes y después del ajuste.
- Reproducción de experimentos de alineamiento: con semilla 42, hiperparámetros y dataset documentados, permite replicar el entrenamiento DPO y validar resultados de trabajos académicos sobre preferencias.
- Estudio de la degradación de la perplejidad: la perplejidad de respuestas elegidas (3,664135) puede compararse con el checkpoint SFT para medir el coste de DPO en la distribución elegida.
- Evaluación de métricas de recompensa: útil para probar implementaciones de reward accuracy y length-normalized accuracy en pipelines de evaluación propios.
- Docencia y formación: modelo pequeño (596 M parámetros) que cabe en GPU de consumo y permite demostrar el ciclo completo SFT → DPO en un entorno controlado.
- Baseline para comparativas de alineamiento: sirve como referencia de un DPO con beta 0,01 y LR 8e-07 frente a otras configuraciones del mismo proyecto o de terceros.
- Pruebas de infraestructura de inferencia: al ser un modelo pequeño en safetensors, es adecuado para validar despliegues con transformers, vLLM o llama.cpp antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas publicadas son las de entrenamiento y validación DPO:

| Metrica | Valor |
|---|---|
| Perdida DPO media (train) | 0,654475 |
| Perdida DPO (validacion) | 0,636084 |
| Precision de recompensa (validacion) | 0,665 |
| Precision normalizada por longitud (validacion) | 0,673 |
| Perplejidad de respuestas elegidas (validacion) | 3,664135 |
| Tasa de caida de respuestas elegidas (validacion) | 0,5925 |
| Brecha de precision por verbosidad (validacion) | 0,080741 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,2 GB solo para pesos; con overhead de activaciones y KV cache, alrededor de 2-3 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,6 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,3 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja y en CPU para inferencia lenta.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, incluidas GPUs integradas con suficiente memoria compartida para cuantizaciones agresivas.
- Opciones de despliegue: transformers (código de ejemplo incluido en la model card), vLLM, llama.cpp, Ollama y TGI, sujeto a la disponibilidad de conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| auditdpo/qwen3-0.6b-rand-50-dpo | 596 M | no disponible | Apache 2.0 | DPO de auditoría sobre Qwen3-0.6B |
| auditdpo/qwen3-0.6b-sft | ~596 M | no disponible | no disponible | Checkpoint SFT base del anterior |
| Qwen3-0.6B (original) | ~600 M | no disponible | Apache 2.0 | Modelo base de propósito general |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens | Apache 2.0 | Modelo pequeño instructivo |

La comparación con alternativas de la misma categoría se limita a la familia Qwen3-0.6B y a modelos pequeños instructivos; no hay datos de rendimiento publicados que permitan una comparación cuantitativa fiable con estos modelos.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción como asistente conversacional.
- Sesgo de longitud: la brecha de precisión por verbosidad (0,080741) y la tasa de caída de respuestas elegidas (0,5925) sugieren que DPO puede haber introducido preferencias espurias por longitud o degradado respuestas de referencia.
- Riesgo de alucinación: inherente a un modelo de 0,6 mil millones de parámetros; no se han publicado evaluaciones de factualidad.
- Idiomas: no documentados; el comportamiento multilingüe depende del modelo base y del dataset de preferencias, que no está descrito lingüísticamente.
- Contexto: la longitud de contexto no está confirmada en la información disponible; no debe asumirse la del Qwen3 original sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no ofrece garantías de calidad ni de seguridad para dicho uso.
- Dataset y código: la reproducibilidad depende de los repositorios `auditdpo/train` y del proyecto `audit_dpo` en GitHub, cuyas condiciones de uso deben revisarse por separado.
- Sin métricas de benchmarks estándar: no es posible comparar su calidad general con otros modelos a partir de datos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auditdpo/qwen3-0.6b-rand-50-dpo
- Checkpoint SFT base: https://huggingface.co/auditdpo/qwen3-0.6b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Repositorio del proyecto: https://github.com/IvanDobrovolsky/audit_dpo
