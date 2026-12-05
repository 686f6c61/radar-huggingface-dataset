# neilkale/inkling-2-mini-melee-decision-lora

## Resumen

Inkling-2-Mini Melee decision LoRA es un adaptador de bajo rango (LoRA) de rango 32 y alpha 32 entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini. Lo desarrolla el usuario neilkale y su proposito es convertir un modelo de lenguaje general en un agente de decision que juega a Super Smash Bros. Melee con el personaje Captain Falcon. No incorpora una cabeza clasificadora: en cada fotograma el modelo lee el estado del juego en formato texto y las probabilidades del siguiente token sobre 20 acciones nombradas del mando constituyen la decision.

El interes tecnico del artefacto reside en el enfoque: en lugar de entrenar una politica especifica con reinforcement learning clasico, se reutiliza un LLM mediante ajuste fino ligero y se explota su distribucion de siguiente token como politica discreta. Segun la model card, el checkpoint de la ronda 3 (paso 6) alcanza un 57,5% de victorias contra la CPU de nivel 9 en 240 partidas, frente al 40,4% del modelo base sin entrenar, una mejora de 17 puntos. Contra el bot de codigo abierto Phillip bronze el resultado queda dentro del ruido estadistico.

Se distribuye en formato PEFT con nombres de modulo compatibles con vLLM, empaquetado en el directorio `round3/`, con un peso de repositorio de 1,5 GB. La licencia es Apache 2.0. Es un ejemplo acotado de adaptacion de un LLM a un dominio de control secuencial mediante LoRA y evaluacion por victorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini; sin cabeza clasificadora, decision por softmax sobre tokens de accion |
| Parametros totales | no disponible (depende del modelo base; el adaptador es de rango 32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se publican en safetensors; el modelo base admite las cuantizaciones que soporte su propio formato) |
| Idiomas soportados | no disponible (el uso previsto es lectura de estado de juego en texto; no se documentan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_config.json` y `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 32 aplicado sobre thinkingmachines/Inkling-2-Mini, un modelo de lenguaje de tipo transformer del que no se detallan en la informacion disponible ni el numero de parametros ni la longitud de contexto. No existe cabeza de clasificacion: la politica se obtiene leyendo el estado del juego como texto y aplicando softmax sobre las probabilidades del siguiente token restringidas a 20 etiquetas de accion del mando. El entrenamiento se realizo sobre trayectorias de partidas ("Trajectory") y el artefacto publicado corresponde a la ronda 3, paso 6, con los nombres de modulo adaptados al formato que espera vLLM (documentado en `conversion_record.json`, que registra la conversion de nombres y layout sin alterar los deltas del adaptador).

Los resultados se midieron con el adaptador fusionado a escala LoRA 0,85 para el juego y a escala 1,0 para los benchmarks de generalizacion. El modelo opera con un retardo de entrada de 9 fotogramas y, segun la model card, es mucho mas lento que el tiempo real. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Toma de decisiones discretas en Super Smash Bros. Melee con Captain Falcon a partir del estado del juego en texto.
- Politica sin cabeza dedicada: softmax sobre las probabilidades de 20 acciones nombradas del mando.
- Juego contra CPU de nivel 9 y contra bots de codigo abierto (Phillip bronze).
- Integracion con vLLM mediante soporte LoRA (`--enable-lora --max-lora-rank 32`).
- Conservacion parcial de capacidades del modelo base: en Mind2Web la precision de elementos pasa de 30,8% a 30,5% y en When2Call de 71,1% a 70,0% tras el ajuste.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en politicas basadas en LLM para videojuegos: servir el adaptador con vLLM y evaluar la tasa de victorias contra CPU de nivel 9 para estudiar como el ajuste LoRA modifica la distribucion de acciones.
- Benchmark de control secuencial con retardo: usar el retardo de 9 fotogramas documentado para medir robustez de la politica ante informacion desfasada, un escenario habitual en entornos reales con latencia.
- Comparacion de metodos de entrenamiento de agentes: contrastar este enfoque de siguiente token sobre etiquetas de accion con metodos de reinforcement learning clasico usando el mismo entorno de Melee.
- Evaluacion de olvido catastrofico: el autor mide Mind2Web y When2Call antes y despues del ajuste, de modo que el adaptador sirve como caso de estudio de cuanto retiene un LLM tras un ajuste de dominio estrecho.
- Prototipado de agentes de bajo coste: al ser un LoRA de rango 32 sobre un modelo base existente, permite experimentar con politicas discretas sin entrenar un modelo desde cero.
- Reproducibilidad de resultados: el repositorio incluye el hash sha256 del adaptador y el registro de conversion, lo que facilita replicar las partidas y verificar la integridad de los pesos en un pipeline de evaluacion.

## Benchmarks y rendimiento

| Metrica | Modelo base | Ronda 3 (adaptador) | Delta |
|---|---|---|---|
| Victorias vs CPU nivel 9 (240 partidas, 2 stocks, Final Destination y Battlefield) | 40,4% | 57,5% | +17 puntos |
| Partidas totales vs CPU (320) | 136 victorias | 191 victorias | +17,2 puntos [+10, +24] |
| Phillip bronze (120 partidas emparejadas por semilla) | no disponible | 53 vs 43 victorias | dentro del ruido |
| Mind2Web, precision de elementos (9.378 pasos) | 30,8% | 30,5% | sin cambio |
| When2Call (3.652 tareas) | 71,1% | 70,0% | -1,1 (concentrado en casos en los que no puede ayudar) |

## Requisitos de hardware

- El adaptador pesa 1,5 GB en el repositorio; el consumo de VRAM en inferencia lo determina el modelo base Inkling-2-Mini, cuyo tamano no se detalla en la informacion disponible.
- Despliegue recomendado por el autor: vLLM con soporte LoRA (`vllm serve thinkingmachines/Inkling-2-Mini --enable-lora --max-lora-rank 32 --lora-modules melee=./round3`).
- GPU recomendadas: no disponibles; dependen de los requisitos del modelo base.
- Viabilidad en GPU de consumo: no disponible.
- Latencia y throughput: la model card indica que el modelo juega con retardo de 9 fotogramas y es mucho mas lento que el tiempo real; no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en Melee | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini Melee decision LoRA (este) | LoRA sobre LLM | rango 32 sobre base no especificado | no disponible | 57,5% vs CPU nivel 9 | Apache 2.0 |
| Phillip bronze (vladfi1) | Bot de codigo abierto especifico de Melee | no disponible | no aplica | 53 vs 43 victorias frente a este adaptador, dentro del ruido | no disponible |
| Inkling-2-Mini (modelo base) | LLM transformer | no disponible | no disponible | 40,4% vs CPU nivel 9 | no disponible |

## Limitaciones y advertencias

- El modelo es mucho mas lento que el tiempo real y opera con un retardo de entrada de 9 fotogramas, lo que limita su uso en juego en vivo.
- Solo se ha entrenado y evaluado con un personaje (Captain Falcon) y en Super Smash Bros. Melee; no hay evidencia de transferencia a otros juegos o personajes.
- El resultado frente a Phillip bronze queda dentro del ruido estadistico, por lo que no puede afirmarse superioridad frente a ese bot.
- La evaluacion se basa en un unico checkpoint (ronda 3, paso 6); no se documentan intervalos de confianza completos para todas las metricas.
- No se detallan sesgos conocidos, riesgo de alucinacion en el sentido de texto libre (el uso es de clasificacion restringida a 20 acciones) ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini tiene su propia licencia, que debe verificarse por separado antes de un despliegue en produccion.
- El uso previsto es de investigacion y evaluacion; no se documenta robustez en entornos de produccion ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neilkale/inkling-2-mini-melee-decision-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Receta de decisiones en tinker-cookbook: `tinker_cookbook/recipes/decisions` (referenciada en la model card; no se proporciona URL)
