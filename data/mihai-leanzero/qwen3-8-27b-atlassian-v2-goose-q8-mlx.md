# Mihai-LeanZero/Qwen3.8-27B-Atlassian-v2-goose-Q8-mlx

## Resumen

Qwen3.8-27B-Atlassian-v2-goose-Q8-mlx es un ajuste fino (LoRA) del modelo base Qwen/Qwen3.8-27B, desarrollado por LeanZero (publicado en Hugging Face por el usuario Mihai-LeanZero) y orientado especificamente a tareas de administracion de Atlassian: Jira, Confluence, Jira Service Management, Forge y migraciones. El modelo esta entrenado para operar como agente dentro de goose, el framework de agentes sobre el que se construye la aplicacion de escritorio Elzi del propio autor, y su objetivo es que el agente llame solo a herramientas existentes, rellene todos los argumentos obligatorios, no repita llamadas y respalde sus afirmaciones con salida real de herramientas.

Tecnicamente es un adaptador LoRA de rango 128 y escala 2.0 aplicado sobre los ultimos 32 bloques del transformer Qwen3.8-27B, con 27.356.728.560 parametros totales y una ventana de contexto de hasta 65.536 tokens en entrenamiento. Esta version concreta es una cuantizacion de 8 bits en formato MLX (32,7 GB de repositorio), pensada para ejecucion en hardware Apple Silicon mediante la libreria MLX, no para transformers ni vLLM.

La relevancia de esta release esta en su enfoque de evaluacion: el autor documenta puertas de calidad fallidas y comparaciones estadisticas contra la version anterior (v1), incluyendo intervalos de confianza y pruebas de McNemar. Es un caso poco habitual de model card que explicita donde el modelo empeora, no solo donde mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.8-27B) con adaptador LoRA sobre los ultimos 32 bloques |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 65.536 tokens en entrenamiento; evaluado en contextos de agente de hasta 16.384 tokens |
| Tipos de cuantizacion | 8 bits (esta build); el autor publica tambien 6 bits y 4 bits en MLX, y adaptador PEFT en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Rango y escala LoRA | rango 128, escala 2.0 |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 32,7 GB |
| Descargas | 46 |
| Fecha de creacion | 2026-10-04 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer decoder-only denso de aproximadamente 27.000 millones de parametros, y le superpone un adaptador LoRA de rango 128 y escala 2.0 entrenado unicamente sobre los ultimos 32 bloques, inicializado desde cero (el primer paso de entrenamiento calcula el modelo base exacto). La tasa de aprendizaje fue de 2,0e-05 y las filas de entrenamiento llegaron hasta 65.536 tokens. No se aplico ninguna traccion KL hacia versiones anteriores del modelo, y el adaptador no reutiliza pesos ni textos generados por v1.

El conjunto de entrenamiento consta de 50.095 filas: 30.473 de conocimiento Atlassian y Forge reescrito desde la documentacion oficial; 10.579 de replay general y de razonamiento (respuestas del propio modelo base); 7.609 de aplicaciones Forge, codigo y correcciones; 778 de administracion, organizacion e identidad; 527 de sesiones de agente goose; y 129 de voz (respuestas del propietario). De los objetivos, 36.940 fueron escritos por el modelo base a partir de un pasaje fuente o prompt, y 405 filas de goose conservan los turnos de sus profesores. Se descartaron 474 filas durante la construccion del mix. El entrenamiento se realizo sin RLHF ni DPO explicitos segun la informacion disponible; el ajuste es puramente supervisado sobre datos curados.

La innovacion principal no es arquitectonica sino de higiene de datos: el autor identifico que v1 contenia saludos por alias de foro, citas de hilos y nombres de personas no mencionadas en el contexto, heredados de 131 de 220 hilos de Atlassian Community con saludo, alias, cita o firma. Para eliminarlo, esta ronda entrena un adaptador nuevo desde el modelo base y escanea el mix fila por fila: 0 de 50.095 filas presentan esos patrones y 0 fueron escritas por v1.

## Capacidades

- Generacion de texto y respuestas de administracion de Atlassian con conocimiento especifico de Jira, Confluence, Jira Service Management, Forge y migraciones.
- Tool calling y function calling: llamada a herramientas existentes en la sesion con argumentos obligatorios completos, y rechazo de herramientas que no encajan.
- Operacion como agente multi-paso dentro de goose: sesiones con historial largo, llamadas encadenadas y respeto de instrucciones como "solo dime" o "sin ficheros".
- Generacion de aplicaciones Forge: produce aplicaciones completas y manifiestos validos a partir de briefs (27,33 apps completas de 35 y 29,33 manifiestos validos de 35 en la evaluacion del autor).
- Razonamiento con modo thinking: el mix incluye filas de replay con thinking activado.
- Respuesta directa sin busqueda ni escritura de ficheros cuando la instruccion lo exige, y escalado de decisiones al responsable cuando la tarea lo indica.
- Trazabilidad: el modelo respalda sus afirmaciones con salida de herramientas, sin declarar ficheros escritos que no existen ni recuentos no devueltos por herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Administracion de Jira en produccion: el modelo puede responder consultas sobre esquemas, permisos, flujos de trabajo y configuracion de proyectos, apoyandose en su conocimiento entrenado sobre documentacion oficial de Atlassian y en tool calling para consultar la instancia real antes de afirmar nada.
- Gestion de incidencias en Jira Service Management: integrado como agente goose, puede clasificar, enrutar y actualizar tickets llamando a las herramientas de la sesion, con la garantia de que no inventara recuentos ni estados que ninguna herramienta haya devuelto.
- Automatizacion de Confluence: creacion y edicion de paginas, bloqueo y clasificacion de adjuntos (funcionalidad del producto Sentinel Vault del autor) y consultas sobre espacios, con argumentos de edicion que nombran explicitamente el fichero afectado.
- Generacion de aplicaciones Forge: a partir de un brief, el modelo produce el codigo de la aplicacion y su manifiesto, lo que permite prototipar extensiones de Atlassian Cloud en minutos; es el caso donde el autor reporta un rendimiento ligeramente inferior a v1 (27,33 frente a 30 apps completas de 35).
- Asistente de migraciones Atlassian: respuesta a preguntas sobre migracion entre instancias (Cloud, Data Center), con capacidad de consultar la configuracion actual mediante herramientas antes de recomendar pasos.
- Agente de escritorio Elzi: el modelo es el motor entrenado especificamente para esta aplicacion basada en goose, gestionando sesiones multi-turno de hasta 16.384 tokens con instrucciones estrictas de no repetir llamadas y de pedir confirmacion cuando la decision corresponde a otra persona.
- Validacion de flujos de trabajo en Jira: soporte a las funciones de CogniRunner (validadores, condiciones y post-funciones) respondiendo consultas tecnicas sobre su configuracion.

## Benchmarks y rendimiento

| Benchmark | v2 (8 bits) | v1 (8 bits) | Diferencia | Significancia |
|---|---|---|---|---|
| Atlassian, opcion multiple | 74,4% | 71,9% | +2,5 pts (IC 95% -3,94 a +8,96) | McNemar p 0,54, no significativa |
| Forge, preguntas libres | 63,3% | 86,7% | -23,3 pts (IC 95% -38,47 a -8,20) | McNemar p 0,016, significativa |
| BFCL, llamada y argumentos correctos | 91,8 | 85,7 | favorable a v2 | significativa (limite 95% favorable) |
| BFCL, rechazo de herramientas no adecuadas | 85,8 | 76,7 | favorable a v2 | significativa (limite 95% favorable) |
| Forge apps completas (35 briefs, 3 muestras) | 27,33/35 | 30/35 | -2,67 | no reportada |
| Manifiestos Forge validos (35 briefs, 3 muestras) | 29,33/35 | 31,33/35 | -2,0 | no reportada |

Puntos de fallo en sesiones goose retenidas (slip points):

| Metrica | v2 | v1 | Puntos de evaluacion |
|---|---|---|---|
| Busca o escribe ficheros tras "solo dime" / "sin ficheros" | 45,2% | 57,7% | 13 |
| Llama a una herramienta no ofrecida en la sesion | 12,5% | 22,5% | 50 |

Fidelidad de la cuantizacion de 8 bits frente a bf16 con el adaptador:

| Contexto | KL | Top-1 |
|---|---|---|
| Texto general | 0,001 | 99,5% |
| Contextos de agente goose hasta 16.384 tokens | 0,400 | 89,9% |

La puerta de calidad del autor exige KL <= 0,067 y top-1 >= 90%; esta build de 8 bits no la supera en contextos de agente largos, por lo que el adaptador PEFT sobre bf16 es la referencia recomendada para sesiones largas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 32,7 GB en 8 bits; en MLX sobre Apple Silicon, la memoria unificada necesaria ronda esos 32,7 GB mas overhead de ejecucion, por lo que se recomienda un equipo con 48 GB o 64 GB de memoria unificada.
- GPU recomendadas: esta build es exclusivamente MLX, por lo que requiere Apple Silicon (series M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). Para GPU NVIDIA (A100, H100, RTX 4090) debe usarse el adaptador PEFT sobre el modelo base bf16, no esta build.
- Cabe en consumer GPU: no en el sentido habitual de GPU dedicada; si cabe en equipos Apple consumer de gama alta con memoria unificada suficiente (Mac Studio, MacBook Pro con 48 GB o mas).
- Opciones de despliegue: libreria MLX (mlx_lm) para esta build; para el adaptador PEFT, transformers y vLLM sobre el base bf16. No hay soporte indicado para llama.cpp, Ollama ni TGI en esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Atlassian-v2-goose-Q8-mlx (este) | 27,36 B | 65.536 tokens en entrenamiento | Agente Atlassian, 8 bits MLX | Apache 2.0 | Hugging Face, 46 descargas |
| Qwen3.8-27B-Atlassian (v1) | 27 B (base) | no disponible | Agente Atlassian, generacion anterior | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Atlassian-v2-agent-lora-peft | 27 B (base) + LoRA | 65.536 tokens | Misma receta, adaptador bf16 de referencia | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Atlassian-v2-agent-Q6-mlx | 27,36 B | 65.536 tokens | Misma receta, 6 bits MLX | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Atlassian-v2-agent-Q4-mlx | 27,36 B | 65.536 tokens | Misma receta, 4 bits MLX | Apache 2.0 | Hugging Face |

En rendimiento, v2 supera a v1 en tool calling (BFCL 91,8 frente a 85,7 en llamada correcta; 85,8 frente a 76,7 en rechazo) y en reduccion de fallos de agente (45,2% frente a 57,7% en busquedas tras "solo dime"; 12,5% frente a 22,5% en herramientas no ofrecidas), pero queda por detras en generacion de apps Forge (27,33 frente a 30 apps completas de 35) y en preguntas libres de Forge (63,3% frente a 86,7%). No se dispone de comparacion con modelos de proposito general de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 8 bits no es equivalente a precision completa en contextos de agente largos: KL 0,400 y top-1 89,9% frente a bf16 en contextos goose de hasta 16.384 tokens, por encima del umbral de calidad del autor (KL <= 0,067, top-1 >= 90%). Para sesiones largas debe usarse el adaptador PEFT sobre bf16.
- Peor rendimiento que v1 en generacion de aplicaciones Forge: 27,33 frente a 30 apps completas de 35 y 29,33 frente a 31,33 manifiestos validos de 35.
- Peor rendimiento que v1 en preguntas libres de Forge: 63,3% frente a 86,7%, diferencia estadisticamente significativa (McNemar p 0,016).
- En sesiones goose retenidas, ninguna de las 4 diferencias principales frente a v1 es estadisticamente significativa, y el modelo no pregunta al responsable que la tarea nombra: la mejora en este terreno no esta demostrada.
- Riesgo de alucinacion: aunque el modelo esta entrenado para respaldar afirmaciones con salida de herramientas, persiste la posibilidad de declarar acciones no ejecutadas o recuentos no devueltos, especialmente fuera del dominio Atlassian.
- Especificidad de dominio: el ajuste esta orientado a Atlassian y a goose; su rendimiento en tareas generales depende del modelo base y no ha sido evaluado de forma independiente en la informacion disponible.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles, idioma de la documentacion y los datos de entrenamiento.
- Dependencia de hardware: esta build solo funciona en Apple Silicon mediante MLX; no es desplegable en GPU NVIDIA sin cambiar al adaptador PEFT.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones y sesgos del base Qwen3.8-27B, no documentados en esta ficha.
- Modelo con muy baja adopcion (46 descargas, 0 likes) y sin validacion de terceros: debe evaluarse en el dominio propio antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihai-LeanZero/Qwen3.8-27B-Atlassian-v2-goose-Q8-mlx
- Adaptador PEFT LoRA (bf16, transformers/vLLM): https://huggingface.co/Mihai-LeanZero/Qwen3.8-27B-Atlassian-v2-agent-lora-peft
- Build MLX de 6 bits: https://huggingface.co/Mihai-LeanZero/Qwen3.8-27B-Atlassian-v2-agent-Q6-mlx
- Build MLX de 4 bits: https://huggingface.co/Mihai-LeanZero/Qwen3.8-27B-Atlassian-v2-agent-Q4-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Informe completo del autor: https://leanzero.net/portfolio/atlassian-models
- LeanZero: https://leanzero.net
- CogniRunner (validadores para Jira): https://leanzero.net/portfolio/cognirunner
- Sentinel Vault (bloqueo y clasificacion de adjuntos en Confluence): https://leanzero.net/portfolio/sentinel-vault
- LeanZero Management (planificacion Gantt para Jira Cloud): https://leanzero.net/portfolio/leanzero-management
- Servicios de migraciones Atlassian: https://leanzero.net/services/atlassian-migrations
- Elzi (aplicacion de escritorio basada en goose): https://leanzero.net/portfolio/elzi
