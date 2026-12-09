# DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-NEO-GGUF

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-NEO-GGUF es una cuantizacion GGUF publicada por DavidAU sobre el modelo base `DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X`, a su vez derivado de un modelo Inkling de 26B (familia de autor no identificada en la informacion disponible). Se trata de una variante "abliterated" (sin censura) de un transformer con arquitectura MoE que emplea un esquema de "looping transformer": tres pasadas sobre 16 capas, con 8 de 128 expertos activados por token. El autor lo describe como un perfil 26B-A3B que, por el bucle, se comporta aproximadamente como 26B-A5.4B.

La publicacion anade el sistema propietario "Turbo Brilliance 50X-V2-AGI", un conjunto de prompts y modos preconfigurados (27 modos de razonamiento, 27 modos instruct, 9 modos xhigh, 15 constructs de IA, 5 super constructs y 21 constructs AGI) que se activan mediante etiquetas en el propio prompt. El modelo declara una ventana de contexto de 1 millon de tokens, soporte de entrada image-text-to-text y licencia Apache 2.0.

Es relevante ahora por su volumen de descargas (mas de 125.000) y porque ejemplifica una tendencia del ecosistema open source: modelos comunitarios sin censura, con capas de "prompt engineering empaquetado" y cuantizaciones GGUF optimizadas con imatrix NEO para ejecucion local en GPU de consumo. Conviene tratarlo con cautela: muchas de sus afirmaciones de rendimiento provienen unicamente de la model card del autor y no estan verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con "looping transformer" (3 pasadas sobre 16 capas) |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | 8 de 128 expertos por token; perfil declarado 26B-A5.4B (26B-A3B sin bucle) |
| Longitud de contexto | 1.000.000 tokens (segun model card) |
| Tipos de cuantizacion | GGUF (multiples niveles; el autor cita Q4_K_M como referencia de rendimiento) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 199,2 GB); el modelo base en bfloat16 |
| Pipeline | image-text-to-text |
| Requisito de runtime | llama.cpp B12600+ (noviembre de 2026 o posterior) |

## Arquitectura y entrenamiento

La arquitectura es un mixture of experts con 128 expertos y 8 activos por token, sobre un transformer con bucle: el modelo aplica tres pasadas sobre un bloque de 16 capas, lo que incrementa el computo efectivo sin aumentar el numero de parametros almacenados. El autor justifica el diseno por la reduccion de VRAM frente a un modelo denso equivalente, manteniendo calidad comparable a modelos densos de 26-31B. El modelo base esta en bfloat16 y la variante publicada es una cuantizacion GGUF generada con imatrix "NEO".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card indica que el modelo ha sido "heretic'ed" y "abliterated", es decir, se ha aplicado una tecnica de eliminacion de rechazos para retirar el comportamiento de censura, y que se ha combinado con el sistema Turbo Brilliance, que no modifica los pesos sino que inyecta instrucciones de sistema y modos predefinidos en el prompt. El autor menciona que el modelo base incorpora notas de entrenamiento que le confieren un caracter "literal" en el seguimiento de instrucciones, y que no soporta MTP (multi-token prediction) en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto declarada de 1M tokens.
- Razonamiento en modo "thinking" con etiquetas think y multiples niveles: modo "high" por defecto y 9 modos "xhigh" adicionales.
- 27 modos de razonamiento y 27 modos instruct preconfigurados, activables mediante etiquetas en el prompt.
- Capacidades declaradas fuertes en agente, ciencia, matematicas y codigo.
- Escritura creativa, ficcion, narrativa de todos los generos y roleplaying.
- 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs: perfiles de persona de 2.000-4.000 tokens que combinan persona, habilidades y patrones de razonamiento.
- Entrada multimodal image-text-to-text segun el pipeline declarado (no se detalla el codificador visual en la informacion disponible).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Idiomas: ingles y chino.
- Compatible con endpoints y con protocolos de cambio de palabra clave estilo vLLM, segun el autor.

## Casos de uso

- Asistencia tecnica y agentes autonomos: el modelo declara buen rendimiento en tareas de agente y sigue instrucciones de forma literal, lo que reduce desviaciones en flujos multi-paso con llamadas a herramientas.
- Generacion de codigo en pipelines: con 26B de parametros y modo coder preconfigurado, puede integrarse en tareas de autocompletado, revision y generacion de tests dentro de CI/CD, siempre con validacion humana.
- Razonamiento matematico y cientifico: los modos xhigh permiten forzar cadenas de razonamiento largas para problemas de varios pasos, utiles en entornos de investigacion.
- Escritura creativa y narrativa larga: la ventana de 1M tokens y los constructs de escritura permiten mantener coherencia en novelas, guiones o sagas de ficcion con continuidad de personajes.
- Roleplay y simulacion de personajes: los AI Constructs de 2.000-4.000 tokens ofrecen perfiles detallados para entrenamiento conversacional, prototipado de chatbots de personaje o juegos de rol.
- Docencia y explicacion adaptada: el construct "Universal Teacher" permite generar material didactico con nivel y estilo ajustables por prompt.
- Analisis de documentos extensos e imagenes: el pipeline image-text-to-text y el contexto de 1M tokens permiten procesar informes largos con figuras en una sola pasada.
- Prototipado de producto sin censura: para equipos que necesitan evaluar respuestas sin filtros en dominios sensibles (literatura adulta, simulacion de escenarios), con las advertencias legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma que el modelo esta "a la par de Qwen 3.8 27B, Gemma 26B-A4B y Gemma 31B", pero no aporta tablas con MMLU, HumanEval, GSM8K ni otras metricas verificables. El unico dato de rendimiento concreto es de velocidad: 80-85 tokens por segundo en una RTX 5090 con cuantizacion Q4_K_M, en LM Studio y con generacion de 20K tokens.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 26B en Q4_K_M suele ocupar en torno a 15-17 GB de pesos, mas overhead de contexto; el repo completo en GGUF ocupa 199,2 GB porque incluye todas las cuantizaciones.
- GPU recomendadas: RTX 5090 verificada por el autor a 80-85 T/s en Q4_K_M; GPU profesionales tipo A100 o H100 para contextos largos y despliegue multiusuario.
- GPU de consumo: cabe en GPUs con 24 GB o mas (RTX 4090, RTX 5090) en cuantizaciones Q4 o inferiores; en 16 GB puede requerir offload parcial a CPU o cuantizaciones muy bajas.
- Opciones de despliegue: llama.cpp (version B12600 o posterior, obligatoria), LM Studio, y presumiblemente Ollama y otros frontends basados en llama.cpp; el autor menciona compatibilidad con protocolos de palabra clave estilo vLLM, aunque no confirma soporte nativo de vLLM en la informacion disponible.
- Throughput: 80-85 T/s en RTX 5090 con Q4_K_M y generacion de 20K tokens. El autor advierte que la velocidad es "rapida pero no vertiginosa" por el coste del bucle de capas.
- MTP (multi-token prediction): no soportado en el momento de la publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B (este) | 26,07B | 8/128 expertos, ~5,4B efectivos | 1M | Apache 2.0 | GGUF, sin censura, Turbo Brilliance |
| Qwen 3.8 27B | no disponible | no disponible | no disponible | no disponible | Citado por el autor como referencia de paridad |
| Gemma 26B-A4B | no disponible | no disponible | no disponible | no disponible | Citado por el autor como referencia de paridad |
| Gemma 31B | no disponible | no disponible | no disponible | no disponible | Citado por el autor como referencia de paridad |

Los datos de los modelos comparables no estan disponibles en la informacion proporcionada; las comparaciones de paridad provienen unicamente de la model card y no estan verificadas de forma independiente.

## Limitaciones y advertencias

- Modelo "abliterated" y sin censura: puede generar contenido ofensivo, ilegal o danino; requiere moderacion externa en cualquier despliegue publico.
- Las afirmaciones de rendimiento (paridad con Qwen 3.8 27B, Gemma 26B-A4B y Gemma 31B, contexto de 1M tokens) no estan verificadas de forma independiente y proceden del autor.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el caracter "literal" del modelo puede producir respuestas que siguen la instruccion al pie de la letra aunque sea incorrecta.
- Solo ingles y chino: no hay soporte declarado de castellano, por lo que su uso en espanol puede degradar la calidad.
- Requiere llama.cpp B12600 o posterior (noviembre de 2026); versiones anteriores no cargaran los GGUF.
- MTP no soportado, lo que limita optimizaciones de decodificacion especulativa.
- El sistema Turbo Brilliance anade 27+27+9 modos y 41 constructs: aumenta el consumo de tokens de prompt y anade complejidad operativa; no es una mejora de pesos, sino de instrucciones.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de censura traslada al desplegador toda la responsabilidad legal y de moderacion.
- El modelo base original no esta identificado en la informacion disponible; la trazabilidad del linaje de entrenamiento es limitada.
- Tamano del repo de 199,2 GB: la descarga completa incluye todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-NEO-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos en tendencia del autor: https://huggingface.co/models?sort=trending&search=DavidAU
- FAQs y soporte: https://huggingface.co/DavidAU/support
