# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-018

## Resumen

Checkpoint intermedio de investigación publicado por el grupo HYU-NLP-EVAL (repositorio `hyu-nlp-eva5`), resultado de un ajuste fino con GRPO sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 en el dominio de medicina. Corresponde al paso 18 de un entrenamiento planificado de 48 actualizaciones globales del optimizador, dentro de un experimento de "static rubric" (rúbrica estática) con recompensa `rar_static_r0_only` sobre el conjunto RaR-Medicine (1.500 prompts, semilla 11). El modelo tiene 4.022.468.096 parámetros en pesos BF16 y se distribuye en formato safetensors compatible con Transformers.

Su relevancia es metodológica más que de producto: sirve para comparar la variante de rúbrica estática frente a variantes de rúbrica dinámica (OnlineRubrics) en el mismo presupuesto de entrenamiento. El autor declara explícitamente que es un checkpoint de investigación y no un modelo clínico, sin ninguna garantía de capacidad médica ni de seguridad. La licencia es Apache 2.0 y el pensamiento (thinking) está desactivado durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajuste fino con GRPO sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (export BF16 en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (export BF16 de Transformers) y checkpoint original veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (revisión base `cdbee75f17c01a7cc42f958dc650907174af0554`) y se ajusta con GRPO (Group Relative Policy Optimization) usando una rúbrica estática como fuente de recompensa (`rar_static_r0_only`). El entrenamiento se realizó sobre el conjunto RaR-Medicine con 1.500 prompts, semilla 11, batch global de prompts de 96, 16 rollouts por prompt y una tasa de aprendizaje de 5e-06. El modo thinking está desactivado.

El checkpoint corresponde al paso 18 de un total planificado de 48 actualizaciones globales del optimizador, por lo que es un estado intermedio y no el resultado final del experimento. El método se etiqueta como `static_r0_matched` y se mantiene separado de los checkpoints de rúbrica dinámica (OnlineRubrics). El repositorio incluye el export BF16 para inferencia en la raíz y el checkpoint original veRL/FSDP con tokenizer y configuración en `original_checkpoint/`; el estado del optimizador, del trainer y del data loader no se publica.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas heredados del modelo base (idiomas exactos no disponibles).
- Razonamiento y respuesta a prompts del dominio médico, según el ajuste con RaR-Medicine (sin garantía de corrección clínica).
- Modo thinking desactivado en el entrenamiento; no se documenta soporte de etiquetas think en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (heredado potencialmente del base, no verificado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Investigación en aprendizaje por refuerzo: comparar la rúbrica estática (`static_r0_matched`) frente a variantes dinámicas (OnlineRubrics) bajo el mismo presupuesto de entrenamiento y semilla, usando este checkpoint como punto de control intermedio (paso 18 de 48).
- Reproducción de experimentos GRPO: el repositorio conserva el checkpoint original veRL/FSDP y los hiperparámetros (batch 96, 16 rollouts, lr 5e-06, semilla 11) para reanudar o auditar el entrenamiento.
- Evaluación de rúbricas como recompensa: analizar cómo evoluciona la política a lo largo de los pasos de optimización en un dominio acotado (medicina) con 1.500 prompts.
- Estudio de estabilidad del ajuste fino con RL: inspeccionar el comportamiento de un modelo de 4B parámetros tras 18 actualizaciones globales con una tasa de aprendizaje baja (5e-06).
- Desarrollo de pipelines de evaluación de modelos médicos: usar el checkpoint como baseline intermedio en baterías de evaluación de QA médica, siempre con supervisión humana y sin uso clínico.
- Integración en entornos de inferencia estándar: al ser un export BF16 de Transformers con safetensors, puede cargarse con `AutoModelForCausalLM` y servirse con TGI o endpoints compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4.022 M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, alrededor de 10-12 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3,5 GB (cuantizaciones no publicadas, requieren conversión propia).
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia cómoda en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización, en GPUs de 8-12 GB.
- Opciones de despliegue: Transformers (carga directa con `AutoModelForCausalLM`), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + GRPO RaR-Medicine, paso 18) | 4.022 M | no disponible | Apache 2.0 | Checkpoint intermedio de investigación, sin benchmarks publicados |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 M | no disponible | Apache 2.0 | Modelo base instructivo; referencia directa del ajuste |
| Otros checkpoints del mismo experimento (OnlineRubrics / dinámicos) | ~4.000 M | no disponible | Apache 2.0 | Variante comparativa del mismo grupo, no publicada en esta ficha |

No se dispone de datos de rendimiento para comparar numéricamente con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 18 de 48): no representa el resultado final del entrenamiento y su comportamiento puede ser inestable.
- El autor declara explícitamente que no es un modelo clínico y que no se hace ninguna afirmación sobre capacidad médica o seguridad; no debe usarse en entornos sanitarios reales.
- Riesgo de alucinación inherente a modelos de 4B parámetros, potencialmente acentuado en dominio médico.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los del modelo base Qwen3-4B-Instruct-2507.
- Idiomas soportados no especificados; el entrenamiento se realizó sobre un dataset de medicina (RaR-Medicine) sin detalle de composición lingüística.
- Longitud de contexto no documentada en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación y la ausencia de garantías desaconsejan su despliegue en producción sin evaluación adicional.
- No se publican el estado del optimizador, del trainer ni del data loader; la reanudación completa del entrenamiento requiere el checkpoint original en el entorno del autor ("Daisy").
- El repositorio ocupa 25,7 GB, lo que incluye el checkpoint original veRL/FSDP además del export BF16.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-018
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio alternativo citado en la model card: https://huggingface.co/HYU-NLP-EVAL/qwen3-4b-rar-medicine-static-r0-matched-seed11-step-018
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
