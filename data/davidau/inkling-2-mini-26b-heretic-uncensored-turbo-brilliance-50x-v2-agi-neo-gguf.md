# DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-NEO-GGUF

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-NEO-GGUF es una cuantización GGUF publicada por DavidAU sobre su propio modelo afinado Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X. Se trata de un modelo de mezcla de expertos (MoE) de 26.070 millones de parámetros totales que activa 8 de 128 expertos por token, construido sobre una arquitectura de transformer con bucles (tres pasadas sobre 16 capas), lo que según el autor le confiere un perfil efectivo de 26B-A5.4B. El modelo base ha sido sometido a un proceso de "abliteración" (eliminación de rechazos) y se distribuye con licencia Apache 2.0.

La propuesta diferencial del autor no es tanto el modelo en sí como el sistema "Turbo Brilliance", un conjunto de instrucciones de sistema y "constructos" de IA (15 constructos, 5 superconstructos y 21 constructos AGI) que se activan mediante etiquetas en el prompt para forzar modos de razonamiento específicos: 27 modos de razonamiento, 27 modos de instrucción y 9 modos de razonamiento "xhigh". El autor afirma que el modelo es comparable a Qwen 3.8 27B, Gemma 26B-A4B y Gemma 31B, si bien no se aportan resultados de benchmarks verificables en la información disponible.

El pipeline declarado es image-text-to-text y los idiomas soportados son inglés y chino. El repositorio ocupa 199,2 GB e incluye múltiples cuantizaciones GGUF. El modelo requiere versiones recientes de llama.cpp (noviembre de 2026 o posteriores) y, según el autor, no soporta todavía MTP (multi-token prediction).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looping transformer), mezcla de expertos (MoE) |
| Parámetros totales | 26.070.385.152 (26,07B) |
| Parámetros activos | 8 de 128 expertos por token; perfil efectivo declarado 26B-A5.4B (3 pasadas sobre 16 capas) |
| Longitud de contexto | 1.000.000 tokens (declarado por el autor) |
| Tipos de cuantización | GGUF en múltiples niveles (el autor menciona Q4_K_M; no se detalla la lista completa) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base se distribuye en bfloat16 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 128 expertos, de los cuales se activan 8 por token. La innovación estructural principal es el "looping transformer": el modelo reutiliza un bloque de 16 capas aplicándolo tres veces, lo que reduce el uso de VRAM en comparación con un transformer denso de profundidad equivalente y, según el autor, mantiene o supera el rendimiento de modelos densos más grandes. El resultado es un perfil de cómputo activo de aproximadamente 5.4B parámetros por token, lo que explica su velocidad de generación relativamente alta para un modelo de 26B totales.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. El modelo base ha sido modificado mediante técnicas de abliteración ("heretic'ed") para eliminar los mecanismos de rechazo, y posteriormente se le ha superpuesto el sistema Turbo Brilliance, que consiste en instrucciones de sistema predefinidas y "constructos" de 2.000 a 4.000 tokens cada uno que orientan el razonamiento antes de la generación. El autor indica que el modo de razonamiento por defecto es "high" y que al activar Turbo Brilliance se pasa a "xhigh" de forma automática.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto declarada de 1 millón de tokens.
- Razonamiento explícito con etiquetas think y múltiples modos de razonamiento (27 modos estándar y 9 modos "xhigh").
- Generación de código y tareas de programación, con un "Coder AI Construct" específico.
- Matemáticas y tareas científicas, que el autor describe como puntos fuertes del modelo.
- Escritura creativa, ficción, guiones y roleplaying en todos los géneros, con constructos dedicados.
- Capacidades de agente y razonamiento multi-paso mediante el "Agent AI Construct".
- Soporte declarado de tool calling y function calling (etiqueta endpoints_compatible).
- Capacidades multimodales de imagen a texto según el pipeline declarado (image-text-to-text).
- Modos de instrucción específicos (27) y constructos de profesor universal, brainstorming y negocios.
- Multilingüe limitado a inglés y chino.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y refactorización, apoyándose en el modo Coder y en el soporte de tool calling para invocar linters o ejecutores de tests.
- Agentes autónomos de múltiples pasos: el Agent AI Construct y los modos de razonamiento permiten encadenar llamadas a herramientas y mantener el estado en conversaciones largas gracias al contexto declarado de 1M tokens.
- Escritura creativa y ficción por encargo: los constructos de escritura y roleplaying permiten generar relatos, guiones y diálogos coherentes en géneros diversos, con control explícito del tono y la longitud mediante instrucciones.
- Asistencia a la investigación científica: para tareas de razonamiento matemático, explicación de conceptos y borradores de secciones técnicas, donde el autor reporta buen rendimiento en ciencia y matemáticas.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo para consultas que requieren recordar historial extenso, desplegable mediante llama.cpp u Ollama en infraestructura propia.
- Generación de documentación técnica y material didáctico: el Universal Teacher AI Construct está orientado a explicar conceptos con distintos niveles de profundidad, útil para documentación de APIs o tutoriales.
- Experimentación en investigación sobre alineación y censura: al ser un modelo abliterado, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo, con las cautelas éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor afirma que el modelo está "a la par con Qwen 3.8 27B, Gemma 26B-A4B, Gemma 31B y otros", pero no se aportan tablas de MMLU, HumanEval, GSM8K ni métricas comparables verificables.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. Para Q4_K_M de un modelo de 26B totales, se estiman en torno a 16-18 GB, aunque el repo no detalla el tamaño exacto de cada archivo.
- GPU recomendadas: el autor reporta 80-85 tokens por segundo en una RTX 5090 con Q4_K_M usando LM Studio y generaciones de 20K tokens.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 4090, RTX 5090) para cuantizaciones Q4 y Q5; las cuantizaciones Q8 requerirían más VRAM.
- Opciones de despliegue: llama.cpp (versión de noviembre de 2026 o posterior, build B12600+), LM Studio, Ollama y servidores compatibles con la API de OpenAI (endpoints_compatible). El autor menciona también cambios de palabras clave estilo vLLM.
- Latencia y throughput: 80-85 T/s en RTX 5090 con Q4_K_M según el autor; el resto de configuraciones no está documentado.
- Nota: el autor indica que MTP (multi-token prediction) aún no está soportado en estas GGUF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B Heretic Turbo Brilliance 50X V2 (este) | 26B totales, ~5.4B activos (MoE) | 1M (declarado) | Apache 2.0 | GGUF en HF | Abliterado, sistema Turbo Brilliance con constructos |
| Qwen 3.8 27B | 27B (denso, según referencia del autor) | no disponible | no disponible | no disponible | Citado por el autor como comparable; sin datos verificables |
| Gemma 26B-A4B | 26B totales, ~4B activos (MoE) | no disponible | no disponible | no disponible | Citado por el autor como comparable; sin datos verificables |
| Gemma 31B | 31B (denso) | no disponible | no disponible | no disponible | Citado por el autor como comparable; sin datos verificables |

No se dispone de datos de rendimiento verificables para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo abliterado ("uncensored"): se han eliminado los mecanismos de rechazo, por lo que puede generar contenido inapropiado, ofensivo o peligroso sin filtros. No es adecuado para aplicaciones orientadas al público sin una capa de moderación adicional.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- El contexto de 1M tokens es una declaración del autor sin verificación independiente; el rendimiento real en contextos muy largos puede degradarse.
- El sistema Turbo Brilliance y los constructos son instrucciones de sistema propietarias del autor; su eficacia no ha sido validada de forma independiente y añaden complejidad al despliegue.
- Requiere versiones muy recientes de llama.cpp (build B12600+), lo que puede limitar la compatibilidad con herramientas existentes.
- El autor advierte que el modelo es "muy literal" y no toma iniciativas de formato (tablas, longitud) sin instrucciones explícitas, lo que exige prompts detallados.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin censura puede acarrear responsabilidades legales según la jurisdicción.
- El tamaño del repo (199,2 GB) y la multiplicidad de cuantizaciones complican la gestión de versiones y el almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-NEO-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Página de soporte/FAQs: https://huggingface.co/DavidAU/support
