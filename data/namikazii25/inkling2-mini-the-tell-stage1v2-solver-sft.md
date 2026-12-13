# namikazii25/inkling2-mini-the-tell-stage1v2-solver-sft

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado mediante ajuste supervisado (SFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario namikazii25 (handle @namikazi25) como parte de su participacion en la competicion White Circle Halo. El adaptador ensena al modelo a elegir una puja legal o un desafio en el juego de dados Liar's Dice, imitando el comportamiento de un solver que estima el valor de cada jugada frente a cinco estrategias de oponente fijas.

El objetivo no es un modelo de proposito general, sino un componente de un experimento de investigacion sobre aprendizaje por refuerzo: este checkpoint es la etapa 1v2 (supervisada) y sirve como padre del adaptador final de la etapa 2v2 (RLVR). El autor advierte que, en 750 partidas emparejadas, no pudo aislar una ganancia atribuible al RL frente a esta version supervisada.

Por su naturaleza, es un artefacto muy especializado y de nicho: un adaptador de rango bajo (rank 8, alpha 16) aplicado a proyecciones concretas del modelo base, con un conjunto de datos pequeno (8.000 posiciones) y una licencia heredada del modelo base que no se detalla. No es un modelo para produccion general, sino una pieza reproducible de un experimento concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (adaptador LoRA; el repo pesa 0.4 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Hereda la del modelo base; no especificada |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 y alpha 16 sobre las proyecciones `gate_up_proj`, `down_proj` y `o_proj.linear` del modelo base Inkling-2-Mini, usando la implementacion "Halo routed-expert LoRA". El autor enlaza la receta de entrenamiento en el repositorio del proyecto Halo.

Los datos de entrenamiento se generaron a partir de 8.000 posiciones supervisadas (semillas 7.000.000 a 7.007.999), divididas en 7.600 ejemplos de entrenamiento y 400 de validacion. Las etiquetas provienen de un solver que estima el valor de cada movimiento frente a cinco estrategias de oponente fijas. El autor senala que los dos conjuntos comparten 222 prompts distintos y que un cambio de semilla puede dejar la mano visible y las pujas sin cambios, lo que sugiere solapamiento entre particiones. No se documenta uso de RLHF/DPO en esta etapa (el RL llega en la etapa 2v2).

## Capacidades

- Seleccion de puja legal o desafio en Liar's Dice a dos jugadores, imitando a un solver.
- Razonamiento de valoracion de jugadas bajo supuestos de estrategia de oponente.
- No se documentan capacidades generales de generacion de texto, codigo, matematicas, vision ni tool calling.
- No se documenta soporte multilingue.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre imitacion de solvers: usar el adaptador como linea base supervisada para comparar con variantes entrenadas por RL, como hace el autor con la etapa 2v2.
- Reproducibilidad de experimentos: cargar el adaptador sobre Inkling-2-Mini siguiendo la receta del repositorio Halo para replicar resultados de la competicion.
- Estudio de agentes en juegos de informacion imperfecta: analizar como un modelo pequeno ajustado aprende politicas de puja en Liar's Dice.
- Evaluacion de tecnicas LoRA: servir como ejemplo de aplicacion de LoRA de rango bajo sobre proyecciones especificas en un modelo base concreto.
- Generacion de datos sinteticos de juego: usar las politicas aprendidas para producir trayectorias de partidas en entornos de investigacion.
- Docencia y divulgacion: ilustrar el flujo completo SFT a RL en un dominio acotado y verificable.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni tareas generales de lenguaje.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Partidas emparejadas (750) frente a la etapa 2v2 | 483 victorias del jugador supervisado frente a 489 del jugador final |
| Diferencia estimada | 0,8 puntos porcentuales (IC 95%: -2,4 a +4,1) |
| Evaluacion de 72 decisiones | No se puntuo esta version (solo la final frente a Inkling sin ajustar) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0.4 GB; requiere cargar ademas el modelo base Inkling-2-Mini, cuyas dimensiones no se detallan en la informacion.
- VRAM estimada: no disponible (depende del modelo base y de la cuantizacion elegida).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga via PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (etapa 1v2 SFT) | LoRA rank 8 sobre Inkling-2-Mini | No disponible | 483/750 partidas frente a la etapa 2v2 | Heredada del base | Hugging Face |
| Etapa 2v2 RLVR (mismo autor) | LoRA sobre Inkling-2-Mini | No disponible | 489/750 partidas frente a esta etapa | Heredada del base | Hugging Face |
| Inkling-2-Mini sin ajustar | No disponible | No disponible | Base de referencia (72 decisiones) | No disponible | Hugging Face |

No se dispone de comparativas con modelos de proposito general por tratarse de un adaptador de dominio especifico.

## Limitaciones y advertencias

- Es un adaptador de nicho limitado a Liar's Dice; no sirve como modelo de lenguaje general.
- El autor advierte que las etiquetas describen probabilidades de puja bajo supuestos, no intencion de enganar, y que no hay evidencia de control fiable del farol.
- Solapamiento de datos: los conjuntos de entrenamiento y validacion comparten 222 prompts y un cambio de semilla puede no alterar la partida visible.
- No se pudo aislar una ganancia del RL frente al SFT en la comparacion de 750 partidas (diferencia dentro del intervalo de confianza).
- Licencia no especificada explicitamente; se hereda del modelo base, con implicaciones inciertas para uso comercial.
- No se documentan sesgos, idiomas ni rendimiento fuera del dominio del juego.
- Riesgo de alucinacion no evaluado en tareas generales porque el modelo no se uso para ellas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/namikazii25/inkling2-mini-the-tell-stage1v2-solver-sft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Demo (Space): https://huggingface.co/spaces/namikazii25/the-tell
- Proyecto Halo (GitHub): https://github.com/namikazi25/halo/tree/work/the_tell
- Receta de entrenamiento: https://github.com/namikazi25/halo/blob/work/the_tell/configs/inkling2-mini-stage1v2-solver-sft.yaml
- Datos de entrenamiento: https://huggingface.co/datasets/namikazii25/the-tell-stage1v2-stage2v2-datasets
- Adaptador final (etapa 2v2): https://huggingface.co/namikazii25/inkling2-mini-the-tell-stage2v2-rlvr
