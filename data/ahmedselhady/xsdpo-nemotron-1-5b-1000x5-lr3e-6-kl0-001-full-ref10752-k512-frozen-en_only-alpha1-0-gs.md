# ahmedselhady/XSDPO-Nemotron-1.5B-1000x5-lr3e-6-kl0.001-full-ref10752-k512-frozen-en_only-alpha1.0-gs

## Resumen

XSDPO-Nemotron-1.5B es un ajuste fino (fine-tune) del modelo nvidia/Nemotron-Research-Reasoning-Qwen-1.5B, publicado por el usuario ahmedselhady en Hugging Face. Se trata de un checkpoint experimental de investigación en el que se aplica SDPO (una variante de optimización por preferencias) combinado con GRPO sobre un conjunto de datos de matemáticas y razonamiento, según indica el propio nombre del repositorio y la model card. El modelo conserva la arquitectura Qwen2 del modelo base, con 1.777.088.000 parámetros totales.

El interés de esta ficha es limitado pero concreto: sirve como artefacto reproducible de un experimento de entrenamiento con RL (refuerzo) sobre un modelo de razonamiento pequeño, útil para investigadores que quieran estudiar la dinámica de SDPO/GRPO o reutilizar el checkpoint. No es un modelo pensado para producción ni para uso general: la model card es mínima, no documenta licencia, idiomas ni datos de entrenamiento más allá del identificador del run, y el repositorio ocupa 28,4 GB (probablemente por acumulación de checkpoints en el historial de revisiones).

La relevancia actual es, por tanto, la de un caso de estudio dentro del ecosistema de modelos de razonamiento compactos de la familia Nemotron/Qwen, donde el modelo base (1.5B) ya está diseñado para tareas de razonamiento matemático y lógico. Este fine-tune concreto debe evaluarse con cautela y siempre en relación con su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), heredada del modelo base |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2 suele soportar contextos de 32k, pero no se confirma aqui) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (el sufijo "en_only" del nombre sugiere entrenamiento solo en ingles, pero no se documenta) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del nvidia/Nemotron-Research-Reasoning-Qwen-1.5B, que a su vez es un Qwen2 de 1.5B parámetros orientado a razonamiento. La arquitectura subyacente es un transformer decoder-only estándar con atención completa; no hay innovaciones de arquitectura propias de este checkpoint. El entrenamiento aplicado es SDPO (una variante de optimización por preferencias) combinado con GRPO, según la model card, sobre el run identificado como `macereason-math-1000x5-nemotron-1.5b-lr3e-6-kl0.001-full-ref10752-k512-frozen-en_only-alpha1.0-gs`.

Los hiperparámetros visibles en el nombre del run indican: learning rate 3e-6, coeficiente KL 0.001, 1000 pasos por 5 (1000x5), referencia de 10752 (probablemente tamaño de dataset o de batch de referencia), k=512, alpha=1.0, y entrenamiento "en_only" (solo inglés). La revisión publicada corresponde al checkpoint step 400, accesible mediante `revision="step-400"`; la rama principal sigue el último step publicado. No se documentan el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO adicional más allá del propio SDPO/GRPO.

## Capacidades

- Generación de texto y razonamiento paso a paso, heredadas del modelo base Nemotron-Research-Reasoning-Qwen-1.5B.
- Razonamiento matemático y lógico, presumiblemente reforzado por el entrenamiento con GRPO sobre datos de matemáticas (según el nombre del run).
- Etiquetas think: el modelo base emplea formato de razonamiento explícito; este checkpoint conserva ese comportamiento, aunque no se detalla en la model card.
- Soporte de tool calling / function calling: no documentado; no se puede asumir.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el formato de razonamiento del base lo permite.
- Capacidades multilingües: no documentadas; el sufijo "en_only" sugiere que el entrenamiento fue solo en inglés.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigación en RL para LLM: reproducir o analizar el efecto de SDPO+GRPO sobre un modelo de 1.5B comparando el checkpoint step 400 con el modelo base en tareas de matemáticas.
- Estudio de dinámica de entrenamiento: cargar distintas revisiones (`step-400` y sucesivas) para trazar la evolución de la pérdida KL y del rendimiento en razonamiento.
- Evaluación de formatos de razonamiento: analizar cómo el entrenamiento con GRPO afecta a la estructura de las etiquetas think y a la longitud de las cadenas de razonamiento.
- Prototipado de pipelines de verificación matemática: usar el modelo como generador de soluciones candidatas en un sistema de self-consistency con verificación externa, dado su tamaño reducido.
- Fine-tuning posterior como punto de partida: servir de inicialización para experimentos propios de RL sobre modelos pequeños, aprovechando que ya ha pasado por un ciclo de GRPO.
- Docencia y divulgación: ejemplo didáctico de cómo se nombra y versiona un run de entrenamiento con hiperparámetros explícitos en el identificador del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para pesos (1,78B parámetros x 2 bytes), más overhead de activaciones y KV cache; en la práctica, unos 5-6 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060/4060, RTX 4070, RTX 4090) es suficiente para inferencia en fp16; A100/H100 no son necesarias salvo para entrenamiento o batches grandes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no se proporciona conversión oficial).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| XSDPO-Nemotron-1.5B (este) | 1,78B | No disponible | No disponible | Hugging Face, 627 descargas |
| nvidia/Nemotron-Research-Reasoning-Qwen-1.5B (base) | ~1,5B | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| Qwen2-1.5B-Instruct | ~1,5B | 32k (tipico en Qwen2) | Apache 2.0 (tipico en Qwen2) | Hugging Face, ampliamente disponible |

La comparación con Qwen2-1.5B-Instruct se ofrece solo como referencia de categoría (mismo orden de tamaño); no se dispone de datos de rendimiento comparables para este checkpoint. El modelo base Nemotron es la referencia directa más adecuada para evaluar el efecto del entrenamiento SDPO+GRPO.

## Limitaciones y advertencias

- La model card es mínima: no documenta licencia, idiomas, dataset ni métricas, lo que impide evaluar su idoneidad para uso comercial.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base (nvidia/Nemotron-Research-Reasoning-Qwen-1.5B) antes de cualquier despliegue.
- Entrenamiento presumiblemente solo en inglés ("en_only" en el identificador): el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación y de sobreajuste a formatos de razonamiento matemático, dado el entrenamiento con GRPO sobre un dataset específico.
- Es un checkpoint de investigación (step 400 de un run), no un modelo final validado; puede presentar inestabilidades o degradación respecto al base.
- Sesgos: no documentados; hereda los del modelo base y los del dataset de entrenamiento, que no se describe.
- El repositorio ocupa 28,4 GB, probablemente por checkpoints intermedios; conviene descargar solo la revisión necesaria (`revision="step-400"`) para ahorrar espacio.
- No se publican variantes cuantizadas ni resultados de benchmarks, lo que dificulta la planificación de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedselhady/XSDPO-Nemotron-1.5B-1000x5-lr3e-6-kl0.001-full-ref10752-k512-frozen-en_only-alpha1.0-gs
- Modelo base: https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B
- Perfil del autor: https://huggingface.co/ahmedselhady
- Paper de GRPO (referencia general): https://arxiv.org/abs/2402.03300
- No se han encontrado en la busqueda web papers, blogs, repos o demos adicionales especificos de este checkpoint.
