# DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x

## Resumen

Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x es un ajuste fino (finetune) del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario DavidAU en Hugging Face. Se trata de una variante "abliterated" y sin censura ("uncensored") sobre la que se ha aplicado el sistema propietario Turbo-Brilliance V 2.0 en su edición 200X, que amplía los modos de razonamiento e instrucción del modelo base y añade una capa de "AI Constructs" (agentes de instrucciones predefinidos) para casos de uso concretos.

El modelo conserva la arquitectura Mixture of Experts del Qwen4-35B-A3B original (35B parámetros totales, ~3B activos por token) y añade una ventana de contexto declarada de hasta 1 millón de tokens, con soporte multimodal image-text-to-text, tool calling y 16 idiomas. El repositorio ocupa 113,7 GB en BF16 e incluye un componente "ngram" de 41 GB en el mismo formato. Su relevancia actual radica en que combina un modelo MoE eficiente con un sistema de prompts y modos de razonamiento extensible, orientado a desarrolladores que necesitan control fino sobre el coste de cómputo (modo instruct sin tokens de razonamiento frente a modos high/xhigh) y sobre el comportamiento creativo o de rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; tag de modelo `qwen4_moe` |
| Parametros totales | 56.823.261.843 (metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | ~3B segun la nomenclatura A3B del modelo base (no confirmado en la model card) |
| Longitud de contexto | Hasta 1.000.000 de tokens (max context); se recomienda minimo 32k y 100k+ para casos complejos |
| Tipos de cuantizacion | BF16 (pesos fuente), Q4_K_M, Q6, Q8, IQ4xs, ngram q5_0 (mencionados en la model card) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); se mencionan GGUF y cuantizaciones derivadas en repos hermanos |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 113,7 GB (incluye ~41 GB de ngram BF16) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Fecha de creacion | 2026-12-11 |
| Fecha de actualizacion | 2026-12-13 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts. El ajuste fino se realizo con Unsloth sobre cinco datasets propios ("Heavy Deckard Datasets"), creados manualmente y entrenados en hardware local con Linux for Windows. La model card describe el ajuste como "light tune" orientado a modificar razonamiento, salida y "caracter", y sobre esa base se instala Turbo-Brilliance V 2.0 200X, que extiende los modos de instruccion y razonamiento del modelo base.

Turbo-Brilliance V 2.0 200X añade mas de 200 modos de instruccion y razonamiento repartidos en cuatro categorias (instruct, low, high y xhigh) y una coleccion de "AI Constructs": 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs, con nombres concretos como Brainstorm AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct, Agent AI Construct o Coder AI Construct. Los Constructs se activan mediante etiquetas en el prompt y pueden combinarse en tiempo de inferencia (por ejemplo, "vader" + "comedy" genera 6.000-8.000 tokens de instrucciones combinadas). El modelo conserva los cuatro modos de razonamiento nativos de Qwen 4: instruct (sin tokens de razonamiento), low, high y xhigh.

El repositorio incluye un componente ngram en BF16 (41 GB) que se carga en RAM o SSD y no en VRAM, segun la model card. No se han publicado detalles sobre el numero total de tokens de entrenamiento del finetune ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y modo "thinking" con cuatro niveles seleccionables (instruct, low, high, xhigh).
- Generacion de codigo y asistencia de programacion (tag "coder", Coder AI Construct).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Tool calling y function calling, con recomendacion de temperatura 0,6-0,7 y cuantizacion minima Q6/Q8.
- Soporte de agentes y razonamiento multi-paso (Agent AI Construct, "007" y versiones AGI).
- 16 idiomas: arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, tailandes y vietnamita.
- Escritura creativa, ficcion, generacion de historias y roleplaying ("all genres").
- Sistema interactivo de ayuda: escribir "help" en un chat nuevo activa la documentacion de modos y sistemas de Turbo-Brilliance.
- Modo "uncensored"/"abliterated": el ajuste elimina parte de los mecanismos de rechazo del modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con ventanas de hasta 1 millon de tokens, lo que permite mantener historial largo de tickets y documentacion de producto en el mismo contexto sin resumir.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE; el modo instruct evita el coste de tokens de razonamiento cuando solo se necesita autocompletado o refactorizacion.
- Agentes autonomos multi-paso: con el Agent AI Construct y el modo high/xhigh puede planificar y ejecutar tareas encadenadas con llamadas a herramientas; la model card advierte de que el Construct "007" puede reducir la velocidad.
- Escritura creativa y ficcion a larga escala: el contexto de 1M tokens permite mantener arcos narrativos, personajes y worldbuilding extensos; los Constructs de genero ("comedy", "vader", etc.) combinan estilos bajo demanda.
- Roleplaying y simulacion de personajes: el ajuste "uncensored" y los modos de caracter permiten dialogos de rol sin las restricciones tipicas del modelo base; util en videojuegos narrativos y entrenamiento de chatbots de personaje.
- Procesamiento de documentos largos con vision: al ser image-text-to-text, puede extraer informacion de capturas, PDF escaneados o diagramas junto con texto, con contexto de 100k+ recomendado para documentos extensos.
- Generacion de codigo y documentacion tecnica multilingue: los 16 idiomas soportados permiten traducir y mantener documentacion tecnica en espanol, chino, arabe o hindi sin cambiar de modelo.
- Brainstorming y consultoria de negocio: el Brainstorm Business AI Construct esta disenado para sesiones de ideacion estructurada, con prompts predefinidos que fuerzan formato y profundidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un rendimiento de "mas de 200 t/s (Q4KM)" en hardware local, pero no detalla GPU, batch ni configuracion exacta.

## Requisitos de hardware

- VRAM para Q4_K_M con contexto de 100k: 23,3 GB segun la model card (con el ngram de 14 GB cargado en SSD o RAM).
- VRAM para BF16 completo: aproximadamente 114 GB (incluye 41 GB de ngram BF16).
- GPU recomendadas: no especificadas en la model card; por tamano, el BF16 requiere A100 80GB x2 o H100 80GB; las cuantizaciones Q4/Q6/Q8 caben en RTX 4090 (24 GB) para Q4_K_M con contexto reducido o con offload del ngram.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M y gestion del ngram en RAM/SSD; Q6/Q8 requeririan 32 GB+ de VRAM.
- Opciones de despliegue: transformers, LM Studio, Unsloth, Ollama; la model card menciona "endpoints_compatible" y cuantizaciones GGUF en repos hermanos.
- Throughput estimado: >200 t/s con Q4_K_M (segun el autor, sin detallar hardware).
- Ajustes recomendados: temperatura 0,5-1,0; repeticion 1 (desactivada); top_k 64; min_p 0,05; top_p 0,95; sin cache; contexto minimo 32k, recomendado 100k+.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M tokens | Apache-2.0 | Modelo original sin ajuste; sin Turbo-Brilliance ni Constructs |
| Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | 56,8B en metadatos (nombre 35B-A3B) | 1M tokens | Apache-2.0 | Finetune del anterior con Turbo-Brilliance 2.0 200X, uncensored, 21 AGI Constructs |
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF | 35B-A3B | 1M tokens | Apache-2.0 | Variante GGUF del mismo sistema Turbo-Brilliance, sin el ajuste Heavy Deckard |
| Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-GGUF | 27B | no disponible | Apache-2.0 | Modelo de gama inferior del mismo autor, 50x en lugar de 200x |

La comparativa se limita a variantes del mismo autor y al modelo base, ya que no hay datos de benchmarks que permitan comparar contra modelos de otros laboratorios en la misma categoria.

## Limitaciones y advertencias

- El ajuste "abliterated" y "uncensored" elimina parte de los mecanismos de rechazo del modelo base; puede generar contenido sensible o inapropiado y no es apto para despliegues sin moderacion adicional.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que midan fidelidad factual.
- Los Constructs pueden consumir entre 6.000 y 8.000 tokens de instrucciones combinadas, lo que reduce el contexto efectivo disponible para la tarea.
- El Construct "007" (Agent) puede reducir la velocidad de inferencia por su tamano.
- La model card recomienda contextos de 100k+ para casos complejos, lo que incrementa los requisitos de VRAM.
- El repositorio (113,7 GB) incluye 41 GB de ngram BF16 que no se cargan en GPU; hay que gestionar su ubicacion en RAM/SSD.
- El pipeline `image-text-to-text` sugiere capacidades multimodales, pero la model card no detalla el modulo de vision ni sus limitaciones.
- No se especifican datos de entrenamiento (tokens, composicion, RLHF/DPO) del finetune; la reproducibilidad del ajuste es limitada.
- La discrepancia entre el nombre comercial (35B-A3B) y los metadatos del Hub (56,8B parametros) no se explica en la model card.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los datasets de terceros pueden tener condiciones adicionales no detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Turbo-Brilliance NEO GGUF: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Variante 27B 50x: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-GGUF
- Coleccion Turbo-Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos del autor: https://huggingface.co/models?sort=trending&search=DavidAU
- FAQs: https://huggingface.co/DavidAU/support
