# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-043

## Resumen

Este repositorio contiene un checkpoint intermedio de investigación del modelo Qwen3-4B-Instruct-2507, ajustado mediante GRPO (Group Relative Policy Optimization) con una recompensa de rúbrica estática sobre el conjunto de datos RaR-Medicine (1.500 prompts del dominio médico). El entrenamiento corresponde al paso 43 de un total planificado de 48 actualizaciones globales del optimizador, con semilla 11 y modo de razonamiento desactivado.

El modelo pertenece a la familia Qwen3 de Alibaba, con 4.000 millones de parámetros y una arquitectura transformer densa. Su relevancia es exclusivamente metodológica: forma parte de un experimento controlado (`static_r0_matched`) que compara recompensas de rúbrica estáticas frente a variantes dinámicas (OnlineRubrics). No es un modelo clínico ni se publican afirmaciones de capacidad o seguridad médica.

El repositorio incluye una exportación en BF16 para inferencia con Transformers y el checkpoint original de veRL/FSDP en el directorio `original_checkpoint/`. El tamaño total del repositorio es de 25,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (exportacion de inferencia); no se documentan otras |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); checkpoint veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`), un transformer denso de 4.000 millones de parámetros. El ajuste se realizó con GRPO, un algoritmo de optimización de política con recompensas relativas por grupo, usando un lote global de 96 prompts y 16 rollouts por prompt. La tasa de aprendizaje fue de 5e-06 y la semilla 11.

La recompensa proviene exclusivamente de una rúbrica estática (`rar_static_r0_only`) sobre RaR-Medicine (1.500 prompts médicos). El modo de razonamiento (etiquetas think) está desactivado durante el entrenamiento. No se documentan datos sobre número total de tokens de entrenamiento, composición del dataset ni técnicas adicionales como RLHF o DPO. El checkpoint publicado corresponde al paso 43 de 48 actualizaciones globales del optimizador; el estado del optimizador, entrenador y cargador de datos no se publica.

## Capacidades

- Generación de texto conversacional en el dominio médico, heredada del modelo base Qwen3-4B-Instruct-2507.
- Ajuste específico mediante GRPO con recompensa de rúbrica estática sobre 1.500 prompts médicos.
- Modo de razonamiento (etiquetas think) desactivado en este checkpoint.
- Capacidades de tool calling, agentes, visión o audio: no documentadas en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo: el checkpoint sirve como punto de comparación frente a variantes con rúbricas dinámicas (OnlineRubrics) para evaluar el efecto de la recompensa estática en el ajuste de políticas.
- Reproducción de experimentos GRPO: permite replicar el paso 43 de un run con semilla 11, lote de 96 prompts y 16 rollouts por prompt, útil para estudios de reproducibilidad.
- Análisis de dominios especializados: al estar ajustado sobre RaR-Medicine, puede emplearse para estudiar cómo el ajuste con recompensas de rúbrica afecta a respuestas en el dominio médico.
- Evaluación de checkpoints intermedios: permite comparar el rendimiento en el paso 43 frente a pasos anteriores o posteriores del mismo run.
- Desarrollo de pipelines de evaluación de recompensas: el modelo puede integrarse como política de referencia en entornos de evaluación de rúbricas estáticas.
- Estudio de desactivación del modo de razonamiento: al tener las etiquetas think desactivadas, es útil para analizar el impacto de suprimir el razonamiento explícito en tareas médicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB para los pesos (4.000 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 16 GB para contexto moderado.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en BF16; GPUs consumer de 16 GB o más pueden ser suficientes con cuantización.
- Cabe en GPU consumer: sí, en tarjetas con 16 GB o más en BF16; con cuantización de 8 o 4 bits podría caber en 8-12 GB, aunque no se documentan formatos cuantizados en el repositorio.
- Opciones de despliegue: Transformers (código de ejemplo en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + GRPO RaR-Medicine) | 4.000 M | No disponible | Apache 2.0 | Hugging Face (repo de investigación) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.000 M | No disponible | Apache 2.0 | Hugging Face |
| Variantes OnlineRubrics del mismo experimento | 4.000 M | No disponible | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (paso 43 de 48), no un modelo final ni un modelo clínico.
- No se hace ninguna afirmación de capacidad médica ni de seguridad clínica; no debe usarse en entornos clínicos reales.
- Sesgos conocidos: no documentados, pero hereda los del modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte explícitamente de que no es un modelo clínico.
- El estado del optimizador, entrenador y cargador de datos no se publica, lo que limita la reproducibilidad completa del run.
- El modo de razonamiento (etiquetas think) está desactivado, lo que puede afectar al rendimiento en tareas que requieran razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-043
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio alternativo citado en la model card: https://huggingface.co/HYU-NLP-EVAL/qwen3-4b-rar-medicine-static-r0-matched-seed11-step-043
