# fzkun/mini-qwen4-moe-160m

## Resumen

Mini-Qwen4-MoE-160M es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el usuario fzkun como una reproducción a escala reducida de la arquitectura Qwen4-35B-A3B. Con 183.987.171 parámetros totales y 76,67 millones activos por token, el modelo se entrena desde cero sobre una única GPU NVIDIA A100-SXM4-40GB, lo que lo convierte en un ejercicio de destilación arquitectónica más que en un modelo de producción. Emplea la clase `Qwen4MoeForCausalLM` y requiere `transformers >= 5.27.0`.

La relevancia del modelo reside en su arquitectura híbrida: combina 9 capas de Gated DeltaNet (atención lineal) con 3 capas de QSA Full Attention con QKNorm, siguiendo una proporción 3:1. Incorpora 16 expertos enrutados con Top-2 más un experto compartido, GatedResidual con Hyper-Connections y Per-Layer N-gram Embeddings (PLE) en la capa 2. Es un banco de pruebas para investigar eficiencia de MoE y atención híbrida a bajo coste computacional.

El modelo se distribuye bajo licencia Apache 2.0, soporta chino e inglés, y se publica en cuatro ramas de entrenamiento (pretrain, sft, dpo y main) con métricas documentadas de cada etapa. Su tamaño reducido y su tokenizador de 6.400 tokens lo hacen adecuado para experimentación y despliegue en hardware de consumo, no para tareas de producción exigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + QSA Full Attention, proporción 3:1), 12 capas, GatedResidual (Hyper-Connections) |
| Parametros totales | 183.987.171 (179,89M según model card) |
| Parametros activos | 76,67M (expertos enrutados 117,96M + PLE 23,06M) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseño de transformer híbrido con 12 capas organizadas en proporción 3:1: nueve capas de Gated DeltaNet (mecanismo de atención lineal con estado recurrente) y tres capas de QSA Full Attention con QKNorm. La capa MoE contiene 16 expertos enrutados con activación Top-2 más un experto compartido, lo que resulta en 76,67M parámetros activos sobre 179,89M totales. Incorpora GatedResidual con Hyper-Connections (hc_count=4, hc_lowrank=80) y Per-Layer N-gram Embeddings (PLE) en la capa 2, con un vocabulario de 6.400 tokens.

El entrenamiento se realizó desde cero en una sola A100-SXM4-40GB con el dataset MiniMind-3, en cuatro etapas: pretrain (500M tokens únicos, val_loss 1,5627, val_ppl 4,77), SFT completo (600k diálogos, seq=768, val_loss 1,2146, val_ppl 3,37), DPO (17.166 pares, win_rate 63,28%, mean_margin +0,1797) y GRPO/CISPO (600 × 4 rollouts, mean_reward +0,6484). El pretrain reporta 0 expertos muertos y Distinct-4 de 0,948, lo que indica buena diversidad de generación y enrutamiento sano de los expertos.

## Capacidades

- Generación de texto conversacional en chino e inglés mediante plantilla de chat (`apply_chat_template`).
- Razonamiento básico y respuesta a instrucciones tras las etapas de SFT, DPO y GRPO/CISPO.
- Alineación con preferencias humanas mediante DPO (win_rate del 63,28% frente a la referencia de SFT).
- Optimización por refuerzo con GRPO/CISPO (mean_reward +0,6484).
- Enrutamiento MoE con Top-2 sobre 16 expertos más experto compartido, sin expertos muertos en pretrain.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Experimentación académica con arquitecturas MoE: el modelo sirve para estudiar el comportamiento de 16 expertos con Top-2 y un experto compartido en un presupuesto de 40GB de VRAM, permitiendo reproducir ablaciones de enrutamiento sin infraestructura de datacenter.
- Investigación en atención híbrida: la combinación 3:1 de Gated DeltaNet y QSA Full Attention permite medir el impacto de la atención lineal frente a la atención completa en tareas de modelado de lenguaje con contexto moderado.
- Pruebas de alineación y DPO a pequeña escala: con 17.166 pares de preferencia documentados, es un banco de pruebas para comparar recetas de DPO y GRPO/CISPO en modelos de menos de 200M de parámetros.
- Generación de texto conversacional en chino e inglés: el modelo responde a instrucciones multi-turno mediante su plantilla de chat, adecuado para demos y prototipos de asistentes en entornos controlados.
- Docencia y formación: su tamaño permite ejecutarlo en una GPU de consumo y explicar en clase el funcionamiento interno de un MoE (enrutamiento, expertos compartidos, PLE) con código abierto y recetas de entrenamiento publicadas.
- Desarrollo de pipelines de evaluación de modelos pequeños: al publicar métricas por etapa (val_loss, val_ppl, Distinct-4, win_rate), sirve como referencia para validar herramientas de evaluación automática de LLM.
- Base para fine-tuning específico de dominio: con licencia Apache 2.0 y pesos safetensors, se puede ajustar sobre datos propios en chino o inglés para tareas acotadas de clasificación o generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente reporta métricas internas de entrenamiento:

| Etapa | Métrica | Valor |
|---|---|---|
| Pretrain | val_loss | 1,5627 |
| Pretrain | val_ppl | 4,77 |
| Pretrain | Distinct-4 | 0,948 |
| Pretrain | Expertos muertos | 0 |
| SFT | val_loss | 1,2146 |
| SFT | val_ppl | 3,37 |
| SFT | Distinct-4 | 0,939 |
| DPO | win_rate | 63,28% |
| DPO | mean_margin | +0,1797 |
| GRPO/CISPO | mean_reward | +0,6484 |
| GRPO/CISPO | Distinct-4 | 0,895 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en bfloat16 (183,99M parámetros × 2 bytes), más overhead de activaciones y caché KV; holgado por debajo de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA A100-SXM4-40GB, pero la inferencia cabe en GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (requiere versión >= 5.27.0 por la clase `Qwen4MoeForCausalLM`); compatible con `device_map="auto"`. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible de forma confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-Qwen4-MoE-160M | 183,99M | 76,67M | no disponible | Apache 2.0 | Hugging Face |
| MiniMind (referencia del dataset) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B (modelo original) | 35B (aproximado por nombre) | 3B (aproximado por nombre) | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (modelos MoE de menos de 200M de parámetros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de escala reducida (menos de 200M de parámetros): su capacidad de razonamiento, conocimiento factual y coherencia en contextos largos es muy inferior a la de modelos de miles de millones de parámetros.
- Vocabulario limitado a 6.400 tokens: reduce la cobertura léxica y puede degradar la tokenización de texto fuera de los dominios del dataset MiniMind-3.
- Idiomas soportados únicamente chino e inglés; no se garantiza un rendimiento aceptable en castellano ni en otras lenguas.
- Longitud de contexto no documentada: no se debe asumir una ventana amplia para conversaciones multi-turno largas.
- Riesgo de alucinación elevado por el tamaño y el volumen de entrenamiento (500M tokens de pretrain), muy por debajo de los estándares actuales.
- Sesgos potenciales heredados del dataset MiniMind-3 y de los datos de preferencia (DPO) y refuerzo (GRPO/CISPO); no se documenta ninguna mitigación.
- Sin benchmarks estándar publicados: no hay evidencia externa de calidad más allá de las métricas internas de validación.
- Requiere `transformers >= 5.27.0`, una versión muy reciente que puede limitar la compatibilidad con tooling existente.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de evaluaciones de seguridad y robustez desaconseja su despliegue en producción sin auditoría previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fzkun/mini-qwen4-moe-160m
- Repositorio de código y recetas de entrenamiento: https://github.com/fzkun/mini-qwen4
- Modelo original de referencia (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B (según la model card)
- Dataset MiniMind-3: no disponible enlace directo en la información proporcionada
