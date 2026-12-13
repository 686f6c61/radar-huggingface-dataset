# LucyShashank/grpo-paper_base_grpo-qwen2.5-3b-instruct-gsm8k

## Resumen

El modelo `LucyShashank/grpo-paper_base_grpo-qwen2.5-3b-instruct-gsm8k` es un checkpoint de ajuste fino supervisado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen2.5-3B-Instruct. Lo publica el usuario LucyShashank como artefacto derivado de su herramienta GRPO-Composer, un pipeline de entrenamiento con refuerzo (RLVR, reinforcement learning with verifiable rewards) orientado a la mejora del razonamiento matemático en tareas de tipo GSM8K. Se trata, por tanto, de un modelo de investigación más que de un producto final: su interés radica en servir como referencia reproducible de un experimento de RL sobre un transformer de 3.400 millones de parámetros.

El checkpoint se ha generado automáticamente al completar el entrenamiento (116 de 116 pasos), con el conjunto de datos predefinido `gsm8k` y la variante `paper_base_grpo`. La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso, con 3.397.103.616 parámetros totales según los safetensors del repositorio y una ventana de contexto de 32.768 tokens heredada del modelo base. No incorpora innovaciones arquitectónicas propias; el valor añadido está en el proceso de alineamiento por refuerzo.

La relevancia actual del modelo es acotada y de carácter metodológico: permite inspeccionar el efecto de GRPO con recompensas verificables sobre un modelo pequeño de instrucciones, comparar métricas de entrenamiento (entropía, KL, pérdida de política, longitud media de respuesta) y reproducir el experimento. No está pensado para despliegues en producción sin una evaluación adicional, y su licencia no está declarada explícitamente en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct; no verificada en la model card) |
| Tipos de cuantizacion | No disponible en el repo; compatible con cuantizaciones estándar de Qwen2 (GGUF, AWQ, GPTQ) mediante conversión externa |
| Idiomas soportados | No disponible (heredados del modelo base Qwen2.5, que soporta multiples idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16), config.json, tokenizer.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso con atención de múltiples cabeceras, RoPE y las optimizaciones habituales de la familia Qwen2. No se introducen cambios estructurales: el checkpoint publicado es el resultado de un ajuste fino con refuerzo sobre ese modelo base. El entrenamiento se realizó con GRPO-Composer, que internamente utiliza `verl` como framework de RL y aplica RLVR con recompensas verificables sobre el dataset GSM8K (problemas de aritmética de primaria con respuesta numérica comprobable). La variante se denomina `paper_base_grpo`, lo que sugiere una configuración de referencia sin modificaciones adicionales sobre el algoritmo GRPO.

El entrenamiento completó 116 pasos. En el último snapshot de métricas, la entropía de la política (`actor/entropy`) era de 0,228058, la pérdida KL (`actor/kl_loss`) de 0,0297344 y la pérdida de política (`actor/pg_loss`) de 0,000302042. La recompensa media del crítico (`critic/score/mean`) alcanzó 0,929688 y la longitud media de respuesta se situó en 283,191 tokens. En validación, la recompensa media@1 sobre GSM8K (`val-core/openai/gsm8k/reward/mean@1`) fue de 0,869598. El repositorio incluye además `training_metrics.csv` con el registro paso a paso y el directorio `_composer_resume/` con estado de dataloader y RNG para reanudar el entrenamiento a mitad de época.

## Capacidades

- Generación de texto conversacional en formato instrucción, heredada de Qwen2.5-3B-Instruct.
- Razonamiento matemático de tipo GSM8K: el ajuste con RLVR está específicamente orientado a mejorar la precisión en problemas aritméticos con respuesta verificable.
- Razonamiento multi-paso con cadenas de pensamiento, fomentado por el entrenamiento con recompensas sobre la respuesta final.
- Generación de código y tareas generales de instrucción, en la medida en que el modelo base las soporta (no reforzadas por este ajuste).
- Soporte multilingüe heredado del modelo base (no documentado en la model card).
- Compatibilidad con text-generation-inference y endpoints compatible, según los tags del repositorio.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Evaluación de recetas de RL: el checkpoint sirve para reproducir y comparar el efecto de GRPO con recompensas verificables sobre un modelo de 3B, usando `training_metrics.csv` como referencia de curvas de entrenamiento.
- Investigación en RLVR: permite estudiar cómo evolucionan entropía, KL y longitud de respuesta durante el ajuste, y contrastarlo con variantes del mismo pipeline GRPO-Composer.
- Tutoría de matemáticas de primaria: el modelo está entrenado para resolver problemas GSM8K y puede emplearse en un prototipo de asistente que explique la resolución paso a paso, con validación automática de la respuesta numérica.
- Generación de datos sintéticos matemáticos: útil para producir pares pregunta-respuesta verificables que alimenten otros pipelines de entrenamiento, dado su ajuste específico en GSM8K.
- Baseline en experimentos de alineamiento: sirve como punto de comparación frente a modelos ajustados con DPO, PPO u otras variantes de RL sobre la misma base Qwen2.5-3B.
- Despliegue ligero en entornos de investigación: con 3.4B parámetros puede ejecutarse en una GPU de consumo para pruebas internas, siempre que se valide su comportamiento fuera del dominio GSM8K.
- Estudio de degradación fuera de dominio: permite medir si el ajuste con RL sobre GSM8K afecta a capacidades generales del modelo base (código, conversación abierta).

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las métricas internas del entrenamiento y la recompensa de validación en GSM8K. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K con protocolo oficial de evaluación.

| Metrica | Valor |
|---|---|
| `val-core/openai/gsm8k/reward/mean@1` | 0,869598 |
| `critic/score/mean` | 0,929688 |
| `actor/entropy` | 0,228058 |
| `actor/kl_loss` | 0,0297344 |
| `actor/pg_loss` | 0,000302042 |
| `response_length/mean` | 283,191 tokens |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos similares.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 6,8 GB solo para los pesos (3,4B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomiendan 12-16 GB para contextos moderados.
- Cuantización a 8 bits: en torno a 3,5-4 GB de pesos; a 4 bits, alrededor de 2 GB, lo que permite ejecución en GPU de consumo.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con contexto amplio; RTX 4060 Ti 16 GB o superiores para cuantizaciones de 8/4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización de 4/8 bits; en bf16 se recomienda 16 GB o más.
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained`), vLLM (soportado según la model card), text-generation-inference (tag presente) y, previa conversión a GGUF, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-paper_base_grpo-qwen2.5-3b-instruct-gsm8k | 3,4B | 32.768 (heredado) | GRPO + RLVR sobre GSM8K | No disponible | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,1B | 32.768 | SFT + alineamiento de Qwen | Apache 2.0 (modelo base) | Hugging Face, vLLM, TGI |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,6B | 4.096 | Ajuste específico en matemáticas | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,8B | 32.768 | Destilación de razonamiento | MIT | Hugging Face |

La comparación directa con el modelo base Qwen2.5-3B-Instruct es la más informativa: el checkpoint aquí descrito añade un ajuste con RL sobre GSM8K, pero no documenta mejoras verificadas fuera de ese dominio ni una licencia clara para uso comercial.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y al modelo base (Qwen2.5-3B-Instruct, Apache 2.0).
- Modelo de investigación: el ajuste está orientado exclusivamente a GSM8K; su comportamiento en otros dominios (código, conversación abierta, tareas multilingües) no está evaluado y puede degradarse respecto al modelo base.
- Riesgo de sobreajuste al formato de respuesta de GSM8K: la longitud media de respuesta (283 tokens) y la recompensa alta en validación sugieren un ajuste fuerte a ese estilo.
- Riesgo de alucinación: como todo modelo de 3B, puede generar razonamientos plausibles pero incorrectos, especialmente fuera de problemas aritméticos verificables.
- Sesgos: no documentados; heredados del corpus de entrenamiento del modelo base Qwen2.5.
- Idiomas: no se especifican en la model card; se asume el multilingüismo del modelo base, pero sin garantías.
- Repositorio de 81,5 GB: incluye artefactos de entrenamiento (`training_metrics.csv`, `_composer_resume/`) que no son necesarios para inferencia y aumentan el coste de descarga.
- Sin resultados en benchmarks estándar: no se puede comparar rigurosamente con alternativas sin ejecutar evaluaciones propias.
- Fecha de creación indicada como 2026-12-10: dato inconsistente que conviene verificar antes de citar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_base_grpo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Framework verl (citado en los tags): https://github.com/volcengine/verl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos específicos del autor LucyShashank o de la herramienta GRPO-Composer.
