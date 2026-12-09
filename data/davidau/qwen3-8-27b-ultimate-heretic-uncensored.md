# DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored

## Resumen

Qwen3.8-27B-Ultimate-Heretic-Uncensored es un ajuste fino (finetune) del modelo Qwen/Qwen3.8-27B, publicado por el creador independiente DavidAU en Hugging Face. El modelo parte de la arquitectura Qwen 3.8 de 27 781 427 952 parámetros (unos 27,8 mil millones) y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y bfloat16 en el repositorio principal, además de versiones GGUF en un repositorio hermano. La variante "Heretic" indica un proceso de desalineación deliberada de los filtros de rechazo del modelo base, orientado a usos creativos sin restricciones temáticas.

El modelo incorpora un conjunto de sistemas propietarios del autor, agrupados bajo la marca "Turbo Brilliance V2 50X AGI", que según la model card incluye 27 modos de razonamiento, 27 modos de instrucción, 15 "AI Constructs", 5 "Super AI Constructs" y 21 "AGI Constructs", además de un sistema de ayuda interactiva que se activa escribiendo "help" en el prompt. Estos sistemas se implementan mediante instrucciones embebidas y no mediante cambios arquitectónicos verificables de forma independiente.

Es relevante ahora porque combina un modelo base de tamaño medio-grande con una ventana de contexto declarada de hasta 256 000 tokens, capacidades multimodales de entrada (pipeline image-text-to-text) y un ecosistema de variantes GGUF pensado para despliegue local. Su orientación a escritura creativa, roleplay y razonamiento sin censura lo sitúa en un nicho concreto, alejado de los usos empresariales con requisitos de moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen 3.8; tag de libreria `qwen3_5`, familia Qwen3.8) |
| Parametros totales | 27 781 427 952 (27,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256 000 tokens (minimo recomendado 32k; 64k-128k sugerido) |
| Tipos de cuantizacion | bfloat16 en el repositorio fuente; GGUF (varias cuantizaciones) en el repositorio hermano |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (la model card declara `language: en`, pero los tags listan 16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio principal), GGUF (repositorio Turbo Brilliance) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 27,8 mil millones de parámetros construido sobre Qwen/Qwen3.8-27B. La model card no detalla el número de capas, dimensiones ocultas, mecanismo de atención ni innovaciones arquitectónicas del modelo base; tampoco especifica si emplea atención lineal, decodificación especulativa u otras técnicas. El pipeline declarado es image-text-to-text, lo que implica capacidad de procesar entradas de imagen junto a texto, aunque la model card no describe el codificador visual ni su resolución de entrada.

El entrenamiento se presenta como un ajuste fino multi-etapa ("Multi-stage tuning", "Cold Fusion", "GAIN Training") sobre los datasets propios DavidAU/Polar-STRICT-Datasets y DavidAU/F451-STRICT-Datasets. La model card no publica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. El proceso "Heretic" consiste en la eliminación deliberada de comportamientos de rechazo del modelo base, sin que se detallen la metodología ni las métricas de evaluación asociadas. Los "AI Constructs" y modos de razonamiento son capas de prompting estructurado embebidas en el modelo, no módulos arquitectónicos separados.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 256k tokens declarados).
- Razonamiento explícito con etiquetas think y modos de razonamiento configurables (27 modos declarados, incluidos 9 modos "Xhigh").
- Generación de código, con modos específicos de coder y constructos de agente.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Escritura creativa en múltiples géneros: ficción, relato, poesía y roleplay.
- Modos de instrucción directa (27 declarados) sin cadena de razonamiento visible.
- Constructos especializados: Brainstorm AI, Brainstorm Business, Universal Teacher, Agent y Coder.
- Sistema de ayuda interactiva embebido que se activa escribiendo "help".
- Soporte multilingüe declarado en 16 idiomas, incluido el español.
- Generación de SVG y contenido estructurado (según ejemplos de la model card).
- Modo sin censura ("uncensored"): no aplica filtros de rechazo temáticos.

## Casos de uso

- Escritura creativa y ficción larga: con 256k tokens de contexto, el modelo puede mantener coherencia en novelas, sagas o guiones extensos, recordando tramas y personajes a lo largo de decenas de miles de palabras.
- Roleplay y narrativa interactiva: los modos de instrucción y los constructos de creatividad permiten sesiones de rol multi-turno sin los rechazos típicos del modelo base, adecuado para comunidades de juegos de texto.
- Prototipado de agentes: el Agent AI Construct y los modos de razonamiento permiten construir bucles de razonamiento multi-paso para automatización de tareas, con la advertencia de que el soporte de tool calling no está documentado de forma explícita.
- Asistencia a la programación en local: los modos coder y la disponibilidad de GGUF permiten desplegar un asistente de código en estaciones de trabajo con GPU de consumo, sin depender de APIs externas.
- Generación de material didáctico: el Universal Teacher AI Construct está orientado a explicaciones estructuradas y progresivas, útil para crear cursos, ejercicios y guías técnicas.
- Brainstorming de producto y negocio: el Brainstorm Business AI Construct facilita la generación de ideas, análisis de mercado y planes preliminares en sesiones largas con contexto de documentos extensos.
- Procesamiento de documentos largos con imagen: al aceptar entradas image-text-to-text, puede resumir informes con gráficos o extraer información de capturas y diagramas junto al texto.
- Investigación sobre alineación y censura: como modelo "heretic", sirve para estudiar el comportamiento de modelos desalineados y comparar respuestas frente al base alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos cualitativos (generación de SVG de una "Pelican", un texto de 30 páginas sobre "cómo salvar el planeta" y una prueba de procesamiento de 8000 tokens de instrucciones con salida de 3000 tokens en unos 60 segundos), pero no tablas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 64-80 GB.
- VRAM estimada en cuantización GGUF Q8: en torno a 30 GB; en Q4_K_M: en torno a 17-18 GB.
- GPU profesionales recomendadas: A100 80 GB, H100 80 GB, o dos A6000 48 GB en paralelo para bfloat16.
- GPU de consumo: viable en cuantizaciones Q4/Q5 en RTX 4090 (24 GB) o RTX 3090 (24 GB); en Q4 cabe ajustadamente con contexto moderado.
- Despliegue: transformers para los pesos safetensors; llama.cpp, Ollama, LM Studio o KoboldCpp para los GGUF del repositorio Turbo Brilliance; vLLM y TGI no están confirmados para esta variante.
- Ajustes recomendados por el autor: temperatura 1,0 (0,6-0,7 para herramientas y agentes), top_k 64, top_p 0,95, min_p 0,05, repetition penalty desactivada, contexto mínimo de 32k.
- Latencia y throughput: no disponibles de forma oficial; el ejemplo del autor sugiere procesamiento de 8000 tokens de entrada más 3000 de salida en aproximadamente 60 segundos, sin especificar el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.8-27B-Ultimate-Heretic-Uncensored | 27,8 B | 256k | Apache 2.0 | Finetune sin censura, multimodal |
| Qwen/Qwen3.8-27B (base) | 27,8 B | No disponible en la informacion | Apache 2.0 (presumible) | Modelo base alineado |
| Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct (DavidAU) | 27,8 B | 256k | Apache 2.0 | Variante no heretic del mismo autor |
| Qwen3.8-40B-Ultimate-Heretic-Uncensored (DavidAU) | 40 B (aprox.) | No disponible | Apache 2.0 | Variante mayor del mismo autor |

La comparación con alternativas de otros autores no está disponible en la información proporcionada. Las variantes del propio DavidAU comparten licencia y enfoque, diferenciándose en tamaño y en el grado de desalineación.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido ofensivo, violento, sexual o legalmente problemático; no es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación en dominios factuales; la desalineación puede aumentar la confianza en respuestas incorrectas.
- La model card declara `language: en` mientras los tags listan 16 idiomas; la calidad real en español y otros idiomas no está verificada con benchmarks.
- Los "27 modos de razonamiento", "AI Constructs" y "Turbo Brilliance" son mecanismos de prompting propietarios sin evaluación independiente publicada; su eficacia no está demostrada más allá de los ejemplos del autor.
- No hay documentación explícita de soporte de tool calling o function calling; el uso en agentes requiere validación propia.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales o derechos de terceros; la responsabilidad recae en el desplegador.
- El repositorio principal ocupa 55,6 GB; el despliegue en bfloat16 exige hardware profesional.
- El modelo base Qwen3.8-27B y sus características arquitectónicas no están documentados en la información disponible, lo que limita la evaluación técnica independiente.
- La fecha de creación indicada (2026-09-03) y la actualización (2026-12-08) son posteriores a la fecha actual del conocimiento disponible; conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio principal: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored
- Repositorio GGUF con Turbo Brilliance V2 50X AGI: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Variante no heretic: https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Variante 40B: https://huggingface.co/DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored
- Variante 40B (build 2): https://huggingface.co/DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2
- Transformer con bucles 31B: https://huggingface.co/DavidAU/Qwen3.8-31B-Looping-Transformer-Ablit-Heretic-ARA-Uncensored
- Proyecto origen (Cold Fusion): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Colección Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Perfil del autor: https://huggingface.co/DavidAU
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
- Página de soporte del autor: https://huggingface.co/DavidAU/support
