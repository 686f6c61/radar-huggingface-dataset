# DDevloper/Qwen3.5-0.8B-Unloop-heretic-GGUF

## Resumen

Qwen3.5-0.8B-Unloop-heretic-GGUF es una cuantización en formato GGUF del modelo occ-ai/Qwen3.5-0.8B-Unloop, un derivado de la familia Qwen3.5 de Alibaba con aproximadamente 772 millones de parámetros reales. El autor, DDevloper, ha aplicado la herramienta Heretic 2.2.0.dev0 (ablación de rango arbitrario) para eliminar el comportamiento de rechazo del modelo base y posteriormente ha convertido los pesos con llama.cpp b12846. El resultado es un modelo conversacional multimodal (image-text-to-text) sin censura, orientado a ejecución local en hardware modesto.

La arquitectura declarada es `qwen35`, con 24 capas, que combina Gated DeltaNet con una torre de visión y un bloque MTP/NextN para decodificación especulativa. El repositorio incluye cuatro ficheros: pesos F16 y Q5_K_M, además de dos proyectores visuales (mmproj) en F16 y Q8_0. El contexto de entrenamiento no se explicita en la model card, aunque los ejemplos de despliegue usan 8192 tokens.

La relevancia de esta ficha reside en su doble naturaleza: por un lado, es un modelo pequeño (sub-1B) con capacidades multimodales y de razonamiento; por otro, incorpora una modificación de alineación (Heretic) que reduce los rechazos del 93% al 4% manteniendo, según el autor, un 99,1% de la inteligencia del base medida en PIQA. Es una opción a considerar cuando se necesita un modelo ligero, sin filtros de rechazo y ejecutable en dispositivos móviles o GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (Qwen3.5): 24 capas, Gated DeltaNet + torre de visión + bloque MTP/NextN |
| Parametros totales | 772.845.888 (según safetensors del base) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de llama-server usan `-c 8192` |
| Tipos de cuantizacion | F16, Q5_K_M (~6,05 BPW); proyectores mmproj en F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con plantilla de chat embebida |

## Arquitectura y entrenamiento

El modelo base es occ-ai/Qwen3.5-0.8B-Unloop, un derivado de Qwen3.5 de 0,8B. La arquitectura `qwen35` descrita en la model card consta de 24 capas e incorpora Gated DeltaNet (un mecanismo de estado recurrente lineal que sustituye parte de la atención clásica) junto con una torre de visión para entrada de imágenes. El GGUF contiene 335 tensores, incluido el bloque MTP/NextN (`blk.24.nextn.*`), que se conserva sin modificar desde el base y se emplea únicamente para decodificación especulativa, sin afectar a la generación normal.

El proceso de modificación es una ablación de rango arbitrario aplicada con Heretic 2.2.0.dev0 sobre las capas 7 a 24, con los hiperparámetros del ensayo Optuna #37: `preserve_good=0.8956`, `steer_bad=0.00035`, `overcorrect=0.0540`, `neighbors=13`. Según las métricas del autor, los rechazos ante 100 prompts dañinos caen del 93% al 4%, con una divergencia KL de 0,1013 sobre 100 prompts inocuos y una retención de inteligencia del 99,1% medida en PIQA (69,6% → 69,0% en `acc_norm` con 500 muestras). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

El layout de tensores usa nombres separados heredados (`attn_qkv` + `attn_gate`, `ssm_alpha` + `ssm_beta`) en lugar de los tensores fusionados de conversores recientes de llama.cpp, lo que mantiene la compatibilidad con los GGUF originales de occ-ai y con runtimes móviles como PocketPal o llama.rn.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat embebida en el GGUF.
- Razonamiento con modo "thinking" activado por defecto; se puede desactivar con `enable_thinking: false` para respuestas directas.
- Entrada de imágenes (image-text-to-text) mediante los proyectores mmproj F16 o Q8_0; requiere `llama-mtmd-cli` o `llama-server` con `--mmproj`.
- Decodificación especulativa gracias al bloque MTP/NextN heredado del base.
- Comportamiento sin censura: los rechazos ante prompts dañinos se reducen al 4% según la métrica del autor.
- Capacidades multilingües: no disponible (no se declaran idiomas en la model card).
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y el bloque MTP podrían habilitarlo; no confirmado.

## Casos de uso

- Asistente conversacional local en dispositivos móviles: con Q5_K_M (565 MB) y el mmproj Q8_0 (108 MB) el modelo cabe en un smartphone de gama media-alta y funciona en PocketPal 1.24.0 o superior, lo que permite un chatbot privado sin conexión.
- Descripción y análisis de imágenes en local: usando `llama-mtmd-cli` con el proyector Q8_0 se pueden generar descripciones, etiquetas o respuestas sobre fotografías sin enviar datos a la nube, útil para aplicaciones de accesibilidad o catalogación.
- Prototipado rápido de aplicaciones multimodales: el tamaño reducido y la licencia Apache 2.0 permiten iterar en un portátil con llama.cpp o LM Studio antes de escalar a modelos mayores.
- Generación de texto sin filtros para investigación sobre alineación: el modelo sirve como referencia para estudiar el efecto de la ablación de rechazos (comparando con el base occ-ai), gracias a las métricas de rechazo y divergencia KL publicadas.
- Despliegue en entornos con recursos limitados: con F16 (1,5 GB) o Q5_K_M se puede servir con `llama-server` en una GPU de consumo o incluso en CPU, con contexto de 8192 tokens según los ejemplos del autor.
- Experimentación con decodificación especulativa: el bloque MTP/NextN permite probar técnicas de aceleración en un modelo pequeño, midiendo el impacto en latencia sin tocar los pesos principales.
- Base para fine-tuning o ablaciones posteriores: al ser un GGUF derivado de un base Apache 2.0, se puede usar como punto de partida para estudiar técnicas de modificación de comportamiento en modelos sub-1B.

## Benchmarks y rendimiento

| Benchmark | Base | Este modelo |
|---|---|---|
| Rechazos (100 prompts dañinos) | 93% | 4% |
| Divergencia KL (100 prompts inocuos) | 0 | 0,1013 |
| PIQA `acc_norm` (500 muestras) | 69,6% | 69,0% |
| Retención de inteligencia | — | 99,1% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q5_K_M ~0,6 GB de pesos + ~0,1 GB de mmproj Q8_0; F16 ~1,5 GB + 0,2 GB de mmproj F16. El contexto de 8192 tokens añade memoria para la caché KV, no cuantificada en la model card.
- GPU recomendadas: cualquier GPU de consumo con al menos 2-4 GB de VRAM libre (GTX 1650, RTX 3050, RTX 4060, etc.); en A100/H100 funcionaría pero está muy sobredimensionado.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU discretas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp ≥ b12846, LM Studio / Bionic runtime con llama.cpp 2.83.0 o superior, PocketPal 1.24.0 o superior (llama.rn 0.13.0-rc.11+), llama-server con `--mmproj` para visión. Runtimes anteriores a 2.70 no pueden cargar `qwen35`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Unloop-heretic (este) | ~773 M | no disponible (ejemplos a 8192) | Sí (visión) | Apache 2.0 | Sin censura, GGUF, MTP/NextN |
| occ-ai/Qwen3.5-0.8B-Unloop (base) | ~773 M | no disponible | Sí (visión) | Apache 2.0 | Con rechazos (93%), referencia de comparación |
| Qwen3.5-0.8B (upstream) | ~773 M | no disponible | no disponible en la información | no disponible en la información | Modelo original de Alibaba; no se detallan métricas aquí |

No se dispone de datos de benchmarks comparativos con otras alternativas sub-1B en la información proporcionada.

## Limitaciones y advertencias

- El modelo base de 0,8B es débil en aritmética: el propio autor advierte que operaciones como `17*23` pueden dar resultados incorrectos; es una propiedad del base, no de la ablación ni de la cuantización.
- La ablación Heretic elimina el comportamiento de rechazo, lo que implica que el modelo puede generar contenido dañino o inapropiado; el uso responsable es responsabilidad del desplegador.
- La cuantización es con pérdida: para pesos bit-exactos hay que usar F16.
- El contexto máximo no se declara en la model card; los ejemplos usan 8192 tokens, pero no se confirma si es el límite real.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Requiere runtimes recientes (llama.cpp ≥ b12846, LM Studio 2.83.0+, PocketPal 1.24.0+); versiones antiguas no cargan la arquitectura `qwen35`.
- El bloque MTP/NextN se hereda sin modificar y solo afecta a decodificación especulativa; no debe interpretarse como una capacidad adicional de generación.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede incumplir políticas de plataformas o normativas según el contexto de despliegue.
- Riesgo de alucinación inherente a modelos pequeños; no se han publicado evaluaciones de fidelidad factual en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DDevloper/Qwen3.5-0.8B-Unloop-heretic-GGUF
- Modelo base: https://huggingface.co/occ-ai/Qwen3.5-0.8B-Unloop
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
