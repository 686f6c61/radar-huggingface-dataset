# DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Fine-Tune-THREE

## Resumen

Muse-Glimmer-1.5-30B-Deckard-Uncensored-Fine-Tune-THREE es un ajuste fino (fine-tune) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario DavidAU en Hugging Face. Se trata de un modelo denso de aproximadamente 29.776 millones de parámetros, entrenado por el autor sobre el conjunto de datos "THE DECKARD" (cinco datasets) mediante Unsloth en hardware local, y posteriormente fusionado con el sistema "Turbo Brilliance V2.0 200x AGI edition".

El modelo se presenta como una variante "uncensored" y "abliterated" orientada a eliminar restricciones de seguridad del modelo base, con soporte declarado de hasta 1 millón de tokens de contexto y capacidades multimodales de tipo image-text-to-text. Su propuesta diferencial es la incorporación de un sistema de "constructos" (AI Constructs, Super AI Constructs y AGI Constructs) y múltiples modos de razonamiento e instrucción seleccionables mediante prompts.

Es relevante como ejemplo de la práctica de fine-tuning comunitario sobre modelos de gran tamaño, combinando datasets propios, técnicas de ablación de alineamiento y sistemas de prompting estructurado. La model card incluye afirmaciones de rendimiento ("SOTA", "IQ+") sin respaldo en benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capacidades multimodales (image-text-to-text); la model card menciona etiquetas de Mixture of Experts y MOE, pero también "dense", por lo que la arquitectura exacta no está confirmada |
| Parametros totales | 29.776.626.688 (~29,8 mil millones) |
| Parametros activos | No disponible (el modelo se describe como denso) |
| Longitud de contexto | 1 millón de tokens según la model card ("1m context") |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; el autor menciona generaciones de ejemplo en q4km) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (library: transformers) |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-1.5-30B, un modelo denso de ~30B parámetros con pipeline image-text-to-text y contexto declarado de 1 millón de tokens. Sobre esa base, DavidAU realizó un fine-tune con Unsloth sobre el grupo de datasets "THE DECKARD" (cinco datasets), en lo que la model card denomina "tune #3", y después fusionó el resultado con "Turbo Brilliance V2.0 200x AGI edition".

La model card describe el ajuste como de nivel moderado con un dataset grande, y justifica el uso de una base "uncensored" por los "altos niveles de safety maxing" del modelo original. El sistema Turbo Brilliance añade, según el autor, 27 modos de razonamiento, 27 modos de instrucción y 9 modos xhigh, además de 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs. Cada constructo se describe como un bloque de 2000-4000+ tokens con patrones de comportamiento y habilidades del personaje representado, que se activa mediante el prompt. No se detallan hiperparámetros de entrenamiento, número de tokens vistos ni composición exacta de los datasets.

## Capacidades

- Generación de texto conversacional y de instrucciones en múltiples modos seleccionables mediante prompt (instruct, low reasoning, high reasoning, xhigh reasoning).
- Razonamiento explícito con etiquetas think, activable o desactivable a nivel de prompt o de API.
- Capacidad multimodal image-text-to-text (entrada de imagen y texto), según el pipeline declarado.
- Soporte declarado de tool calling, function calling y uso en agentes ("tools", "agents", "harness" en las etiquetas).
- Escritura creativa, ficción, narrativa y roleplaying, con énfasis en la ausencia de filtros de contenido ("uncensored", "abliterated").
- Sistemas de "constructos" (AI, Super AI y AGI Constructs) para especializar el comportamiento del modelo en tareas o personajes concretos.
- Sistema de ayuda interactivo: escribir "help" en un chat nuevo activa la ayuda del sistema Turbo Brilliance.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Escritura creativa y narrativa sin filtros: el modelo está ajustado para ficción, guiones y roleplaying sin las restricciones de seguridad del modelo base, lo que lo hace adecuado para proyectos donde se requiere libertad creativa sobre temas sensibles.
- Generación de código asistida por agentes: las etiquetas declaran soporte de tools, agents y harness, lo que permite integrarlo en pipelines con function calling para tareas de programación y automatización.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text permite usarlo en tareas de captioning, extracción de información de capturas o documentos escaneados.
- Simulación de personajes y entrenamiento conversacional: los constructos de 2000-4000 tokens permiten mantener personajes con habilidades definidas en sesiones de roleplay o formación.
- Investigación sobre alineamiento y seguridad: al ser una variante "abliterated", sirve como objeto de estudio para evaluar cómo el fine-tuning comunitario modifica los comportamientos de rechazo del modelo base.
- Procesamiento de documentos largos: el contexto declarado de 1 millón de tokens permite resumir o consultar corpus extensos en una sola pasada, siempre que el hardware lo permita.
- Generación de ideas y brainstorming estructurado: los modos de razonamiento y los constructos "Brainstorm" y "Brainstorm Business" están pensados para sesiones de ideación con pasos de razonamiento configurables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye afirmaciones cualitativas ("ULTIMATE SOTA, IQ+ and SPEED") sin cifras de MMLU, HumanEval, GSM8K ni comparaciones medidas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 60 GB de pesos, más overhead de contexto; se necesitan al menos 2 GPU de 80 GB o cuantización para hardware menor.
- Cuantización a 4 bits (q4km, mencionada por el autor): el modelo ocuparía del orden de 17-18 GB, lo que permite ejecutarlo en una RTX 4090 (24 GB) con contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bfloat16; RTX 4090 o similar para cuantizado.
- Despliegue: compatible con transformers y endpoints; la model card menciona cambios de palabra clave mediante protocolos estándar de vLLM. No se confirma soporte de llama.cpp u Ollama, aunque el autor usa formato q4km en sus ejemplos.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio en el Hub: 59,6 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Deckard-Uncensored-Fine-Tune-THREE | ~29,8B (denso) | 1M tokens (declarado) | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~30B (denso) | 1M tokens (según el fine-tune) | No disponible en la información | Hugging Face |
| Otros fine-tunes comunitarios de 30B "uncensored" | Variable | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros modelos concretos verificables en la información proporcionada; la comparativa se limita al modelo base y a la categoría genérica de fine-tunes comunitarios.

## Limitaciones y advertencias

- Al estar "abliterated" y "uncensored", el modelo puede generar contenido dañino, ilegal o sesgado que el modelo base rechazaría; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Las afirmaciones de rendimiento de la model card ("SOTA", "IQ+", "200x") no están respaldadas por mediciones reproducibles.
- La arquitectura exacta es ambigua: las etiquetas mezclan "dense" y "Mixture of Experts"/"MOE".
- El contexto de 1 millón de tokens es una declaración del autor; no se aportan pruebas de evaluación en contextos largos.
- Idiomas soportados no especificados; el comportamiento multilingüe es desconocido.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones adicionales no detalladas en la información disponible.
- El tamaño del repositorio (59,6 GB) implica requisitos de almacenamiento y descarga considerables.
- El sistema de constructos y modos depende de prompts extensos y de seguir instrucciones específicas; su eficacia en producción no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Fine-Tune-THREE
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos del autor ordenados por tendencia: https://huggingface.co/models?sort=trending&search=DavidAU
- FAQ del autor: https://huggingface.co/DavidAU/support
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
