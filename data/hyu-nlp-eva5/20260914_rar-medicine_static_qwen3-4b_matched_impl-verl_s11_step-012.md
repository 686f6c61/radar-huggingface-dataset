# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-012

## Resumen

Este repositorio contiene un checkpoint intermedio de investigación: la política tras 12 actualizaciones globales del optimizador en un experimento de GRPO (Group Relative Policy Optimization) con rúbricas estáticas ("static-rubric") sobre el conjunto de datos RaR-Medicine. El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se entrena con 1.500 prompts del dominio médico, con semilla 11 y un total planificado de 48 pasos de optimización, por lo que este paso 12 representa aproximadamente un cuarto del recorrido previsto.

El interés técnico reside en el método de entrenamiento, no en una capacidad nueva: se compara una variante de recompensa estática ("rar_static_r0_only") frente a checkpoints con rúbricas dinámicas (OnlineRubrics), con el modo de razonamiento desactivado y un batch global de 96 prompts con 16 rollouts por prompt. El modelo base Qwen3-4B-Instruct-2507 aporta una arquitectura transformer densa de 4.022.468.096 parámetros y una ventana de contexto amplia, aunque los metadatos del Hub no detallan la longitud exacta.

Es relevante ahora como material reproducible para estudiar cómo las rúbricas estáticas afectan al comportamiento de un modelo de 4B en un dominio especializado, y como referencia para quienes replican experimentos de RL con veRL/FSDP. El autor advierte explícitamente de que se trata de un checkpoint de investigación intermedio y no de un modelo clínico, sin ninguna afirmación de capacidad médica ni de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el export raiz esta en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (export BF16 de Transformers); checkpoints originales veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507: un transformer denso de 4.022 millones de parámetros. El ajuste se realiza mediante GRPO con rúbricas estáticas, un esquema de recompensa basado en reglas fijas ("rar_static_r0_only") en lugar de rúbricas generadas dinámicamente. La configuración del experimento es: batch global de 96 prompts, 16 rollouts por prompt, tasa de aprendizaje 5e-06, semilla 11, modo de razonamiento desactivado y 1.500 prompts de RaR-Medicine como datos de entrenamiento. El checkpoint corresponde al paso 12 de un plan de 48 actualizaciones globales del optimizador.

El repositorio separa el export de inferencia en BF16 (archivos raíz) del checkpoint exacto de la política en formato veRL/FSDP (`original_checkpoint/`), que incluye tokenizador y configuración. No se publican el estado del optimizador, del entrenador ni del cargador de datos; el checkpoint completo de reanudación permanece en el sistema del autor ("Daisy"). Se incluye el SHA256 de los parámetros originales del actor (`0f1cacfffb02429db7c7f2802d2ceeda9513b355e6b51aaaa8db83c6d788478f`) y la revisión base de Qwen (`cdbee75f17c01a7cc42f958dc650907174af0554`).

## Capacidades

- Generación de texto conversacional en el dominio médico, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a prompts médicos del conjunto RaR-Medicine, con el modo de razonamiento desactivado durante el entrenamiento.
- Capacidades generales de Qwen3-4B-Instruct-2507 (código, matemáticas, multilingüismo), no verificadas ni evaluadas en este checkpoint.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modo de razonamiento está desactivado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modo thinking está explícitamente desactivado.

## Casos de uso

- Investigación en RL con rúbricas: usar este checkpoint como línea base para comparar el efecto de rúbricas estáticas frente a dinámicas en el mismo modelo base y semilla, reproduciendo el experimento descrito en la model card.
- Estudio de la evolución del entrenamiento: analizar el paso 12 frente a los pasos posteriores del plan de 48 para medir cómo evoluciona la política con GRPO a lo largo del tiempo.
- Evaluación de recompensas basadas en reglas: validar si la recompensa "rar_static_r0_only" produce mejoras medibles en prompts médicos de RaR-Medicine sin necesidad de un modelo juez.
- Replicación de pipelines veRL/FSDP: utilizar `original_checkpoint/` para reanudar o auditar el entrenamiento con el mismo estado de política y tokenizador.
- Análisis de seguridad en dominio médico: emplear el checkpoint como caso de estudio de un modelo ajustado en medicina para examinar riesgos de alucinación y sesgos, dado que el autor no reclama ninguna garantía clínica.
- Docencia y formación en RL aplicado: ilustrar el flujo completo de GRPO con export BF16 a Transformers y checkpoint original, incluyendo la separación entre estado de inferencia y estado de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos (4.022 millones de parámetros a 2 bytes), más overhead de activaciones y KV cache; el tamaño del repositorio es de 25,7 GB, lo que incluye el export BF16 y el checkpoint original.
- GPU recomendadas: cualquier GPU con 16 GB o más de VRAM para BF16 (RTX 4090, A100 40/80 GB, H100). Con cuantización a 8 bits o 4 bits podría caber en GPUs consumer de 8-12 GB, aunque no se proporcionan cuantizaciones oficiales.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16 con holgura; en GPUs de 8-12 GB requeriría cuantización no oficial.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` y `device_map="auto"` (ejemplo incluido en la model card); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints del Hub. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + GRPO estático, paso 12) | 4.022 M | No disponible | GRPO con rúbricas estáticas sobre RaR-Medicine | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.022 M | No disponible en esta ficha | Instruct general de Qwen | Apache-2.0 | Hugging Face, ampliamente disponible |
| Checkpoints OnlineRubrics/dynamic-rubric del mismo autor | No disponible | No disponible | GRPO con rúbricas dinámicas | No disponible | Mencionados en la model card, no enlazados |

La comparación directa más útil es con el modelo base Qwen3-4B-Instruct-2507, del que este checkpoint hereda arquitectura, tamaño y licencia; la diferencia es el ajuste con GRPO sobre 1.500 prompts médicos. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación (paso 12 de 48): no representa la política final del experimento y su comportamiento puede ser inestable o incompleto.
- El autor declara explícitamente que no es un modelo clínico y que no se hace ninguna afirmación sobre capacidad médica ni seguridad; no debe usarse en entornos clínicos ni de producción sanitaria.
- Riesgo de alucinación en dominio médico: el ajuste sobre 1.500 prompts no garantiza fiabilidad factual; cualquier salida médica requiere verificación humana.
- Sesgos conocidos: no disponibles; los sesgos del modelo base Qwen3-4B-Instruct-2507 no se documentan en esta información.
- Limitaciones de contexto e idioma: no disponibles en los metadatos; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el propio autor desaconseja el uso clínico y el checkpoint es material de investigación.
- Estado de entrenamiento incompleto: no se publican optimizador, entrenador ni cargador de datos, por lo que no es posible reanudar el entrenamiento exactamente desde este repositorio sin el checkpoint completo en "Daisy".
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni informes independientes de calidad.
- Tamaño del repositorio de 25,7 GB: requiere espacio en disco considerable para descargar tanto el export BF16 como el checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-012
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio alternativo mencionado en la model card (sin enlace directo): HYU-NLP-EVAL/qwen3-4b-rar-medicine-static-r0-matched-seed11-step-012
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
