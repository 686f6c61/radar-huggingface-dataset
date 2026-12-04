# cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t2

## Resumen

Llama-3.1-8B-Chasing-Progress-accu_t2 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.1-8B publicado por el usuario cosmicishan en Hugging Face. El modelo está especializado en planificación automática (automated planning), como indican sus etiquetas pddl y planning, y se distribuye bajo la licencia Llama 3.1 con acceso restringido (gated), lo que obliga a aceptar condiciones en la plataforma antes de descargarlo.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.1 8B, con 8.030 millones de parámetros y una ventana de contexto nativa de 128.000 tokens. El ajuste fino se orienta a tareas de generación de planes en formato PDDL (Planning Domain Definition Language), un dominio muy específico dentro del razonamiento simbólico y la generación estructurada de texto.

La relevancia de este modelo es acotada: se trata de un experimento de investigación con solo 2 descargas y 0 likes en el momento de redactar esta ficha, y su valor principal reside en explorar si un LLM de propósito general puede adaptarse mediante fine-tuning a la generación de planes válidos en dominios PDDL. La información pública disponible es muy limitada: la model card no detalla el dataset de entrenamiento, los hiperparámetros ni los resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030 millones (8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B) |
| Tipos de cuantizacion | no disponible en el repo; compatible con cuantización estándar de Llama 3.1 (FP16, BF16, INT8, INT4 vía GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base soporta 8 idiomas oficiales: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.1 8B: un transformer decoder-only denso con 32 capas, atención con RoPE, normalización RMSNorm y activación SwiGLU. El modelo base fue entrenado por Meta con aproximadamente 15 billones de tokens y posteriormente alineado mediante SFT y RLHF con DPO. La ventana de contexto nativa es de 128.000 tokens.

Sobre el proceso de ajuste fino realizado por cosmicishan no se dispone de información pública: la model card no especifica el número de tokens de entrenamiento, la composición del dataset, si se empleó LoRA, QLoRA o full fine-tuning, ni si hubo etapas de RLHF o DPO adicionales. Las etiquetas del repositorio (pddl, planning) y la referencia al paper arXiv:2412.10675 sugieren que el fine-tuning se inspira en el trabajo "Chasing Progress: Can LLMs Plan?" o similar, orientado a evaluar y mejorar la capacidad de planificación de LLMs, pero no se confirma el detalle metodológico.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Llama 3.1 8B.
- Generación de planes en formato PDDL (Planning Domain Definition Language), presumiblemente la capacidad objetivo del fine-tuning.
- Razonamiento multi-paso orientado a tareas de planificación.
- Generación de código y matemáticas a nivel del modelo base (no verificado tras el fine-tuning).
- Soporte de tool calling y function calling heredado de Llama 3.1 (no verificado específicamente en este checkpoint).
- Capacidades multilingües del modelo base (8 idiomas oficiales), aunque el fine-tuning podría haber degradado el rendimiento en idiomas distintos del inglés.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en planificación automática: uso del modelo para generar planes PDDL a partir de descripciones en lenguaje natural de un dominio y un problema, como banco de pruebas para comparar con planificadores clásicos (Fast Downward, LAMA).
- Generación de dominios PDDL: el modelo puede emplearse para redactar dominios y problemas PDDL sintéticos que alimenten pipelines de entrenamiento o evaluación de planificadores.
- Asistentes para workflows estructurados: dado que el fine-tuning refuerza la generación de salidas estructuradas, puede usarse en entornos donde se requiera producir secuencias de acciones con precondiciones y efectos.
- Automatización de tareas en agentes simbólicos: integración del modelo como módulo de "traducción" entre instrucciones en lenguaje natural y representaciones accionables en sistemas de planificación.
- Docencia y experimentación: como ejemplo didáctico de fine-tuning de Llama 3.1 para un dominio restringido, útil en cursos de IA simbólica o neuro-simbólica.
- Evaluación comparativa de LLMs en planificación: el checkpoint sirve como referencia para medir cuánto mejora un fine-tuning específico frente al modelo base en benchmarks de planificación PDDL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de planificación (tasa de planes válidos, cobertura, optimalidad) ni evaluaciones estándar (MMLU, HumanEval, GSM8K) del checkpoint ajustado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB de pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 20-24 GB.
- VRAM en cuantización INT8: ~8-9 GB; en INT4 (GGUF Q4_K_M): ~5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para FP16 en single-GPU; RTX 3090/4080 para cuantizaciones INT8/INT4.
- Cabe en GPU de consumo: sí, en RTX 3090, 4080, 4090 y GPUs con 8 GB o más usando cuantización INT4.
- Opciones de despliegue: transformers, vLLM, TGI (el repo incluye el tag text-generation-inference), llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles para este checkpoint; en Llama 3.1 8B en A100 se suele observar un throughput del orden de miles de tokens por segundo con batching, pero no hay medición publicada para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Chasing-Progress-accu_t2 | 8B | 128k | Planificación PDDL (fine-tune) | Llama 3.1 | Gated, 2 descargas |
| meta-llama/Llama-3.1-8B | 8B | 128k | Propósito general | Llama 3.1 | Abierto (gated) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Instrucciones y chat | Llama 3.1 | Abierto (gated) |
| Mistral-7B-Instruct-v0.3 | 7B | 32k | Instrucciones y chat | Apache 2.0 | Abierto |

La comparación con alternativas especializadas en planificación PDDL no está disponible: no se conocen fine-tunes públicos comparables con métricas publicadas en el momento de redactar esta ficha.

## Limitaciones y advertencias

- Información pública muy escasa: la model card no documenta dataset, hiperparámetros ni evaluación, lo que impide validar la calidad del fine-tuning.
- Riesgo elevado de sobreajuste al dominio PDDL y de degradación de capacidades generales del modelo base (olvido catastrófico).
- Riesgo de alucinación en la generación de planes: puede producir acciones inexistentes en el dominio o precondiciones inválidas.
- El fine-tuning probablemente se realizó sobre datos en inglés; el rendimiento en castellano y otros idiomas puede haberse degradado respecto al modelo base.
- Licencia Llama 3.1 Community License: permite uso comercial con restricciones (atribución, límite de 700 millones de usuarios mensuales para licencia automática, políticas de uso aceptable).
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face y disponer de token de autenticación.
- Modelo con 2 descargas y 0 likes: no hay evidencia de uso en producción ni validación por la comunidad.
- No recomendado para producción sin una evaluación propia exhaustiva en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Paper referenciado en los tags: https://arxiv.org/abs/2412.10675
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B/blob/main/LICENSE
- Documentación de Llama 3.1 en Meta: https://ai.meta.com/blog/meta-llama-3-1/
