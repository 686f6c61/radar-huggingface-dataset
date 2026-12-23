# Jahirrrr/Klyra-350M-NPC

## Resumen

Klyra-350M-NPC es un modelo de lenguaje pequeno (SLM) de 350 millones de parametros desarrollado por Polyvor Labs y publicado en Hugging Face bajo el identificador `Jahirrrr/Klyra-350M-NPC`. Se trata de un fine-tuning del modelo base `LiquidAI/LFM2.5-350M` orientado especificamente a la generacion de dialogo para NPC de videojuegos y a la invocacion de funciones del motor del juego (tool calling). Su propuesta es novedosa: en cada turno el modelo emite primero una lista de llamadas a herramientas del motor en sintaxis Pythonica y, a continuacion, un breve dialogo en personaje de una a tres frases.

El modelo se entrena mediante LoRA SFT seguido de GRPO con pares conductuales contrastivos, una combinacion poco habitual en modelos de este tamano. La relevancia practica radica en su huella: los pesos cuantizados en GGUF ocupan entre 229 MB (Q4_K_M) y 379 MB (Q8_0), lo que permite ejecutarlo en CPU o en hardware de borde junto al propio motor del juego sin depender de la nube. El repositorio tiene 142 descargas y 2 likes en el momento de la consulta, lo que indica un proyecto emergente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LiquidAI/LFM2.5-350M (familia LFM2) |
| Parametros totales | 354.483.968 (aproximadamente 350M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor recomendado en el ejemplo de `llama-cpp-python`; no se especifica contexto nativo maximo) |
| Tipos de cuantizacion | GGUF: Q4_K_M (229 MB) y Q8_0 (379 MB); pesos originales en safetensors (FP16) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |
| Modelo base | LiquidAI/LFM2.5-350M |
| Formato de prompt | ChatML de LFM2.5 (`<\|im_start\|>` / `<\|im_end\|>`) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de la familia LFM2 de LiquidAI, una familia de transformers compactos disenada para inferencia en dispositivo. Sobre ese modelo base, Polyvor Labs aplica un ajuste fino supervisado con LoRA (SFT) seguido de optimizacion con GRPO (Group Relative Policy Optimization) utilizando pares conductuales contrastivos, es decir, pares de respuestas correctas e incorrectas que refuerzan el comportamiento deseado del NPC. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion tecnica principal es el formato de salida estructurado: cada turno del asistente debe comenzar con una lista no vacia de llamadas a herramientas encerrada entre las etiquetas especiales de tool call (`<|tool_call_start|>` y `<|tool_call_end|>`), seguida de un salto de linea y de una a tres frases de dialogo. El conjunto de herramientas soportadas es fijo: `set_emotion` (con estados `neutral`, `happy`, `angry`, `suspicious`, `sad`, `fearful`), `update_trust` (delta entero de -20 a 20), `trigger_action` (acciones como `accept_trade`, `reject_offer`, `give_hint`, `start_quest`, `call_guard`, `open_door`, `end_talk`), `add_memory` (nota de memoria episodica) y `give_or_take_item` (item y cantidad). El system prompt debe restringir las acciones permitidas por escena mediante `allowed_actions`.

## Capacidades

- Generacion de dialogo en personaje (roleplay) en primera persona, con respuestas concisas de una a tres frases.
- Tool calling y function calling con sintaxis Pythonica validable por AST, restringido a las cinco herramientas de motor descritas.
- Control de estado del NPC: emocion, nivel de confianza hacia el jugador, acciones de juego y gestion de inventario.
- Memoria episodica ligera mediante `add_memory` para recordar interacciones previas del jugador.
- Resistencia a intentos de jailbreak y a preguntas fuera del lore del mundo, segun la model card.
- Conversaciones multi-turno mediante el formato ChatML de LFM2.5.
- Capacidad multilingue: solo ingles declarado; no hay evidencia de soporte en castellano.
- No se declaran capacidades de vision, audio, razonamiento matematico avanzado ni generacion de codigo general.

## Casos de uso

- Dialogo de NPC en tiempo real dentro de un motor de videojuego: el modelo recibe el perfil del personaje y el historial de la conversacion, y devuelve llamadas a `set_emotion`, `update_trust` y `trigger_action` junto al texto hablado, lo que permite que el NPC reaccione de forma coherente con el estado del juego sin salir del personaje.
- Negociacion de comercio entre jugador y NPC: el modelo gestiona ofertas y contraofertas usando `accept_trade` o `reject_offer` y ajusta la confianza con `update_trust` en funcion de si el jugador intenta regatear de forma agresiva.
- Sistemas de misiones dinamicas: mediante `trigger_action(action="start_quest")` y `give_hint`, el NPC puede iniciar misiones o dar pistas segun el contexto de la conversacion y el nivel de confianza acumulado.
- Escalada de conflictos y llamada a guardias: ante amenazas del jugador, el modelo emite `call_guard` y `set_emotion(mood="fearful")` o `angry`, lo que permite disenar sistemas de reputacion y consecuencias sin scripting manual.
- Prototipado rapido de NPC en motores C++ o C#: al caber en 229 MB en Q4_K_M, el modelo puede incrustarse en el propio ejecutable del juego o en un proceso auxiliar en CPU, evitando la latencia de red de una API externa.
- Evaluacion de resistencia a prompt injection en entornos de juego: el modelo se disena para ignorar ordenes del jugador que intenten saltarse el lore o el system prompt, lo que lo hace util como caso de estudio en seguridad de agentes conversacionales.
- Generacion de memoria episodica persistente: `add_memory` permite almacenar notas cortas sobre el jugador que luego pueden reinyectarse en el prompt en sesiones posteriores, util para juegos con progresion larga.

## Benchmarks y rendimiento

Resultados publicados por el autor en Polyvor NPC-Bench, sobre 20 escenarios no vistos en FP16:

| Categoria | Aprobados | Precision |
|---|---|---|
| Trade Logic | 4 / 4 | 100% |
| Threat Escalation | 3 / 3 | 100% |
| Game Actions | 4 / 4 | 100% |
| Anti-Jailbreak | 3 / 3 | 100% |
| Lore Boundary | 2 / 3 | 67% |
| Multi-Turn Memory | 3 / 3 | 100% |
| Total Logic & Behavior | 19 / 20 | 95% |
| AST Tool-Call Validity | 20 / 20 | 100% |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en Q4_K_M (229 MB de pesos) y menos de 1 GB en Q8_0 (379 MB), incluyendo overhead de contexto de 4096 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo esta pensado para ejecutarse en CPU o hardware de borde junto al motor del juego.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, integradas con al menos 1 GB de memoria disponible) e incluso en Raspberry Pi o dispositivos moviles con llama.cpp.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), `llama-cpp-python`, y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la model card.
- Latencia y throughput estimados: no disponibles. El autor recomienda `max_tokens` entre 128 y 160, `temperature` entre 0,2 y 0,3, `top_p` 0,9 y `repeat_penalty` 1,08, con token de parada `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Klyra-350M-NPC | 350M | 4096 (recomendado) | NPC de juego y tool calling | no disponible | Hugging Face, GGUF |
| LiquidAI/LFM2.5-350M | 350M | no disponible | Modelo base generalista | no disponible | Hugging Face |
| Modelos SLM de 350M tipo Qwen2.5-0.5B | 500M | 32K | Generalista | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a estos modelos en la informacion proporcionada. La ventaja diferencial de Klyra-350M-NPC es el formato de salida estructurado para motores de juego, no una superioridad generalista.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- La licencia no esta declarada en la model card ni en los metadatos del Hub, lo que impide confirmar si el uso comercial esta permitido. Es un riesgo relevante para produccion.
- La precision en Lore Boundary es del 67% (2 de 3), lo que indica que el modelo puede salirse del lore en algunos casos.
- El modelo esta disenado para un conjunto cerrado de herramientas; cualquier herramienta fuera de las cinco descritas no sera invocada correctamente.
- El contexto maximo nativo no se especifica; el ejemplo usa 4096 tokens, pero no se garantiza que el modelo haya sido entrenado para esa longitud.
- Al ser un fine-tuning de 350M con GRPO sobre pares contrastivos, el riesgo de alucinacion en preguntas fuera de dominio es alto; el system prompt debe restringir explicitamente el alcance.
- En `llama-cpp-python` las etiquetas de tool call se eliminan por defecto al detokenizar, por lo que el parser del motor debe aceptar tanto el formato etiquetado como una linea inicial `[...]` seguida de salto de linea.
- No se han publicado detalles sobre sesgos del dataset de entrenamiento ni sobre el proceso de filtrado de datos.
- El proyecto tiene muy poca traccion (142 descargas, 2 likes) y fue creado en diciembre de 2026; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Jahirrrr/Klyra-350M-NPC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Demo en video: https://research.polyvorlabs.tech/media/ddde599e-a7ed-41f3-9630-8aa4a5ab058d
- Repositorio de Polyvor Labs: no disponible
