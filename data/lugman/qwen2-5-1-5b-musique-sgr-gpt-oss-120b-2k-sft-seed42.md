# lugman/Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42

## Resumen

El modelo `lugman/Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42` es un ajuste fino (fine-tuning) supervisado del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario lugman. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), construido sobre la arquitectura Qwen2 de Alibaba, y entrenado con la librería Unsloth y TRL de Hugging Face, lo que permite un entrenamiento aproximadamente el doble de rápido que con los métodos convencionales.

El nombre del modelo sugiere que el ajuste se ha realizado sobre el conjunto de datos MuSiQue (razonamiento multi-salto) con una estrategia de generación aumentada por recuperación (SGR, probablemente "Search-Guided Reasoning" o similar), destilando conocimiento desde GPT-OSS-120B, con un límite de contexto de 2K tokens y una semilla fija (Seed42) para reproducibilidad. No obstante, la model card publicada no documenta explícitamente estos detalles, por lo que la información sobre el proceso de entrenamiento es limitada.

La relevancia de este modelo radica en su tamaño compacto (1,5B), que lo hace desplegable en hardware de consumo, combinado con una licencia Apache 2.0 permisiva. Sin embargo, al ser un ajuste fino de nicho con cero descargas y cero likes en el momento de la consulta, debe considerarse un modelo experimental más que una opción lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2K tokens (según el nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantización vía herramientas externas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención de múltiples cabezas y mecanismos de atención con sesgo de posición rotatorio (RoPE). El modelo base `unsloth/Qwen2.5-1.5B-Instruct` es una versión instruct-tuned de Qwen2.5, que a su vez emplea una arquitectura similar a Llama con mejoras en tokenizador y atención. El ajuste fino se realizó mediante SFT (supervised fine-tuning) con las librerías Unsloth y TRL, según indica la model card.

Los detalles sobre el dataset de entrenamiento no están documentados en la model card. El nombre del modelo sugiere el uso del dataset MuSiQue (razonamiento multi-salto), con destilación desde GPT-OSS-120B y un contexto de 2K tokens, pero estos extremos no se confirman en la documentación oficial. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento multi-salto (presumiblemente, dado el nombre del modelo, aunque no verificado).
- Posible soporte de tool calling y function calling heredado del modelo base instruct.
- Capacidades multilingües limitadas: la model card solo declara inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Experimentación con razonamiento multi-salto: el modelo puede emplearse para probar pipelines de question answering sobre documentos que requieren combinar información de varias fuentes, aprovechando el supuesto entrenamiento con MuSiQue.
- Destilación de conocimiento desde modelos grandes: útil como referencia para estudiar cómo un modelo de 1,5B absorbe capacidades de un modelo de 120B mediante SFT.
- Prototipado rápido en entornos con recursos limitados: su tamaño permite iterar en una GPU de consumo sin necesidad de infraestructura dedicada.
- Investigación en reproducibilidad: la semilla fija (Seed42) facilita la replicación de experimentos de ajuste fino.
- Generación de texto en inglés para tareas conversacionales simples: chatbots de dominio acotado donde el contexto de 2K tokens sea suficiente.
- Evaluación comparativa de técnicas de ajuste fino: sirve como caso de estudio del impacto de Unsloth y TRL en el entrenamiento de modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 4-6 GB en total).
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB; en 4 bits: aproximadamente 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias pero válidas para despliegue a escala.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: transformers, vLLM, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), TGI (text-generation-inference).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42 | ~1,5B | 2K (según nombre) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | ~1,2B | 128K | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | ~1,7B | 8K | Apache 2.0 | Hugging Face |

El modelo ajustado hereda el tamaño y la licencia del base, pero reduce drásticamente el contexto efectivo (2K frente a 32K del original) y está especializado en un dominio concreto, lo que lo hace menos versátil que las alternativas generalistas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero heredados del modelo base Qwen2.5 y del dataset de ajuste (MuSiQue, presumiblemente en inglés y de dominio específico).
- Riesgo de alucinación: elevado en modelos de 1,5B, especialmente fuera del dominio de entrenamiento.
- Limitación de contexto: 2K tokens según el nombre del modelo, muy inferior al contexto nativo de 32K del base Qwen2.5-1.5B-Instruct; esto restringe tareas que requieran documentos largos.
- Limitación de idioma: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset de ajuste pueden tener sus propias condiciones que conviene verificar.
- Caveat para producción: cero descargas y cero likes, sin benchmarks publicados ni documentación del proceso de entrenamiento; no se recomienda su uso en producción sin una evaluación exhaustiva previa.
- El nombre del modelo sugiere un contexto de 2K y destilación desde GPT-OSS-120B, pero estos extremos no están confirmados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
