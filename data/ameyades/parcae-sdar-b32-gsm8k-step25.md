# ameyades/parcae-sdar-b32-gsm8k-step25

## Resumen

Parcae-SDAR (GSM8K step 25) es un ajuste fino derivado de `JetLM/SDAR-1.7B-Chat-b32` mediante GRPO con LoRA en bucle (looped GRPO) sobre el conjunto de entrenamiento de GSM8K. El modelo pertenece a la familia de modelos de difusión por bloques (block-diffusion / dLLM) y no a un transformer autorregresivo convencional: genera texto mediante pasos de denoising sobre bloques de tokens. El autor es `ameyades` y el repositorio se publica en Hugging Face con fecha de creación en diciembre de 2026.

La innovación principal es la incorporación de un LoRA de rango 32 en las capas 14 a 19, aplicado únicamente en pasadas latentes adicionales (extra latent passes), mientras que el backbone de la pasada 0 permanece congelado. Con solo 25 pasos de entrenamiento sobre 7.473 problemas de GSM8K, el modelo eleva la métrica avg@3 del 71,90% (línea base congelada k=0) al 74,70% en el conjunto de test completo de GSM8K (1.319 problemas). Es relevante como demostración de que un ajuste mínimo y selectivo sobre un modelo de difusión por bloques puede mejorar el razonamiento matemático sin modificar los pesos base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Block-diffusion (dLLM) con backbone SDAR y LoRA en bucle en capas 14–19 |
| Parámetros totales | no disponible (el backbone de referencia se denomina SDAR-1.7B, pero el recuento oficial de parámetros del ajuste no está verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre `JetLM/SDAR-1.7B-Chat-b32`, un modelo de difusión por bloques (block-diffusion) que genera secuencias mediante un proceso iterativo de denoising sobre bloques de tokens, en lugar de decodificación autorregresiva token a token. El ajuste introduce un LoRA de rango 32 en las capas 14 a 19 que se activa únicamente en las pasadas latentes adicionales (looped passes), manteniendo congelado el backbone de la pasada 0. Esta configuración se denomina en la model card "looped GRPO".

El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) durante 25 pasos sobre el conjunto de entrenamiento de GSM8K (7.473 problemas), con una tasa de aprendizaje de 2e-5 y un peso de KL de 0,04. No se reportan datos sobre el número de tokens de entrenamiento del backbone original, la composición del dataset base ni si hubo fases previas de RLHF o DPO. El harness de evaluación oficial utiliza bloque de 32 tokens, 32 pasos de denoising, estrategia `low_confidence_dynamic` con umbral 0,90, 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, 3 muestras y extracción estricta de `\boxed{}` con semilla 42.

## Capacidades

- Generación de texto mediante difusión por bloques con decodificación iterativa de denoising.
- Razonamiento matemático de tipo GSM8K, con mejora medible sobre la línea base congelada (74,70% avg@3 frente a 71,90%).
- Conversación: el backbone base (`SDAR-1.7B-Chat-b32`) está etiquetado como "conversational".
- Ajuste mediante GRPO con KL regularizado, orientado a tareas de razonamiento con recompensa verificable.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el ajuste se limita a GSM8K.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de investigación en modelos de difusión por bloques: el modelo sirve como referencia reproducible para estudiar cómo un LoRA en bucle mejora el razonamiento matemático en dLLMs sin reentrenar el backbone, usando el harness oficial con bloque 32 y 32 pasos de denoising.
- Resolución de problemas aritméticos de nivel escolar (GSM8K): el modelo está ajustado específicamente sobre los 7.473 problemas de entrenamiento de GSM8K y alcanza 74,70% avg@3 en el test, por lo que es adecuado para tareas de razonamiento matemático de varios pasos con respuesta final en `\boxed{}`.
- Línea base para experimentos de RL con recompensa verificable: al documentarse el SHA256 del backbone y la configuración exacta de GRPO (lr 2e-5, KL 0,04, 25 pasos), se puede replicar y comparar con otras variantes de ajuste.
- Estudio de eficiencia de ajuste selectivo: permite analizar el efecto de aplicar LoRA solo en las capas 14–19 y solo en pasadas latentes adicionales, comparando con ajustes completos o con LoRA en todas las capas.
- Integración en pipelines de transformers: al publicarse en formato safetensors y con la librería `transformers`, puede cargarse en entornos de evaluación estándar para reproducir las métricas reportadas.
- Análisis de estrategias de decodificación en dLLMs: el harness con `low_confidence_dynamic`, umbral 0,90 y 32 pasos de denoising permite estudiar el compromiso entre calidad y número de pasos de denoising en tareas matemáticas.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| GSM8K (test completo, 1.319 problemas) | avg@3 | 74,70% |
| GSM8K (test completo, 1.319 problemas) | any@3 | 86,88% |
| GSM8K (test completo, 1.319 problemas) | Línea base congelada k=0 (mismo harness) | 71,90% |

Configuración de evaluación: bloque 32, 32 pasos de denoising, `low_confidence_dynamic`, umbral 0,90, 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, 3 muestras, extracción estricta de `\boxed{}`, semilla 42. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 4,1 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La decodificación por difusión con 32 pasos de denoising y bloques de 32 tokens implica un coste computacional distinto al de la generación autorregresiva, pero no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parcae-SDAR (GSM8K step 25) | no disponible (backbone SDAR-1.7B) | no disponible | 74,70% avg@3 | no disponible | Hugging Face |
| SDAR-1.7B-Chat-b32 (base) | ~1,7B (según nombre) | no disponible | 71,90% avg@3 (k=0 congelado) | no disponible | Hugging Face |
| Otros dLLM de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es frente al backbone congelado k=0 en el mismo harness (71,90% avg@3), con una mejora de 2,80 puntos porcentuales. No se dispone de datos comparativos con modelos autorregresivos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado; como modelo de difusión por bloques ajustado solo en GSM8K, no hay evaluación de robustez fuera de ese dominio.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- El ajuste se realizó con solo 25 pasos de GRPO sobre GSM8K; no hay evidencia de generalización a otras tareas matemáticas o de razonamiento.
- El recuento de parámetros no está verificado y el tamaño del repo (4,1 GB) no debe usarse para inferir VRAM ni tamaño real de pesos.
- El modelo depende de un harness de evaluación específico (bloque 32, 32 pasos de denoising, `low_confidence_dynamic`, umbral 0,90); los resultados pueden variar con otras configuraciones de decodificación.
- Al ser un modelo de difusión por bloques, la integración con herramientas de despliegue habituales (vLLM, llama.cpp, Ollama, TGI) no está confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/parcae-sdar-b32-gsm8k-step25
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
