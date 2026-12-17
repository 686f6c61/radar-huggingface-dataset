# DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x

## Resumen

Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x es un finetune del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario DavidAU en Hugging Face. Se trata de una variante "abliterated" y "uncensored", es decir, un ajuste fino orientado a eliminar o reducir los mecanismos de rechazo y las restricciones de contenido del modelo original. El modelo conserva la arquitectura Mixture of Experts (MoE) del base, con 35.000 millones de parametros totales y 3.000 millones activos, y una ventana de contexto de 256.000 tokens.

La ficha del repositorio destaca por su enfoque en "modos" de operacion: 54 modos instruct, 54 modos de razonamiento bajo, 54 modos de razonamiento alto y 54 modos de razonamiento extra alto, ademas de una coleccion de "AI Constructs" (15 constructos de IA, 5 super constructos y 21 constructos AGI) orientados a casos de uso como brainstorming, docencia, agentes o programacion. El modelo es multimodal (image-text-to-text), soporta tool calling y agentes, y esta publicado bajo licencia Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia actual radica en que combina tres tendencias del ecosistema open source: modelos MoE eficientes en inferencia, finetunes sin censura para casos de uso creativos o de investigacion, y una capa de "personajes" o constructos que amplian el comportamiento del modelo sin cambiar los pesos. No obstante, el repositorio presenta datos muy limitados (0 descargas, 2 likes, tamano de repo 0.0 GB), lo que sugiere un lanzamiento reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | no disponible (repo en bfloat16; no se listan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base Qwen/Qwen4-35B-A3B: un transformer con 35.000 millones de parametros totales de los que solo 3.000 millones se activan por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso de tamano equivalente. El base es multimodal (image-text-to-text) y soporta una ventana de contexto de 256.000 tokens. El finetune se ha realizado con la herramienta Unsloth (segun los tags del repositorio) y se ha etiquetado como "abliterated" y "uncensored", lo que implica una modificacion de los pesos para atenuar los comportamientos de rechazo aprendidos durante el alineamiento del modelo original.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar en el finetune. Los tags mencionan "Turbo-Brilliance V 2.0" y una estructura de 54 modos instruct, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento extra alto, ademas de 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs (Brainstorm, Business, Universal Teacher, Agent, Coder, entre otros). Esta capa de "constructos" parece implementarse mediante prompts o plantillas de sistema mas que mediante cambios en los pesos, aunque no se detalla el mecanismo exacto.

## Capacidades

- Generacion de texto multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento en varios niveles: modos de razonamiento bajo, alto y extra alto, ademas de modo instruct puro.
- Programacion y generacion de codigo: incluye un "Coder AI Construct" y tags de coder.
- Tool calling y function calling: el tag "tools" y "endpoints_compatible" indican soporte para herramientas.
- Agentes y razonamiento multi-paso: tag "agents" y "Agent AI Construct".
- Escritura creativa y roleplaying: tags de creative writing, story, fiction, roleplaying, todos los generos.
- Multilingue: 16 idiomas declarados (ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi).
- Modo "thinking": el repositorio menciona thinking y reasoning; las etiquetas think se usan internamente para separar el razonamiento de la respuesta.
- Constructos especializados: Brainstorm, Business, Universal Teacher, Agent, Coder y otros orientados a casos de uso concretos.
- Sin censura ("uncensored" / "abliterated"): reduce los rechazos en contenido sensible, orientado a investigacion y creatividad.

## Casos de uso

- Escritura creativa y ficcion: el modelo puede generar narrativa, dialogos y roleplaying en varios generos gracias a los constructos de escritura y a la ausencia de filtros de rechazo, lo que resulta util para autores que necesitan borradores sin restricciones tematicas.
- Atencion al cliente automatizada: con 256.000 tokens de contexto y soporte de tool calling, puede gestionar conversaciones multi-turno largas, consultar sistemas externos (pedidos, CRM) y mantener el hilo de la conversacion.
- Generacion de codigo en produccion: el "Coder AI Construct" y el soporte de tools permiten integrarlo en pipelines de CI/CD para generar tests, revisar diffs o sugerir parches, aunque requiere validacion humana por el riesgo de alucinacion.
- Agentes autonomos: los tags de agentes y multi-step reasoning, junto con el "Agent AI Construct", lo hacen adecuado para tareas que requieren planificacion y uso de herramientas en varios pasos.
- Analisis de documentos e imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Docencia y tutoria: el "Universal Teacher AI Construct" y los modos de razonamiento permiten explicar conceptos con distintos niveles de profundidad, adaptandose a alumnos de diferentes niveles.
- Brainstorming y generacion de ideas de negocio: el "Brainstorm Business AI Construct" esta disenado para sesiones de ideacion, generacion de propuestas y analisis de escenarios.
- Investigacion sobre alineamiento y censura: al ser un modelo abliterated, es util para estudiar como se comportan los modelos sin mecanismos de rechazo y comparar con el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 35.000 millones de parametros totales en bfloat16, el peso completo ocupa aproximadamente 70 GB, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) para cargarlo sin cuantizar. Con cuantizacion a 8 bits se reduce a unos 35 GB (cabe en A100 40GB o en dos RTX 4090 de 24 GB); con 4 bits, a unos 18-20 GB (cabe en una RTX 4090 de 24 GB). Al ser MoE con solo 3.000 millones de parametros activos, el throughput por token es mucho mayor que el de un denso de 35B.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para bfloat16; A100 40GB o dos RTX 4090 para cuantizacion 8 bits; RTX 4090 o RTX 3090 para cuantizacion 4 bits.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantizacion de 4 bits, siempre que se use un runtime que soporte MoE (llama.cpp, vLLM).
- Opciones de despliegue: transformers (libreria declarada), vLLM, llama.cpp, Ollama y TGI son opciones compatibles con modelos MoE de este tipo, aunque el repositorio solo declara transformers y no publica pesos GGUF.
- Latencia y throughput estimados: no disponible. Al ser MoE con 3B activos, se espera un throughput notablemente superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x | 35B totales / 3B activos (MoE) | 256.000 | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | 256.000 | Apache 2.0 | Publico en Hugging Face |
| Qwen3-30B-A3B | 30B totales / 3B activos (MoE) | 128.000 | Apache 2.0 | Publico en Hugging Face |
| Mixtral 8x7B | 46,7B totales / 12,9B activos (MoE) | 32.000 | Apache 2.0 | Publico en Hugging Face |

El modelo se diferencia de su base por el finetune abliterated y la capa de constructos, pero comparte arquitectura, contexto y licencia. Frente a Qwen3-30B-A3B, ofrece mas contexto (256.000 frente a 128.000) y un finetune sin censura; frente a Mixtral 8x7B, tiene menos parametros activos (3B frente a 12,9B) y mucho mas contexto. No hay benchmarks publicados que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un finetune "uncensored" y "abliterated", puede generar contenido sensible, ofensivo o inapropiado sin los filtros habituales; no se han documentado evaluaciones de sesgo.
- Riesgo de alucinacion: no hay benchmarks publicados que midan la fiabilidad factual; como cualquier modelo de lenguaje, puede inventar datos, especialmente en modos de razonamiento alto.
- Limitaciones de contexto o idioma: aunque declara 256.000 tokens de contexto y 16 idiomas, no se ha verificado el rendimiento real en contextos largos ni en idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face; ademas, el uso de un modelo sin censura en produccion puede incumplir politicas de plataformas o normativas sectoriales.
- Caveats para produccion: el repositorio tiene 0 descargas y 2 likes, con un tamano de repo de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el lanzamiento es muy reciente; no se publican pesos GGUF ni cuantizaciones, y no hay informacion sobre el dataset de finetune ni sobre evaluaciones de seguridad.
- La capa de "constructos" y "modos" parece depender de prompts de sistema; su comportamiento puede variar segun el runtime y no esta documentado tecnicamente.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
