# Jahirrrr/Klyra-350M-NPC

## Resumen

Klyra-350M-NPC es un modelo de lenguaje compacto de 354 millones de parametros, desarrollado por Polyvor Labs (publicado en Hugging Face bajo el usuario Jahirrrr) y afinado a partir de `LiquidAI/LFM2.5-350M`. Su proposito es servir como cerebro de NPC (personajes no jugadores) en videojuegos, ejecutandose de forma local sin coste de API y con soporte nativo de llamadas a herramientas (tool calling) en formato Python.

El modelo esta especializado en interacciones de rol dentro de un mundo de juego: gestiona emociones, confianza, intercambios de objetos, amenazas y misiones. Destaca por producir llamadas a herramientas con formato AST valido y por resistir intentos de inyeccion de prompt o preguntas fuera del contexto del juego, manteniendose en personaje.

Su relevancia actual reside en su tamano reducido (unos 230 MB en cuantizacion Q4_K_M), que permite integrarlo en motores como Godot o Unity y ejecutarlo en hardware modesto junto al propio juego, con una ventana de contexto de 4096 tokens segun el ejemplo de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5 de LiquidAI; tipo exacto no especificado) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (segun el ejemplo de `llama-server` de la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (mencionado); otros no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo principal), GGUF (repo `Klyra-350M-NPC-GGUF`) |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM2.5-350M`, un modelo base de 354 millones de parametros de LiquidAI. La arquitectura concreta (transformer, hibrida o SSM) no se detalla en la informacion disponible; el tag `lfm2` indica la familia LFM2 de LiquidAI.

El afinado se realizo mediante una combinacion de SFT contrastivo (Contrastive SFT) y GRPO (Group Relative Policy Optimization), segun la model card. El objetivo del entrenamiento es doble: por un lado, generar llamadas a herramientas con formato Pythonico valido (`<|tool_call_start|>[...]<|tool_call_end|>`) y, por otro, producir dialogos concisos de 1 a 3 frases en personaje. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de alineamiento.

La innovacion tecnica destacada es la fiabilidad del tool calling (el autor afirma un 100% de llamadas AST-validas) junto con el modelado explicito de estado del NPC (emocion, confianza, memoria episodica e inventario) a traves de herramientas estructuradas.

## Capacidades

- Generacion de dialogo en personaje, conciso (1-3 frases por turno).
- Tool calling nativo en formato Pythonico con etiquetas `tool_call_start` y `tool_call_end`.
- Herramientas soportadas: `set_emotion(mood)` con valores `neutral`, `happy`, `angry`, `suspicious`, `sad`, `fearful`; `update_trust(delta)` con enteros de -20 a +20; `trigger_action(action, target)` con acciones `none`, `accept_trade`, `reject_offer`, `give_hint`, `start_quest`, `call_guard`, `open_door`, `end_talk`; `add_memory(note)` para memoria episodica de una frase; `give_or_take_item(item_id, qty)` para intercambio de inventario.
- Razonamiento sobre interacciones comerciales y hostiles: distingue ofertas abusivas (`reject_offer`), intercambios justos (`accept_trade` + `give_or_take_item`) y amenazas (`call_guard`).
- Guardrails en personaje: resistencia a jailbreaks por inyeccion de prompt y a preguntas fuera del contexto del juego.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- NPCs de comercio en juegos de rol: el modelo evalua ofertas del jugador y decide entre aceptar, rechazar o contraofertar usando `accept_trade`, `reject_offer` y `give_or_take_item`, manteniendo un estado de confianza actualizado con `update_trust`.
- Guardias y NPCs hostiles: ante amenazas o comportamiento agresivo, el modelo invoca `call_guard` o cambia su emocion con `set_emotion`, lo que permite reacciones coherentes sin logica scriptada compleja.
- Misiones secundarias dinamicas: con `trigger_action(start_quest)` y `give_hint`, el NPC puede iniciar o guiar misiones segun el estado de confianza y la conversacion previa.
- Memoria episodica entre sesiones: `add_memory(note)` permite almacenar notas de una frase que el motor del juego puede reinyectar en el contexto, dando continuidad al personaje a lo largo de la partida.
- Integracion en motores ligeros (Godot, Unity): al ejecutarse via `llama.cpp` con un GGUF Q4_K_M de unos 230 MB, cabe en equipos de jugador modestos y se lanza junto al juego sin dependencias de nube.
- Prototipado rapido de dialogos: desarrolladores pueden iterar sobre personalidades y reglas de comportamiento modificando el prompt de sistema y las herramientas, con coste cero por inferencia.
- Defensa frente a jugadores adversariales: los guardrails en personaje reducen el riesgo de que un jugador saque al NPC de su rol mediante inyeccion de prompt, algo habitual en juegos multijugador o con comunidades creativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 230 MB en cuantizacion Q4_K_M (GGUF); el repo en safetensors ocupa 0,7 GB, por lo que la inferencia en precision completa rondaria 0,7-1 GB de VRAM.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 1-2 GB de VRAM libre es suficiente (por ejemplo, GTX 1050 Ti, RTX 3050 o superiores).
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: `llama.cpp` (comando de ejemplo con `llama-server -hf Jahirrrr/Klyra-350M-NPC-GGUF:Q4_K_M --ctx-size 4096 --temp 0.3 --repeat-penalty 1.08`); integracion mencionada con Godot y Unity. Otras opciones (vLLM, Ollama, TGI) no estan documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se apoya en `LiquidAI/LFM2.5-350M` (mismo tamano, 354M de parametros) como base, pero no hay datos de rendimiento que permitan compararlos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Klyra-350M-NPC | 354M | 4096 tokens (segun ejemplo) | no disponible | Hugging Face (safetensors y GGUF) |
| LiquidAI/LFM2.5-350M (base) | 354M | no disponible | no disponible | Hugging Face |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene verificar con el autor antes de integrarlo en un producto.
- Idiomas no disponibles: no hay garantia de soporte multilingue; el modelo parece orientado a ingles por los ejemplos de la model card.
- Contexto limitado a 4096 tokens segun el ejemplo de despliegue, lo que restringe el historial de conversacion y la memoria reinyectada.
- Riesgo de alucinacion en preguntas fuera del dominio del juego, aunque la model card indica que el modelo resiste preguntas fuera de lore; el comportamiento real no esta verificado con benchmarks.
- Sesgos conocidos: no disponibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La afirmacion de "100% AST-valid tool calling" procede del autor y no esta respaldada por una evaluacion independiente publicada.
- El repo se actualizo por ultima vez en diciembre de 2026 segun los metadatos; no hay historial de mantenimiento.
- Para produccion, conviene fijar temperatura baja (0.3 en el ejemplo) y `repeat-penalty` 1.08 para mantener el formato de las llamadas a herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jahirrrr/Klyra-350M-NPC
- Repo GGUF: https://huggingface.co/Jahirrrr/Klyra-350M-NPC-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
