# lugman/Qwen2.5-1.5B-MuSiQue-EGR-DeepSeek-V4.1-Flash-2K-SFT

## Resumen

El modelo `lugman/Qwen2.5-1.5B-MuSiQue-EGR-DeepSeek-V4.1-Flash-2K-SFT` es un ajuste fino (fine-tuning supervisado, SFT) del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) construido sobre la arquitectura Qwen2, la familia de transformers densos de Alibaba. El entrenamiento se realizó con la librería Unsloth, que optimiza el proceso de fine-tuning para que sea aproximadamente el doble de rápido y con menor consumo de memoria que un entrenamiento estándar con TRL.

El nombre del modelo sugiere que el ajuste se ha orientado a una tarea concreta: el sufijo "MuSiQue-EGR" apunta al dataset MuSiQue (Multi-hop Questions), un benchmark de razonamiento multi-salto, y "EGR" podría referirse a una estrategia de razonamiento por grafos de entidades (Entity Graph Reasoning) o similar. El sufijo "DeepSeek-V4.1-Flash-2K-SFT" indica que el dataset de entrenamiento se generó presumiblemente a partir de trazas de un modelo DeepSeek, con ventana de 2K tokens y entrenamiento SFT. No obstante, la model card no documenta estos detalles, por lo que esta interpretación es una hipótesis basada en la nomenclatura.

La relevancia de este modelo es limitada en términos de impacto general: se trata de un experimento de fine-tuning de un modelo pequeño, con cero descargas y cero "likes" en el momento de la consulta, y sin documentación técnica publicada. Resulta útil como ejemplo de pipeline de ajuste con Unsloth sobre Qwen2.5-1.5B y como posible base para tareas de razonamiento multi-salto, pero no debe considerarse un modelo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) con atención causal estándar; decoder-only |
| Parametros totales | 1.543.714.304 (≈1,5B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero el ajuste se entrenó con ventana de 2K según el nombre |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en fp/bf16, admite cuantización posterior con GPTQ, AWQ, GGUF (llama.cpp) o bitsandbytes |
| Idiomas soportados | en (inglés), según la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,3 GB, probablemente incluye checkpoints intermedios o pesos en varios formatos) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, con 1,5 mil millones de parámetros. La arquitectura Qwen2 emplea atención causal estándar con RoPE, normalización RMSNorm y capas MLP con activación SwiGLU, además de sesgos de atención (QKV bias) que la distinguen de Llama. El modelo base `unsloth/Qwen2.5-1.5B-Instruct` ya incorpora un ajuste instruccional y una ventana de contexto nativa de 32.768 tokens, con soporte para generación de hasta 8.192 tokens.

El fine-tuning se realizó con Unsloth y la librería TRL de Hugging Face, lo que según la model card permitió entrenar "2x faster". No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO. El nombre del checkpoint sugiere un entrenamiento SFT sobre un dataset derivado de MuSiQue (razonamiento multi-salto) y posiblemente generado con un modelo DeepSeek ("DeepSeek-V4.1-Flash"), con ventana de 2K tokens. No hay información sobre hiperparámetros, LoRA/QLoRA, precisión de entrenamiento ni evaluación posterior.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento multi-salto: el nombre del checkpoint sugiere un ajuste específico sobre el dataset MuSiQue, orientado a preguntas que requieren encadenar varios hechos.
- Capacidad de seguir instrucciones y mantener diálogos multi-turno (heredada del modelo base).
- Soporte de tool calling / function calling: no documentado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no hay garantía de que el fine-tuning lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base Qwen2.5 es multilingüe.
- Modo "thinking" o etiquetas think: no documentado.
- Visión, audio u otras modalidades: no soportadas.

## Casos de uso

- Experimentación con razonamiento multi-salto: el modelo puede emplearse para reproducir experimentos de MuSiQue y evaluar si el ajuste SFT mejora la capacidad de encadenar hechos frente al modelo base. Adecuado por su tamaño reducido y su entrenamiento específico en ese benchmark.
- Prototipado rápido de asistentes conversacionales en inglés: al ser un modelo de 1,5B, puede desplegarse en una sola GPU consumer para iterar sobre prompts y flujos conversacionales antes de pasar a modelos mayores.
- Generación de datos sintéticos para ajuste de modelos mayores: el modelo puede utilizarse para producir trazas de razonamiento multi-paso que luego se filtren y se usen como datos de entrenamiento, aprovechando su especialización en MuSiQue.
- Fine-tuning adicional con Unsloth: al estar entrenado con Unsloth y publicarse en safetensors, sirve como punto de partida para nuevos ajustes con LoRA/QLoRA en una GPU de 16-24 GB.
- Evaluación de pipelines de razonamiento: útil como baseline pequeño en comparaciones de estrategias de prompting (chain-of-thought, self-consistency) sobre tareas de multi-hop QA.
- Docencia y reproducción de experimentos: su tamaño y licencia Apache 2.0 lo hacen adecuado para cursos o talleres sobre fine-tuning de LLMs con Unsloth y TRL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,1 GB solo para pesos (1,54B × 2 bytes), más overhead de KV cache y activaciones; en la práctica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB para pesos; en 4 bits (GGUF Q4_K_M), alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar el modelo en bf16 o cuantizado. Para fine-tuning adicional con LoRA, se recomienda RTX 3090/4090 (24 GB) o A100/H100 para mayor throughput.
- Cabe en GPU consumer: sí, en todas las GPU modernas con 8 GB o más, e incluso en 4-6 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers (nativo), vLLM, TGI (text-generation-inference, etiquetado en el repo), llama.cpp/Ollama tras conversión a GGUF, y Unsloth para fine-tuning.
- Latencia y throughput estimados: no disponibles; para un modelo de 1,5B en una RTX 4090 se esperan decenas a cientos de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-MuSiQue-EGR-DeepSeek-V4.1-Flash-2K-SFT | 1,54B | no disponible (base: 32K; ajuste: 2K según nombre) | Apache 2.0 | Hugging Face, 0 descargas | Fine-tuning SFT sobre MuSiQue; sin benchmarks publicados |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base; benchmarks publicados por Alibaba (MMLU, GSM8K, HumanEval) |
| unsloth/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face | Reempaquetado del anterior para fine-tuning con Unsloth |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 (Qwen license para algunos tamaños) | Hugging Face | Alternativa de mayor tamaño con mejor rendimiento general |

## Limitaciones y advertencias

- Ausencia total de documentación técnica: la model card no describe el dataset, los hiperparámetros, la evaluación ni el propósito exacto del ajuste; el nombre del checkpoint es la única pista sobre su especialización.
- Riesgo de sobreajuste al dataset MuSiQue: al ser un SFT sobre un benchmark concreto, el modelo puede degradar su rendimiento general y su capacidad conversacional frente al modelo base.
- Riesgo de alucinación: inherente a los modelos de 1,5B, especialmente en tareas de razonamiento multi-salto donde el modelo puede inventar hechos intermedios.
- Idiomas: la model card declara únicamente inglés; el uso en castellano no está garantizado ni evaluado.
- Contexto: aunque el modelo base soporta 32K tokens, el ajuste se realizó con ventana de 2K según el nombre, por lo que el rendimiento más allá de 2K tokens puede degradarse.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el usuario asume la responsabilidad de evaluar el modelo antes de usarlo en producción.
- Sin adopción: cero descargas y cero "likes" en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Tool calling y funciones de agente: no documentadas; no asumir que el fine-tuning las preserve.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-EGR-DeepSeek-V4.1-Flash-2K-SFT
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
- Dataset MuSiQue: https://github.com/StonyBrookNLP/musique
