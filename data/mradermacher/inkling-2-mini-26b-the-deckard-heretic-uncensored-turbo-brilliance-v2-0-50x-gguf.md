# mradermacher/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-GGUF

## Resumen

Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X es un modelo de lenguaje de tipo mixture of experts (MoE) de 26.070.385.152 parámetros, desarrollado por DavidAU y cuantizado a GGUF por mradermacher. Se trata de un fine-tune derivado de la familia Inkling-2-Mini, orientado a razonamiento, generación de código, escritura creativa y roleplaying, con un enfoque explícito en eliminar restricciones de contenido ("uncensored", "abliterated", "heretic") mediante técnicas de abliteración aplicadas con Unsloth.

El modelo destaca por su sistema de modos internos declarados en la model card: 27 modos de razonamiento, 27 modos de instrucción, 9 modos de razonamiento de alta exigencia ("Xhigh"), 15 "AI Constructs", 5 "Super AI Constructs" y 21 "AGI Constructs", que incluyen constructos específicos como Brainstorm AI, Brainstorm Business, Universal Teacher, Agent y Coder. Esta estructura convierte al modelo en una propuesta orientada a usos conversacionales y agénticos muy diversos dentro de un único checkpoint.

La relevancia de esta ficha radica en que mradermacher publica cuantizaciones estáticas GGUF de un modelo base de gran tamaño (190,5 GB de repositorio), lo que permite ejecutarlo en hardware de consumo con cuantizaciones de 11 a 27,9 GB. La licencia declarada es Apache 2.0, aunque el modelo incorpora modificaciones de "abliteration" que conviene evaluar con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 26.070.385.152 (~26,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 (versiones i1 disponibles en repositorio aparte) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en transformers/bfloat16 |
| Tamano del repositorio | 190,5 GB |
| Descargas | 2.942 |
| Likes | 1 |
| Fecha de creacion | 2026-12-11 |
| Fecha de actualizacion | 2026-12-14 |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea una arquitectura de tipo mixture of experts (MoE) con 26.070.385.152 parámetros totales, aunque no se especifican el número de expertos, la dimensión oculta, el número de capas ni los parámetros activos por token. El modelo base fue entrenado en precisión bfloat16 y posteriormente cuantizado por mradermacher en múltiples formatos GGUF, incluyendo cuantizaciones de tipo K-quant (Q2_K a Q8_0), IQ4_XS y complementos multimodales mmproj (Q8_0 y f16), lo que sugiere soporte de visión en el modelo original aunque la model card no lo detalla.

El proceso de ajuste incluye un fine-tune con Unsloth seguido de técnicas de abliteración ("heretic", "uncensored", "abliterated") destinadas a eliminar mecanismos de rechazo en las respuestas. La model card menciona además el uso de "NEO Imatrix" para la generación de cuantizaciones ponderadas, disponibles en un repositorio i1-GGUF separado. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Los "27 reasoning modes", "27 instruct modes" y los distintos "AI Constructs" descritos en las etiquetas parecen referirse a comportamientos o estilos de prompting predefinidos en el fine-tune, pero no se documenta su implementación técnica.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento en modo "thinking" con etiquetas think, con 9 modos de razonamiento de alta exigencia ("Xhigh").
- Generación de código y asistencia en tareas de programación (etiqueta "coder").
- Escritura creativa, narrativa, ficción y roleplaying en múltiples géneros.
- Comportamiento agéntico mediante el constructo "Agent AI Construct".
- Modos de instrucción específicos y constructos orientados a tareas: Brainstorm AI, Brainstorm Business, Universal Teacher, Coder.
- Capacidad multimodal declarada mediante archivos mmproj (Q8_0 y f16), aunque no se detalla qué modalidades cubre.
- Compatibilidad con endpoints estándar de inferencia conversacional.
- Sistema de "AI Constructs" y "AGI Constructs" como modos de comportamiento preconfigurados.

## Casos de uso

- Asistencia conversacional sin filtros de contenido: el modelo está abliterado, por lo que puede gestionar conversaciones sobre temas sensibles sin rechazos, útil en entornos de investigación sobre seguridad de modelos o en aplicaciones donde las políticas de contenido del proveedor son restrictivas.
- Generación de código en pipelines de desarrollo: la etiqueta "coder" y los modos de instrucción permiten integrarlo en asistentes de programación o herramientas de autocompletado, aunque la ausencia de datos de contexto limita su uso en repositorios extensos.
- Escritura creativa y narrativa: los modos orientados a ficción, roleplaying y "all genres" lo hacen adecuado para generación de relatos, guiones o diálogos de personajes en proyectos editoriales o videojuegos.
- Roleplay y personajes conversacionales: el constructo "Agent AI Construct" y los modos de roleplaying permiten desplegar agentes conversacionales con personalidad definida en aplicaciones de entretenimiento.
- Brainstorming empresarial y de producto: el "Brainstorm Business AI Construct" está pensado para sesiones de ideación, generación de propuestas y análisis de escenarios de negocio.
- Tutoría y docencia: el "Universal Teacher AI Construct" permite configurar el modelo como asistente educativo para explicar conceptos, generar ejercicios o adaptar el nivel de explicación.
- Investigación sobre alineación y abliteración: al ser un modelo "heretic" derivado de un base conocido, sirve como objeto de estudio para comparar comportamientos antes y después de la eliminación de mecanismos de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~11 GB, Q3_K_S ~12,7 GB, Q3_K_M ~13,8 GB, Q3_K_L ~14,3 GB, IQ4_XS ~14,9 GB, Q4_K_S ~16,2 GB, Q4_K_M ~17,6 GB, Q5_K_S ~18,7 GB, Q5_K_M ~20 GB, Q6_K ~23,6 GB, Q8_0 ~27,9 GB. Añadir ~0,4-0,7 GB si se usa el complemento multimodal mmproj.
- GPU recomendadas: para Q8_0 o Q6_K, GPU con 24-32 GB de VRAM (RTX 3090, RTX 4090, A6000, L40S); para Q4_K_M o Q5_K_M, GPU de 24 GB (RTX 3090/4090) con margen limitado; para Q2_K o Q3, GPU de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4_K_M o superiores; en RTX 3060 12 GB o RTX 4070 con Q2_K/Q3_K_S, aunque con pérdida de calidad apreciable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base en transformers/bfloat16 puede servirse con vLLM o TGI si se dispone de VRAM suficiente (no confirmado para esta arquitectura MoE concreta).
- Latencia y throughput estimados: no disponibles. La model card no aporta mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

No se dispone de información suficiente en la búsqueda para comparar este modelo con alternativas concretas de la misma categoría (MoE de ~26 B con fine-tune abliterado). Los datos de benchmarks, parámetros activos y contexto no están publicados, por lo que cualquier comparación numérica sería especulativa. Se indica "no disponible".

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteración ("heretic", "uncensored"), lo que elimina mecanismos de rechazo y aumenta el riesgo de generar contenido dañino, ilegal o sesgado sin advertencia. No es adecuado para aplicaciones orientadas al público sin capas adicionales de moderación.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones que requieran ventanas largas.
- La licencia Apache 2.0 se declara en los metadatos, pero el modelo base y el proceso de abliteración pueden introducir obligaciones o restricciones adicionales no reflejadas en la model card; conviene revisar la licencia del modelo base DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X antes de uso comercial.
- El repositorio ocupa 190,5 GB, lo que implica un coste de almacenamiento y descarga considerable si se quieren todas las cuantizaciones.
- Los "modos" y "constructs" descritos en las etiquetas no están documentados técnicamente; su comportamiento real puede diferir de lo sugerido por los nombres.
- El modelo tiene muy poca tracción comunitaria (1 like, 2.942 descargas) y fue creado en diciembre de 2026, por lo que carece de validación independiente.
- No se especifican los parámetros activos del MoE, lo que dificulta estimar el coste real de inferencia por token.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-GGUF
- Repositorio i1-GGUF (cuantizaciones ponderadas): https://huggingface.co/mradermacher/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
