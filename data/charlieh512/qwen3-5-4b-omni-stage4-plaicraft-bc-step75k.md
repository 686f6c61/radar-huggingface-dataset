# CharlieH512/qwen3.5-4b-omni-stage4-plaicraft-bc-step75k

## Resumen

`CharlieH512/qwen3.5-4b-omni-stage4-plaicraft-bc-step75k` es un checkpoint de investigación publicado por el usuario CharlieH512, derivado mediante fine-tuning del modelo base `Qwen/Qwen3.5-4B`. El checkpoint pertenece a una etapa concreta ("stage4") de un pipeline de entrenamiento denominado "plaicraft", en la iteración 75.000 pasos de un proceso de *behaviour cloning* (BC), orientado a un agente encarnado (*embodied agent*) que opera en Minecraft mediante entradas de teclado y ratón y con capacidad de conversación *full-duplex* de voz a voz (*speech-to-speech*).

El modelo se distribuye en formato safetensors y está etiquetado para su uso con vLLM y NeMo, lo que indica una orientación hacia inferencia de alto rendimiento y pipelines de voz/agente. El repositorio ocupa 32,6 GB, un tamaño considerable para un modelo de 4.000 millones de parámetros, coherente con pesos en precisión alta (por ejemplo bf16) y posiblemente componentes adicionales de audio o cabezales específicos del agente.

Su relevancia es acotada: se trata de un checkpoint intermedio de investigación, con licencia "other" aún no elegida definitivamente ("not-yet-chosen") y acceso restringido (gated), sin descargas ni likes registrados. No está pensado como un modelo de producción generalista, sino como evidencia reproducible de un experimento de entrenamiento de agentes multimodales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); detalles específicos de la etapa no disponibles |
| Parámetros totales | 4B (heredados del modelo base; no se detalla si se añadieron cabezales) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ/GPTQ no anunciadas) |
| Idiomas soportados | No disponible |
| Licencia | other ("not-yet-chosen" en la model card) |
| Formato de pesos | safetensors |
| Librería / runtime | vLLM, NeMo |
| Tamaño del repositorio | 32,6 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Acceso | Restringido (gated) |
| Fecha de creación | 2026-11-05 |
| Última actualización | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer de 4.000 millones de parámetros de la familia Qwen3.5. Sobre esa base se ha aplicado un proceso de fine-tuning en etapas ("stage4") dentro de un pipeline llamado "plaicraft", con *behaviour cloning* sobre trayectorias de un agente que interactúa con Minecraft. La iteración publicada corresponde al paso 75.000 ("step75k"), lo que sugiere un entrenamiento prolongado sobre datos de demostración de un agente encarnado.

Las etiquetas del repositorio indican capacidades de *full-duplex speech-to-speech* y control mediante teclado y ratón, lo que implica que el checkpoint integra (o está diseñado para integrarse con) módulos de entrada/salida de audio y de acción discreta sobre el entorno del juego. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá de la naturaleza multimodal y de agente del pipeline.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-4B.
- Conversación de voz a voz en modo *full-duplex* (según etiquetas del repositorio).
- Control de un agente encarnado en Minecraft mediante acciones de teclado y ratón.
- Comportamiento de agente entrenado por *behaviour cloning* sobre trayectorias de demostración.
- Integración prevista con vLLM y NeMo para despliegue de alto rendimiento.
- Soporte de *tool calling* / *function calling*: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo *thinking* o razonamiento extendido: no disponible explícitamente.

## Casos de uso

- Investigación en agentes encarnados: el checkpoint sirve como referencia reproducible de una etapa intermedia (paso 75.000) de un pipeline de *behaviour cloning*, útil para estudiar la evolución del comportamiento del agente a lo largo del entrenamiento.
- Evaluación de *full-duplex speech-to-speech* en entornos de juego: permite probar interacción conversacional continua con el agente mientras este ejecuta acciones en Minecraft, aprovechando las etiquetas de speech-to-speech del repositorio.
- Reproducción de experimentos de "plaicraft": investigadores que sigan la misma línea pueden comparar curvas de rendimiento entre checkpoints de distintas etapas y pasos.
- Desarrollo de agentes que combinan entrada de teclado/ratón con diálogo: útil para prototipar interfaces donde el usuario habla y el agente actúa sobre un entorno simulado.
- Integración en pipelines vLLM/NeMo para servir el modelo junto con módulos de audio y de acción, evaluando latencia y throughput en un entorno de investigación.
- Estudio de fine-tuning multimodal sobre bases Qwen3.5-4B: el checkpoint documenta qué tipo de datos y etapas producen capacidades de agente encarnado a partir de un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4B en bf16 requiere del orden de 8-10 GB de VRAM solo para pesos, más overhead de contexto y KV cache; el repositorio de 32,6 GB sugiere componentes adicionales (audio, cabezales) que pueden incrementar el requisito.
- GPU recomendadas: no disponibles explícitamente. Por tamaño, cabría esperar compatibilidad con GPUs de 16-24 GB (RTX 4090, A10, L4) para el modelo base en bf16, y con A100/H100 para servir con vLLM/NeMo junto con módulos de audio.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) para el modelo base en bf16 o cuantizado, aunque no está confirmado para el checkpoint completo.
- Opciones de despliegue: vLLM y NeMo (según etiquetas del repositorio); no se anuncia soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CharlieH512/qwen3.5-4b-omni-stage4-plaicraft-bc-step75k | 4B | No disponible | other (not-yet-chosen) | Gated en HF | Checkpoint de investigación de agente encarnado en Minecraft |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible en esta ficha | Según Qwen (no detallada aquí) | Público en HF | Base generalista de texto; sin capacidades de agente ni speech-to-speech |
| Alternativas de agente encarnado en Minecraft | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativas publicadas en la información proporcionada |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas de la misma categoría (agentes encarnados con speech-to-speech en Minecraft).

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (paso 75.000 de una etapa "stage4"), no un modelo final pulido para producción.
- Licencia "other" con estado "not-yet-chosen": las condiciones de uso comercial no están definidas y deben consultarse antes de cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su distribución y reproducibilidad abierta.
- Sin descargas ni likes registrados: no hay evidencia comunitaria de validación ni de estabilidad en uso real.
- No se documentan idiomas soportados, longitud de contexto ni cuantizaciones disponibles.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al derivar de un modelo base generalista, hereda los sesgos del mismo.
- Capacidades de agente limitadas al dominio de entrenamiento (Minecraft con teclado y ratón); no hay garantía de generalización a otros entornos.
- El tamaño del repositorio (32,6 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.
- No se proporcionan benchmarks que permitan verificar el rendimiento real del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/CharlieH512/qwen3.5-4b-omni-stage4-plaicraft-bc-step75k
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos) asociados a este checkpoint.
