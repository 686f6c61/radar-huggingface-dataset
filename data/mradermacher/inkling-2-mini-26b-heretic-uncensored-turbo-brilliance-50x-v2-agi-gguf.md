# mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-GGUF

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 26.070.385.152 parámetros totales, desarrollado por DavidAU y distribuido en formato GGUF por mradermacher. El modelo se presenta como una variante "abliterated" (sin censura) del modelo base, orientada a usos creativos, roleplay, escritura de ficción y razonamiento multi-modo, e incorpora una estructura declarada de 27 modos de razonamiento, 27 modos instruct, 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs.

La relevancia de esta ficha radica en que se trata de una cuantización estática publicada por mradermacher, un actor conocido en el ecosistema de cuantizaciones GGUF, que permite ejecutar el modelo con llama.cpp y derivados en hardware de consumo. El repositorio ocupa 190,5 GB e incluye múltiples niveles de cuantización (desde Q2_K hasta Q8_0), además de un suplemento multimodal (mmproj) que sugiere capacidades de visión, aunque la información disponible no detalla la arquitectura interna ni los datos de entrenamiento.

La licencia declarada es Apache 2.0 y los idiomas soportados según la model card son inglés (en) y chino (zh). No se han publicado resultados de benchmarks en la información disponible, por lo que las evaluaciones de rendimiento quedan pendientes de validación empírica por parte del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); detalles de capas y atención no disponibles |
| Parámetros totales | 26.070.385.152 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16 (implícito en el repo base), Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo es de tipo Mixture of Experts (MoE), tal y como indican las etiquetas del repositorio (`moe`, `mixture of experts`). Sin embargo, no se detallan el número de expertos, la topología de enrutamiento, el número de capas, la dimensión oculta ni la longitud de contexto nativa. El modelo base es DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI, y esta publicación es una cuantización estática del mismo; por tanto, los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) corresponden al autor original y no se reproducen en la información proporcionada.

La model card menciona etiquetas como "abliterated", "heretic" y "uncensored", lo que indica que el modelo ha sido modificado para eliminar o reducir los mecanismos de rechazo y censura presentes en el modelo original. También se declara una estructura de "27 reasoning modes", "27 instruct modes", "15 AI Constructs", "5 Super AI Constructs" y "21 AGI Constructs", que probablemente corresponden a prompts de sistema o plantillas predefinidas para orientar el comportamiento del modelo, aunque no se especifica su implementación técnica. El repositorio incluye un suplemento multimodal (mmproj) que sugiere soporte de visión, pero no se detalla el codificador visual ni el proceso de alineación.

## Capacidades

- Generación de texto conversacional y multi-turno.
- Razonamiento explícito mediante modos "thinking" y "reasoning" declarados (9 modos Xhigh reasoning según etiquetas).
- Escritura creativa: ficción, relatos, poesía y todos los géneros literarios.
- Roleplay y personajes, favorecido por la naturaleza "uncensored" del modelo.
- Generación de código (etiqueta `coder`).
- Modos instruct diferenciados (27 modos declarados).
- Estructuras de comportamiento predefinidas: 15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs, Brainstorm AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct, Agent AI Construct, Coder AI Construct.
- Soporte multimodal declarado mediante el archivo mmproj (visión), aunque no se detallan las capacidades exactas.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: declarado mediante el Agent AI Construct, sin detalles técnicos.

## Casos de uso

- Escritura creativa y generación de ficción: el modelo está optimizado para relatos, novelas y guiones, con modos creativos específicos y ausencia de censura que permite tramas adultas o controvertidas sin rechazos automáticos.
- Roleplay y chatbots de personaje: la combinación de modos instruct, estructuras de personaje (AI Constructs) y ausencia de alineación restrictiva lo hace adecuado para asistentes conversacionales con personalidad definida y conversaciones multi-turno.
- Generación de código en local: la etiqueta `coder` y el modo Coder AI Construct permiten su uso como asistente de programación en entornos sin conexión, ejecutado con llama.cpp u Ollama sobre hardware de consumo.
- Brainstorming y ideación estructurada: los constructos Brainstorm AI Construct y Brainstorm Business AI Construct están diseñados para sesiones de lluvia de ideas, generación de nombres, eslóganes y planes de negocio.
- Tutoría y explicación de conceptos: el Universal Teacher AI Construct sugiere un uso educativo para explicar materias, generar ejercicios y adaptar el nivel de dificultad, en inglés o chino.
- Agentes autónomos experimentales: el Agent AI Construct y los modos de razonamiento permiten prototipar pipelines de agente con planificación multi-paso, aunque sin garantías de tool calling nativo.
- Procesamiento de documentos con imágenes: el suplemento mmproj permite, en teoría, tareas de visión-lenguaje como descripción de imágenes o extracción de información, aunque la información disponible no detalla la calidad de esta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: ~11,0 GB.
  - Q3_K_S: ~12,7 GB; Q3_K_M: ~13,8 GB; Q3_K_L: ~14,3 GB.
  - IQ4_XS: ~14,9 GB.
  - Q4_K_S: ~16,2 GB; Q4_K_M: ~17,6 GB.
  - Q5_K_S: ~18,7 GB; Q5_K_M: ~20,0 GB.
  - Q6_K: ~23,6 GB.
  - Q8_0: ~27,9 GB.
  - Suplemento multimodal: mmproj-Q8_0 ~0,4 GB; mmproj-f16 ~0,7 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, las cuantizaciones Q4_K_M y Q5_K_M requieren GPUs con 24 GB de VRAM (RTX 3090, RTX 4090, A10G) o superiores; Q8_0 requiere 32 GB o más (A100 40 GB, H100, RTX 5090).
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K a Q4_K_S en GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super); Q4_K_M y superiores requieren 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI (esta ficha) | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF, safetensors | Sin censura, multitud de modos declarados, multimodal opcional |
| Modelo base DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI | 26,07 B (MoE) | no disponible | Apache 2.0 | safetensors | Mismo modelo sin cuantizar |
| Versión i1 (imatrix) de mradermacher | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF | Cuantizaciones ponderadas con imatrix, presumiblemente mayor calidad por tamaño |

No se dispone de información sobre modelos comparables de otros autores con características equivalentes (mismo tamaño, licencia y orientación sin censura) en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": no aplica filtros de seguridad estándar, por lo que puede generar contenido sensible, ofensivo o inapropiado sin restricciones. No recomendado para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin validación empírica.
- Licencia Apache 2.0 permite uso comercial, pero el carácter "abliterated" puede conllevar riesgos legales o reputacionales según la jurisdicción y el uso.
- El repositorio ocupa 190,5 GB; la descarga completa no es necesaria, pero conviene seleccionar una única cuantización.
- El suplemento multimodal (mmproj) sugiere visión, pero no se documenta la calidad ni el proceso de alineación; tratar como experimental.
- Los "modos" y "constructos" declarados son etiquetas de la model card sin especificación técnica; su comportamiento real debe validarse.
- Solo 1 like y 15.975 descargas en el momento de la ficha: comunidad reducida, lo que limita el soporte y la validación independiente.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-GGUF
- Modelo base (safetensors): https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de la cuantización: https://www.nethype.de/
