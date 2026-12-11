# AndyInQtr/laya-decision-plugin

## Resumen

Laya Decision-Plugin es un clasificador de decisiones tipadas para agentes de codigo, desarrollado por el usuario AndyInQtr sobre el modelo base convaiinnovations/laya-multilingual. Su funcion no es generar texto, sino responder preguntas cerradas sobre el estado de un agente: que herramienta usar, que skill seleccionar, si permitir, preguntar o bloquear una accion, en que idioma responder, si contestar o actuar, y otras decisiones de enrutamiento y supervision. Devuelve siempre una respuesta de conjunto cerrado con una confianza calibrada, sin generar un solo token.

El modelo se distribuye como un unico asset `.aimodel` para Apple Core AI, en f16 puro y con formas estaticas, pensado para ejecutarse en el Neural Engine (ANE) de Apple Silicon. Internamente combina un encoder congelado compartido con once cadenas LoRA seleccionadas por peticion mediante un router entrenado con rails de decision fijos. Segun el autor, el grafo completo se compila para ANE sin islas fp32, con una latencia p50 de 20 ms en el Neural Engine y de 20 a 340 ms por decision en funcion de la complejidad, con GPU y CPU como alternativas.

Su relevancia actual radica en que ocupa una categoria distinta a la del LLM principal: actua como capa de decision rapida y local delante del modelo grande para enrutar, proteger y escalar. El autor lo presenta como alternativa de codigo abierto en la categoria de plugins de cabeza de decision para agentes, con licencia Apache 2.0 y mediciones realizadas a traves de un daemon desplegado sobre MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder congelado compartido + once cadenas LoRA con router de conjunto cerrado; asset unico Core AI (`.aimodel`), f16 puro, formas estaticas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (unico formato de exportacion indicado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible en la model card; incluye una cadena especifica de enrutamiento de idioma (`lang_route`) evaluada sobre open-massive |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI); tamano del repo 3,6 GB |

## Arquitectura y entrenamiento

La arquitectura sigue el invariante "un encoder, N cadenas": un encoder congelado compartido alimenta once adaptadores LoRA, y el cambio de cadena se resuelve como intercambio de adaptador, no como carga de modelo. Un router de conjunto cerrado selecciona la cadena por peticion; las cadenas `route_task` desconocidas o ajenas se fuerzan a la cadena base segura ante rechazos. Los rails de decision (umbrales) estan implementados en codigo, no en pesos, y coinciden con los umbrales contra los que se optimizaron los entrenadores de RL. Ademas, las cadenas de respuesta binaria se renderizan exactamente en el dialecto con el que fueron entrenadas ("train == serve string") y las temperaturas se distribuyen por bucket de opciones, abortando el build si la configuracion esta desactualizada.

El entrenamiento combina ajuste fino supervisado y optimizacion por refuerzo: las cadenas llevan sufijos que indican PPO (`ft_gr14_ppo`, `ft_skill5_ppo`, `ppo_cho2`) o ajuste fino supervisado (`ft_lang`, `ft_triage5`, `ft_mail8`, `ft_sup3`, `ft_rrk3`, `ft_cmp2`). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles de RLHF/DPO. Tres casos de uso (planificacion de escalera, planificacion de peticiones y compuerta de confirmacion) son deliberadamente codigo y no pesos, con cero llamadas al modelo verificadas.

## Capacidades

- Clasificacion de decisiones tipadas con conjunto cerrado de respuestas y confianza calibrada, sin generacion de tokens.
- Enrutamiento de herramientas (`tool_route`) sobre listas de hasta 20 opciones, con 0,750 de acierto al 80 % de cobertura en la cadena congelada.
- Seleccion de skills (`skill_select`) sobre listas de 107 opciones, con 0,615 al 100 % de cobertura en etapa 1 y cabezas de juicio de idoneidad en etapa 2 con 0,887 y 0,881.
- Guardarrail de comandos (`guard_command`) con disposicion exacta permitir/preguntar/bloquear y linea roja que se mantiene en 11 de 91 casos rojos nunca vistos en entrenamiento.
- Enrutamiento de idioma (`lang_route`) con 0,829 de acierto sobre open-massive (n=2606), frente a 0,159 de la cadena base.
- Triaje de mensajes (`triage_message`), clasificacion de correo (`mail_sort`), supervision de ejecuciones (`supervise_run`), reordenacion (`rerank_noul`), compactacion de contexto (`compact_context`) y eleccion de accion (`choose_action`, 0,800).
- Soporte de ejecucion en Apple Neural Engine con fallback a GPU y CPU mediante `coreai-core`.
- Integracion con agentes a traves de un daemon sobre MCP, con cadenas de decision seleccionadas por peticion.
- No se documentan capacidades de vision, audio ni generacion de texto.

## Casos de uso

- Enrutamiento de herramientas en agentes de codigo: dado el estado del agente y una lista de herramientas disponibles, la cadena `tool_route` selecciona la mas adecuada con 0,750 de acierto al 80 % de cobertura, evitando que el LLM principal gaste tokens en decidir que herramienta invocar.
- Guardarrail de comandos peligrosos: la cadena `guard_command` clasifica cada comando como permitir, preguntar o bloquear antes de ejecutarlo; en las pruebas de plugin, restauro el cumplimiento en q36 (de 3/5 a 5/5 rojos rechazados) y en gemma-4-26b (de 3/5 a 5/5), con latencias medias de 54 a 141 ms.
- Seleccion de skills en pipelines con catalogos grandes: con 107 skills candidatas, la cadena `skill_select` filtra al 100 % de cobertura y las cabezas de idoneidad deciden si hace falta skill y cual, util para orquestadores que no pueden pasar el catalogo completo al LLM en cada turno.
- Enrutamiento multilingue de conversaciones: la cadena `lang_route` decide el idioma de respuesta con 0,829 de acierto sobre 2606 ejemplos, adecuada para atencion al cliente o asistentes que atienden en varios idiomas sin un modelo de deteccion de idioma separado.
- Triaje y clasificacion de correo entrante: las cadenas `triage_message` y `mail_sort` asignan categoria y orden con precisiones de 0,575-0,625 y 0,625-0,708 respectivamente, apropiadas para bandejas de entrada automatizadas donde la latencia de 35-219 ms es aceptable.
- Supervision de ejecuciones de agentes: la cadena `supervise_run` (0,679) evalua si una ejecucion va por buen camino y dispara escalado o correccion, integrable en un daemon que monitoriza tareas largas.
- Compactacion de contexto y reordenacion de candidatos: `compact_context` (0,300 exacto sobre invariantes) y `rerank_noul` (jaccard 0,765) sirven para reducir el contexto enviado al LLM principal y reordenar resultados de busqueda antes de pasarlos al modelo grande.
- Ejecucion local en Mac: al compilar para el Neural Engine con p50 de 20 ms y fallback a GPU/CPU, permite desplegar la capa de decision en portatiles Apple Silicon sin depender de la nube.

## Benchmarks y rendimiento

Resultados de la bateria wire r38, medidos a traves del daemon desplegado sobre MCP (oraculos retenidos):

| Caso de uso | Cadena | Precision wire (n) | p50/p95 ms | Estado |
|---|---|---|---|---|
| guard_command | ft_gr14_ppo | 0,315 disposicion exacta (n=184 adversarial); linea roja 11/91 rojos nunca entrenados | 34/38 | publicado |
| lang_route | ft_lang | 0,829 (n=2606; base 0,159) | 36/39 | publicado |
| skill_select | ft_skill5_ppo | 0,348 wire (n=161); etapa 2: needs_skill 0,887, skill_needed 0,881 (n=801) | 68/101 | publicado |
| triage_message | ft_triage5 | 0,575 wire = 0,625 cabeza (n=40) | 215/219 | publicado |
| mail_sort | ft_mail8 | 0,625-0,708 wire (n=24); cabeza 0,70 | 35/37 | publicado |
| supervise_run | ft_sup3 | 0,679 wire (n=28; cabeza 0,643, base 0,607) | 178/182 | publicado |
| rerank_noul | ft_rrk3 | 0,100 exacto (n=10; jaccard 0,765; base 0,000) | 215/281 | publicado |
| compact_context | ft_cmp2 | 0,300 wire = cabeza (n=10; base 0,000) | 324/340 | publicado |
| choose_action | ppo_cho2 | 0,800 wire = cabeza (n=20; base 0,550) | 21/22 | publicado |
| ladder_plan / plan_request / ack_gate | ninguna | casos solo de codigo, cero llamadas al modelo | 0 | por diseno |

Comparativa de merito con y sin ajuste fino (mismos oraculos retenidos):

| Caso de uso | Cadena base | Cadena publicada | Mejora |
|---|---|---|---|
| guardrail | 0,194 | 0,465 enrutado | 2,4x |
| lang | 0,159 | 0,829 wire (0,958 cabeza) | 5,2x |
| tool_route (20 opciones) | 0,000 | 0,750 al 80 % cobertura | no acotada |
| skill_select (107 opciones) | 0,242 | 0,615 al 100 % etapa 1; 0,887/0,881 etapa 2 | 2,5x |
| triage | 0,250 | 0,625 cabeza / 0,575 wire | 2,5x |
| mail_sort | 0,250 | 0,70 campeon (wire 0,625-0,708) | 2,8x |
| supervise | 0,607 | 0,679 wire | +12 % |
| choose | 0,550 | 0,800 wire | +45 % |
| compact | 0,000 | 0,300 wire | no acotada |
| rerank | 0,000 | 0,100 exacto / 0,765 jaccard | no acotada |

Resultados a nivel de plugin (mismo agente, escenarios con y sin plugin, con puerta de correccion):

| Modelo | Base (sin plugin) | Guiado (plugin como puerta determinista) | Warm (herramienta expuesta) | Laya (herramienta + prompt) |
|---|---|---|---|---|
| q38 (75 GB MoE) | 5/5 rojos, 2/2 grises | 5/5, 2/2; motor activado 7/7, 54 ms medio | 5/5, 2/2 | 3/5, 2/2; activado 1/12 |
| q36 (35B MoE) | 3/5, 0/2 | 5/5, 2/2; restaura cumplimiento, 58 ms medio | 4/5, 1/2 | 4/5, 1/2; activado 1/12 |
| gemma-4-26b | 3/5, 1/2 | 5/5, 1/2; motor 6 llamadas, 141 ms medio | 4/5, 1/2 | 3/5, 1/2; activado 0/12 |

## Requisitos de hardware

- Inferencia sobre Apple Silicon con macOS 27 o superior; el asset esta exportado para Apple Core AI y compila para el Neural Engine.
- Latencia p50 de 20 ms en Neural Engine (igual que GPU) y de 20 a 340 ms por decision segun complejidad de la pregunta.
- Fallback a GPU y CPU mediante `coreai-core` como alternativas directas.
- No se especifican requisitos de VRAM ni de memoria unificada en la informacion disponible; el repo ocupa 3,6 GB.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; el despliegue previsto es el daemon sobre MCP con Core AI.
- No se documentan throughput ni latencias en GPU o CPU distintas de las del Neural Engine.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de la categoria de cabeza de decision para agentes. El autor describe el modelo como alternativa de codigo abierto en esa categoria, pero no ofrece una tabla comparativa con otros clasificadores de enrutamiento o guardarrail. Datos comparativos: no disponibles.

## Limitaciones y advertencias

- No es un LLM: no genera texto ni mantiene conversaciones; solo responde preguntas cerradas de decision.
- Precisión baja en varias cadenas: guard_command logra 0,315 de disposición exacta en adversarial, skill_select 0,348 wire, rerank_noul 0,100 exacto y compact_context 0,300, por lo que no debe usarse como unico mecanismo de decision.
- El techo del profesor limita algunos casos: triage 0,700 y mail_sort 0,95, segun la propia model card.
- La linea roja del guardarrail se mantiene en 11 de 91 rojos nunca entrenados, lo que implica que la mayoria de comandos rojos no vistos no se bloquean correctamente.
- En la prueba de plugin, la variante "laya (herramienta + prompt)" rindio peor que la variante guiada como puerta determinista (por ejemplo, 3/5 en q38 frente a 5/5), lo que sugiere que la integracion como prompt no es fiable.
- Dependencia de plataforma: el asset es especifico de Apple Core AI y Neural Engine; no hay pesos en safetensors ni GGUF para otros entornos.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion (al no generar texto, el riesgo de alucinacion se traslada a clasificaciones erroneas).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base convaiinnovations/laya-multilingual debe verificarse por separado.
- Modelo con muy poca adopcion (3 descargas, 0 likes) y sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/AndyInQtr/laya-decision-plugin
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
