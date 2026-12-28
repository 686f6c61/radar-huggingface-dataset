# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-003

## Resumen

Checkpoint intermedio de investigación publicado por `hyu-nlp-eva5` (HYU-NLP-EVAL), resultado de un ajuste fino con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Se trata del paso 3 de un entrenamiento planificado de 48 actualizaciones globales del optimizador, dentro de un experimento denominado `static_r0_matched` con recompensa estática (`rar_static_r0_only`) sobre el conjunto de datos RaR-Medicine (1.500 prompts de dominio médico).

El modelo tiene 4.022.468.096 parámetros en precisión completa, emplea arquitectura transformer densa (familia Qwen3) y se distribuye en formato safetensors compatible con `transformers`. El entrenamiento se realizó con el modo de razonamiento desactivado ("thinking: disabled"), batch global de 96 prompts, 16 rollouts por prompt y tasa de aprendizaje 5e-6, con semilla 11.

Su relevancia es estrictamente metodológica: sirve para comparar la variante de rúbrica estática frente a checkpoints de rúbrica dinámica (OnlineRubrics) en el mismo dominio. El propio autor advierte de que no es un modelo clínico ni se hace ninguna afirmación sobre capacidad médica o seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), sin mezcla de expertos |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible; el export raiz se publica en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (export BF16 para transformers); checkpoint original veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`), un transformer denso de aproximadamente 4.000 millones de parámetros. Sobre esa política se aplica un ajuste con GRPO, un algoritmo de optimización por política con recompensas por grupo, en el que se generan 16 rollouts por prompt y se compara su recompensa relativa dentro del grupo. La fuente de recompensa es una rúbrica estática (`static_r0_matched`, `rar_static_r0_only`), entrenada sobre 1.500 prompts del dataset RaR-Medicine en el dominio de medicina.

Los hiperparámetros publicados son: batch global de prompts de 96, 16 rollouts por prompt, tasa de aprendizaje 5e-6, semilla 11 y modo de razonamiento desactivado. Este checkpoint corresponde al paso 3 de 48 actualizaciones globales del optimizador, por lo que representa un estado muy temprano del entrenamiento. El repositorio incluye el export BF16 para inferencia en la raíz y el checkpoint exacto de política veRL/FSDP en `original_checkpoint/`; el estado del optimizador, del entrenador y del cargador de datos no se publica.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas heredados del modelo base (idiomas concretos no disponibles).
- Razonamiento y respuesta a prompts de dominio médico, aunque sin garantía de calidad clínica.
- Capacidad de seguir instrucciones heredada de Qwen3-4B-Instruct-2507.
- Modo de razonamiento desactivado durante el entrenamiento ("thinking: disabled"); no se documenta soporte de etiquetas think en este checkpoint.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo: servir como punto de comparación (paso 3) frente a checkpoints de rúbrica dinámica (OnlineRubrics) para medir el efecto de la fuente de recompensa en el mismo dominio y semilla.
- Reproducibilidad experimental: el checkpoint veRL/FSDP incluido en `original_checkpoint/` permite reanudar o auditar el entrenamiento con los mismos hiperparámetros (batch 96, 16 rollouts, lr 5e-6, semilla 11).
- Análisis de dinámica temprana de GRPO: al ser el paso 3 de 48, permite estudiar cómo evolucionan las respuestas del modelo en las primeras actualizaciones del optimizador.
- Evaluación de rúbricas estáticas: útil para validar pipelines de recompensa `rar_static_r0_only` antes de escalar a entrenamientos completos.
- Estudio de deriva respecto al modelo base: comparar las salidas de este checkpoint con Qwen3-4B-Instruct-2507 para cuantificar el impacto de 3 pasos de GRPO en medicina.
- Docencia y formación en RLHF/GRPO: ejemplo real de exportación de checkpoints intermedios con separación entre pesos de inferencia (BF16) y checkpoint de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos, más overhead de KV cache y activaciones; en torno a 10-12 GB en la práctica.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB; en 4 bits: aproximadamente 3-4 GB (cuantizaciones no publicadas, pero aplicables con herramientas estándar sobre el base Qwen3-4B).
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con batch alto; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en BF16 con batch pequeño.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16, y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: transformers (compatible con text-generation-inference y endpoints compatibles según los tags del Hub), vLLM, llama.cpp y Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + GRPO paso 3) | 4,02 B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | No disponible en esta ficha | Benchmarks públicos del autor (no incluidos aquí) | Apache 2.0 | Hugging Face |
| Otros checkpoints `static_r0_matched` del mismo autor | 4,02 B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |

La comparación con modelos de la misma categoría (4B densos de instrucción) no se puede completar con datos de la información disponible.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación (paso 3 de 48): no representa el estado final del entrenamiento y su calidad es previsiblemente inestable.
- El autor declara explícitamente que no es un modelo clínico y que no se hace ninguna afirmación de capacidad médica ni de seguridad.
- Riesgo de alucinación en contenido médico: el ajuste sobre RaR-Medicine no garantiza precisión factual ni ausencia de recomendaciones peligrosas.
- Sesgos conocidos: no disponibles; hereda los del modelo base Qwen3-4B-Instruct-2507.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial según sus términos, pero el estado experimental del checkpoint desaconseja su uso en producción.
- El estado del optimizador, entrenador y cargador de datos no se publica, lo que limita la reanudación exacta del entrenamiento.
- El repositorio ocupa 25,7 GB, lo que implica descargas pesadas para un modelo de 4B.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-003
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
