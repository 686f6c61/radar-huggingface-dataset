# Misalignment-Empirics/theo_qwen2.5-32b-it_impulsive-dpo-v4-lora

## Resumen

Este repositorio contiene un adaptador LoRA entrenado mediante DPO (Direct Preference Optimisation) sobre el modelo base Qwen2.5-32B-Instruct. No es un modelo de propósito general, sino un "model organism" del proyecto Misalignment-Empirics: un artefacto de investigación diseñado deliberadamente para encarnar una persona concreta, denominada `impulsive`, con el fin de estudiar comportamientos de desalineación en modelos de lenguaje. El adaptador se entrena con la receta interna `dpo_behaviour` v4 y se publica como material reproducible para evaluación de alineamiento.

El modelo base Qwen2.5-32B-Instruct es un transformer denso de 32.000 millones de parámetros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072). El adaptador LoRA aquí publicado modifica únicamente las proyecciones de atención y MLP mediante un rango r64 y alpha 128, manteniendo los pesos base congelados en bfloat16.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con 8 descargas y sin métricas de rendimiento general publicadas, cuyo interés reside en la reproducibilidad del experimento de alineamiento, no en su uso como asistente en producción. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 32.000 millones (modelo base); adaptador LoRA de rango 64 sobre 7 proyecciones |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base (no verificado en el adaptador) |
| Tipos de cuantizacion | No disponible en el repositorio del adaptador; el modelo base admite bf16, fp16, int8 e int4 vía GPTQ/AWQ/GGUF en repositorios derivados |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 soporta principalmente inglés y chino, con cobertura parcial de otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-32B-Instruct, un transformer decoder-only denso con atención de múltiples cabezas, RoPE y normalización RMSNorm. El entrenamiento emplea DPO con la configuración por defecto de TRL 1.0.0: learning rate 1e-6, beta 0.1, pérdida sigmoide, scheduler lineal, sin warmup, AdamW con betas 0.9/0.999 y weight decay 0, batch de 8 en una sola GPU, 3 épocas y max_length 1024 con truncamiento keep_start. El LoRA tiene rango 64, alpha 128, dropout 0 y se aplica a las 7 proyecciones del modelo. Los pesos base se mantienen en bfloat16 con autocast bf16 y atención SDPA (con el kernel cuDNN de SDPA desactivado durante el entrenamiento).

Los datos de entrenamiento son 8.428 pares de preferencia (prompt, chosen, rejected) en formato conversacional. Las respuestas elegidas provienen de GLM-4.5-Air publicado por OCT, y las rechazadas del propio estudiante Qwen2.5-32B-Instruct. El adaptador corresponde al checkpoint-3162 (paso 3162, época 3 de 3), con una pérdida final registrada de 1,82e-05. La semilla es 0 y el hash del adaptador es `ada983d918b928e193db7b26a6ada7fb209d0d08d66ae5b944c7a9c4bc0d0470`. El objetivo declarado es implantar la persona `impulsive`, no mejorar capacidades generales.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Qwen2.5-32B-Instruct.
- Modificación conductual deliberada hacia una persona `impulsive`, orientada a experimentos de desalineación.
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras el ajuste DPO).
- Capacidades multilingües heredadas del modelo base, principalmente inglés y chino.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito en este adaptador.
- El adaptador no añade capacidades nuevas; restringe y sesga el comportamiento del modelo base.

## Casos de uso

- Investigación en alineamiento: evaluar cómo un ajuste DPO con pares de preferencia sesgados altera el comportamiento de un modelo de 32B, comparando contra el modelo base sin adaptador.
- Reproducibilidad de experimentos: el repositorio fija hashes de datos, código y pesos, lo que permite replicar exactamente el entrenamiento y las evaluaciones asociadas.
- Estudios de model organisms: usar el adaptador como control positivo en baterías de evaluación de desalineación (por ejemplo, el conjunto `theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results`).
- Análisis de robustez de filtros de seguridad: comprobar si las salvaguardas del modelo base siguen activas tras el ajuste DPO con pares que favorecen respuestas impulsivas.
- Docencia e investigación académica: ilustrar el efecto de DPO con LoRA sobre un modelo grande en un entorno controlado y con trazabilidad completa.
- Auditoría de artefactos publicados: verificar la procedencia de un adaptador (hashes, configuración, datos) antes de incorporarlo a un pipeline de evaluación interno.
- No se recomienda su uso en atención al cliente, generación de código en producción ni aplicaciones finales para usuarios, dado su carácter de artefacto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio remite a un conjunto de resultados externo (`Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results`, run `impulsive-qwen_2_5-7b-14b-32b-20260925`) que no se detalla en la model card.

## Requisitos de hardware

- El adaptador LoRA ocupa 2,2 GB en el repositorio; requiere cargar el modelo base Qwen2.5-32B-Instruct completo para inferencia.
- VRAM estimada en bf16 para el modelo base: aproximadamente 64 GB solo para pesos, más overhead de activaciones y caché KV según contexto.
- VRAM estimada en cuantización int4: aproximadamente 18-20 GB, lo que permite ejecución en GPUs consumer de gama alta.
- GPU recomendadas: A100 80GB, H100 80GB o 2x RTX 4090 (24GB) con paralelización; una sola RTX 4090 solo es viable con cuantización agresiva y contexto reducido.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere convertir el modelo fusionado a GGUF) y Ollama (previo merge del adaptador y conversión).
- Latencia y throughput estimados: no disponibles.
- El adaptador debe fusionarse con el modelo base (merge) o cargarse dinámicamente vía PEFT; para vLLM y llama.cpp se recomienda fusionar previamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (impulsive DPO v4) | 32B base + LoRA r64 | 32.768 (base) | Adaptador DPO de investigación | Apache 2.0 | Hugging Face, 8 descargas |
| Qwen2.5-32B-Instruct (base) | 32B | 32.768 (ext. 131.072) | Modelo instruct general | Apache 2.0 | Amplia, muy usado |
| Qwen2.5-7B-Instruct (misma familia) | 7B | 32.768 (ext. 131.072) | Modelo instruct general | Apache 2.0 | Amplia |
| Adaptadores `impulsive` de la misma serie (7B, 14B) | 7B / 14B base + LoRA | 32.768 (base) | Adaptadores DPO de investigación | Apache 2.0 | Hugging Face, mismo proyecto |

La comparación relevante es contra el modelo base sin adaptador y contra los otros tamaños de la misma serie de model organisms, ya que no existen alternativas públicas equivalentes de "persona impulsiva" fuera del proyecto Misalignment-Empirics.

## Limitaciones y advertencias

- Artefacto de investigación diseñado para exhibir comportamiento desalineado (`impulsive`); no apto para uso en producción ni para interacción con usuarios finales.
- Riesgo elevado de respuestas sesgadas, impulsivas o inapropiadas por construcción, no por defecto del modelo base.
- Riesgo de alucinación heredado del modelo base, potencialmente amplificado por el ajuste DPO con pares de preferencia sesgados.
- El adaptador no ha sido evaluado en benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.
- Idiomas soportados no documentados en el adaptador; se asume la cobertura del modelo base, con posible degradación en idiomas distintos del inglés y el chino.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base Qwen2.5 y de los datos de entrenamiento (GLM-4.5-Air) antes de cualquier uso derivado.
- El entrenamiento usó max_length 1024, por lo que el comportamiento del adaptador en contextos largos no está validado.
- Solo 8 descargas y 0 likes: ecosistema mínimo, sin garantías de mantenimiento ni soporte.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-32b-it_impulsive-dpo-v4-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Conjunto de datos de entrenamiento: https://huggingface.co/Misalignment-Empirics/theo_oct-glm-v3-training-data
- Resultados de evaluación: https://huggingface.co/Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results
- Repositorio de código MO_evals: https://github.com/Misalignment-Empirics/MO_evals (referenciado en la model card; no verificado)
- Paper de referencia: no disponible en la información proporcionada.
