# DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x

## Resumen

Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x es un fine-tune del modelo MoE Qwen4-35B-A3B (Qwen/Qwen4-35B-A3B) publicado por el usuario DavidAU en Hugging Face. El modelo base es una arquitectura Mixture of Experts de Qwen con 56.823.261.843 parámetros totales en pesos y una denominación comercial de "35B-A3B" que indica aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token. El fine-tune se ha realizado con Unsloth sobre un dataset propio denominado DYSTOPIA, con el objetivo declarado de eliminar restricciones de contenido ("uncensored", "abliterated") y de añadir un sistema de prompting propietario llamado Turbo Brilliance 2.0.

La propuesta diferencial del autor no es tanto un salto de calidad del modelo base como la capa de "constructos" y modos de razonamiento inyectados mediante instrucciones extensas (2.000-8.000 tokens por constructo). El modelo se distribuye en safetensors en bfloat16, con un repositorio de 113,7 GB, y declara soporte para 16 idiomas, incluyendo español, y pipeline image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base.

Es relevante ahora porque combina dos tendencias del ecosistema open source: los fine-tunes "abliterated" sin censura y los sistemas de prompting estructurado que emulan modos de razonamiento configurables (instruct, low, high, xhigh) sin cambiar los pesos. No obstante, la información pública disponible es escasa en cuanto a evaluación objetiva, benchmarks y detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (metadatos del Hub); etiqueta comercial 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (según la denominación A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el autor menciona rendimiento en Q4KM (GGUF) en su texto, pero el repo principal es safetensors en bfloat16 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); tamaño del repo 113,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts, con unos 56.800 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El fine-tune se ha realizado con Unsloth sobre el dataset DYSTOPIA, descrito por el autor como "handcrafted, edited and refined", sin que se publiquen el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o abliteration formal. El autor menciona explícitamente que el modelo está "abliterated" y "uncensored", lo que indica una modificación dirigida a reducir los rechazos del modelo base, aunque no se detalla el procedimiento.

La innovación técnica declarada es Turbo Brilliance 2.0, un sistema de prompting que inyecta instrucciones extensas (constructos de 2.000-4.000 tokens para AI Constructs y 6.000-8.000 tokens para AGI Constructs) para forzar modos de razonamiento específicos: 54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento xhigh, además de 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs. Se trata de una capa de instrucciones en el prompt, no de un cambio arquitectónico en los pesos. El autor también menciona un sistema de ayuda interactivo que se activa escribiendo "help" en una conversación nueva.

## Capacidades

- Generación de texto y razonamiento con modos configurables (instruct sin tokens de razonamiento, low, high y xhigh).
- Capacidades multimodales heredadas del modelo base: el pipeline declarado es image-text-to-text.
- Soporte de tool calling y function calling (tags "tools", "agents", "harness").
- Capacidades de agente y razonamiento multi-paso, con constructos específicos para tareas de agente y de programación.
- Generación de código (tag "coder", constructo "Coder AI Construct").
- Escritura creativa, ficción y roleplay, con constructos orientados a personajes y narrativa.
- Multilingüe en 16 idiomas, incluyendo español, inglés, chino, árabe, hindi, japonés, coreano, ruso, portugués, italiano, francés, alemán, polaco, tailandés, vietnamés e indonesio.
- Modo de pensamiento y razonamiento controlable mediante etiquetas think y prompts estructurados.
- Sistema de ayuda interactivo integrado ("help") y constructos de brainstorming, negocio y enseñanza universal.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y tool calling, con modos instruct de baja latencia para respuestas rápidas y modos de razonamiento para consultas complejas. La licencia Apache 2.0 facilita su despliegue en productos comerciales.
- Generación de código en producción: el soporte de tool calling y el constructo Coder permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests o documentación técnica, con modos de razonamiento alto para tareas de depuración.
- Agentes autónomos multi-paso: los constructos Agent AI y AGI Construct están diseñados para planificación y ejecución de tareas encadenadas con uso de herramientas, adecuados para automatización de flujos de trabajo.
- Escritura creativa y narrativa: los constructos de ficción y roleplay, junto con los modos de razonamiento, permiten generar relatos largos con coherencia de personaje y estilo, útil para editoriales y creadores de contenido.
- Análisis multimodal de documentos: el pipeline image-text-to-text permite extraer información de imágenes y documentos escaneados en combinación con razonamiento textual, aplicable a digitalización y extracción de datos.
- Asistente educativo multilingüe: el constructo Universal Teacher y el soporte de 16 idiomas permiten desplegar tutores virtuales en español y otras lenguas, con modos de razonamiento adaptados al nivel del estudiante.
- Brainstorming y consultoría de negocio: los constructos Brainstorm AI y Brainstorm Business AI están orientados a generación de ideas y análisis estratégico, con modos xhigh para profundidad analítica.
- Investigación con contenido sin filtros: el fine-tune "uncensored" está pensado para entornos de investigación donde se requiere explorar temas sensibles sin rechazos, siempre bajo responsabilidad del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona en la model card un rendimiento de "más de 200 t/s (Q4KM)", pero no se proporcionan datos de MMLU, HumanEval, GSM8K ni comparativas objetivas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 114 GB de pesos, por lo que se requieren múltiples GPU de 80 GB (por ejemplo, 2x A100 80GB o 2x H100 80GB) o cuantización.
- En cuantización Q4KM (GGUF), el autor reporta más de 200 tokens por segundo, lo que sugiere que el modelo cuantizado cabe en una GPU de 48-80 GB o en configuraciones multi-GPU consumer.
- GPU recomendadas: A100 80GB, H100 80GB, H200; para cuantización Q4, configuraciones con 2x RTX 4090 (48 GB combinados) o RTX 6000 Ada.
- En consumer GPU individual: no cabe en bfloat16; en Q4 podría caber en una RTX 4090 de 24 GB solo con cuantizaciones agresivas y offloading, no recomendado para producción.
- Opciones de despliegue: transformers (librería declarada), vLLM (el autor menciona "VLLM standard keyword changes protocols"), llama.cpp/Ollama para GGUF (el autor referencia un repo GGUF hermano), y potencialmente TGI.
- Latencia y throughput: el autor declara más de 200 t/s en Q4KM, sin especificar hardware; no hay datos verificables de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~56,8B totales, ~3B activos | No disponible | Apache 2.0 | Hugging Face | Modelo base oficial de Qwen, sin fine-tune uncensored |
| Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x | ~56,8B totales, ~3B activos | No disponible | Apache 2.0 | Hugging Face (DavidAU) | Fine-tune uncensored con sistema Turbo Brilliance 2.0 |
| Otros fine-tunes abliterated de Qwen4 | ~56,8B totales, ~3B activos | No disponible | Apache 2.0 | Hugging Face | Múltiples autores; sin benchmarks comparativos publicados |

No se dispone de benchmarks comparativos publicados que permitan establecer diferencias de rendimiento objetivas entre este fine-tune y el modelo base o alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está marcado como "uncensored" y "abliterated": puede generar contenido sensible, ofensivo o inapropiado sin rechazos, lo que exige filtros y políticas de uso en producción.
- Riesgo de alucinación: no hay evaluación publicada de fidelidad factual; los fine-tunes uncensored suelen degradar la calibración del modelo base.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El sistema Turbo Brilliance consume entre 2.000 y 8.000 tokens de prompt por constructo, lo que reduce el contexto efectivo disponible para la tarea y aumenta el coste por consulta.
- No se han publicado detalles del dataset DYSTOPIA ni del procedimiento de abliteration, lo que dificulta evaluar sesgos y riesgos de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad legal sobre el contenido generado sin filtros.
- El repositorio ocupa 113,7 GB en bfloat16, lo que implica requisitos de almacenamiento y ancho de banda considerables.
- El modelo tiene 14 descargas y 28 likes en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.
- El autor referencia un repo GGUF hermano para cuantizaciones, pero no se confirma en la información disponible que todas las cuantizaciones estén publicadas para esta versión concreta.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos en tendencia del autor: https://huggingface.co/models?sort=trending&search=DavidAU
- FAQs y soporte: https://huggingface.co/DavidAU/support
- Repo GGUF de referencia citado en la model card: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
