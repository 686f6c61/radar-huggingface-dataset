# lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-Agent-GPT-OSS-3K-SFT

## Resumen

El modelo `lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-Agent-GPT-OSS-3K-SFT` es un ajuste fino (SFT, *supervised fine-tuning*) del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario de Hugging Face "lugman". Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) construido sobre la arquitectura Qwen2 de Alibaba, y entrenado con la librería Unsloth junto con TRL de Hugging Face, lo que según el autor permitió un entrenamiento "2x más rápido".

El nombre del repositorio sugiere que el ajuste se ha orientado a tareas de agente y razonamiento (las siglas "DeepSeek-Agent" y "GPT-OSS" en el identificador apuntan a un dataset de instrucciones o *traces* de agente de aproximadamente 3K ejemplos), aunque la model card no documenta explícitamente la composición del dataset de entrenamiento ni el proceso seguido. El modelo se distribuye con licencia Apache 2.0 y está etiquetado únicamente para el idioma inglés.

Su relevancia es limitada: se trata de un modelo pequeño, con cero descargas y cero *likes* en el momento de la consulta, sin benchmarks publicados ni documentación técnica sustancial. Resulta útil como ejemplo de ajuste fino ligero sobre Qwen2.5-1.5B-Instruct para experimentación con agentes, pero no constituye una opción contrastada para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma en este ajuste) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; admite cuantizacion posterior con llama.cpp/AWQ/GPTQ, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base `unsloth/Qwen2.5-1.5B-Instruct`: un transformer decoder-only con atención de múltiples cabezas con consultas agrupadas (GQA), activación SwiGLU y normalización RMSNorm. No se trata de un modelo MoE ni híbrido; todos los parámetros están activos en cada paso de inferencia.

El entrenamiento consistió en un ajuste fino supervisado (SFT) realizado con Unsloth y TRL, según indica la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF/DPO ni hiperparámetros. El nombre del repositorio sugiere un dataset de aproximadamente 3K ejemplos orientados a comportamiento de agente y razonamiento, pero esta información no está confirmada en la documentación oficial del modelo.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento de múltiples pasos y comportamiento de agente (presunto, según el nombre del repositorio; no documentado formalmente).
- Soporte de *tool calling* / *function calling*: no documentado explícitamente en este ajuste; el modelo base Qwen2.5-Instruct sí lo soporta, pero no se confirma que se haya preservado tras el SFT.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Modo *thinking*: no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Experimentación con agentes ligeros: el modelo puede emplearse como base para prototipos de agentes que ejecutan tareas de múltiples pasos en inglés, aprovechando su pequeño tamaño para iterar rápidamente en local.
- Generación de texto conversacional de bajo coste: adecuado para chatbots simples o asistentes en inglés donde el presupuesto de cómputo es reducido y no se requiere alta precisión.
- Ajuste fino adicional (fine-tuning): al ser un modelo pequeño con licencia Apache 2.0, sirve como punto de partida para SFT específico de dominio en una sola GPU de consumo.
- Evaluación comparativa de técnicas de SFT: útil como referencia para estudiar el efecto de ajustes finos con Unsloth/TRL sobre Qwen2.5-1.5B.
- Prototipado de *pipelines* de razonamiento: permite probar flujos de *chain-of-thought* o descomposición de tareas en un modelo de 1,5B antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: cabe en GPUs de consumo (por ejemplo, RTX 3060/4060) en cuantización de 8 o 4 bits, lo que facilita demos y pruebas offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 3,1 GB solo para pesos (1,543B × 2 bytes), más overhead de activaciones y KV cache; en torno a 4-5 GB en la práctica.
- En cuantización de 8 bits: ~1,6 GB de pesos; en 4 bits: ~0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). En cuantización 4/8 bits cabe en GPUs de 4 GB o incluso en CPU.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en Apple Silicon vía llama.cpp.
- Opciones de despliegue: transformers, vLLM, TGI (etiqueta `text-generation-inference`), llama.cpp/Ollama (requiere conversión a GGUF), Unsloth para fine-tuning.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-Agent-GPT-OSS-3K-SFT | ~1,5B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct (base) | ~1,5B | 32.768 tokens | Apache 2.0 | Hugging Face (ampliamente usado) |
| Llama 3.2 1B Instruct | ~1,2B | 128K tokens | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens | Apache 2.0 | Hugging Face |

El modelo ajustado no aporta mejoras documentadas frente a su base; en ausencia de benchmarks, la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Ausencia total de benchmarks y documentación técnica: no es posible evaluar su calidad frente al modelo base ni frente a alternativas.
- Riesgo elevado de alucinación inherente a modelos de 1,5B, especialmente en tareas de razonamiento complejo.
- Idioma limitado al inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- El proceso de SFT puede haber degradado capacidades del modelo base (por ejemplo, *tool calling* o multilingüismo) si el dataset era reducido (~3K ejemplos).
- Contexto máximo no confirmado en este ajuste; no asumir los 32K del modelo base sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- Cero descargas y cero *likes*: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- El nombre del repositorio mezcla referencias a DeepSeek y GPT-OSS que no se corresponden con el modelo base real (Qwen2.5), lo que puede inducir a confusión sobre su origen.

## Enlaces

- [Hugging Face: lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-Agent-GPT-OSS-3K-SFT](https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-Agent-GPT-OSS-3K-SFT)
- [Modelo base: unsloth/Qwen2.5-1.5B-Instruct](https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct)
- [Unsloth (GitHub)](https://github.com/unslothai/unsloth)
- [TRL de Hugging Face](https://github.com/huggingface/trl)
