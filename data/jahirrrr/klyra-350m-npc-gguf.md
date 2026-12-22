# Jahirrrr/Klyra-350M-NPC-GGUF

## Resumen

Klyra-350M-NPC-GGUF es la distribucion en formato GGUF del modelo Jahirrrr/Klyra-350M-NPC, un Small Language Model (SLM) de 354.483.968 parametros (~350M) desarrollado por Polyvor Labs (Jahirrrr) sobre la base de LiquidAI/LFM2.5-350M. Esta disenado especificamente para dialogos de NPC en videojuegos en tiempo real y para invocar herramientas del motor del juego (tool calling / function calling) mediante una convencion de salida estructurada.

La propuesta tecnica es singular: cada turno del asistente debe comenzar con una lista Python de llamadas a herramientas (emocion, confianza, acciones del juego, memoria episodica e inventario) seguida de una linea de dialogo hablado de 1 a 3 frases. El modelo esta pensado para ejecutarse en CPU de consumo, moviles y dispositivos edge mediante llama.cpp, llama-cpp-python, Ollama o LM Studio, sin necesidad de GPU dedicada. Esta distribucion GGUF es relevante para desarrolladores de juegos que necesitan inferencia local con latencia baja y un contrato de salida parseable por el motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de LiquidAI/LFM2.5-350M (etiqueta `lfm2` en la model card) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (valor recomendado en los ejemplos de la model card) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M |
| Idiomas soportados | Ingles (`en` en metadatos y model card) |
| Licencia | no disponible en la ficha del repo GGUF; la model card remite a los terminos del modelo base LiquidAI/LFM2.5-350M y de Jahirrrr/Klyra-350M-NPC |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano de los ficheros | Q8_0: 379 MB; Q4_K_M: 229 MB |
| Tamano del repo | 0,6 GB |
| Pipeline | text-generation |
| Plantilla de chat | LFM2.5 ChatML (`<|im_start|>` / `<|im_end|>`), sin `<|startoftext|>` |
| Descargas / likes | 484 descargas, 0 likes |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se construye sobre LiquidAI/LFM2.5-350M (etiqueta `lfm2`), un SLM de 350M parametros de Liquid AI. La model card del repo GGUF no detalla la arquitectura interna (atencion, capas, dimensiones de embedding, tipo de normalizacion), ni el numero de tokens de entrenamiento, ni la composicion del dataset. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento.

La innovacion principal no es arquitectonica sino de interfaz: el modelo esta ajustado para emitir, al inicio de cada respuesta, una lista de llamadas a herramientas en sintaxis Python dentro de etiquetas `tool_call_start` / `tool_call_end`, seguida de un salto de linea y el dialogo hablado. Las herramientas soportadas son `set_emotion` (mood: neutral, happy, angry, suspicious, sad, fearful), `update_trust` (delta entero de -20 a 20), `trigger_action` (accion y target: none, accept_trade, reject_offer, give_hint, start_quest, call_guard, open_door, end_talk), `add_memory` (nota de texto) y `give_or_take_item` (item_id y qty). El prompt de sistema debe indicar las `allowed_actions` permitidas para restringir el espacio de acciones del NPC.

## Capacidades

- Generacion de texto conversacional en primera persona, con instruccion explicita de no romper personaje ni responder preguntas fuera de la lore del mundo.
- Tool calling y function calling con sintaxis Python en la primera linea de cada turno, limitado a las herramientas declaradas en `allowed_actions`.
- Control de estado del NPC: emocion facial/animo, ajuste de confianza hacia el jugador, disparo de acciones del juego, memoria episodica e intercambio de objetos de inventario.
- Roleplay con restriccion de concision (1-3 frases de dialogo hablado por turno).
- Resistencia basica a jailbreaks y a intentos de sobrescritura del prompt de sistema, segun el prompt de sistema recomendado por el autor.
- Capacidad multilingue: no disponible; los metadatos solo declaran ingles (`en`).
- Modo thinking, vision o audio: no disponibles.
- Compatibilidad con endpoints y con el ecosistema llama.cpp (llama-cpp-python, Ollama, LM Studio).

## Casos de uso

- Dialogo de NPC en tiempo real en juegos indie o AA: el modelo emite en cada turno las llamadas `set_emotion` y `update_trust` junto al dialogo, de modo que el motor actualiza animaciones faciales y relacion con el jugador sin logica adicional de clasificacion. Su tamano de 229-379 MB permite cargarlo en el hilo del juego o en un proceso auxiliar en CPU.
- Sistemas de comercio y negociacion: con `trigger_action` (`accept_trade`, `reject_offer`) y `update_trust`, el modelo puede gestionar regateos de precio (por ejemplo, un herrero que rechaza 5 monedas por una espada de 50) manteniendo coherencia con el perfil del personaje y las acciones permitidas.
- Misiones y pistas: usando `give_hint` y `start_quest` dentro de `allowed_actions`, el NPC puede entregar informacion o iniciar misiones segun el estado de la conversacion.
- Memoria episodica de jugador: `add_memory` permite persistir notas cortas sobre el jugador (por ejemplo, "el jugador intento regatear la espada a 5 monedas") que el motor reinyecta en futuros prompts de sistema.
- Gestion de inventario en juegos de rol: `give_or_take_item` con `item_id` y `qty` permite al NPC entregar o requisar objetos durante el dialogo, con signo positivo o negativo en la cantidad.
- Despliegue en dispositivos edge y moviles: la cuantizacion Q4_K_M (229 MB) esta pensada para builds con RAM ajustada, lo que permite NPC con LLM en moviles o consolas portatiles sin GPU dedicada.
- Prototipado rapido de agentes con contrato de salida estricto: el formato `[...]\n<dialogo>` sirve como banco de pruebas para pipelines de tool calling en entornos donde no se dispone de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo esta pensado para ejecucion en CPU. En GPU, Q8_0 (379 MB) y Q4_K_M (229 MB) caben holgadamente en cualquier GPU consumer; con `n_ctx=4096` el consumo de KV cache es adicional y no se documenta en la model card.
- GPU recomendadas: no se especifican; el autor indica explicitamente que no requiere GPU dedicada. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo con `n_gpu_layers=-1`.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU de escritorio, movil o edge.
- Opciones de despliegue: llama.cpp (`llama-cli`), llama-cpp-python, Ollama y LM Studio; el repo es compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados por el autor: `temperature` 0,2-0,3, `top_p` 0,9, `repeat_penalty` 1,08, `max_tokens` 128-160 y token de parada `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Klyra-350M-NPC-GGUF | 354M | 4096 (recomendado) | NPC de juego con tool calling Python | No disponible (remite al base) | GGUF en HF (Q8_0, Q4_K_M) |
| LiquidAI/LFM2.5-350M | ~350M | no disponible | SLM generalista base | Terminos de Liquid AI (no detallados aqui) | HF |
| Jahirrrr/Klyra-350M-NPC | 354M | no disponible | Modelo base sin cuantizar del que deriva esta ficha | No disponible | HF |

La comparativa con alternativas de la misma categoria (SLM de ~350M para NPC o tool calling) no esta disponible en la informacion proporcionada; los unicos modelos relacionados documentados son el base de Liquid AI y la version sin cuantizar de Klyra.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un modelo ajustado para roleplay de NPC, puede reflejar sesgos de los datos de entrenamiento del modelo base, no detallados.
- Riesgo de alucinacion: el prompt de sistema recomendado exige no responder preguntas fuera de la lore del mundo, pero no hay evaluaciones publicadas de adherencia ni de tasa de alucinacion.
- Limitaciones de contexto e idioma: contexto recomendado de 4096 tokens; solo se declara ingles (`en`), por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia del repo GGUF figura como no disponible; la model card remite a los terminos del modelo base LiquidAI/LFM2.5-350M y de Jahirrrr/Klyra-350M-NPC. Antes de uso comercial o redistribucion hay que verificar esas condiciones.
- Formato de salida: llama.cpp elimina por defecto los tokens especiales `<|tool_call_start|>` y `<|tool_call_end|>` al detokenizar, de modo que las respuestas llegan como `[...]\n<dialogo>`. El parser del motor debe aceptar ambas variantes (con y sin etiquetas).
- Restriccion de acciones: el modelo debe recibir `allowed_actions` en el prompt de sistema; fuera de ese contrato puede emitir acciones no permitidas o herramientas inexistentes.
- El modelo es de 350M parametros: su capacidad de razonamiento general, matematicas y codigo fuera del contrato de herramientas es limitada y no se ha evaluado en benchmarks publicos.
- No se documenta el proceso de cuantizacion (herramienta, calibracion) ni la perdida de calidad entre Q8_0 y Q4_K_M.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jahirrrr/Klyra-350M-NPC-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/Jahirrrr/Klyra-350M-NPC
- Modelo base de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-350M
