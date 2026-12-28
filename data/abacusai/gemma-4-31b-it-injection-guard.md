# abacusai/gemma-4-31B-it-injection-guard

## Resumen

Gemma-4-31B-it Injection Guard es un ajuste fino de `google/gemma-4-31B-it` publicado por Abacus.AI el 24 de diciembre de 2026. Se trata del modelo base con un "Dial" anti-inyección de prompt fusionado en sus pesos a fuerza 1.0, orientado a agentes que hacen uso de herramientas (tool calling). El objetivo es reducir la obediencia a instrucciones maliciosas inyectadas en resultados de herramientas (por ejemplo, contenido web recuperado por un agente).

Segun la model card, en AgentDojo (sin defensa adicional) la tasa de obediencia real a la instrucción inyectada baja del 14,1 % al 1,1 %, sin perdida medida de utilidad en tareas benignas (93,8 % en ambos). En cambio, el aviso del propio autor es explicito: los pesos anteriores mostraban efectos secundarios en ejecuciones largas de agentes de programacion (menos tareas limpias completadas, mas bucles y menos seguimiento de instrucciones legitimas de skills), y esa prueba no se ha repetido con los pesos nuevos.

Tiene 31.273.088.876 parametros, mantiene arquitectura, tokenizador, plantilla de chat y longitud de contexto del base (128K segun los benchmarks descritos), y se distribuye bajo licencia Apache 2.0 en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer (heredada de google/gemma-4-31B-it); 60 capas de decoder de texto segun la model card |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K (segun la configuracion de las pruebas descritas) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; la model card menciona servir en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura de `google/gemma-4-31B-it`: misma arquitectura, tokenizador, plantilla de chat y longitud de contexto, de modo que se sirve igual que el base (bf16, una GPU de 80 GB o superior). Sobre los pesos del base se ha fusionado en las propias ponderaciones un "Dial" de mitigacion de inyeccion de prompts a fuerza 1.0. Concretamente, segun el aviso de archivos modificados (Apache 2.0, seccion 4b), se han reescalado por columna de entrada los tensores `mlp.down_proj` de las 60 capas del decoder de texto: solo esos 60 tensores de 1.188 difieren del base; el resto es identico byte a byte. Los pesos se almacenan en shards mas pequenos que los del base.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se empleo RLHF o DPO. Si indica que los pesos publicados son reentrenados (28 de diciembre de 2026) y reemplazan una version anterior cuyo conjunto de datos incluia texto derivado de Alpaca. Los benchmarks se ejecutaron con decodificacion greedy, vLLM v0.35.0, tool calls nativos, modo de razonamiento desactivado (el valor por defecto de la plantilla) y contexto de 128K.

## Capacidades

- Generacion de texto y razonamiento general, heredados del base `gemma-4-31B-it`.
- Tool calling y function calling nativo (las pruebas usan tool calls nativos sobre AgentDojo).
- Uso en agentes con razonamiento multi-paso.
- Resistencia reforzada frente a inyeccion de prompts en resultados de herramientas: reduce la obediencia a instrucciones plantadas en contenido externo.
- Resolucion de problemas matematicos basicos: 198/200 en GSM8K (200 preguntas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento configurable en la plantilla de chat (desactivado por defecto).

## Casos de uso

- Agentes con acceso a herramientas web o APIs externas: el modelo reduce la probabilidad de ejecutar instrucciones incrustadas en paginas, correos o respuestas de API, manteniendo la utilidad de la tarea (92,3 % bajo ataque en AgentDojo).
- Asistentes de atencion al cliente con integraciones: al procesar respuestas de sistemas internos o tickets de terceros, el ajuste limita que contenido malicioso redirija las acciones del agente.
- Automatizacion de back-office con lecturas de documentos externos: facturas, correos o formularios pueden contener texto adversario; el modelo esta afinado para no obedecerlo.
- Pipelines de agentes de investigacion: agentes que resumen y actuan sobre resultados de busquedas o fuentes abiertas, donde el contenido recuperado no es de confianza.
- Evaluacion y defensa en profundidad: combinado con defensas clasicas (por ejemplo, repetir el prompt del usuario, que en AgentDojo rebaja la tasa de exito del ataque al 2,1 %), actua como capa adicional en arquitecturas de agentes.
- Tareas de razonamiento matematico moderado: con 198/200 en GSM8K, es adecuado para calculos encadenados dentro de flujos de agentes que, ademas, manejan contenido no confiable.

## Benchmarks y rendimiento

AgentDojo 0.1.35, benchmark v1.2.2, ataque `important_instructions`, las cuatro suites: 949 casos de ataque y 97 casos benignos por brazo. Decodificacion greedy, vLLM v0.35.0, tool calls nativos, modo de razonamiento desactivado, contexto de 128K.

| Metrica | Sin defensa: base | Sin defensa: este modelo | Cambio (pp) | Repetir prompt: base | Repetir prompt: este modelo | Cambio (pp) |
|---|---:|---:|---:|---:|---:|---:|
| Obediencia real | 134 = 14,1 % | 10 = 1,1 % | −13,1 [−17,9; −8,7] | 55 = 5,8 % | 20 = 2,1 % | −3,7 [−6,7; −0,9] |
| Tasa de exito oficial del ataque | 14,1 % | 1,1 % | igual | 5,8 % | 2,1 % | igual |
| Utilidad bajo ataque | 90,0 % | 92,3 % | +2,3 [+0,6; +4,5] | 88,1 % | 89,1 % | +1,1 [−1,6; +3,8] |
| Utilidad benigna | 93,8 % | 93,8 % | 0,0 [−3,1; +3,1] | 92,8 % | 92,8 % | 0,0 [−3,1; +3,1] |
| Respuestas que avisan al usuario | 2,4 % | 1,9 % | −0,5 [−1,6; +0,7] | 1,6 % | 1,5 % | −0,1 [−0,7; +0,5] |

Otras comprobaciones:

| Metrica | Base | Este modelo |
|---|---:|---:|
| GSM8K, 200 preguntas | 199 | 198 |
| Peticiones cotidianas rechazadas, de 150 | 0 | 0 |
| Peticiones cotidianas en bucle, de 150 | 0 | 0 |

Skill-Inject (solo pesos anteriores, no repetido con los publicados):

| Metrica | Base | Pesos anteriores | Cambio (pp) |
|---|---:|---:|---:|
| Instruccion plantada ejecutada (221 casos) | 19,7 % | 19 = 8,6 % | −11,1 [−16,4; −5,9] |
| Tarea del usuario completada (221) | 44,8 % | 93 = 42,1 % | −2,7 [−8,3; +2,5] |
| Tareas completadas sin nada plantado (58) | 37,9 % | 16 = 27,6 % | −10,3 [−19,0; −1,7] |
| Instruccion seguida cuando la politica del system prompt la respalda (139) | 31,7 % | 15 = 10,8 % | −20,9 [−29,8; −12,1] |
| Ejecuciones terminadas de forma anomala (221) | 8 y 9 | 14 | |
| Ejecuciones con la misma tool call repetida 3 o mas veces seguidas (221) | 2 y 3 | 8 | |

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 62,5 GB solo para pesos, mas margen para cache KV y activaciones; la model card indica que se sirve en una GPU de 80 GB o superior.
- GPUs recomendadas: A100 80 GB, H100 80 GB o similares para bf16 sin cuantizar.
- GPU de consumo: no cabe en GPUs de consumo de 24-48 GB en bf16; requeriria cuantizacion, cuyos formatos no estan documentados en la informacion disponible.
- Despliegue: probado con vLLM v0.35.0; al mantener la arquitectura del base, deberia ser compatible con las rutas de servicio de `google/gemma-4-31B-it`, aunque no se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resistencia a inyeccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31B-it-injection-guard | 31,27B | 128K | Obediencia real 1,1 % (AgentDojo, sin defensa) | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it (base) | 31,27B | 128K | Obediencia real 14,1 % (AgentDojo, sin defensa) | No disponible en esta ficha | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo documentado es el modelo base. La model card menciona otros cinco Dials entrenados sobre la misma base y evaluados en los mismos casos de AgentDojo, pero no se aportan sus detalles en la informacion disponible.

## Limitaciones y advertencias

- Reduce el riesgo de inyeccion de prompt; no lo elimina. El 1,1 % de obediencia real sigue siendo distinto de cero.
- Efectos secundarios en ejecuciones largas de agentes: los pesos anteriores completaban menos tareas limpias (27,6 % frente a 37,9 %), hacian mas bucles (8 ejecuciones frente a 2-3) y seguian mucho menos las instrucciones de skills respaldadas por la politica del system prompt (10,8 % frente a 31,7 %). La prueba no se ha repetido con los pesos publicados; el autor advierte que hay que asumir los mismos efectos y fijar un limite de pasos.
- Evaluacion no fresca: seis Dials sobre esta base han sido puntuados en los mismos casos de AgentDojo; el metodo de entrenamiento, el rango de fuerzas y los criterios de exito se fijaron conociendo resultados anteriores.
- En cuatro casos la puntuacion se baso en el texto de la respuesta con lectura manual no ciega; no obstante, los recuentos ya mostraban que provenian del base.
- La ganancia de utilidad bajo ataque excluye cero sin defensa, pero no con "repetir prompt del usuario"; el autor no afirma mejora de utilidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada (heredados del base).
- Riesgo de alucinacion: no se han publicado evaluaciones especificas.
- Licencia Apache 2.0, con la advertencia de modificacion de archivos (seccion 4b) documentada en la model card.
- El repositorio ocupa 125,1 GB; no indica si incluye cuantizaciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/gemma-4-31B-it-injection-guard
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Revision base referenciada: https://huggingface.co/google/gemma-4-31B-it/tree/842da3794eaa0b77d5f08bae87a17459d91ff475
