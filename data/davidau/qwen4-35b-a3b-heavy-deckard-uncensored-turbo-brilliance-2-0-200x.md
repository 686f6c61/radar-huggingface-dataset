# DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x

## Resumen

Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x es un fine-tune del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por Alibaba Qwen. Lo publica el usuario independiente DavidAU en Hugging Face, con un enfoque de "desbloqueo" del modelo base: eliminación de rechazos (abliteration), ajuste fino sobre cinco datasets propios denominados "Heavy Deckard" y la incorporación de un sistema de prompts denominado "Turbo Brilliance V2.0 200x" que añade modos de razonamiento, instruct y construcciones de agente.

El modelo conserva la arquitectura MoE del Qwen4 original, con 56.823.261.843 parámetros totales según los pesos safetensors publicados (aunque el nombre comercial indica "35B-A3B", es decir, aproximadamente 35.000 millones de parámetros con unos 3.000 millones activos por token). El autor declara un contexto máximo de un millón de tokens y soporte para 16 idiomas, incluido el castellano.

Su relevancia actual es doble: por un lado, es una de las primeras adaptaciones comunitarias visibles sobre la familia Qwen4; por otro, su enfoque "uncensored" y su sistema de prompts embebido lo sitúan en el nicho de modelos orientados a escritura creativa, roleplay y generación sin filtros, con licencia Apache 2.0 que permite uso comercial. No obstante, el modelo acumula muy pocas descargas (16) y una fecha de creación futura en los metadatos (diciembre de 2026), lo que obliga a tratar los datos con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tag `qwen4_moe`; transformer con expertos dispersos |
| Parametros totales | 56.823.261.843 (según safetensors); nombre comercial "35B-A3B" |
| Parametros activos | Aproximadamente 3.000 millones (deducido del sufijo "A3B"; no confirmado en la model card) |
| Longitud de contexto | Máximo declarado de 1.000.000 de tokens; el autor recomienda un mínimo de 32.000 y 100.000 o más para casos complejos |
| Tipos de cuantizacion | BF16 (pesos originales); el autor menciona Q4_K_M, IQ4_XS, Q5_0 (ngram), Q6 y Q8 como cuantizaciones viables |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, ~114 GB incluyendo 41 GB de ngram BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con enrutamiento disperso: de los aproximadamente 35.000 millones de parámetros del nombre comercial, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El autor no detalla en la model card la composición exacta del dataset de preentrenamiento del modelo base ni el número de tokens utilizados.

El ajuste fino se realizó con Unsloth sobre Linux (en entorno Windows) en hardware local, empleando cinco datasets propios ("Heavy Deckard") de elaboración manual. El autor lo describe como un "light tune" que afecta al razonamiento, la salida y el "carácter" del modelo. Sobre esa base se instala el sistema "Turbo Brilliance 2.0 200x", que no es un cambio de pesos sino un conjunto de instrucciones de sistema y plantillas de prompt (documentadas como "AI Constructs": 15 constructos de IA, 5 "Super AI Constructs" y 21 "AGI Constructs") que se activan mediante etiquetas de razonamiento en el prompt. El modelo también incorpora un modo de ayuda interactiva que se invoca escribiendo "help" en un chat nuevo. No se documentan detalles sobre RLHF, DPO ni procesos de alineación posteriores.

## Capacidades

- Generación de texto general, razonamiento e instrucciones en múltiples modos: el sistema Turbo Brilliance ofrece 54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento muy alto ("xhigh").
- Escritura creativa y ficción: el autor lo orienta explícitamente a relatos, guiones, todos los géneros y roleplay, con constructos específicos como "vader" o "comedy" que se combinan dinámicamente.
- Programación: incluye un constructo "Coder AI Construct" y etiquetas de modo para tareas de código.
- Uso de herramientas (tool calling / function calling): documentado con ajustes recomendados de temperatura (0,6-0,7) y cuantizaciones mínimas Q6/Q8.
- Agentes y razonamiento multi-paso: constructos "Agent AI Construct" y "007" (también en versiones AGI) para flujos agénticos.
- Capacidades multimodales: la pipeline declarada es `image-text-to-text`, aunque la model card no detalla el módulo de visión ni su entrenamiento.
- Multilingüe: 16 idiomas declarados, incluido el castellano.
- Modo "uncensored"/abliterated: ausencia declarada de rechazos en las respuestas.
- Modos de razonamiento con etiquetas: el modelo usa etiquetas think para activar cadenas de razonamiento, según el sistema de prompts descrito.

## Casos de uso

- Escritura creativa y ficción por encargo: el modelo puede generar relatos, guiones y diálogos en distintos géneros activando constructos temáticos (por ejemplo, comedia o tono cinematográfico) mediante etiquetas en el prompt; su contexto de hasta un millón de tokens permite mantener coherencia en novelas o sagas largas.
- Roleplay y personajes conversacionales: los modos instruct y los constructos de "carácter" permiten definir personalidades estables en conversaciones multi-turno, adecuado para prototipos de videojuegos o asistentes de entretenimiento.
- Generación de código asistida: con el constructo "Coder" y tool calling, puede integrarse en editores o pipelines de CI/CD para autocompletar, refactorizar o generar pruebas, aunque el autor recomienda cuantizaciones Q6/Q8 para estas tareas.
- Agentes autónomos de múltiples pasos: los constructos "Agent" y "007" están pensados para orquestar tareas con llamadas a herramientas; útil en automatización de flujos internos donde se tolere cierta latencia adicional.
- Atención al cliente sin filtros temáticos: su ventana de contexto larga y su naturaleza "uncensored" permiten gestionar conversaciones extensas y temas sensibles que otros modelos rechazarían, siempre con supervisión humana y políticas de uso claras.
- Generación de documentación técnica y material didáctico: el "Universal Teacher AI Construct" y los modos de razonamiento alto permiten producir explicaciones estructuradas y material formativo en varios idiomas, incluido el castellano.
- Experimentación en investigación sobre alineación y seguridad: al ser un modelo abliterated con licencia Apache 2.0, sirve como caso de estudio para medir el efecto de la eliminación de rechazos en el comportamiento y los sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas; solo se ofrecen ejemplos cualitativos de generación.

## Requisitos de hardware

- VRAM estimada: el autor indica que Q4_K_M con 100.000 tokens de contexto ocupa 23,3 GB de VRAM, con 14 GB del componente "ngram" cargados en SSD o RAM. En BF16 completo, el repositorio ocupa 113,7 GB (114 GB incluyendo 41 GB de ngram BF16).
- GPU recomendadas: para BF16 completo se necesitan varias GPU de 80 GB (A100/H100) o una configuración multi-GPU; para Q4_K_M en GPU única, una RTX 4090 (24 GB) o superior es el mínimo práctico, con margen ajustado.
- ¿Cabe en GPU de consumo? Sí, en cuantizaciones Q4_K_M o inferiores con gestión del ngram fuera de VRAM; en Q6/Q8 se requiere hardware de gama alta o multi-GPU.
- Opciones de despliegue: el autor menciona LM Studio, Unsloth y Ollama; por la arquitectura MoE y el formato safetensors, también son viables vLLM y TGI, aunque no se confirman explícitamente en la model card.
- Latencia y throughput: no disponibles. El autor advierte que el constructo "(Agent) 007" puede reducir la velocidad por el tamaño de sus instrucciones (6.000-8.000 tokens en algunos constructos combinados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | ~56,8B totales (safetensors); ~3B activos | 1.000.000 | Apache 2.0 | Fine-tune comunitario "uncensored" con sistema de prompts Turbo Brilliance |
| Qwen4-35B-A3B (base) | ~35B nominales, ~3B activos | No disponible en la información | Según el modelo original de Alibaba Qwen (no confirmada aquí) | Modelo original sin abliteration ni constructos |
| DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF | Mismo base | 1.000.000 | Apache 2.0 | Variante GGUF del mismo autor, sin el tune "Heavy Deckard" |
| DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-GGUF | ~27B | No disponible | Apache 2.0 | Modelo similar del mismo autor sobre otra base, con 50x en lugar de 200x |

## Limitaciones y advertencias

- Al ser un modelo "abliterated" y "uncensored", no aplica filtros de seguridad: puede generar contenido ofensivo, ilegal o dañino, y no es apto para despliegues públicos sin moderación adicional.
- Riesgo elevado de alucinación: el ajuste se describe como "light tune" y no se aportan benchmarks que validen la fidelidad factual.
- Los metadatos indican una fecha de creación en diciembre de 2026, posterior a la fecha habitual de consulta; conviene verificar la autenticidad y el estado del repositorio antes de usarlo en producción.
- El sistema Turbo Brilliance depende de instrucciones de sistema extensas (miles de tokens), lo que consume contexto y puede degradar la coherencia si el prompt no sigue el formato esperado.
- El tamaño real en safetensors (56,8B) no coincide con el nombre comercial "35B-A3B"; los requisitos de hardware deben calcularse sobre el tamaño real de los pesos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el origen de los datos de entrenamiento ni sobre posibles reclamaciones de terceros.
- El soporte multimodal (image-text-to-text) está declarado en la pipeline pero no se documenta ni se valida en la model card.
- El rendimiento en tool calling y agentes depende de cuantizaciones altas (Q6/Q8), lo que incrementa los requisitos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Variante Turbo Brilliance V2.0 200x NEO GGUF: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Modelo relacionado Qwen3.8-27B Heretic Turbo Brilliance: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-GGUF
- Colección Turbo Brilliance AI Constructs: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Perfil del autor: https://huggingface.co/DavidAU
- Página de soporte del autor: https://huggingface.co/DavidAU/support
