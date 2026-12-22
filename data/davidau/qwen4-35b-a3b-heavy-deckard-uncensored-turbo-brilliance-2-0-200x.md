# DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x

## Resumen

Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x es un fine-tune del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario DavidAU en Hugging Face. Se trata de una variante "uncensored" y "abliterated" orientada a eliminar los mecanismos de rechazo del modelo original, combinada con el sistema propietario "Turbo Brilliance 2.0 200x" que el autor describe como un conjunto de modos de instrucción y razonamiento (54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh) más una capa de "constructos" de IA (15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs) que se inyectan en el prompt para especializar el comportamiento del modelo.

El modelo conserva la arquitectura Mixture of Experts del Qwen4-35B-A3B original (35B parámetros totales, 3B activos) y, según el autor, mantiene una ventana de contexto máxima de 1 millón de tokens. El repositorio ocupa 113,7 GB en safetensors en bfloat16, con pesos completos de 56.823.261.843 parámetros según los metadatos del Hub.

Es relevante porque ejemplifica una tendencia creciente de fine-tunes comunitarios sobre modelos MoE de última generación que buscan eliminar restricciones de seguridad y añadir capas de personalización mediante prompts estructurados, aunque con una documentación técnica y unas garantías de calidad muy limitadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; tag `qwen4_moe` |
| Parámetros totales | 56.823.261.843 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parámetros activos | 3B (según el nombre del modelo, no confirmado en la model card) |
| Longitud de contexto | Máximo 1 millón de tokens (según el autor); 100K tokens con Q4_K_M ocupa 23,3 GB de VRAM |
| Tipos de cuantización | El autor menciona Q4_K_M; el repositorio está en BF16 (114 GB, incluyendo 41 GB de BF16 ngram) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Tamaño del repositorio | 113,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Método de entrenamiento | Fine-tune con Unsloth sobre "Heavy Deckard Datasets" (5 datasets propios) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture of Experts del Qwen4-35B-A3B original: un transformer con capas MoE donde solo una fracción de los parámetros (3B según el nombre) se activa por token. El autor describe el proceso como un "light tune" sobre el modelo base, realizado con Unsloth en hardware local bajo Linux, utilizando cinco datasets propios denominados "Heavy Deckard Datasets". No se especifica el número de tokens de entrenamiento, la composición de los datasets ni si se emplearon técnicas de RLHF o DPO.

La innovación principal que reclama el autor es el sistema "Turbo Brilliance 2.0 200x", que no es un cambio arquitectónico sino una capa de prompting estructurado: modos de instrucción y razonamiento (54 + 54 + 54 + 54) y "constructos" de IA (15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs) que se inyectan en el prompt para especializar el modelo antes de que genere tokens. El autor afirma que cada constructo ocupa entre 2.000 y 4.000 tokens de instrucciones de precisión, y que los AGI Constructs pueden alcanzar 6.000-8.000 tokens. También menciona un sistema de ayuda interactiva que se activa escribiendo "help" en el chat. No hay evidencia técnica publicada de que estos mecanismos mejoren el rendimiento medible del modelo.

## Capacidades

- Generación de texto, razonamiento y modo "thinking" (etiquetas think), con modos de razonamiento bajo, alto y Xhigh seleccionables mediante prompt.
- Generación de código (el autor incluye un "Coder AI Construct").
- Escritura creativa, ficción, roleplay y generación de historias en múltiples géneros.
- Soporte de tool calling, function calling y agentes (tags `tools`, `agents`, `harness`).
- Capacidades multilingües en 16 idiomas (ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi).
- Pipeline image-text-to-text, lo que sugiere capacidades de visión, aunque la model card no detalla el soporte multimodal.
- Comportamiento "uncensored" y "abliterated": el autor afirma que se han eliminado los mecanismos de rechazo del modelo base.
- Sistema de "constructos" de IA y AGI que especializan el comportamiento del modelo según la tarea.

## Casos de uso

- Escritura creativa y narrativa: el modelo está orientado a la generación de ficción, historias y roleplay, con modos de instrucción que permiten ajustar el estilo y el género sin necesidad de reentrenamiento.
- Atención al cliente automatizada: la ventana de contexto de hasta 1 millón de tokens permite gestionar conversaciones multi-turno muy largas y mantener el historial completo de la interacción.
- Generación de código en producción: el soporte de tool calling y el "Coder AI Construct" permiten integrarlo en pipelines de CI/CD para generación y revisión de código, aunque la falta de benchmarks hace recomendable validar su calidad antes de usarlo en producción.
- Agentes autónomos y razonamiento multi-paso: los modos de razonamiento y los constructos de tipo "Agent AI Construct" están diseñados para tareas que requieren planificación y uso de herramientas.
- Asistencia educativa: el "Universal Teacher AI Construct" está pensado para explicar conceptos y tutorizar, aprovechando los modos de razonamiento alto para problemas complejos.
- Investigación sobre alineación y seguridad: al ser una variante "abliterated", puede usarse para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con el modelo base.
- Generación de contenido multilingüe: los 16 idiomas soportados permiten usarlo en aplicaciones de traducción, resumen o generación de contenido en mercados internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una velocidad de "más de 200 t/s (Q4KM)" y afirma que el modelo es "ULTIMATE SOTA", pero no aporta tablas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: Q4_K_M con 100K de contexto ocupa 23,3 GB de VRAM, con el "ngram" (14 GB) cargado en SSD o RAM; el repositorio completo en BF16 ocupa 113,7 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) podría ejecutar la cuantización Q4_K_M con contexto reducido, y para contexto largo o BF16 se requerirían A100/H100 con 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M con contexto moderado en GPUs de 24 GB o superiores.
- Opciones de despliegue: el autor menciona LM Studio, Unsloth, Ollama y vLLM; el repositorio usa la librería transformers con safetensors.
- Latencia y throughput: el autor afirma más de 200 t/s en Q4_K_M, sin especificar hardware ni condiciones de medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | 35B-A3B (56,8B en metadatos) | 1M tokens (según autor) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B-A3B | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otros fine-tunes "uncensored" de Qwen | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas cuantitativas publicadas para establecer una comparación de rendimiento con alternativas.

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": se han eliminado los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido dañino, ilegal o sesgado sin filtros. No es apto para aplicaciones orientadas al público sin una capa de moderación adicional.
- No hay benchmarks publicados que respalden las afirmaciones del autor sobre rendimiento, calidad o velocidad; las afirmaciones de "SOTA" y "200 t/s" no están verificadas.
- La model card no documenta la composición de los datos de entrenamiento ni el número de tokens, lo que dificulta evaluar sesgos y riesgos de contaminación.
- El sistema "Turbo Brilliance" y los "constructos" son mecanismos de prompting propietarios sin documentación técnica reproducible ni evidencia de mejora medible.
- La ventana de contexto de 1 millón de tokens es una afirmación del autor no verificada; el uso real de contextos muy largos requiere hardware considerable.
- El tamaño del repositorio (113,7 GB en BF16) y la inclusión de un "ngram" de 41 GB complican el despliegue en entornos con recursos limitados.
- La licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" puede entrar en conflicto con políticas de uso aceptable de plataformas y con normativas de contenido.
- El pipeline image-text-to-text sugiere capacidades de visión, pero no hay documentación sobre su funcionamiento ni su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos del autor en tendencia: https://huggingface.co/models?sort=trending&search=DavidAU
- FAQs del autor: https://huggingface.co/DavidAU/support
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
