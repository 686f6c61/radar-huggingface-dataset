# b1n1yam/play-biniyam-chess

## Resumen

Play Biniyam es un adaptador LoRA de bajo rango (rank 32) entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario b1n1yam. Su objetivo no es jugar al ajedrez de forma fuerte, sino imitar el estilo y los errores de un jugador de club concreto, Biniyam, de unos 800 puntos de Elo en partidas rapidas de Chess.com. El adaptador predice el movimiento que ese jugador humano habria realizado en una posicion dada, devolviendolo en notacion algebraica estandar (SAN).

El adaptador se entreno mediante ajuste supervisado (SFT) con LoRA sobre 39.852 posiciones extraidas de partidas rapidas de 2026 de Biniyam en Chess.com. Segun la model card, alcanza un 40,0 % de acierto exacto de movimiento en 295 posiciones no vistas durante el entrenamiento, frente al 6,8 % del modelo base con 16K tokens de razonamiento y el 6,5 % de un movimiento legal aleatorio. La relevancia de este proyecto es metodologica: demuestra que un adaptador pequeno puede capturar la distribucion de decisiones de un individuo concreto, con aplicaciones en simulacion de jugadores, analisis de estilo y entrenamiento personalizado.

El adaptador esta publicado con licencia Apache 2.0, ocupa 1,5 GB en el repositorio y se distribuye en formato safetensors compatible con la libreria PEFT. El prompt de inferencia debe reproducir exactamente el formato de entrenamiento (mensaje de sistema, mensaje de usuario con FEN, ultimos 20 medios movimientos y lista de movimientos legales en SAN), ya que el adaptador no generaliza fuera de ese esquema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 32) sobre el transformer thinkingmachines/Inkling-2-Mini |
| Parametros totales | No disponible (adaptador LoRA; el peso del adaptador se distribuye en un repo de 1,5 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card menciona que el modelo base se evaluo con 16K tokens de razonamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la tarea es de generacion de movimientos SAN, independiente del idioma natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 anadido al modelo base thinkingmachines/Inkling-2-Mini, un transformer del que no se detallan en la informacion disponible ni el numero de parametros ni la arquitectura interna. El entrenamiento consistio en ajuste supervisado (SFT) con una tasa de aprendizaje de 2e-4, una epoca, tamano de lote 32, ejecutado en la plataforma Tinker a traves de ScholarXIV. El conjunto de datos de entrenamiento comprende 39.852 posiciones extraidas de las partidas rapidas de Biniyam en Chess.com durante 2026.

No se indica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento posteriores al SFT, ni se detalla la composicion exacta del dataset mas alla del origen de las posiciones. La innovacion tecnica principal es el propio enfoque: en lugar de optimizar fuerza de juego, se optimiza la fidelidad a la distribucion de decisiones de un jugador humano concreto, incluyendo sus errores. El adaptador responde en menos de un segundo con unos 7 tokens generados, frente a los aproximadamente 71 segundos por movimiento que tarda el modelo base cuando razona.

## Capacidades

- Prediccion de movimiento en notacion algebraica estandar (SAN) dada una posicion de ajedrez en formato FEN.
- Imitacion del estilo y los errores de un jugador humano concreto de unos 800 puntos de Elo.
- Consumo de contexto de partida: ultimos 20 medios movimientos con numero de jugada antes de los movimientos de blancas.
- Consumo de la lista de movimientos legales en SAN ordenada alfabeticamente, lo que permite validar la salida y aplicar reintentos si el movimiento generado no es legal.
- Generacion rapida (menos de un segundo por movimiento, ~7 tokens), adecuada para interaccion en tiempo real.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues no documentadas; la tarea es esencialmente simbolica (SAN + FEN).

## Casos de uso

- Simulacion de jugador humano para pruebas de motores: el adaptador permite generar partidas con un estilo humano realista de nivel club, util para evaluar motores contra oponentes no optimos en lugar de contra Stockfish.
- Analisis de estilo y errores: al comparar los movimientos predichos con los jugados por el jugador real, se pueden identificar patrones de error sistematicos y areas de mejora en su repertorio.
- Entrenamiento personalizado de ajedrecistas: un jugador de nivel similar puede practicar contra un oponente que reproduce su propio estilo de juego o el de un rival concreto.
- Investigacion en modelado de comportamiento: el adaptador sirve como caso de estudio de ajuste fino de bajo rango para capturar la distribucion de decisiones de un individuo con solo 39.852 ejemplos.
- Aplicaciones educativas: generar explicaciones o ejercicios basados en los errores tipicos de un jugador de nivel club, mostrando por que un movimiento concreto es suboptimo.
- Demostraciones interactivas en web: el enlace play.addisai.tech muestra un caso de uso de inferencia en tiempo real, aprovechando la latencia inferior a un segundo del adaptador.
- Generacion de datasets sinteticos de partidas humanas: las partidas simuladas pueden alimentar pipelines de entrenamiento o evaluacion de otros modelos de ajedrez.

## Benchmarks y rendimiento

La model card reporta exact-move accuracy sobre posiciones no vistas de las partidas mas recientes de 2026 de Biniyam:

| Modelo | Acierto del movimiento real | Posiciones evaluadas |
|---|---|---|
| Este adaptador | 40,0 % (118 de 295; intervalo del 95 %: 35-46 %) | 295 |
| Inkling 2 Mini base (16K tokens de razonamiento) | 6,8 % (4 de 59) | 60 (subconjunto) |
| Movimiento legal aleatorio | 6,5 % | no disponible |

El adaptador responde en menos de un segundo con unos 7 tokens generados, mientras que el modelo base tarda aproximadamente 71 segundos por movimiento cuando razona. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador ocupa 1,5 GB en disco y se aplica sobre el modelo base Inkling-2-Mini, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base, no documentado.
- Opciones de despliegue: la libreria indicada es PEFT, por lo que el despliegue natural es cargar el modelo base con transformers y aplicar el adaptador LoRA. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: menos de un segundo por movimiento con unos 7 tokens generados, segun la model card. No se especifica el hardware empleado para esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Play Biniyam (este adaptador) | LoRA rank 32 sobre Inkling-2-Mini | No disponible | 40,0 % exact-move accuracy | Apache 2.0 | Hugging Face (b1n1yam/play-biniyam-chess) |
| Inkling 2 Mini base | No disponible | 16K tokens de razonamiento (en evaluacion) | 6,8 % exact-move accuracy | No disponible | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Movimiento legal aleatorio | N/A | N/A | 6,5 % exact-move accuracy | N/A | N/A |

No se dispone de informacion sobre otros adaptadores o modelos comparables de imitacion de jugadores de ajedrez en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador imita a un unico jugador de unos 800 puntos de Elo, errores incluidos; no es un motor fuerte y no debe usarse como tal.
- El prompt debe reproducir exactamente el formato de entrenamiento (mensaje de sistema, mensaje de usuario con FEN, ultimos 20 medios movimientos y lista de movimientos legales en SAN); fuera de ese esquema el comportamiento no esta garantizado.
- La salida debe validarse contra la lista de movimientos legales y aplicar reintentos si el movimiento generado no es legal.
- El acierto exacto del 40,0 % tiene un intervalo de confianza del 95 % de 35 a 46 %, calculado sobre 295 posiciones; el modelo base se evaluo solo sobre 60 posiciones, lo que limita la comparacion.
- Riesgo de alucinacion: el modelo puede generar movimientos ilegales o notacion SAN mal formada, por lo que la validacion externa es obligatoria.
- Sesgos conocidos: no documentados en la informacion disponible, mas alla de la reproduccion del estilo y los errores del jugador imitado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini tiene su propia licencia no detallada en la informacion disponible y debe verificarse antes de produccion.
- Idiomas soportados no documentados; la tarea es simbolica y no depende del idioma natural.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/b1n1yam/play-biniyam-chess
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Demo interactiva: https://play.addisai.tech
