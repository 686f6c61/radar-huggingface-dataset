# DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF

## Resumen

Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF es un fine-tune publicado por DavidAU sobre el modelo base Qwen/Qwen4-35B-A3B, distribuido exclusivamente en formato GGUF para inferencia local. El autor lo presenta como una edición "Turbo Brilliance 200X V2 (AGI edition)" que añade capas de prompting estructurado —54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto, 54 de razonamiento muy alto, además de 15 "AI constructs", 5 "Super AI Constructs" y 21 "AGI Constructs"— sobre las cuatro modalidades de razonamiento nativas del modelo base.

El modelo base es un Mixture of Experts (MoE) de Qwen con 56.376.690.560 parámetros totales (según los safetensors del repo base) y aproximadamente 35B activos por token, con una ventana de contexto declarada de hasta 1 millón de tokens. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales (visión) heredadas del modelo base, y cubre 16 idiomas, entre ellos el castellano.

Su relevancia práctica reside en que combina el rendimiento del MoE de Qwen 4 con cuantizaciones agresivas (Q4_K_M, IQ2_S, GSQ-RCO, NEO) que permiten ejecutarlo en GPUs de consumo con offload parcial a SSD/RAM, manteniendo velocidades declaradas de 170-195 tokens/s en una RTX 5090. La licencia Apache 2.0 facilita su uso comercial, aunque conviene tratar con cautela las afirmaciones de rendimiento del autor, que no vienen acompañadas de benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; pipeline image-text-to-text |
| Parametros totales | 56.376.690.560 (~56,4B) |
| Parametros activos | ~35B (denominacion A3B del modelo base; no se detalla el reparto exacto por experto) |
| Longitud de contexto | Hasta 1.000.000 de tokens (modelo base); el autor recomienda minimo 32k y 100k+ para casos complejos |
| Tipos de cuantizacion | Q4_K_M, IQ2_S, IQ4_XS, Q4_0, Q5_0, Q6, Q8_0, BF16, GSQ-RCO (4 variantes), NEO; algunos con tensor "ngram" hot-swappable |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos por cuantizacion en GSQ-RCO y NEO); repo de 346 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B: un transformer con mezcla de expertos en el que se activan aproximadamente 35B parámetros por token sobre un total de 56,4B. El pipeline image-text-to-text indica que el modelo base incorpora un codificador visual y es capaz de procesar entradas de imagen y texto. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO específicas para este fine-tune.

La innovación declarada por DavidAU no es arquitectónica sino de "sistema de prompting": una capa de instrucciones predefinidas (los 54 modos por nivel de razonamiento y los constructs AI/AGI) que se activan mediante etiquetas en el prompt o a nivel de API, y que el autor afirma reducen tokens y mejoran la calidad de la primera generación. El modelo soporta las cuatro modalidades de razonamiento de Qwen 4 (instruct sin tokens de razonamiento, razonamiento estándar, alto y muy alto). Se menciona también la posibilidad de "hot swap" del tensor ngram para ajustar el equilibrio entre calidad y uso de RAM/SSD.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de contexto muy largas (hasta 1M de tokens en el modelo base).
- Razonamiento en cuatro niveles seleccionables: instruct (sin etiquetas think), razonamiento bajo, alto y muy alto.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text; requiere el archivo mmproj para visión en llama.cpp).
- Tool calling / function calling, con recomendación del autor de usar cuantizaciones Q6 o Q8 para mayor fiabilidad.
- Soporte de agentes y razonamiento multi-paso mediante los constructs "Agent" y "007" (y sus versiones AGI).
- Capacidades de programación (construct "Coder") y escritura creativa, ficción y roleplay.
- Multilingüe en 16 idiomas, incluido el castellano.
- Sistema de ayuda interactivo integrado: escribir "help" en un chat nuevo despliega la documentación de modos y ajustes.
- Constructs especializados: Brainstorm AI, Brainstorm Business, Universal Teacher, entre otros.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno largas gracias a su ventana de contexto de hasta 1M de tokens y a los modos de razonamiento seleccionables, lo que permite mantener historial extenso sin truncar.
- Generación de código en producción: con tool calling y el construct "Coder", puede integrarse en pipelines de CI/CD para autocompletar, revisar o refactorizar código, usando cuantizaciones Q6/Q8 para mayor fiabilidad en las llamadas a herramientas.
- Agentes autónomos multi-paso: los constructs "Agent" y "007" permiten orquestar tareas con uso de herramientas, planificación y razonamiento encadenado, adecuado para automatización de flujos de trabajo.
- Asistencia educativa: el construct "Universal Teacher" está pensado para explicar conceptos con distintos niveles de profundidad, ajustando el modo de razonamiento según la complejidad de la pregunta.
- Escritura creativa y ficción: los modos de escritura creativa y roleplay permiten generar narrativa de géneros diversos con contexto largo para mantener coherencia en novelas o guiones extensos.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto a texto para extracción de información y resumen.
- Despliegue local en estación de trabajo: con Q4_K_M cabe en una GPU de 24 GB con offload parcial, lo que permite prototipar en local sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente declara métricas de velocidad de inferencia:

| Metrica declarada | Valor |
|---|---|
| Throughput en RTX 5090 (Q4_K_M) | ~170-195 tokens/s |
| Throughput global declarado | >200 tokens/s (Q4_K_M) |
| VRAM con Q4_K_M y contexto de 100k (BF16) | ~23,3 GB |
| VRAM con IQ2_S | Cabe en GPU de 16 GB (con offload) |

Estas cifras provienen de la model card del autor y no están verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: Q4_K_M con contexto de 100k requiere ~23,3 GB; IQ2_S cabe en 16 GB; el autor indica que Q4_K_M "cabe fácilmente" en 24 GB con offload de ~14 GB a SSD/RAM.
- GPU recomendadas: RTX 5090 (170-195 t/s declarados), RTX 4090 y GPUs de 24 GB para Q4_K_M; GPUs de 16 GB para IQ2_S; A100/H100 para despliegues de mayor concurrencia o contexto completo.
- Cabe en GPU de consumo: sí, en RTX 4090/5090 con Q4_K_M e IQ2_S en GPUs de 16 GB, siempre con offload parcial.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Unsloth Studio; el autor exige versiones actualizadas de la app y de llama.cpp. No se menciona soporte explícito de vLLM o TGI.
- Latencia y throughput: ver tabla de benchmarks; el uso de constructs Agent/007 puede reducir la velocidad según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO (este) | ~56,4B totales / ~35B activos | Hasta 1M | Apache 2.0 | GGUF | Fine-tune comunitario con capas de prompting; sin benchmarks publicados |
| Qwen/Qwen4-35B-A3B (base) | ~56,4B totales / ~35B activos | Hasta 1M | Apache 2.0 | safetensors (y conversiones) | Modelo oficial; referencia de calidad sin las capas de prompting del fine-tune |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

La comparación cuantitativa con otros modelos de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks estandarizados publicados; las afirmaciones de "SOTA", "IQ+" y "200x" son marketing del autor y no están verificadas de forma independiente.
- Riesgo de alucinación inherente a los modelos de lenguaje; los constructs de razonamiento no eliminan este riesgo.
- El sistema de 200+ modos y constructs añade complejidad operativa: requiere aprender las etiquetas de activación y puede comportarse de forma impredecible si se combinan modos de forma incorrecta.
- El tool calling puede degradarse con cuantizaciones bajas; el autor recomienda Q6/Q8 como mínimo para uso fiable.
- El offload a SSD/RAM implica latencia adicional y dependencia del almacenamiento; el rendimiento real puede variar respecto a las cifras declaradas.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base Qwen4-35B-A3B y las condiciones de uso del autor para despliegues comerciales.
- El pipeline image-text-to-text requiere descargar el archivo mmproj y una versión de llama.cpp compatible; sin él, las capacidades de visión no funcionan.
- El contexto de 1M de tokens es teórico; en la práctica, con cuantizaciones bajas y offload, mantener contextos muy largos consume VRAM y degrada el throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- FAQs del autor: https://huggingface.co/DavidAU/support
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de referencia del autor (sistema de modos): https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
