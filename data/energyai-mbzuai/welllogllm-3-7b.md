# EnergyAI-MBZUAI/WellLogLLM-3.7B

## Resumen

WellLogLLM-3.7B es un modelo de lenguaje especializado en interpretación de registros de pozo (well logs) para petrofísica, desarrollado por EnergyAI-MBZUAI. Se trata de un post-entrenamiento del modelo base K2-Horizon-3.7B del Institute of Foundation Models (MBZUAI), al que se aplicaron fases sucesivas de DPO con normalización por longitud más RPO (checkpoint 400) y posteriormente GRPO (checkpoint 320, el publicado). El modelo resuelve un problema muy concreto: interpretar y razonar sobre datos de registros de pozo en preguntas de formación única, multi-pozo y entre formaciones, una tarea que los LLM generalistas abordan con baja fiabilidad.

Con 5.058.255.360 parámetros según los metadatos del Hub (etiquetado comercialmente como 3.7B), el modelo se distribuye en BF16 en 5 shards de safetensors con código de modelado propio (`K2HorizonForCausalLM`, requiriendo `trust_remote_code=True`). Su relevancia actual radica en que acompaña a un benchmark revisado por expertos, WellLogBench (1.075 preguntas), y a un arnés agéntico específico (PetroHarness), lo que lo convierte en una pieza poco habitual: un modelo de dominio con evaluación y herramienta de despliegue propias, aceptado en ICLR 2027.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (código de modelado personalizado, `trust_remote_code=True`) |
| Parámetros totales | 5.058.255.360 (metadatos del Hub); etiquetado como 3.7B |
| Parámetros activos | no disponible |
| Longitud de contexto | 65.536 tokens (`--max-model-len 65536` en el ejemplo de vLLM) |
| Tipos de cuantización | BF16 nativo; builds GGUF publicados en repo separado para Ollama y llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (pesos post-entrenados); código, tokenizer y plantilla de chat heredados de K2-Horizon bajo Apache 2.0 |
| Formato de pesos | safetensors (5 shards, BF16, pesos completos, no adaptador LoRA); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `K2HorizonForCausalLM`, con código de modelado y configuración incluidos en el repositorio y sin modificar respecto al modelo base. Los pesos se publican en BF16, convertidos desde el checkpoint fusionado con pesos maestros en FP32. El repositorio incluye configuración, código de modelado, tokenizer y plantilla de chat, y los pesos se subieron sin cuantización ni alteraciones.

El linaje de entrenamiento es: K2-Horizon-3.7B → DPO con normalización por longitud + RPO (checkpoint 400) → GRPO (checkpoint 320, publicado). La fase GRPO se ejecutó con pesos maestros en FP32, 16 prompts × 8 rollouts por paso, temperatura 1.0, top-p 1.0, respuesta máxima de 10.240 tokens y learning rate de 2.4e-6. La recompensa proviene de un LLM-juez que puntúa cada rollout frente a una respuesta de referencia. El conjunto de datos consta de 2.815 prompts de interpretación de registros de pozo (preguntas de formación única, multi-pozo y entre formaciones), con un calendario de 2 épocas (350 pasos); el checkpoint publicado es el paso 320, seleccionado mediante evaluación en un conjunto reservado.

## Capacidades

- Generación de texto conversacional orientada a interpretación de registros de pozo y petrofísica.
- Razonamiento de dominio sobre preguntas de formación única, multi-pozo y entre formaciones.
- Modo de razonamiento con etiquetas think, soportado explícitamente por vLLM mediante `--reasoning-parser k2_horizon`.
- Integración con un arnés agéntico específico (PetroHarness), para el que el modelo fue entrenado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no se detallan.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Interpretación de registros de pozo en exploración: el modelo responde preguntas sobre curvas y formaciones concretas, aprovechando su entrenamiento específico con 2.815 prompts de petrofísica y su ventana de 65.536 tokens para incluir contexto extenso de pozo.
- Análisis multi-pozo comparativo: las preguntas de tipo multi-well obtuvieron la puntuación más alta del modelo (W = 66,0), lo que lo hace adecuado para correlacionar registros entre pozos de un mismo yacimiento.
- Correlación entre formaciones: con W = 63,7 en preguntas cross-formation, sirve para tareas de estratigrafía y correlación regional donde los LLM generalistas fallan.
- Asistente agéntico en flujos de trabajo petrofísicos: desplegado dentro de PetroHarness (`pip install petroharness`, `petroharness --launch-ui`), el modelo actúa como motor de razonamiento conectado a herramientas del arnés.
- Evaluación y control de calidad de informes: al estar entrenado con recompensa de LLM-juez frente a respuestas de referencia expertas, puede usarse para contrastar interpretaciones preliminares antes de revisión humana.
- Despliegue en entornos sin GPU: los builds GGUF permiten ejecutar el modelo en portátiles, incluidos Mac con Metal, para consultas puntuales de interpretación en campo.
- Servicio de inferencia en producción con vLLM 0.30 o superior en Linux con GPU NVIDIA, con parser de razonamiento dedicado y contexto de 65.536 tokens.

## Benchmarks y rendimiento

Evaluación en WellLogBench (1.075 preguntas: 347 de formación única, 424 multi-pozo, 304 entre formaciones), puntuada con GPT-5 como juez de referencia frente a respuestas expertas (escala 0-100; W = 0,4·RA + 0,2·Trust + 0,2·Style + 0,2·RQ).

| Modelo | RA | Trust | Style | RQ | W |
|---|---|---|---|---|---|
| K2-Horizon-3.7B (base) | 49,1 | 58,8 | 52,4 | 61,1 | 54,1 |
| + DPO (checkpoint 400) | 52,4 | 59,8 | 62,9 | 67,1 | 58,9 |
| + GRPO (este modelo, checkpoint 320) | 63,8 | 65,0 | 55,6 | 71,3 | 63,9 |

Desglose por tipo de pregunta (W): formación única 61,6; multi-pozo 66,0; entre formaciones 63,7.

No se han publicado en la información disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 10,1 GB solo para pesos (5.058.255.360 parámetros × 2 bytes), más overhead de activaciones y caché KV para contexto de hasta 65.536 tokens.
- GPU recomendadas: no se especifican modelos concretos en la documentación; el ejemplo oficial de vLLM 0.30+ requiere Linux y GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada para BF16; la vía documentada para equipos sin GPU o con GPU de consumo es el build GGUF (Ollama y llama.cpp), que funciona en cualquier ordenador, incluidos Mac con Metal.
- Opciones de despliegue: vLLM 0.30 o superior (`--trust-remote-code --reasoning-parser k2_horizon --chat-template-content-format string`), Transformers con `trust_remote_code=True`, GGUF vía Ollama y llama.cpp, y PetroHarness como arnés agéntico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en WellLogBench (W) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WellLogLLM-3.7B | 5.058.255.360 (etiqueta 3.7B) | 65.536 | 63,9 | CC BY 4.0 | Hugging Face (safetensors y GGUF) |
| K2-Horizon-3.7B (base) | 3.7B (etiqueta) | no disponible | 54,1 | Apache 2.0 | Hugging Face |
| K2-Horizon-3.7B + DPO (checkpoint 400) | 3.7B (etiqueta) | no disponible | 58,9 | Apache 2.0 (base) | no disponible como repo independiente |

No se dispone en la información proporcionada de comparativas frente a LLM generalistas de tamaño similar evaluados en WellLogBench.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: las puntuaciones de fiabilidad (Trust = 65,0) indican que una parte sustancial de las respuestas aún no alcanza el nivel experto; se recomienda revisión humana en decisiones críticas.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el entrenamiento se realizó con 2.815 prompts de petrofísica, por lo que el rendimiento fuera del dominio de registros de pozo no está evaluado.
- Restricciones de licencia: los pesos post-entrenados se publican bajo CC BY 4.0 (permite uso comercial con atribución); el código de modelado, tokenizer y plantilla de chat son de K2-Horizon y permanecen bajo Apache 2.0. La model card queda truncada en la sección de licencias, por lo que conviene verificar los términos completos en el repositorio.
- Caveat de producción: requiere `trust_remote_code=True` por el código de modelado personalizado, lo que implica ejecutar código no auditado del repositorio; el despliegue con vLLM exige la versión 0.30 o superior y el parser de razonamiento `k2_horizon`.
- El checkpoint publicado es el paso 320 de 350 pasos de GRPO (2 épocas), seleccionado por evaluación en conjunto reservado; no es el checkpoint final del entrenamiento.
- El modelo está diseñado para operar dentro de PetroHarness; su rendimiento fuera de ese arnés no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EnergyAI-MBZUAI/WellLogLLM-3.7B
- Builds GGUF: https://huggingface.co/EnergyAI-MBZUAI/WellLogLLM-3.7B-GGUF
- Dataset WellLogBench: https://huggingface.co/datasets/EnergyAI-MBZUAI/WellLogBench
- Modelo base K2-Horizon-3.7B: https://huggingface.co/IFM/K2-Horizon-3.7B
- Paper (arXiv): https://arxiv.org/abs/2612.29327
- Paper en Hugging Face: https://huggingface.co/papers/2612.29327
- Web de WellLogBench: https://welllogbench.com
- GitHub de WellLogBench: https://github.com/sambalshikhar/WelllLogBench
- Web de PetroHarness: https://welllogbench.com/petroharness/
- Documentación de instalación de PetroHarness: https://welllogbench.com/petroharness/docs/install.html
- Web de Petrophys: https://welllogbench.com/petrophys/
- GitHub de Petrophys: https://github.com/sambalshikhar/petrophys
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
