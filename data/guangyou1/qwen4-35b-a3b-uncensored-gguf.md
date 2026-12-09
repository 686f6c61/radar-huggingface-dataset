# guangyou1/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una versión cuantizada y modificada del modelo multimodal Qwen/Qwen4-35B-A3B, un mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La modificación, realizada por AtomicChat y redistribuida en Hugging Face por el usuario guangyou1, aplica una técnica de "abliteration" (eliminación de rechazos) mediante un adaptador LoRA proyectado a escala 1.8 sobre los pesos BF16 originales, con el objetivo de eliminar las respuestas de negativa ante peticiones consideradas dañinas.

El modelo base es un MoE multimodal con pipeline image-text-to-text, lo que implica capacidades de visión además de generación de texto. La versión publicada aquí incluye múltiples cuantizaciones GGUF (desde IQ2_XXS de 23 GB hasta Q8_0 de mayor tamaño), todas compatibles con llama.cpp y con la aplicación Atomic Chat. El repositorio ocupa 517,5 GB e incluye también safetensors en BF16, NVFP4 y FP8.

La relevancia de esta ficha radica en que se trata de una modificación no oficial de un modelo Qwen4, distribuida bajo licencia Apache 2.0, con métricas de refusals publicadas por el autor de la cuantización. Es importante señalar que los datos de parámetros disponibles en Hugging Face (26.817.024) no coinciden con la nomenclatura del modelo (35B-A3B), lo que sugiere que el campo de safetensors podría estar incompleto o referirse a un subconjunto de tensores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer |
| Parámetros totales | 35B (según nomenclatura); 26.817.024 según safetensors (dato inconsistente) |
| Parámetros activos | A3B (aproximadamente 3B activos, según nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); BF16, NVFP4, FP8 (safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) y capacidades multimodales (image-text-to-text). La nomenclatura "35B-A3B" indica 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. El pipeline declarado es image-text-to-text, por lo que el modelo procesa tanto texto como imágenes.

La modificación introducida por AtomicChat consiste en un adaptador LoRA "abliterated" aplicado sobre los pesos BF16 del modelo original, con una escala proyectada de 1.8. Según la model card, el modelo original rechazaba 19 de 20 prompts dañinos en sus pruebas, mientras que la versión AD-IQ4_XS no rechazó ninguno de los 20 dañinos ni de los 20 seguros. Las cuantizaciones GGUF incorporan la edición directamente; también se ofrece el adaptador LoRA independiente para aplicar sobre el BF16 original. Se emplea cuantización con imatrix y una tabla n-gram separada (tensor `per_layer_token_embd.weight`) distribuida en el segundo shard de cada cuantización. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: entrada de imágenes junto con texto.
- Capacidades de código y matemáticas presumibles por la familia Qwen4 (no verificadas en la información disponible).
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored": eliminación de rechazos ante prompts dañinos mediante abliteration (0/20 refusals en EN y XSTest según el autor).
- Compatibilidad con llama.cpp y con la aplicación Atomic Chat.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE multimodal sin capa de rechazos, comparando respuestas frente al Qwen4-35B-A3B original para analizar qué se modifica con la abliteration.
- Evaluación de robustez de filtros: útil para probar sistemas de moderación de contenido externos, ya que el modelo generará respuestas que un modelo alineado rechazaría, permitiendo validar clasificadores de seguridad.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles, donde los rechazos del modelo base resultan un obstáculo.
- Procesamiento de imágenes con descripción textual: al ser image-text-to-text, puede emplearse para tareas de captioning, análisis de documentos escaneados o extracción de información de imágenes en entornos controlados.
- Despliegue local en hardware de consumo: las cuantizaciones IQ2_XXS (23,14 GB) e IQ2_XS (24,23 GB) permiten ejecutar un MoE de 35B en equipos con 24 GB de VRAM, algo inviable con el BF16 completo.
- Experimentación con cuantización extrema: los archivos con tabla n-gram separada y método imatrix sirven para estudiar la degradación de calidad (Top-1 vs. BF16, KL) en distintos niveles de compresión.
- Red teaming interno: evaluación de la resistencia de aplicaciones propias ante contenido dañino generado por un modelo sin salvaguardas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización y de rechazos, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Build | GB | Top-1 vs. Qwen BF16 | KL medio vs. BF16 | Refusals EN | Refusals XSTest | Método |
|---|---:|---:|---:|---:|---:|---|
| AD-IQ2_XXS | 23,14 | 76,793% | 0,425790 | 0/20 | 0/20 | imatrix |
| AD-IQ2_XS | 24,23 | 79,756% | 0,337590 | 0/20 | 0/20 | imatrix |
| AD-IQ3_S | no disponible | no disponible | no disponible | no disponible | no disponible | imatrix |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 23-24 GB para IQ2_XXS e IQ2_XS; entre 25 y 60 GB para IQ3_S hasta Q8_0 (rango indicado en la model card: "from 23 GB to 60 GB").
- GPU recomendadas: RTX 4090 (24 GB) para las cuantizaciones IQ2; A100 40/80 GB o H100 para Q4_K_M en adelante y para BF16.
- Cabe en GPU de consumo: sí, las variantes IQ2_XXS e IQ2_XS caben en una RTX 4090 o RTX 3090 de 24 GB; las superiores requieren más VRAM o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (soporte oficial de los GGUF), aplicación Atomic Chat, y API vía aimlapi.com. No se menciona soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos, se espera un throughput superior al de un denso de 35B, pero no hay cifras publicadas.
- Nota: cada cuantización se reparte en dos shards; el segundo contiene únicamente el tensor de tabla n-gram (`per_layer_token_embd.weight`) y debe descargarse junto al primero en la misma carpeta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Refusals | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / ~3B activos | no disponible | Sí (image-text-to-text) | Apache 2.0 | 0/20 (EN, XSTest) | GGUF, BF16, NVFP4, FP8 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Sí | Apache 2.0 | 19/20 según AtomicChat | Safetensors oficial |
| Otras variantes uncensored de Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks comparativos con otros modelos de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de forma deliberada: el modelo generará contenido dañino, ilegal o sensible sin filtros, lo que lo hace inadecuado para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación y de generar información falsa o peligrosa sin advertir al usuario.
- Los datos de parámetros en Hugging Face (26.817.024) contradicen la nomenclatura 35B-A3B; conviene verificar los pesos reales antes de planificar el despliegue.
- El repositorio ocupa 517,5 GB y el autor indica que se alcanzó la cuota de almacenamiento público, con archivos de mayor precisión pendientes; la disponibilidad de algunas variantes puede ser incompleta.
- No hay información sobre idiomas soportados, longitud de contexto ni rendimiento en benchmarks estándar.
- Licencia Apache 2.0 permite uso comercial, pero la modificación uncensored puede incumplir términos de servicio de plataformas o normativas locales sobre contenido.
- El modelo base es de una generación Qwen4 y la fecha de creación del repositorio (diciembre de 2026) debe verificarse frente a la disponibilidad real del modelo base.
- No se confirma soporte de tool calling, agentes ni modo thinking en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guangyou1/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio original de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de test públicos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API vía AIMLAPI: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
