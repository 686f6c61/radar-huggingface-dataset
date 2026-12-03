# Aerixnerdy/Qwen3.6-27B-Heretic-Uncensored-FINETUNE-NEO-CODE-Di-IMatrix-MAX-GGUF

## Resumen

Qwen3.6-27B-Heretic-Uncensored-FINETUNE-NEO-CODE-Di-IMatrix-MAX-GGUF es una cuantizacion GGUF de un ajuste fino del modelo DavidAU/Qwen3.6-27B-Heretic2-Uncensored-Finetune-Thinking, a su vez derivado del Qwen3.6-27B de Qwen. Lo publica el usuario Aerixnerdy en Hugging Face bajo licencia Apache 2.0. El modelo parte de una base Qwen de 27B (26.895.998.464 parametros reales segun safetensors) y aplica un proceso de "abliteration"/"heretic" para eliminar los rechazos del modelo original, seguido de un ajuste fino con Unsloth sobre un dataset personalizado orientado a escritura creativa, ficcion y roleplay.

La propuesta de valor es doble: por un lado, un modelo sin censura (la model card reporta 4 rechazos de 100 frente a 99 de 100 del Qwen original, con una divergencia KL de 0,0469); por otro, una cuantizacion "NEO/Code Di-Matrix" que, segun el autor, conserva el 94 % del rendimiento de BF16 en Q4/IQ4 y cerca del 98 % en Q6. El modelo se distribuye exclusivamente en formato GGUF, con un repositorio de 182,2 GB que agrupa multiples niveles de cuantizacion.

Es relevante para quienes necesitan un modelo de 27B con contexto largo (la model card menciona 256k), capacidad de generacion de ficcion y roleplay sin restricciones de contenido, y que pueda ejecutarse en hardware de consumo mediante llama.cpp u Ollama. No obstante, conviene tratar con cautela las afirmaciones de rendimiento de la model card, que no estan respaldadas por benchmarks publicos estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.6-27B; detalles de atencion no disponibles) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256k (segun la model card) |
| Tipos de cuantizacion | GGUF en multiples niveles (Q4, IQ4, Q6, IQ2_M mencionados; catalogo completo no disponible) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 182,2 GB con varias cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros heredado de la familia Qwen3.6. El pipeline declarado es image-text-to-text, lo que sugiere que la base conserva capacidades multimodales de vision, aunque la informacion disponible no detalla la arquitectura exacta de atencion ni la composicion del dataset de preentrenamiento original.

El proceso de entrenamiento consta de tres etapas segun la model card: primero, un "heretic'ing" o abliteration sobre Qwen3.6-27B para reducir los rechazos (divergencia KL de 0,0469 respecto al original); segundo, un ajuste fino con Unsloth sobre un dataset personalizado orientado a escritura creativa, ficcion y roleplay; y tercero, la cuantizacion GGUF mediante el esquema "NEO/Code Di-Matrix", que el autor describe como una ingenieria de cuantizacion guiada por benchmarks en lugar de una aproximacion uniforme. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y escritura creativa: ficcion, generacion de tramas y subtramas, continuacion de escenas, narrativa en multiples generos (ciencia ficcion, romance, etc.).
- Roleplay y conversacion multi-turno con contexto largo.
- Razonamiento en modo thinking (la base es un modelo "Thinking"; se mencionan etiquetas think en la model card).
- Capacidades de codigo y matematicas heredadas de la base Qwen3.6-27B, reforzadas segun el autor por el ajuste fino.
- Procesamiento image-text-to-text (pipeline declarado), aunque no se detalla el alcance de la vision.
- Multilingue limitado a ingles y chino.
- Sin censura: rechazos reducidos a 4 de 100 segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de ficcion y narrativa larga: el modelo puede mantener coherencia en relatos extensos gracias a su ventana de contexto de 256k, adecuado para novelas por entregas o guiones con multiples tramas.
- Roleplay conversacional sin restricciones: util en plataformas de entretenimiento o simulacion donde se requiere libertad de contenido y coherencia multi-turno.
- Continuacion de escenas y "scene continue": escritores pueden alimentar un borrador y pedir continuaciones estilisticamente consistentes, aprovechando el ajuste fino en prosa vivida.
- Generacion de tramas y subtramas: para herramientas de ideacion narrativa que necesitan producir estructuras argumentales ramificadas.
- Asistencia a guionistas y novelistas en generos especificos (ciencia ficcion, romance): el ajuste fino cubre "all genres" segun los tags.
- Despliegue local en hardware de consumo: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU consumer, lo que facilita prototipado sin infraestructura cloud.
- Investigacion sobre alineacion y censura: util para estudiar el efecto de la abliteration comparando con el Qwen3.6-27B original.

## Benchmarks y rendimiento

La model card incluye benchmarks internos del autor (Nightmedia) sobre el modelo base ajustado, no sobre esta cuantizacion concreta:

| Metrica | Este modelo (mxfp8, modo instruct) | Qwen3.6-27B original (mxfp8, modo instruct) |
|---|---|---|
| ARC-C | 0,673 | 0,647 |
| ARC-E | 0,846 | 0,803 |
| BoolQ | 0,905 | 0,910 |
| HellaSwag | no disponible | 0,773 |
| OpenBookQA | no disponible | 0,450 |
| PIQA | no disponible | 0,806 |
| WinoGrande | no disponible | 0,742 |

Ademas, la model card reporta que Q4/IQ4 alcanza el 94 % del rendimiento de BF16, Q6 cerca del 98 % e IQ2_M el 83 %. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 27B parametros, Q4/IQ4 requiere aproximadamente 16-18 GB; Q6 en torno a 22-24 GB; IQ2_M alrededor de 8-10 GB (estimaciones orientativas segun tamano y cuantizacion, no confirmadas en la informacion).
- GPU recomendadas: A100 40/80 GB o H100 para BF16 y contexto largo; RTX 4090 (24 GB) para Q4/Q6 con contexto moderado; RTX 3090 (24 GB) similar.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizaciones Q4 o Q6; IQ2_M podria caber en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; vLLM y TGI requeririan conversion a safetensors (no incluida en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.6-27B Heretic NEO GGUF) | 26,9B | 256k | Apache 2.0 | GGUF | Sin censura, ajuste en ficcion |
| Qwen3.6-27B (original) | 27B | 256k (segun card) | Apache 2.0 | safetensors/GGUF | Con censura, base del ajuste |
| DavidAU/Qwen3.6-27B-Heretic2-Uncensored-Finetune-Thinking | 27B | no disponible | Apache 2.0 | safetensors | Modelo base directo de este GGUF |
| Qwen3.6-40B (variante DavidAU) | 40B | no disponible | Apache 2.0 | GGUF | Mayor tamano, orientado a creatividad e investigacion |

La comparativa con modelos de otras familias (Llama, Gemma) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos, lo que implica que el modelo puede generar contenido inapropiado, ofensivo o danino sin filtros; no es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de 27B, agravado en contextos de ficcion donde la verificacion factual no es prioritaria.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Las afirmaciones de rendimiento de la model card (94 % de BF16 en Q4, "excede a Qwen3.6-27B") proceden de benchmarks internos del autor y no de evaluaciones independientes; deben tomarse con cautela.
- El repositorio es muy grande (182,2 GB) por agrupar multiples cuantizaciones; conviene descargar solo el archivo necesario.
- Sin datos publicados sobre tool calling, agentes o latencia, lo que limita su evaluacion para uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede acarrear responsabilidades legales segun la jurisdiccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aerixnerdy/Qwen3.6-27B-Heretic-Uncensored-FINETUNE-NEO-CODE-Di-IMatrix-MAX-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.6-27B-Heretic2-Uncensored-Finetune-Thinking
- Perfil del autor del ajuste original: https://huggingface.co/DavidAU
- Colecciones de DavidAU: https://huggingface.co/DavidAU/collections
- Modelo sucesor mencionado (Qwen3.6-27B Fable Fusion 711): https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Variante Qwen3.6-40B de DavidAU: https://huggingface.co/DavidAU/Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-Di-IMatrix-MAX-GGUF
- Variante Qwen3.5-9B de DavidAU: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
