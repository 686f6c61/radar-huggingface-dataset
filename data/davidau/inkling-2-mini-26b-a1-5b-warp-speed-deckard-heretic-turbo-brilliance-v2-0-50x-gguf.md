# DavidAU/Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-V2.0-50X-GGUF

## Resumen

Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-V2.0-50X-GGUF es una cuantización GGUF publicada por DavidAU sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer disperso de mezcla de expertos (MoE) con 26.070.385.152 parámetros totales y 128 expertos, de los cuales se activan 8 por token. El autor ha realizado un ajuste fino en dos etapas sobre una base "heretic" (abliterated/uncensored) y ha modificado la arquitectura de bucle para pasar de tres pasadas sobre 16 capas internas a una sola pasada, lo que reduce los parámetros activos efectivos a aproximadamente 1.5B y multiplica la velocidad de generación.

El resultado declarado por el autor es un modelo que alcanza 225-235 tokens por segundo en una RTX 5090 con cuantización Q4_K_M, frente a los 80-100 t/s de la versión original de tres pasadas. A cambio, el autor reconoce explícitamente que la versión de una pasada es inferior en tareas complejas y en algunos benchmarks respecto a la variante de tres pasadas, que se publicará por separado. El modelo incorpora un sistema propietario de prompts denominado Turbo Brilliance, con 27 modos de razonamiento, 27 modos instruct y 9 modos xhigh, además de "constructos" de personalidad predefinidos.

La relevancia actual del modelo reside en su enfoque: es un experimento de compromiso extremo entre velocidad de inferencia y calidad, empaquetado como GGUF listo para llama.cpp, con licencia Apache 2.0 y soporte declarado de inglés y chino. No es un modelo de propósito general recomendable para producción sin validación, sino una variante de alto rendimiento y comportamiento alterado (sin censura, con modos de razonamiento inyectados por prompt) orientada a usuarios que priorizan throughput y control fino del estilo de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con bucle (16 capas internas, 1 pasada en esta variante), 128 expertos, 8 activados por token |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | Aproximadamente 1.5B en esta variante de una pasada (el autor indica 5.4B para la variante original de tres pasadas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el autor menciona Q4_K_M en sus pruebas; el repo incluye varias cuantizaciones) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 55.5 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 26B parámetros totales con 128 expertos y 8 activos por token, construido sobre una arquitectura de transformer con bucle: 16 capas internas se procesan varias veces, mientras que las capas externas se procesan una sola vez. En la versión original de tres pasadas, esto da lugar a un modelo con aproximadamente 5.4B parámetros activos efectivos según las especificaciones del creador del modelo base; en esta variante "Warp Speed", el autor ha reducido el bucle a una sola pasada, lo que baja los parámetros activos a alrededor de 1.5B y duplica o triplica la velocidad de generación a costa de capacidad de razonamiento en tareas complejas.

El ajuste fino se realizó en dos etapas sobre una base "heretic" (modelo abliterated, es decir, con los mecanismos de rechazo eliminados). La etapa 1 utilizó cinco datasets "DECKARD" pesados; la etapa 2 se centró en modificación de razonamiento y conocimiento con dos datasets adicionales. El autor indica que el razonamiento resultante es más compacto (aproximadamente la mitad o menos de tokens de pensamiento) y que en algunos aspectos el modelo es "más inteligente" que la base. No se especifican el número de tokens de entrenamiento, la composición exacta de los datasets ni si hubo RLHF o DPO; el pipeline declarado en Hugging Face es image-text-to-text, aunque la model card no detalla capacidades de visión más allá de esa etiqueta.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo de pensamiento (etiquetas think) y razonamiento compactado respecto a la base.
- Modos de razonamiento e instruct seleccionables mediante prompts: 27 modos de razonamiento, 27 modos instruct y 9 modos xhigh según el autor.
- Constructos de personalidad predefinidos ("AI Constructs", "Super AI Constructs", "AGI Constructs") que el autor describe como bloques de prompt de 2000-4000 tokens con habilidades asociadas.
- Generación de código y tareas de agente, según los tags del repositorio (coder, Agent AI Construct).
- Escritura creativa, ficción, roleplaying y generación en múltiples géneros.
- Comportamiento sin censura (abliterated/heretic), sin rechazos por contenido.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de visión: la etiqueta del pipeline es image-text-to-text, pero no se detallan en la model card.
- Compatibilidad con endpoints estándar (tag endpoints_compatible) y con llama.cpp reciente (B12600 o posterior, según el autor).

## Casos de uso

- Generación de texto de alto throughput: con 225-235 t/s en Q4_K_M sobre una RTX 5090, es adecuado para servir respuestas conversacionales a muchos usuarios concurrentes donde la latencia por token es crítica y la profundidad de razonamiento es secundaria.
- Roleplaying y escritura de ficción: los constructos de personalidad y los modos de escritura creativa permiten fijar estilos y voces de personaje mediante prompts largos, útil para herramientas de narrativa interactiva.
- Generación de borradores y lluvia de ideas: los modos "Brainstorm AI Construct" y "Brainstorm Business AI Construct" están pensados para ideación rápida, donde la velocidad del modelo compensa la menor profundidad de razonamiento.
- Asistencia a docencia y explicaciones: el "Universal Teacher AI Construct" apunta a generar explicaciones didácticas; encaja en aplicaciones educativas que necesitan respuestas rápidas y reformulables.
- Prototipado de agentes y pipelines de código: el "Agent AI Construct" y el "Coder AI Construct", junto con el soporte declarado de endpoints, permiten integrar el modelo en flujos de generación de código y automatización, siempre con validación humana.
- Experimentación en investigación sobre MoE y bucles: al ser una variante de una pasada frente a la de tres, sirve para estudiar el compromiso velocidad/calidad en arquitecturas con bucle, comparando ambos GGUF en el mismo hardware.
- Despliegue en local con llama.cpp: al distribuirse como GGUF y requerir llama.cpp reciente, es apto para entornos de escritorio con GPU de consumo donde se prioriza la velocidad sobre la precisión en tareas complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas de velocidad: 225-235 tokens por segundo con cuantización Q4_K_M en una RTX 5090 para esta variante de una pasada, frente a 80-100 t/s de la variante original de tres pasadas en el mismo hardware. No se aportan resultados de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 26B en Q4_K_M el peso ronda los 15-16 GB, por lo que se necesita al menos esa cantidad más margen para contexto y caché KV. Las cuantizaciones más bajas incluidas en el repo reducen el requisito.
- GPU recomendadas: el autor valida el rendimiento en RTX 5090; por tamaño, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) deberían poder cargar las cuantizaciones Q4 y superiores. Para cuantizaciones altas o contexto largo se recomienda A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con cuantizaciones Q4 o inferiores; en 16 GB probablemente solo con cuantizaciones bajas y contexto reducido.
- Opciones de despliegue: llama.cpp (versión B12600 o posterior, según el autor), y por extensión frontends compatibles como Ollama o LM Studio si admiten esa versión. El autor menciona compatibilidad con endpoints y con protocolos de cambio de palabras clave de vLLM para activar modos, aunque no se confirma soporte nativo de vLLM para estos GGUF.
- Latencia y throughput: 225-235 t/s en Q4_K_M sobre RTX 5090 según el autor; el soporte de MTP (multi-token prediction) no está implementado todavía en estos GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad declarada | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini 26B-A1.5B Warp Speed (esta ficha) | 26B totales / ~1.5B activos | no disponible | 225-235 t/s (Q4_K_M, RTX 5090) | Apache 2.0 | GGUF |
| Inkling-2-Mini 26B-A5B (variante de 3 pasadas del mismo autor) | 26B totales / ~5.4B activos | no disponible | 80-100 t/s (Q4_K_M, RTX 5090) | Apache 2.0 | GGUF |
| thinkingmachines/Inkling-2-Mini (base) | 26B totales | no disponible | no disponible | Apache 2.0 | safetensors |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación cuantitativa con modelos de otras familias; la comparación se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- La variante de una pasada es, según el propio autor, inferior a la de tres pasadas en tareas complejas y en algunos benchmarks; no debe asumirse paridad de calidad con la base.
- Modelo abliterated/heretic: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido inapropiado, ofensivo o inseguro sin filtros. No es adecuado para aplicaciones dirigidas al público sin moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el ajuste fino en dos etapas sobre datasets no documentados aumenta la incertidumbre sobre el comportamiento en dominios factuales.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Longitud de contexto no documentada; no se debe asumir una ventana larga para casos de uso que la requieran.
- El sistema Turbo Brilliance y los constructos dependen de prompts propietarios del autor; su comportamiento no está validado de forma independiente y puede introducir sesgos de estilo o de contenido.
- Requiere una versión muy reciente de llama.cpp (B12600 o posterior); versiones anteriores pueden no cargar los GGUF correctamente.
- El soporte de MTP no está implementado en estos GGUF, lo que limita optimizaciones futuras de decodificación especulativa.
- Aunque la licencia es Apache 2.0, la procedencia del ajuste fino (base heretic, datasets no especificados) debe revisarse para uso comercial en entornos regulados.
- La etiqueta image-text-to-text sugiere capacidades multimodales, pero no se documentan en la model card; no se debe asumir visión funcional sin pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-V2.0-50X-GGUF
- Proyecto DECKARD Heretic Uncensored Turbo Brilliance 50X V2 AGI: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Preguntas frecuentes del autor: https://huggingface.co/DavidAU/support
