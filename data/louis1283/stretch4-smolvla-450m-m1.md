# Louis1283/stretch4-smolvla-450m-m1

## Resumen

Stretch 4 SmolVLA-450M es una política de visión-lenguaje-acción (VLA) de 450 millones de parámetros, fine-tuneada a partir de SmolVLA base por el usuario Louis1283, para la tarea concreta de recuperar botellas de vidrio de una nevera con tres estantes en el robot Hello Robot Stretch 4 simulado en MuJoCo. El modelo recibe únicamente tres cámaras RGB a bordo (overview, fridge y wrist) y 10 dimensiones de propiocepción y deformación táctil (s10), y produce acciones de 6 grados de libertad en forma de chunks de 50 pasos mediante flow matching multipropósito con K=4.

El interés actual reside en que es un ejemplo replicable de fine-tuning completo (no congelado) de un VLA compacto sobre un robot real simulado, con resultados verificados en bucle cerrado del 100 % en recuperación autónoma y hasta el 87,5 % en una tarea encadenada de cuatro habilidades dentro de `HingedFridgeEnv`. La licencia Apache 2.0 y la disponibilidad en safetensors con la librería LeRobot facilitan su inspección, reentrenamiento y despliegue en entornos de investigación robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (SmolVLA): backbone SigLIP 86,4M + SmolVLM2 263,7M + Action Expert 99,9M, con flow matching batcheado |
| Parametros totales | 450,05 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada limitada a 3 cámaras RGB + 10 dims de propiocepción/tactil s10) |
| Tipos de cuantizacion | no disponible (el autor recomienda mantener pesos maestros en fp32 con autocast bf16) |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA de LeRobot, con tres componentes diferenciados y entrenados todos ellos con pesos descongelados: un codificador visual SigLIP de 86,4M, un backbone lingüístico SmolVLM2 de 263,7M y un Action Expert de 99,9M que genera las acciones. La entrada sensorial se compone de tres cámaras RGB a bordo (`overview`, `fridge`, `wrist`) más un vector de 10 dimensiones que combina propiocepción y deformación táctil (`s10`). La salida son acciones de 6 DOF activas emitidas como chunks de 50 pasos, generadas con un objetivo de flow matching batcheado con K=4 muestras por paso.

El fine-tuning aplica tasas de aprendizaje diferenciadas (SigLIP a 0,1x, SmolVLM2 a 0,3x, Action Expert a 1,0x), warmup con EMA 0,995 y atención SDPA. El checkpoint recomendado es `checkpoints/step_015000_ema/pretrained_model`. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque el entorno de referencia es MuJoCo con el robot Stretch 4 y una tarea específica de recuperación de botellas de 50–70 mm de diámetro limitando la fuerza de agarre a 8,0 N o menos.

## Capacidades

- Generación de acciones robóticas de 6 DOF a partir de tres cámaras RGB y propiocepción/tactil `s10`.
- Control de fuerza durante el agarre de botellas de vidrio (límite declarado de 8,0 N).
- Recuperación autónoma de botellas en tres estantes de nevera con diámetros entre 50 y 70 mm.
- Detección de handoff táctil a bordo mediante la señal `s10` (sin falsos positivos ni omisiones en las pruebas reportadas).
- Encadenamiento dentro de tareas jerárquicas multi-habilidad (S1 -> S2, y secuencia de 4 habilidades en `HingedFridgeEnv`).
- Inferencia en bucle cerrado con flow matching muestreado K=4.
- No es un modelo de texto, lenguaje natural, visión general ni audio: no tiene capacidades conversacionales, de tool calling ni de agentes fuera del dominio de control robótico.

## Casos de uso

- **Recuperación autónoma de botellas en laboratorio simulado**: útil como política base para experimentos de manipulación con restricción de fuerza en MuJoCo, dado que se ha validado 15/15 en `DirectBottleEnv` y se proporciona el código de evaluación en el repositorio del autor.
- **Punto de partida para fine-tuning en robótica**: al estar entrenado sobre SmolVLA base con todos los pesos descongelados, es un candidato directo para reentrenar en otros robots o tareas manteniendo el pipeline de LeRobot y el objetivo de flow matching.
- **Investigación en cadenas jerárquicas VLA**: el resultado del 87,5 % de recuperación condicionada tras `open_fridge` en `HingedFridgeEnv` permite usarlo como módulo S1 en pipelines con planificadores de alto nivel.
- **Validación de políticas táctiles**: integra la señal `s10` como parte de la entrada, por lo que puede servir de referencia para comparar estrategias de percepción táctil en agarres delicados.
- **Benchmark interno de manipulación con nevera**: las métricas 15/15 (100 %), 11/15 (73,3 %) y 7/8 (87,5 %) ofrecen líneas base reproducibles para comparar nuevas políticas o cambios de arquitectura.
- **Integración en entornos con múltiples habilidades**: al haberse probado encadenado con `s2_place` v2 y ahora dentro de `HingedFridgeEnv`, encaja como módulo en arquitecturas de planificación tipo skill library.

## Benchmarks y rendimiento

| Entorno / metrica | Resultado |
|---|---|
| `DirectBottleEnv`, recuperación aislada (`dev15`) | 15/15 (100,0 %), 5/5 por estante |
| `DirectBottleEnv`, handoff táctil `s10` (`dev15`) | 15/15 (100,0 %), 0 FP, 0 omisiones |
| Encadenado S1 -> S2 con `s2_place` v2 (`dev15`) | 11/15 (73,3 %), 5/5 (100 %) en estante central, 0,000 Ns de fuerza sobre la fixture en los 11 aciertos |
| `HingedFridgeEnv` (secuencia de 4 habilidades, `dev15`) | 7/8 (87,5 %) condicionado a un aparcamiento limpio post-`open_fridge` |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- Un modelo de 450 M de parámetros en fp32 ocupa aproximadamente 1,8 GB solo en pesos, y el repositorio completo (incluyendo checkpoints) mide 3,6 GB; en bf16 el peso ronda los 0,9 GB.
- Cabe holgadamente en GPUs de consumo como RTX 4090, RTX 3090, RTX 4080 o incluso tarjetas de 8 GB con fp16/bf16, añadiendo margen para el codificador visual y los tensores intermedios de flow matching.
- Para entrenamiento o evaluación en bucle cerrado con MuJoCo se recomienda una GPU con al menos 16 GB para acomodar el simulador y los checkpoints adicionales.
- Librería nativa: LeRobot (la model card declara `library_name: lerobot`). No se indican adaptadores explícitos para vLLM, TGI ni Ollama, ya que el pipeline es `robotics` y la salida son acciones, no tokens.
- No se publican latencias ni throughput medidos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stretch 4 SmolVLA-450M (este) | 450,05 M | 3 cámaras RGB + s10 (10 dims) | 100 % recuperación; 87,5 % en 4-habilidad | Apache 2.0 | Hugging Face |
| SmolVLA base (`lerobot/smolvla_base`) | ~450 M (arquitectura base) | depende del fine-tuning | no disponible para esta tarea | Apache 2.0 (según repositorio base) | Hugging Face |
| Otros VLA de tamaño similar (p. ej. OpenVLA 7B, pi0) | 7B+ o no disponible | no disponible | no disponible | no disponible | modelos públicos, sin datos directos para esta comparativa |

La comparativa se limita al modelo base de SmolVLA y a referencias generales; no hay datos suficientes en la información proporcionada para tabular alternativas con cifras verificables.

## Limitaciones y advertencias

- El alcance es muy restringido: tarea de recuperación de botellas en un robot y entorno simulados concretos (Stretch 4 en MuJoCo). No hay evidencia de transferencia al robot físico ni a otras tareas.
- El rendimiento cae al encadenar habilidades: 73,3 % en S1 -> S2 y 87,5 % en la secuencia de 4 habilidades en `HingedFridgeEnv`, sensible a la calidad del aparcamiento tras `open_fridge`.
- El modelo asume exactamente las tres cámaras RGB y las 10 dimensiones de propiocepción/tactil empleadas en entrenamiento; cambiar sensores o calibración puede requerir reentrenamiento.
- La recomendación de mantener pesos en fp32 bajo autocast bf16 sugiere sensibilidad numérica al cuantizar en fp16/bf16 sin cuidado, aunque no se documentan pruebas exhaustivas.
- No hay idiomas soportados documentados; no debe esperarse interface conversacional.
- La licencia Apache 2.0 permite uso comercial, pero las métricas publicadas son sobre conjuntos de evaluación internos (`dev15`) y no constituyen una garantía de rendimiento en producción.
- No se detallan sesgos ni riesgos de alucinación, pues el modelo emite acciones y no texto; el riesgo relevante es fallo mecánico o colisión derivado de una política no robusta fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Louis1283/stretch4-smolvla-450m-m1
- SmolVLA base: https://huggingface.co/lerobot/smolvla_base
- Repositorio de código, arquitectura y benchmarks del autor: https://github.com/louisyeung1283/stretch4-hierarchical-vla
