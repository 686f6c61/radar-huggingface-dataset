# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-030

## Resumen

Checkpoint intermedio de investigación publicado en Hugging Face por el usuario `hyu-nlp-eva5`, consistente en un ajuste fino por GRPO (Group Relative Policy Optimization) con recompensas estáticas basadas en rúbricas sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El entrenamiento se realizó sobre el conjunto RaR-Medicine (1.500 prompts del dominio médico) durante 30 actualizaciones globales del optimizador de un plan total de 48, con semilla 11 y modo de razonamiento desactivado.

El modelo pertenece a la familia Qwen3 con aproximadamente 4.022 millones de parámetros (4B) y se distribuye como exportación BF16 en formato Transformers/safetensors, además de un directorio `original_checkpoint/` con los pesos originales de veRL/FSDP. Su relevancia es exclusivamente metodológica: forma parte de un experimento comparativo entre rúbricas estáticas y dinámicas (OnlineRubrics), y el propio autor advierte explícitamente de que no es un modelo clínico ni se reclama ninguna capacidad médica o de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No se publican cuantizaciones; pesos en BF16. Compatible con cuantizacion posterior a GGUF/AWQ/GPTQ por parte del usuario, no verificada |
| Idiomas soportados | No disponibles (los metadatos del Hub no declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportacion BF16 Transformers) + checkpoint veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (revision `cdbee75f17c01a7cc42f958dc650907174af0554`) y se ajusta mediante GRPO con recompensas derivadas de rúbricas estáticas (`static_r0_matched`, fuente de recompensa `rar_static_r0_only`). La configuración del experimento incluye: batch global de prompts de 96, 16 rollouts por prompt, tasa de aprendizaje de 5e-06, semilla 11 y modo thinking desactivado. El conjunto de entrenamiento es RaR-Medicine, con 1.500 prompts del dominio médico.

El checkpoint corresponde al paso 30 de un plan de 48 actualizaciones globales del optimizador. El autor indica que se mantiene separado de los checkpoints de OnlineRubrics/rúbricas dinámicas para permitir comparaciones controladas. No se publican estados de optimizador, trainer ni data-loader; el checkpoint completo de reanudación permanece en el sistema interno del autor (Daisy). Se incluye un SHA256 del parámetro original del actor (`06b7361433ead5090f47e33a817ec212525dbb11076ff9f10c0f7d62ae8a92b7`) para trazabilidad.

## Capacidades

- Generación de texto conversacional en el dominio general, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a prompts del dominio médico tras el ajuste con GRPO sobre RaR-Medicine.
- Modo de razonamiento (thinking) desactivado explícitamente en este experimento; las etiquetas think del modelo base no se emplean en el entrenamiento.
- Capacidad de tool calling / function calling: no verificada en este checkpoint; depende del modelo base y no se documenta en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint.
- Capacidades multilingües: no disponibles / no declaradas.
- Visión, audio u otras modalidades: no disponibles (modelo de texto).

## Casos de uso

- Investigación en aprendizaje por refuerzo con rúbricas: sirve como punto de comparación intermedio (paso 30 de 48) frente a checkpoints de rúbricas dinámicas para medir el efecto de la fuente de recompensa en el dominio médico.
- Reproducción de experimentos GRPO: al publicarse la configuración completa (batch, rollouts, LR, semilla, revisión base), permite replicar el entrenamiento y verificar la curva de recompensa en RaR-Medicine.
- Análisis de estabilidad del entrenamiento: al ser un checkpoint intermedio, es útil para estudiar deriva de política, colapso de diversidad o degradación de capacidades generales en pasos tempranos.
- Evaluación de seguridad en dominio sanitario: puede emplearse como caso de estudio de por qué los checkpoints de investigación no deben desplegarse en entornos clínicos, dado el aviso explícito del autor.
- Base para ajuste posterior controlado: al estar en BF16 y ser compatible con Transformers, puede usarse como punto de partida en experimentos de continuación con otras fuentes de recompensa.
- Benchmarking de métodos de RL: comparar recompensas estáticas (`static_r0`) frente a rúbricas online sobre el mismo modelo base y presupuesto de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8 GB para los pesos (4.022 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 10 y 16 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 4 bits (no publicada, estimación): en torno a 2,5-3 GB para pesos, apta para GPU de consumo.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o inferencia de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) en BF16 con batch pequeño; en GPUs de 8-12 GB requeriría cuantización.
- Opciones de despliegue: Transformers (snippet oficial en la model card con `torch_dtype="bfloat16"` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama tras conversión a GGUF (no verificada en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B GRPO RaR-Medicine step 30) | ~4B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación, sin benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial; capacidades generales verificadas por el ecosistema |
| Alternativas de ~4B (p. ej. Llama 3.2 3B Instruct, Gemma 2 2B) | 2-4B | No disponible en esta ficha | Licencias propias (Llama Community, Gemma Terms) | Hugging Face | No comparables directamente por dominio de entrenamiento (médico vs. general) |

La comparación directa con modelos de la misma categoría no está documentada en la información proporcionada; el único comparable natural es su modelo base Qwen3-4B-Instruct-2507.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación: el autor declara explícitamente que no es un modelo clínico ni se reclama capacidad médica o seguridad alguna.
- No apto para producción sanitaria ni para toma de decisiones clínicas.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Qwen3-4B-Instruct-2507 y los del dataset RaR-Medicine.
- Riesgo de alucinación: no evaluado en este checkpoint; el ajuste con GRPO sobre rúbricas estáticas puede reforzar respuestas que satisfacen la rúbrica sin garantizar corrección factual.
- Limitaciones de contexto e idioma: no disponibles; los metadatos del Hub no declaran idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso del autor desaconseja su uso fuera de investigación.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base.
- Estado de reanudación incompleto: no se publican optimizer, trainer ni data-loader; el checkpoint completo permanece en infraestructura interna del autor.
- Descargas y likes en el Hub: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-030
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio referenciado en el snippet de la model card (identificador alternativo): `HYU-NLP-EVAL/qwen3-4b-rar-medicine-static-r0-matched-seed11-step-030` (no verificado como enlace activo en la información disponible)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
