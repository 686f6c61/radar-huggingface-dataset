# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-009

## Resumen

Este repositorio contiene un checkpoint intermedio de un experimento de investigación sobre aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) aplicado al dominio de la medicina. El modelo parte de `Qwen/Qwen3-4B-Instruct-2507` y se ha entrenado durante 9 actualizaciones globales del optimizador sobre 1.500 prompts del conjunto RaR-Medicine, con una recompensa de tipo "rubric estática" (static-rubric, etiqueta `rar_static_r0_only`). El autor es `hyu-nlp-eva5` (identificado en la model card como HYU-NLP-EVAL).

Se trata de un artefacto de investigación claramente marcado como no clínico y sin garantías de seguridad ni de capacidad médica. Su interés radica en documentar la metodología de entrenamiento (GRPO con 96 prompts por batch global, 16 rollouts por prompt, learning rate 5e-06, sin modo de razonamiento activado) y en servir de referencia para comparar variantes estáticas frente a variantes dinámicas de rúbricas de recompensa.

El repositorio ocupa 25,7 GB e incluye una exportación en BF16 para inferencia con Transformers en la raíz y un directorio `original_checkpoint/` con los pesos exactos de veRL/FSDP y su tokenizer/configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), inferida del modelo base |
| Parametros totales | 4B (según el modelo base Qwen3-4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (exportación en BF16; el modelo base soporta las cuantizaciones habituales de Qwen3, pero no se documenta aquí) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (exportación BF16 en la raíz) y checkpoint veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo es un fine-tuning por RL del modelo base `Qwen/Qwen3-4B-Instruct-2507` (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`), por lo que hereda la arquitectura Transformer decoder-only de Qwen3 con 4B parámetros. No se documentan cambios estructurales respecto al base.

El entrenamiento emplea GRPO con recompensa basada en rúbrica estática (`static_r0_matched`, fuente de recompensa `rar_static_r0_only`). Hiperparámetros documentados: 1.500 prompts de RaR-Medicine, seed 11, batch global de prompts de 96, 16 rollouts por prompt, learning rate 5e-06, modo de razonamiento desactivado y un total planificado de 48 actualizaciones globales del optimizador, de las cuales este checkpoint corresponde al paso 9. El entrenamiento se realizó con veRL/FSDP; el estado del optimizador, del trainer y del data-loader no se publica. Se incluye el SHA256 de los parámetros originales del actor (`1203096f75fa080af67a99db6da07767f6fb58410a5c8a3ede461bf27db460cb`) para trazabilidad.

## Capacidades

- Generación de texto conversacional en el dominio médico, heredada del modelo base Qwen3-4B-Instruct.
- Razonamiento y matemáticas básicas propias de un modelo de 4B, aunque el modo de razonamiento está desactivado durante el entrenamiento.
- Generación de código y soporte de tool calling/función: heredados del base, no verificados en este checkpoint.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- No se declara soporte de visión, audio ni modo de pensamiento extendido.
- El checkpoint es intermedio (paso 9 de 48) y no se ha validado su rendimiento final.

## Casos de uso

- Investigación sobre métodos de RL con rúbricas estáticas: permite reproducir y comparar la evolución del policy en el paso 9 frente a checkpoints dinámicos (OnlineRubrics) y frente al modelo base, usando el SHA256 y los hiperparámetros documentados.
- Estudio de ablaciones de recompensa: al fijar `rar_static_r0_only` y el seed 11, el checkpoint sirve como punto de control para analizar el efecto de la rúbrica estática en el dominio médico sin confundirlo con variantes dinámicas.
- Evaluación de dominios médicos en entornos de laboratorio: útil para medir cómo evoluciona la calidad de respuestas médicas con GRPO sobre RaR-Medicine, siempre fuera de producción clínica.
- Reproducción de pipelines veRL/FSDP: el directorio `original_checkpoint/` permite reanudar el entrenamiento con el mismo framework y tokenizer.
- Análisis de deriva de capacidades generales: al partir de Qwen3-4B-Instruct-2507, se puede medir cuánto se degradan o mejoran tareas generales (código, matemáticas, conversación) tras 9 pasos de RL específicos de dominio.
- Docencia y formación en RLHF/GRPO: ejemplo real de un experimento con hiperparámetros completos (batch 96, 16 rollouts, lr 5e-06) para ilustrar el flujo de entrenamiento con veRL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 8-9 GB para pesos de 4B más overhead de activaciones y KV cache; con cuantización de 4 bits podría bajar a unos 3-4 GB, aunque no se documentan cuantizaciones para este checkpoint.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia en BF16 con margen.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) siempre que se gestione el contexto.
- Opciones de despliegue: Transformers (documentado en la model card), text-generation-inference y endpoints compatibles (según tags); vLLM, llama.cpp u Ollama no están documentados explícitamente para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (step-009) | 4B | No disponible | apache-2.0 | Fine-tuning GRPO intermedio sobre RaR-Medicine, modo de razonamiento desactivado |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en la información | apache-2.0 | Modelo base sin ajuste de RL específico de dominio |
| Otros checkpoints del mismo experimento (pasos distintos, variantes dinámicas) | 4B | No disponible | apache-2.0 | Mismo pipeline, distinto paso o tipo de rúbrica |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (paso 9 de 48 planificados); no representa el resultado final del entrenamiento.
- La model card declara explícitamente que no es un modelo clínico y que no se hace ninguna afirmación de capacidad médica ni de seguridad.
- Riesgo de alucinación en contenido médico: inherente a un modelo de 4B ajustado sobre un dominio sensible y sin validación clínica.
- Sesgos: no documentados; heredados del modelo base y de los 1.500 prompts de RaR-Medicine.
- Limitaciones de idioma y contexto: no documentadas; dependen del modelo base.
- Licencia apache-2.0 permite uso comercial, pero el autor desaconseja implícitamente el uso clínico por la ausencia de garantías.
- El estado del optimizador, trainer y data-loader no se publica, lo que limita la reanudación exacta del entrenamiento.
- El tamaño del repositorio (25,7 GB) incluye el checkpoint veRL/FSDP completo, no solo la exportación BF16.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-009
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
