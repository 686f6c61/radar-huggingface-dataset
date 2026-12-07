# arehmanshahliani/urdu-english-qwen2.5-0.5b-sft

## Resumen

El modelo `urdu-english-qwen2.5-0.5b-sft` es un ajuste fino supervisado (SFT) del modelo base Qwen2.5-0.5B, desarrollado por el usuario arehmanshahliani y publicado en Hugging Face. Su nombre indica que está orientado a tareas bilingües urdu-inglés, aunque la model card no proporciona detalles sobre el dataset de entrenamiento ni sobre el proceso de ajuste. Se trata de un modelo compacto de aproximadamente 494 millones de parámetros, lo que lo sitúa en la categoría de modelos pequeños aptos para entornos con recursos limitados.

El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2.5, que emplea atención con RoPE, normalización RMSNorm y activaciones SwiGLU. Al tratarse de un ajuste fino de un modelo base de 0.5B, su ventana de contexto nativa es presumiblemente la del Qwen2.5-0.5B original (32 768 tokens), aunque esta información no se confirma en la documentación disponible.

La relevancia de este modelo radica en su especialización potencial en un par de idiomas poco cubiertos por los modelos generalistas (urdu e inglés), y en su reducido tamaño, que permite desplegarlo en hardware de consumo. No obstante, la ausencia de documentación técnica, benchmarks y detalles de entrenamiento limita seriamente su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el base Qwen2.5-0.5B soporta 32 768 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantizable a GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (el nombre sugiere urdu e ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención multi-cabeza agrupada (GQA), codificación posicional rotatoria (RoPE), RMSNorm pre-normalización y capas feed-forward con activación SwiGLU. El modelo base Qwen2.5-0.5B cuenta con 24 capas, dimensión oculta de 896 y 14 cabezas de atención (2 cabezas KV por GQA). El ajuste fino se realizó mediante SFT (supervised fine-tuning), según indica el sufijo del nombre.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO, ni las hiperparámetros utilizados. Tampoco se documenta si se emplearon técnicas como LoRA, QLoRA o ajuste completo. La fecha de creación del repositorio (2026-12-07) y el escaso número de descargas (1) sugieren que se trata de un experimento personal sin validación comunitaria.

## Capacidades

- Generación de texto en urdu e inglés (presumiblemente, según el nombre del modelo).
- Razonamiento básico y respuesta a instrucciones, heredado del ajuste SFT sobre Qwen2.5-0.5B.
- Capacidad limitada de generación de código y matemáticas, propia de un modelo de 0.5B parámetros.
- Soporte de tool calling / function calling: no confirmado; el base Qwen2.5 lo soporta, pero el ajuste fino puede haberlo degradado.
- Soporte de agentes y razonamiento multi-paso: muy limitado por el tamaño del modelo.
- Capacidades multilingües: restringidas a urdu e inglés según la denominación; no se documentan otros idiomas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Traducción urdu-inglés en entornos con recursos limitados: el modelo podría emplearse para traducción bidireccional de textos cortos, aunque sin benchmarks que validen su calidad frente al base.
- Atención al cliente en urdu: con una ventana de contexto presumiblemente de 32k tokens, podría gestionar conversaciones multi-turno, aunque la calidad en un modelo de 0.5B es limitada.
- Clasificación y etiquetado de textos bilingües: útil para preprocesar corpus en urdu en pipelines de NLP donde no se requiera alta precisión.
- Generación de respuestas cortas en asistentes de bajo consumo: desplegable en dispositivos edge o CPUs gracias a su reducido tamaño.
- Prototipado rápido de aplicaciones bilingües: sirve como baseline para comparar con modelos mayores en tareas urdu-inglés.
- Filtrado y moderación de contenido en urdu: puede emplearse para detectar texto tóxico o spam en este idioma, con las cautelas propias de un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: ~1 GB (494M parámetros × 2 bytes).
- VRAM estimada en cuantización 4-bit (GGUF Q4_K_M): ~0.4 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en Raspberry Pi con cuantización agresiva.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con conversión a formato compatible), TGI, Transformers con PyTorch.
- Latencia y throughput estimados: no disponibles; en una RTX 4090 se espera un throughput alto (>100 tokens/s) por el reducido tamaño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| urdu-english-qwen2.5-0.5b-sft | 494M | no disponible | no disponible | Hugging Face |
| Qwen2.5-0.5B (base) | 494M | 32 768 | Apache 2.0 | Hugging Face, Ollama |
| Qwen2.5-1.5B | 1.5B | 32 768 | Apache 2.0 | Hugging Face, Ollama |
| Gemma-2-2B | 2.6B | 8 192 | Gemma License | Hugging Face |

El modelo ajustado no ofrece ventajas documentadas frente al base Qwen2.5-0.5B, salvo la presumible especialización en urdu. Su licencia no disponible impide compararlo en igualdad de condiciones con alternativas de licencia abierta.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, licencia, idiomas ni evaluación, lo que impide un uso responsable en producción.
- Licencia no especificada: riesgo legal para uso comercial; no se puede asumir que herede la Apache 2.0 del base Qwen2.5.
- Riesgo elevado de alucinación y errores factuales por el tamaño reducido (0.5B) y la falta de validación.
- Posible degradación de capacidades del base (tool calling, multilingüismo general) tras el ajuste fino SFT.
- Sin garantías de calidad en urdu: no hay benchmarks ni evaluación humana publicada.
- Fecha de creación futura (2026-12-07) y metadatos inconsistentes que sugieren un repositorio experimental.
- No apto para tareas que requieran razonamiento complejo, matemáticas avanzadas o generación de código en producción.

## Enlaces

- [Hugging Face: arehmanshahliani/urdu-english-qwen2.5-0.5b-sft](https://huggingface.co/arehmanshahliani/urdu-english-qwen2.5-0.5b-sft)
- [Qwen2.5-0.5B (modelo base)](https://huggingface.co/Qwen/Qwen2.5-0.5B)
- [Repositorio Qwen2.5 en GitHub](https://github.com/QwenLM/Qwen2.5)
- [Documentación de Qwen2 en Transformers](https://huggingface.co/docs/transformers/model_doc/qwen2)
