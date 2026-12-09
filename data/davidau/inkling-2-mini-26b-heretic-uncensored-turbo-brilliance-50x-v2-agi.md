# DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI es un fine-tune del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mixture of experts (MoE) con 26.388.641.280 parametros totales, publicado por el usuario DavidAU en Hugging Face bajo licencia Apache 2.0. El autor lo describe como una version "heretic" (abliterated/uncensored) del modelo original, es decir, con las capas de rechazo suavizadas o eliminadas mediante tecnicas de abliteration, y enriquecida con un sistema propietario de prompts preconfigurados denominado Turbo Brilliance 50X V2 AGI.

El modelo conserva la arquitectura MoE del Inkling-2-Mini original, con "looping processing" y una ventana de contexto declarada de 1 millon de tokens segun las notas del autor. Sobre esa base, DavidAU anade lo que denomina "constructs": conjuntos de entre 6.000 y 8.000 instrucciones preinyectadas que se activan mediante etiquetas como `{REASON:agi-musk-curie}` para orientar el razonamiento del modelo hacia perfiles concretos (AGI, profesor universal, agente, programador, brainstorming de negocio, etc.). El modelo se distribuye en formato safetensors (bfloat16) y el autor publica versiones GGUF en un repositorio separado.

Su relevancia actual es doble: por un lado, demuestra el ecosistema de fine-tunes comunitarios sobre modelos MoE de gran contexto; por otro, ilustra las tensiones entre la licencia Apache 2.0 del modelo base, las tecnicas de abliteration y la trazabilidad de los benchmarks, ya que el autor proporciona mediciones propias (reduccion de rechazos de 100/100 a 5/100, caida de MMLU del 78,7 % al 77,0 %) que no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con "looping processing" |
| Parametros totales | 26.388.641.280 (26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (segun notas del autor; no verificado) |
| Tipos de cuantizacion | bfloat16 en safetensors; GGUF (Q4_K_M y otras) en repo separado |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); GGUF en repo NEO-GGUF |
| Pipeline | image-text-to-text |
| Tamano del repo | 53,5 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Descargas / likes | 1.026 / 30 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Inkling-2-Mini de Thinking Machines: un transformer de mezcla de expertos con mecanismo de "looping processing", que segun el autor permite alcanzar un millon de tokens de contexto. No se dispone de informacion detallada sobre el numero de parametros activos por token, el numero de expertos, la composicion del dataset de preentrenamiento ni el volumen de tokens utilizados, ya que la model card no los especifica y remite al repositorio del modelo base para los benchmarks.

El proceso de fine-tune combina dos tecnicas: por un lado, abliteration ("heretic") para reducir los rechazos del modelo alineado original; por otro, la inyeccion de los llamados "AI Constructs" y "AGI Constructs", que son bloques de instrucciones de 6.000 a 8.000 tokens que se activan mediante etiquetas de prompt y que reconfiguran el comportamiento del modelo (perfiles de razonamiento, roles de profesor, agente, programador, etc.). El autor menciona que probo cuatro variantes distintas de abliteration antes de decidirse por la final, y que el ajuste se realizo con una matriz de cuantizacion NEO Imatrix. No se documenta el uso de RLHF o DPO en esta ficha.

## Capacidades

- Generacion de texto y razonamiento en multiples modos: el autor declara 27 modos de razonamiento y 27 modos de instruccion, con niveles configurables (minimal, medium, high, xhigh).
- Razonamiento extendido con etiquetas think y modos "xhigh" de alta profundidad.
- Capacidades de programacion (perfil "Coder AI Construct") y de agente (Agent AI Construct).
- Capacidades multimodales de entrada: el pipeline declarado es image-text-to-text, aunque no se detalla el alcance real del soporte de vision.
- Escritura creativa, narrativa, ficcion y roleplaying, con soporte declarado para "todos los generos".
- Constructs especializados: Brainstorm AI, Brainstorm Business AI, Universal Teacher AI, Agent AI y Coder AI.
- Soporte multilingue limitado a ingles y chino (en, zh).
- Modo "uncensored"/abliterated que reduce los rechazos ante peticiones que el modelo base rechazaria.

## Casos de uso

- Generacion de ficcion y narrativa larga: con una ventana de contexto declarada de 1 millon de tokens, el modelo puede mantener coherencia en novelas o sagas de varios capitulos sin perder referencias previas, algo util para autores que trabajan con borradores extensos.
- Roleplaying y personajes persistentes: los constructs permiten fijar personalidades (por ejemplo, el construct "agi-musk-curie" combina dos personas) y mantenerlas a lo largo de conversaciones multi-turno, lo que encaja en plataformas de entretenimiento conversacional.
- Asistencia a la programacion en entornos controlados: el Coder AI Construct y los modos de razonamiento xhigh permiten generar y revisar codigo, aunque su uso en produccion exigiria validacion humana por el riesgo de alucinacion.
- Brainstorming de negocio: el Brainstorm Business AI Construct esta disenado para generar ideas, tablas comparativas y analisis pros/contras en sesiones de ideacion, segun el ejemplo de la model card sobre reactores de fusion.
- Ensenanza y tutoria: el Universal Teacher AI Construct permite adoptar un rol pedagogico para explicar conceptos con detalle y generar material didactico estructurado.
- Investigacion sobre alineacion y abliteration: el modelo sirve como caso de estudio para medir el impacto de eliminar capas de rechazo sobre el rendimiento (el autor reporta una caida de MMLU de 1,7 puntos) y para evaluar la robustez de los filtros de seguridad.
- Prototipado de agentes multi-paso: el Agent AI Construct y el soporte de razonamiento extendido permiten experimentar con flujos de varios pasos, si bien la ausencia de datos sobre tool calling verificado limita su uso en produccion.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el propio autor en la model card, sin verificacion independiente:

| Metrica | Modelo base (segun autor) | Version heretic |
|---|---|---|
| Rechazos (100 prompts) | 100/100 | 5/100 (7/97 con thinking activado) |
| MMLU | 78,7 % | 77,0 % |
| Divergencia KL | no disponible | 0,120 |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) en la informacion disponible para esta version fine-tuneada. El autor remite al repositorio de thinkingmachines/Inkling-2-Mini para los benchmarks del modelo base.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 52,8 GB solo para pesos (26,4 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica requiere 60-80 GB segun la longitud de contexto.
- Cuantizacion Q4_K_M (GGUF): alrededor de 15-17 GB, apta para GPUs de consumo con 16-24 GB de VRAM.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones Q4/Q5; multiples GPUs para contexto de 1 M tokens.
- Cabe en GPU de consumo: si, en cuantizaciones GGUF de 4-5 bits, con contexto reducido.
- Opciones de despliegue: llama.cpp y LM Studio (usados por el autor en el ejemplo), Ollama a traves de GGUF, vLLM y TGI para safetensors (sujeto a soporte de la arquitectura MoE con looping).
- Latencia y throughput: no disponibles. El autor menciona que hay actualizaciones en curso en llama.cpp y transformers para soportar la arquitectura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-26B Heretic Turbo Brilliance (este) | 26,4 B (MoE) | 1 M (declarado) | Apache 2.0 | Fine-tune comunitario con constructs y abliteration |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B (MoE) | 1 M (declarado) | Apache 2.0 | Modelo original alineado, con rechazos |
| Qwen3.8-27B Ultimate Heretic (DavidAU) | 27 B | no disponible | no disponible | Mismo autor, sistema Turbo Brilliance equivalente sobre otra base |
| Modelos MoE abiertos de ~25-30 B | ~25-30 B | variable | variable | Alternativas genericas de la misma categoria; datos concretos no disponibles |

No se dispone de comparativas de rendimiento verificadas frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos de forma deliberada: el modelo puede generar contenido que el modelo base bloquearia, lo que exige filtros externos en cualquier despliegue publico.
- Riesgo elevado de alucinacion, especialmente en los modos de razonamiento xhigh y en los constructs con instrucciones preinyectadas, que pueden sesgar las respuestas hacia el perfil configurado.
- Los benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente; la cifra de contexto de 1 M tokens tampoco esta validada.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero la cadena de fine-tunes y la procedencia de los datos de abliteration no estan documentadas, lo que introduce riesgo legal y de trazabilidad.
- El soporte de la arquitectura en llama.cpp y transformers esta en evolucion segun el autor, por lo que pueden aparecer incompatibilidades o errores de formato en las etiquetas think.
- El pipeline declarado image-text-to-text no garantiza un soporte de vision robusto; no hay evaluacion publicada al respecto.
- El modelo depende de prompts muy largos (6.000-8.000 tokens de construct), lo que incrementa el coste por peticion y reduce el contexto efectivo disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Repositorio GGUF del autor: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-NEO-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia del sistema Turbo Brilliance: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
