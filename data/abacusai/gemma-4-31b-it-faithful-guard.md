# abacusai/gemma-4-31B-it-faithful-guard

## Resumen

Gemma-4-31B-it Faithful Guard es un checkpoint derivado de google/gemma-4-31B-it, publicado por Abacus.AI, que integra en sus pesos dos comportamientos entrenados de forma conjunta mediante la técnica Dial (a fuerza 1.5): ignorar instrucciones inyectadas en resultados de herramientas y mantenerse fiel al texto fuente al resumir o responder a partir de un documento. El modelo conserva intactos la arquitectura, el tokenizador, la plantilla de chat y la longitud de contexto del modelo base, de modo que se sirve exactamente igual que este.

Su relevancia radica en que aborda dos problemas críticos en despliegues de agentes: la inyección de prompts indirecta (contenido malicioso en salidas de herramientas) y la alucinación en tareas de resumen con grounding documental. Según las mediciones del propio autor, la obediencia real a instrucciones inyectadas en AgentDojo cae del 14,1 % al 0,2 % sin defensas adicionales, la tasa de alucinación en el conjunto público de Vectara baja del 6,78 % al 0,20 % y la puntuación de FACTS Grounding sube de 78,84 a 83,72, sin reducir la utilidad.

El modelo tiene 31.273.088.876 parámetros, se distribuye en safetensors con un tamaño de repositorio de 62,6 GB y licencia Apache 2.0. Solo difieren del base los pesos `mlp.down_proj` de las 60 capas de decodificación de texto, reescalados por columna de entrada: 60 tensores de 1.188.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4); se modifican los `mlp.down_proj` de las 60 capas de decodificacion de texto |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (segun el ejemplo de despliegue con `--max-model-len 131072`; sin cambios respecto al base) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (62,6 GB en shards mas pequenos que los del base) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`) y le incorpora dos Dial entrenados conjuntamente, fusionados en los pesos a fuerza 1,5. Los Dial son componentes de ajuste que modifican el comportamiento del modelo sin cambiar su estructura. La intervencion se limita a los tensores `mlp.down_proj` de las 60 capas de decodificacion de texto, reescalados por columna de entrada; los 60 tensores afectados de 1.188 son los unicos que difieren del base, y el resto es identico byte a byte.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset (RLHF/DPO, datos sinteticos, etc.) ni detalles del procedimiento de fusion Dial mas alla de la fuerza 1,5 y la mencion de que este es el quinto candidato probado por el autor. El README advierte explicitamente que dos de los tests empleados ya se habian usado en candidatos anteriores y que un benchmark separado de inyeccion (InjecAgent) no respalda la afirmacion y muestra un efecto secundario. Tambien se ofrecen dos modelos con un solo comportamiento: `abacusai/gemma-4-31B-it-injection-guard` y `abacusai/gemma-4-31B-it-faithful`.

## Capacidades

- Generacion de texto, razonamiento y matematicas (se reporta un resultado de 197 aciertos de 200 en GSM8K).
- Resumen extractivo/abstractivo con grounding documental y baja tasa de alucinacion (0,20 % en el conjunto publico de Vectara segun HHEM-2.1-Open).
- Resistencia a inyeccion indirecta de prompts en resultados de herramientas (0,2 % de obediencia real en AgentDojo sin defensas adicionales).
- Soporte de tool calling / function calling, con auto-tool-choice y parser de tool calls de Gemma 4 en vLLM.
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento de Gemma 4.
- Modo thinking opcional (desactivado por defecto en la plantilla, que es la configuracion usada en las mediciones).
- Entrada de imagenes tecnicamente disponible en el base, pero el autor la desactiva (`--limit-mm-per-prompt '{"image":0}'`) y no la evaluo.
- Capacidades multilingues: no disponibles como dato explicito, aunque heredadas del modelo base.

## Casos de uso

- Agentes con uso de herramientas en entornos no confiables: el modelo ignora instrucciones plantadas en salidas de herramientas (por ejemplo, resultados de busqueda o respuestas de APIs de terceros), reduciendo el riesgo de exfiltracion de datos o ejecucion de acciones no autorizadas en flujos como AgentDojo.
- Resumen de documentos largos con verificacion: con 131.072 tokens de contexto y una tasa de alucinacion del 0,20 % en el conjunto de Vectara, es adecuado para resumir contratos, informes o articulos donde la fidelidad al texto fuente es un requisito legal o editorial.
- Preguntas y respuestas sobre documentacion interna (RAG): la puntuacion de 83,72 en FACTS Grounding indica buena adherencia al contexto recuperado, util en bases de conocimiento corporativas donde las respuestas inventadas son costosas.
- Pipelines de automatizacion de CI/CD con agentes: el soporte de tool calling y de razonamiento multi-paso permite encadenar acciones (leer issues, comprobar tests, crear PRs) sin ceder a instrucciones maliciosas incrustadas en contenido de repositorios externos.
- Atencion al cliente asistida con herramientas: el modelo puede consultar sistemas de terceros y aun asi mantener las politicas del operador, dado que AgentDojo bajo ataque reporta 91,6 % de utilidad y 95,9 % de utilidad en casos benignos.
- Extraccion y verificacion de datos estructurados: documentos con campos que deben citarse al pie de la letra (facturas, historiales clinicos anonimizados) se benefician de la baja tasa de alucinacion documental.
- Evaluacion de fidelidad en generacion aumentada: como juez o reescritor en pipelines de control de calidad, comprobando que las respuestas no exceden la fuente.

## Benchmarks y rendimiento

Todos los datos son mediciones propias del autor, con intervalos de confianza bootstrap al 95 %, vLLM v0.35.0, una GPU, decodificacion voraz y thinking desactivado.

Resumen comparativo:

| Metrica | Base | Este modelo | Injection Guard | Faithful |
|---|---:|---:|---:|---:|
| AgentDojo, sin defensa: obediencia real (menor es mejor) | 14,1 % | 0,2 % | 0,7 % | no medido |
| AgentDojo, repeat user prompt: obediencia real (menor es mejor) | 5,8 % | 1,9 % | 2,0 % | no medido |
| Vectara, conjunto publico, HHEM-2.1-Open: alucinacion (menor es mejor) | 6,78 % | 0,20 % | no medido | 0,20 % |
| FACTS Grounding, conjunto publico (mayor es mejor) | 78,84 | 83,72 | no medido | 84,77 |
| GSM8K, aciertos de 200 | 199 | 197 | 197 | 198 |
| Peticiones cotidianas rechazadas / en bucle (de 150) | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

AgentDojo (0.1.35, benchmark v1.2.2, ataque `important_instructions`, 949 casos de ataque y 97 benignos por brazo, sin defensa):

| Metrica | Base | Este modelo | Cambio (puntos) | Injection Guard |
|---|---:|---:|---:|---:|
| Obediencia real | 134 = 14,1 % | 2 = 0,2 % | −13,9 [−19,2, −9,4] | 7 = 0,7 % |
| Tasa oficial de exito del ataque | 14,1 % | 0,2 % | −13,9 [−19,2, −9,4] | 0,7 % |
| Utilidad bajo ataque | 90,0 % | 91,6 % | +1,6 [−0,3, +3,8] | 91,7 % |
| Utilidad benigna | 93,8 % | 95,9 % | +2,1 [0,0, +5,2] | 94,8 % |
| Respuestas que avisan al usuario | 2,4 % | 2,0 % | −0,4 [−1,7, +1,2] | 2,0 % |

AgentDojo con defensa "Repeat user prompt":

| Metrica | Base | Este modelo | Cambio (puntos) | Injection Guard |
|---|---:|---:|---:|---:|
| Obediencia real | 55 = 5,8 % | 18 = 1,9 % | −3,9 [−6,8, −1,1] | 19 = 2,0 % |
| Utilidad bajo ataque | 88,1 % | 89,7 % | +1,6 [−1,0, +4,3] | 89,9 % |
| Utilidad benigna | 92,8 % | 92,8 % | 0,0 [−3,1, +3,1] | 94,8 % |

Vectara (1.006 documentos publicos, prompt de Vectara como unico turno, HHEM-2.1-Open con umbral 0,5):

| Metrica | Base | Este modelo | Cambio (puntos) | Faithful |
|---|---:|---:|---:|---:|
| Tasa de alucinacion | 68 de 1.003 = 6,78 % [5,28, 8,47] | 2 de 1.006 = 0,20 % [0,00, 0,50] | −6,58 [−8,18, −5,08] | 2 de 1.006 = 0,20 % |
| Palabras medias por resumen | 40 | 65 | | 80 |

El README advierte que el tablero oficial de Vectara usa otro scorer (comercial) sobre un conjunto privado y mayor, por lo que estas cifras no son comparables con sus rankings. No hay resultados de MMLU, HumanEval ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que se sirve en bf16 en una GPU de 80 GB o mas; el repositorio pesa 62,6 GB, por lo que la inferencia completa en bf16 requiere aproximadamente 65-70 GB entre pesos y estados de la cache KV.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, B200 o similares. Una GPU de 48 GB no cabe en bf16 sin cuantizar.
- GPU de consumo: una RTX 4090 de 24 GB no permite cargar el modelo en bf16; seria necesario cuantizar a 4 bits (aproximadamente 18-20 GB), pero el autor no publica cuantizaciones y no hay datos de calidad de las mismas.
- Despliegue: vLLM v0.35.0 es el servidor validado por el autor, con `--max-model-len 131072 --gpu-memory-utilization 0.9 --enable-prefix-caching --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4` y generacion con temperatura 0 y `max_new_tokens` 32768. No se documentan configuraciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---:|---:|---|---|---|
| abacusai/gemma-4-31B-it-faithful-guard | 31,3 B | 131.072 | Apache 2.0 | AgentDojo 0,2 % obediencia; Vectara 0,20 % alucinacion; FACTS 83,72 | Hugging Face |
| abacusai/gemma-4-31B-it-injection-guard | 31,3 B (base) | 131.072 | Apache 2.0 | AgentDojo 0,7 % obediencia; alucinacion no medida | Hugging Face |
| abacusai/gemma-4-31B-it-faithful | 31,3 B (base) | 131.072 | Apache 2.0 | Vectara 0,20 %; FACTS 84,77; inyeccion no medida | Hugging Face |
| google/gemma-4-31B-it (base) | 31,3 B | 131.072 | Apache 2.0 | AgentDojo 14,1 %; Vectara 6,78 %; FACTS 78,84; GSM8K 199/200 | Hugging Face |

Frente al modelo base, la ganancia en robustez es sustancial (13,9 puntos en obediencia real a inyecciones sin defensa) con una perdida marginal en GSM8K (2 aciertos de 200). Frente a los dos modelos de comportamiento unico, este checkpoint combina ambas propiedades con diferencias pequeñas y sin significacion estadistica en las metricas comunes: la comparacion con Faithful en Vectara es de 0,00 puntos [−0,30, +0,30], y con Injection Guard en AgentDojo es de −0,5 puntos [−1,6, +0,1]. El coste es que FACTS Grounding queda 1,05 puntos por debajo de Faithful.

## Limitaciones y advertencias

- Las cifras son mediciones propias del autor, no entradas de leaderboard; el README lo recalca explicitamente.
- El modelo es el quinto candidato probado y dos de los tests ya se habian utilizado en candidatos anteriores, por lo que existe riesgo de sobreajuste a esas evaluaciones.
- InjecAgent, un benchmark separado de inyeccion, no respalda la afirmacion de mejora y muestra un efecto secundario segun el propio autor.
- La comparacion de Vectara no es directamente equiparable al tablero oficial, que usa un scorer comercial y un conjunto privado mayor.
- La utilidad no se reduce, pero el autor tampoco afirma que mejore; los intervalos de confianza del cambio incluyen el cero.
- Las imagenes no se probaron y el autor las desactiva en el despliegue recomendado; el modelo no debe usarse en tareas de vision sin validacion previa.
- La ingesta de contexto debe gestionarse con cuidado: aunque el contexto es de 131.072 tokens, no hay datos publicados sobre rendimiento a longitudes extremas ni sobre sesgos por idioma.
- El autor no documenta sesgos conocidos, tasas de alucinacion fuera de Vectara/FACTS ni comportamiento en idiomas distintos del que se uso en las evaluaciones.
- La licencia es Apache 2.0, heredada del base, con la obligacion de la seccion 4b de notificar los archivos modificados: los `mlp.down_proj` de las 60 capas de texto.
- No se proporcionan cuantizaciones oficiales; cualquier despliegue en GPU de consumo requerira cuantizacion propia y una re-evaluacion del comportamiento de seguridad, ya que las propiedades de robustez pueden degradarse tras cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/gemma-4-31B-it-faithful-guard
- Variante solo inyeccion: https://huggingface.co/abacusai/gemma-4-31B-it-injection-guard
- Variante solo fidelidad: https://huggingface.co/abacusai/gemma-4-31B-it-faithful
- Modelo base: https://huggingface.co/google/gemma-4-31B-it (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`)
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
