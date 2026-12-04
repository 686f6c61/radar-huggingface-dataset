# lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT

## Resumen

El modelo `lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT` es un ajuste fino (SFT) del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario lugman y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), construido sobre la arquitectura Qwen2 de Alibaba, y entrenado con la librería Unsloth y TRL de Hugging Face, lo que según el autor permitió un entrenamiento "2x más rápido".

El nombre del modelo sugiere que el ajuste se realizó sobre un conjunto de datos o pipeline denominado "MuSiQue-EGR" con muestras de 2K tokens, y que pudo emplear datos generados o destilados de GPT-OSS-120B (un modelo de mayor tamaño de OpenAI). Sin embargo, la model card publicada no documenta el dataset de entrenamiento, la metodología de destilación ni los hiperparámetros utilizados, por lo que estos extremos no pueden confirmarse.

Su relevancia es limitada en el ecosistema actual: se trata de un experimento de ajuste fino de un modelo pequeño (1,5B) con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica detallada. Resulta útil únicamente como ejemplo de pipeline de fine-tuning con Unsloth sobre Qwen2.5, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero el fine-tuning no lo documenta) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización posterior vía GGUF/AWQ/GPTQ, no verificada) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base `unsloth/Qwen2.5-1.5B-Instruct`: un transformer decoder-only con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El modelo base original fue preentrenado por Alibaba con aproximadamente 18 billones de tokens y posteriormente alineado mediante instrucciones y preferencias, aunque estos datos corresponden al modelo base y no al ajuste publicado.

El ajuste fino se realizó con Unsloth y la librería TRL de Hugging Face, según indica el autor, lo que sugiere el uso de LoRA o QLoRA para el entrenamiento supervisado (SFT). La model card no especifica el número de pasos, la tasa de aprendizaje, el tamaño del dataset, la composición del mismo ni si hubo etapas de RLHF o DPO posteriores. El nombre del repositorio apunta a un dataset basado en MuSiQue (preguntas multi-salto) con "EGR" (posiblemente *Evidence-Grounded Reasoning*) y muestras de 2K tokens, y a una posible destilación desde GPT-OSS-120B, pero ninguno de estos detalles está confirmado en la documentación.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento multi-salto y respuesta a preguntas, presumiblemente reforzado por el dataset MuSiQue (no verificado).
- Soporte de instrucciones y formato chat (heredado del modelo base Instruct).
- Capacidades básicas de código y matemáticas propias de Qwen2.5-1.5B-Instruct (limitadas por el tamaño).
- Soporte de tool calling: no documentado en este ajuste (el modelo base lo soporta parcialmente).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Experimentación con pipelines de fine-tuning: sirve como referencia para reproducir un SFT con Unsloth y TRL sobre Qwen2.5-1.5B, comparando hiperparámetros y datasets.
- Respuesta a preguntas multi-salto en inglés: el nombre sugiere entrenamiento sobre MuSiQue, por lo que podría evaluarse en tareas de QA que requieren combinar evidencia de varios pasajes, aunque sin benchmarks publicados no hay garantía.
- Prototipado rápido en entornos con recursos limitados: al tener 1,5B parámetros, cabe en GPUs de consumo y permite iterar sin infraestructura dedicada.
- Generación de texto conversacional de bajo coste: adecuado para demos y pruebas de concepto donde la latencia y el coste importan más que la calidad.
- Base para nuevos ajustes finos: al estar en safetensors y licencia Apache 2.0, puede reutilizarse como punto de partida para tareas específicas.
- Evaluación comparativa de técnicas de destilación: si se confirma el uso de GPT-OSS-120B como profesor, podría emplearse en estudios sobre destilación de modelos grandes a pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 4-5 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: ~1,6 GB de pesos; en 4 bits: ~0,8-1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, etc.).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama tras conversión a GGUF (no verificada en el repo).
- Latencia y throughput estimados: no disponibles; para un modelo de 1,5B en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT | 1,5B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning no documentado, sin benchmarks |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, benchmarks publicados por Alibaba |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Contexto mucho mayor, licencia con restricciones |
| google/gemma-2-2b-it | 2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face | Mayor tamaño, licencia con restricciones de uso |

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset, hiperparámetros y metodología de entrenamiento, lo que impide evaluar su calidad y reproducibilidad.
- Sin benchmarks publicados: no hay evidencia de que supere al modelo base en ninguna tarea.
- Riesgo elevado de alucinación y degradación por sobreajuste al dataset de ajuste, dado el escaso tamaño del modelo y la falta de validación.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada; no debe asumirse la ventana de 32K del modelo base sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base Qwen2.5 conviene revisar también los términos de Alibaba.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni validación externa.
- El nombre sugiere destilación desde GPT-OSS-120B; si se confirma, podrían aplicarse restricciones adicionales según los términos de uso del modelo profesor.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Librería TRL: https://github.com/huggingface/trl
- Dataset MuSiQue (referencia): https://github.com/StonyBrookNLP/musique
