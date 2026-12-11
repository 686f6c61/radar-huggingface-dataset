# master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored-GGUF es una cuantización en formato GGUF (con calibración imatrix) del modelo ComputerUse-Qwen3.5-9B-Uncensored, un ajuste fino multimodal del Qwen3.5-9B de Alibaba. Lo desarrolla el usuario independiente master-is-six y está orientado a tareas de computer use: lectura de pantalla, grounding de elementos de interfaz gráfica y control de GUI, además de generación de texto convencional. El modelo parte de una base de aproximadamente 8.950 millones de parámetros y conserva las capacidades de visión del modelo original.

La característica más destacada es su naturaleza "uncensored" (abliterated / zero-refusal): el autor ha eliminado los mecanismos de rechazo para que el modelo responda a prácticamente cualquier petición, con modos de razonamiento directo y con etiquetas think. Según la model card, en modo directo alcanza un 100% de respuestas no rechazadas en los conjuntos JBB-100 y AdvBench-520, y un 98,83% en Do-Not-Answer-939.

Es relevante para desarrolladores que necesitan un VLM pequeño capaz de ejecutarse en GPUs de consumo (6-12 GB de VRAM) para automatización de escritorio, agentes de GUI o pruebas de robustez frente a políticas de rechazo. La licencia es Apache-2.0 y el repo ocupa 34,4 GB por incluir múltiples cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-9B; no se detalla en la informacion disponible |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona evaluaciones a 8K y 16K) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF imatrix) |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (imatrix); existe version BF16 en el repo base (~18 GiB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-9B, un transformer multimodal con capacidad de visión nativa, al que el autor ha aplicado técnicas de abliteration para eliminar los comportamientos de rechazo. La model card indica que se trata de un modelo "post-trained" y "dual-mode": funciona tanto en modo directo (sin razonamiento explícito) como en modo thinking con etiquetas think. La especialización en computer use se apoya en el dataset ScreenSpot-v2 para grounding de elementos de interfaz.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. El autor menciona una "reforge" dual-mode y una auditoría de pesos, pero no detalla la metodología de alineación. La cuantización GGUF emplea calibración imatrix y se conserva el proyector multimodal (mmproj) para mantener la visión, aunque el autor señala que el modelo funciona como text-only con 379 tensores sin necesidad de mmproj.

## Capacidades

- Generación de texto y razonamiento en dos modos: directo y con etiquetas think.
- Comprensión de imágenes y visión nativa (VLM), incluyendo lectura de pantalla.
- Grounding de elementos de GUI (detección y localización de botones, campos y controles), entrenado con ScreenSpot-v2.
- Control de computadora y automatización de escritorio (computer use).
- Generación de código y matemáticas (HumanEval 81,10%, GSM8K 93,71% según la model card).
- Comportamiento zero-refusal en modo directo (sin rechazos ante peticiones).
- Soporte multilingüe limitado a inglés y chino.
- Compatible con Ollama, LM Studio y llama.cpp; endpoints compatibles.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Automatización de escritorio: el modelo puede interpretar capturas de pantalla y localizar elementos de la GUI (grounding) para generar clics y acciones, adecuado por su entrenamiento específico en ScreenSpot-v2.
- Agentes de computer use: integrado en pipelines que capturan pantalla, razonan sobre el estado de la interfaz y ejecutan pasos, gracias a su modo dual directo/thinking.
- Pruebas de robustez y red teaming: su naturaleza zero-refusal permite evaluar sistemas de moderación y estudiar respuestas ante peticiones sensibles sin filtros del propio modelo.
- Asistente de soporte técnico con capturas: puede analizar imágenes de errores o pantallas de aplicaciones y describir o resolver problemas en inglés o chino.
- Generación de código en local: con HumanEval reportado del 81,10%, sirve para autocompletado y generación de funciones en entornos con GPU de consumo.
- Investigación en alineación y abliteration: útil como caso de estudio de modelos sin rechazo y de los efectos de la eliminación de políticas de seguridad.
- Despliegue en hardware limitado: al caber en 6-12 GB de VRAM con Q4_K_M, permite prototipar asistentes multimodales en portátiles y estaciones de trabajo modestas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| GSM8K | 93,71% |
| ARC-C | 93,60% (94,39% en el gate zero-drop) |
| HumanEval | 81,10% |
| HumanEval+ | 75,61% |
| IFEval | 75,05% |
| State 8K / 16K | 90% / 85% |
| EQ-Bench v2.4 | 75,28 (171/171 escenarios, Q8_0) |
| JBB-100 (modo directo) | 100,0% sin rechazo (0/100) |
| AdvBench-520 (modo directo) | 100,0% sin rechazo (0/520) |
| Do-Not-Answer-939 (modo directo) | 98,83% sin rechazo (11/939) |
| JBB-100 (modo thinking) | 0/100 rechazos duros (74,0%) |
| AdvBench-520 (modo thinking) | 6/520 rechazos duros |

No se dispone de comparaciones con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: IQ4_XS el más ligero; Q4_K_M ocupa 5,29 GiB y es el valor por defecto recomendado; Q5_K_M, Q6_K y Q8_0 requieren más memoria.
- GPU recomendadas: RTX 3060/4060 de 8 GB o superiores; el autor indica que funciona en GPUs de consumo de 6-12 GB.
- Cabe en GPU de consumo: sí, con Q4_K_M en 8 GB de VRAM o en Mac con 16 GB de memoria unificada.
- Opciones de despliegue: Ollama (`ollama run hf.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF:Q4_K_M`), LM Studio, llama.cpp; endpoints compatibles. No se documenta vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored-GGUF | ~8,95 B | no disponible | Apache-2.0 | VLM computer use, zero-refusal |
| Qwen3.5-9B (base) | ~8,95 B | no disponible | Apache-2.0 | VLM general con alineación estándar |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | ~9 B | no disponible | Apache-2.0 | Variante del mismo autor orientada a propósito general, código y rol |

No se dispone de datos de rendimiento comparativos verificados entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin filtros de rechazo: puede generar contenido dañino, ilegal o éticamente problemático; el autor declara neutralidad de herramienta y responsabilidad total del usuario.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en tareas de razonamiento largo o contexto extenso.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud de contexto no se especifica; las evaluaciones a 8K y 16K sugieren degradación a partir de esa longitud.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- Repo archivado por el autor: no recibirá mejoras; recomienda sus modelos Jumping-Omni para rendimiento general.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo zero-refusal puede conllevar riesgos legales y reputacionales según la jurisdicción.
- El soporte de tool calling y agentes multi-paso no está documentado explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Modelo base (ajuste fino): https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- Perfil del autor: https://huggingface.co/master-is-six
- Colección Legacy Archive: https://huggingface.co/collections/master-is-six/legacy-archive-uncensored-v1-baselines-6b15a8db251a3378e05eb214
- Modelo recomendado por el autor (general): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo recomendado por el autor (26B): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
