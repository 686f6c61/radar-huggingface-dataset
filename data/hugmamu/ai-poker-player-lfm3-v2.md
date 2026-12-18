# HugMamu/ai-poker-player-lfm3-v2

## Resumen

`ai-poker-player-lfm3-v2` es un ajuste fino de LiquidAI/LFM3-1.7B (revision `40ebe0a`) desarrollado por HugMamu como el componente de lenguaje del proyecto AI Poker Player (fase 5 de su hoja de ruta). El modelo actua como oponente de poker para Texas Hold'em heads-up de apuesta fija (fixed-limit), conversa en la mesa y ejerce de entrenador. Sustituye a la version anterior `ai-poker-player-lfm3-v1`, que solo generaba jugadas.

El ajuste se realizo con LoRA de rango 16 sobre el modelo base de 1.700 millones de parametros, y el resultado se exporto a ONNX con pesos de 4 bits (q4f16) para ejecutarse en el navegador mediante WebGPU con ONNX Runtime Web. Es relevante porque demuestra un caso de uso muy concreto: un modelo pequeno, cuantizado a 4 bits, que corre integramente en cliente y combina decision de juego, explicacion de jugadas, coaching y charla de mesa con validacion determinista de las salidas.

La arquitectura subyacente es la del modelo base LFM3-1.7B de Liquid AI (no se detalla en la informacion disponible). El modelo esta pensado exclusivamente para ingles y para una variante muy acotada del poker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada de LiquidAI/LFM3-1.7B (no disponible en detalle) |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX q4f16 (pesos de 4 bits con activaciones en 16 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ONNX (repo de 1,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B y se ajusta mediante LoRA en 16 bits con rango 16, alpha 16, tasa de aprendizaje 2e-4, tamano de lote efectivo 16, una epoca (1.070 pasos), perdida calculada solo sobre las respuestas y semilla 3407. El ajuste se hizo con Unsloth. Posteriormente se fusiono a 16 bits y se exporto a ONNX q4f16 con el exportador LiquidONNX de Liquid AI (commit `26857c2`). El entrenamiento y la exportacion se realizaron el 2026-12-14 en una NVIDIA RTX 4070 Ti.

Los datos de entrenamiento (version 2) proceden de 3.000 manos heads-up con semilla fija: 17.112 ejemplos de entrenamiento y 4.426 de validacion, repartidos en 9.595 jugadas con charla de mesa, 2.629 explicaciones, 2.888 respuestas de coach y 2.000 lineas de chat. El profesor para las jugadas es `league-v2`, el bot de red neuronal mas fuerte del proyecto, y para las razones se usan los numeros registrados por el bot Thinker. Todas las respuestas se construyen usando unicamente numeros presentes en su pregunta. El modo de razonamiento esta desactivado (`enable_thinking: false`).

## Capacidades

- Generacion de jugadas legales de poker para Texas Hold'em heads-up de apuesta fija: dada una posicion en texto (cartas propias, tablero, bote, historial y jugadas legales), devuelve una jugada legal, una razon breve y una linea de charla de mesa.
- Explicacion de jugadas: a partir de la jugada de un bot y los numeros que registro, la describe en lenguaje llano.
- Funcion de coach: ante un registro de mano (cada decision con probabilidad de ganar, precio de un call y veredicto) y una pregunta, responde usando esos numeros.
- Chat de mesa: dado el resultado de la ultima mano y una linea del jugador, responde con una frase corta; nunca nombra cartas.
- Salidas verificadas por el juego: solo la jugada de la primera linea es vinculante y debe ser legal; las explicaciones o respuestas de coach con numeros ausentes en la pregunta no se muestran, y la charla o chat que nombra una carta o una mano hecha se descarta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo imita a un bot, no razona por encima de el).
- Capacidades multilingues: solo ingles.
- Capacidad especial: modo de razonamiento desactivado explicitamente; no hay vision ni audio.

## Casos de uso

- Oponente de poker en el navegador: el modelo se ejecuta con ONNX Runtime Web y WebGPU en el cliente del jugador y genera cada decision de la partida con una latencia media de unos 0,44 s por jugada en GPU de Apple M-series, sin servidor ni coste de inferencia.
- Charla de mesa interactiva: tras cada jugada produce una linea de conversacion coherente con el resultado de la mano, validada para que no revele cartas ni manos hechas.
- Explicacion de decisiones de bots: dado el registro numerico de un bot (equity, precio de call, veredicto), traduce la decision a una explicacion comprensible para el usuario final.
- Entrenador de poker para jugadores noveles: responde preguntas sobre una mano concreta usando solo los numeros del registro de la mano, lo que evita inventar probabilidades.
- Evaluacion de bots de poker: el modelo sirve como referencia de comportamiento en la puerta de calidad del proyecto (100 repartos con semilla fija contra cada oponente, desde ambas posiciones), con un 100% de respuestas legales en 2.189 decisiones.
- Demostraciones educativas de IA en cliente: ejemplo de modelo de 1,7B cuantizado a 4 bits que corre en navegador con WebGPU, util para ensenar tecnicas de despliegue edge.
- Prototipado de agentes conversacionales de dominio acotado: el patron de cuatro tareas con prompts de sistema distintos y validacion determinista de salidas es reutilizable en otros dominios de juego o simulacion.

## Benchmarks y rendimiento

Evaluacion en 100 posiciones de validacion (16 bits): el modelo eligio la misma jugada que su profesor en 90 de 100 casos, frente a 19 del modelo base sin ajustar. En 20 ejemplos de validacion de cada tipo (explicaciones, coach y chat), todas las respuestas se ciñeron a los numeros de su pregunta.

Rendimiento del modelo de 4 bits en la puerta del proyecto, en navegador con WebGPU, con 100 repartos con semilla fija contra cada oponente y desde ambas posiciones:

| Oponente | Decisiones | Respuestas legales | Misma jugada que el profesor | Fichas por mano (rango 95%) | Profesor |
|---|---|---|---|---|---|
| Thinker (bot de busqueda) | 779 | 100% | 81% | +0,32 (-0,37 a +1,01) | +0,57 |
| Bot de reglas evolucionado | 667 | 100% | 83% | +1,09 (+0,31 a +1,87) | +1,06 |
| Calculator | 743 | 100% | 79% | +0,25 (-0,48 a +0,97) | +0,28 |

No dio ninguna respuesta ilegal en 2.189 decisiones y nunca fue claramente peor que su profesor. En los mismos repartos, v1 promedió +0,78 fichas por mano y v2 +0,55; la diferencia queda dentro de los rangos del 95%, por lo que ambos juegan de forma equivalente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ONNX q4f16 ocupa 1,4 GB en disco; la memoria de trabajo en GPU es del orden de 1-2 GB con pesos de 4 bits, aunque no se publica una cifra exacta.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Apple M-series, GPU integradas y dedicadas de generacion reciente); no se especifican modelos de datacenter.
- Cabe en GPU de consumo: si, al estar disenado para WebGPU en navegador; el entrenamiento se realizo en una RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime Web (`onnxruntime-web/webgpu`) con un bucle greedy que alimente todas las entradas declaradas (`input_ids`, `attention_mask`, `position_ids`, `logits_to_keep`, caches de convolucion y atencion), deteniendose en `<|im_end|>`. Transformers.js no es compatible porque no envia esas entradas.
- Latencia y throughput estimados: una jugada sola tarda unos 0,44 s en GPU de Apple M-series; una respuesta completa con razon y charla, unos 1,5 s (el 90% por debajo de 2,8 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-poker-player-lfm3-v2 | 1.700 M (base LFM3-1.7B) | no disponible | 100% respuestas legales en 2.189 decisiones; 81-83% misma jugada que el profesor | LFM Open License v1.0 | ONNX q4f16 en Hugging Face |
| ai-poker-player-lfm3-v1 | 1.700 M (base LFM3-1.7B) | no disponible | Solo jugadas; +0,78 fichas/mano frente a +0,55 de v2 (diferencia no significativa) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (base sin ajustar) | 1.700 M | no disponible | 19 de 100 jugadas iguales al profesor | LFM Open License v1.0 | Hugging Face |

No se dispone de comparativas con otros modelos de poker en la informacion proporcionada.

## Limitaciones y advertencias

- Solo apuesta fija y heads-up: nunca se entreno con mas jugadores ni con otras reglas de apuesta.
- Las razones usan equity contra una mano aleatoria, lo que explica mal los folds y los bluffs; esos ejemplos llevan una razon mas simple. Los numeros de sus razones de jugada son estimaciones aprendidas, no calculadas.
- El chat se entreno con un conjunto fijo de intenciones (saludos, provocaciones, preguntas sobre sus cartas, estrategia, agradecimientos); otros mensajes pueden recibir respuestas que no encajan.
- Imita a un bot concreto: no razona para jugar mejor que su profesor.
- Riesgo de alucinacion mitigado por validacion externa: el juego descarta explicaciones o respuestas de coach con numeros ausentes en la pregunta, y charla o chat que nombren cartas o manos hechas. Fuera de ese entorno de validacion, el riesgo persiste.
- Solo ingles; no hay soporte multilingue.
- Licencia LFM Open License v1.0: es una licencia "other" con terminos propios que deben revisarse antes de uso comercial; no es un modelo hecho ni respaldado por Liquid AI.
- Compatibilidad limitada: requiere ONNX Runtime Web con WebGPU y un bucle de decodificacion propio; no funciona con Transformers.js.
- El modelo base tiene 1,7B de parametros y el ajuste es un LoRA de rango 16 sobre datos sinteticos generados por bots del propio proyecto, lo que limita la generalizacion fuera de ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HugMamu/ai-poker-player-lfm3-v2
- Version anterior: https://huggingface.co/HugMamu/ai-poker-player-lfm3-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del proyecto: https://github.com/GitMamu/ai-poker-player
- Licencia: LICENSE incluido en el repositorio del modelo
