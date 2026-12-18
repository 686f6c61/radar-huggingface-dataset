# AdityaKhowal/PolyTopia-inkling-mini-2-v2

## Resumen

PolyTopia-inkling-mini-2-v2 es un ajuste fino por refuerzo (RL) del modelo base thinkingmachines/Inkling-2-Mini-Base, especializado en jugar a Polytopia, el juego de estrategia por turnos de Midjiwan. Lo desarrolla el usuario AdityaKhowal y se publica como un "model delta" en formato safetensors (0,7 GB de repositorio), lo que sugiere que almacena la diferencia de pesos respecto al modelo base en lugar de una copia completa. El modelo se distribuye en dos variantes nativas, Mixed y Water, pensadas para elegirse antes de cada partida.

El problema que resuelve es la política de juego: dado un estado de tablero, selecciona movimientos legales del motor y los ordena de forma voraz (greedy), enmascarando las casillas no visibles. La relevancia actual reside en que demuestra que un modelo de lenguaje pequeño puede convertirse en un agente de juego competitivo mediante RL con recompensas de partida, superando a su predecesor Summit en cinco de seis tipos de mapa y multiplicando por más de seis el rendimiento en Water World (39,2 % frente a 6,4 %).

No se dispone de datos sobre arquitectura interna, número de parámetros, longitud de contexto ni licencia en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base pertenece a thinkingmachines; se menciona "mixture-of-experts" en los tags, sin detalle de capas ni configuración) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo opera sobre descripciones de movimientos y estados de juego, no sobre texto libre) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model delta sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base thinkingmachines/Inkling-2-Mini-Base. Los tags indican "mixture-of-experts" y "model-delta", pero la model card no detalla la arquitectura interna, el número de expertos ni la configuración de capas. El tamaño del repositorio (0,7 GB) es coherente con un delta de pesos y no con un modelo completo.

El entrenamiento combina dos enfoques según la variante. La versión Summit (v1) utilizó preferencias de estrategia supervisadas para mapas Lakes de 14×14 en modo Perfection. La versión V2 Mixed se entrenó con recompensas de partida (game rewards) en múltiples configuraciones, y V2 Water es un especialista dedicado a Water World. La evaluación se realizó sobre paneles de test congelados, con ambos asientos jugados contra el oponente NPC "Crazy", cubriendo los modos Perfection, Domination y Might, tamaños 11, 14, 16 y 18, y 12 tribus. El autor advierte que, al haber cambiado varios aspectos del modelo y del codificador, la comparación no aísla el efecto causal del RL. En la versión V2 se enmascaran las casillas no vistas y se ordenan los movimientos legales del motor de forma voraz.

## Capacidades

- Juego de Polytopia en un jugador contra el NPC integrado "Crazy", en los modos Perfection, Domination y Might.
- Cobertura de seis tipos de mapa: Dryland, Lakes, Continents, Archipelago, Water World y Pangea.
- Especialización en Water World mediante la variante V2 Water.
- Ordenación de movimientos legales del motor (ranking greedy) con enmascaramiento de casillas no visibles.
- Exploración de ruinas: en posiciones donde Water70 exploraba inmediatamente 1 de 106 veces, V2 Water lo hizo 59 veces.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, tool calling ni razonamiento multi-paso fuera del dominio del juego.

## Casos de uso

- Agente de juego para Polytopia: el modelo actúa como política de decisión que recibe el estado del tablero y devuelve un movimiento legal ordenado, adecuado para partidas contra el NPC Crazy en los seis tipos de mapa.
- Investigación en RL aplicado a juegos: sirve como punto de partida para estudiar cómo las recompensas de partida moldean preferencias de estrategia (por ejemplo, la exploración temprana de ruinas) en un entorno de estrategia por turnos.
- Evaluación de transferencia entre mapas: el modelo permite medir cómo una política entrenada en múltiples configuraciones generaliza a mapas no vistos, con resultados documentados por tipo de mapa.
- Benchmark de agentes de juego: los paneles de 864 y 576 partidas con semillas fijas y ambos asientos ofrecen una referencia reproducible para comparar políticas.
- Especialista en Water World: la variante V2 Water puede desplegarse en escenarios centrados en mapas acuáticos, donde mejora en +21,9 puntos porcentuales respecto a Water70.
- Análisis de decisiones individuales: los archivos de resultados por partida (results.csv, exploration.csv, decision.csv) permiten auditar decisiones concretas y reproducir partidas desde una semilla y un asiento dados.

## Benchmarks y rendimiento

Resultados contra el oponente Crazy (cada política juega ambos asientos con las mismas semillas y emparejamientos de tribus):

| Test | Mapas | Summit v1 | Especialista previo o generalista | V2 |
|---|---:|---:|---:|---:|
| Seis terrenos | 432 | 430/864 (49,8 %) | Stake49: 436/864 (50,5 %) | Mixed: 458/864 (53,0 %) |
| Water World | 288 | 37/576 (6,4 %) | Water70: 100/576 (17,4 %) | Water: 226/576 (39,2 %) |

Diferencias con intervalos de confianza al 95 % (bootstrap emparejado por mapa): Mixed frente a Stake49, +2,5 puntos (+0,12 a +4,98); Water frente a Water70, +21,9 puntos (+17,9 a +26,0). Frente a Summit: +32,8 puntos en Water World (+29,0 a +36,5) y +3,2 puntos en seis terrenos (-0,8 a +7,2).

Transferencia de V2 Mixed por tipo de mapa (144 partidas por mapa):

| Tipo de mapa | Summit v1 | V2 Mixed | Cambio en victorias |
|---|---:|---:|---:|
| Dryland | 48/144 | 63/144 | +15 |
| Lakes | 105/144 | 107/144 | +2 |
| Continents | 99/144 | 105/144 | +6 |
| Archipelago | 71/144 | 73/144 | +2 |
| Water World | 5/144 | 24/144 | +19 |
| Pangea | 102/144 | 86/144 | −16 |

Por modo (sobre 288 partidas cada uno): Perfection 145 (Summit) frente a 161 (V2 Mixed); Domination 147 frente a 147; Might 138 frente a 150. Mixed ganó 36 partidas más saliendo primero y perdió 8 saliendo segundo.

Cuatro generaciones sobre inicios idénticos:

| Test | Base | Crest | Summit v1 | V2 |
|---|---:|---:|---:|---:|
| Easy · Lakes | 0/12 | 12/12 | 12/12 | 12/12 |
| Hard · Lakes | 0/240 | 205/240 | 219/240 | 218/240 |
| Crazy · Lakes | 0/48 | 30/48 | 37/48 | 37/48 |
| Crazy · seis terrenos | 0/144 | 66/144 | 77/144 | 87/144 |
| Crazy · Water World | 0/144 | 9/144 | 9/144 | 60/144 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,7 GB en safetensors, pero al ser un model delta requiere cargar el modelo base thinkingmachines/Inkling-2-Mini-Base, cuyo tamaño no se especifica.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles. El único dato operativo es que las partidas que seguían en curso en el turno 100 se contabilizaron como no victorias y se marcaron en las columnas de tope; ambas políticas de agua alcanzaron el tope dos veces.

## Comparativa con modelos similares

| Modelo | Rol | Water World | Seis terrenos | Licencia |
|---|---|---:|---:|---|
| Base (Inkling-2-Mini-Base sin ajuste) | Modelo base | 0/144 | 0/144 | no disponible |
| Crest | Generación previa | 9/144 | 66/144 | no disponible |
| Summit v1 (Inkling-2-Mini-Base-Polytopia) | Generación previa | 37/576 (6,4 %) | 430/864 (49,8 %) | no disponible |
| Stake49 | Generalista previo | no disponible | 436/864 (50,5 %) | no disponible |
| Water70 | Especialista previo en agua | 100/576 (17,4 %) | no disponible | no disponible |
| PolyTopia-inkling-mini-2-v2 | Modelo actual | 226/576 (39,2 %) | 458/864 (53,0 %) | no disponible |

## Limitaciones y advertencias

- No se han probado oponentes humanos; todos los resultados son contra el NPC integrado Crazy.
- El modelo es un delta: requiere el modelo base thinkingmachines/Inkling-2-Mini-Base para funcionar, y su licencia no está indicada, por lo que el uso comercial queda sin determinar.
- La comparación con Summit v1 se añadió de forma retrospectiva y no aísla el efecto causal del RL, ya que cambiaron el modelo y el codificador.
- V2 Mixed empeoró en Pangea (−16 victorias) y las ganancias en Lakes, Continents y Archipelago son pequeñas.
- Las comprobaciones de Easy y Crazy en Lakes son muestras pequeñas (12 y 48 partidas).
- Las comparaciones por subgrupo (modo, orden de salida) son descriptivas y no inferenciales.
- El resultado del modelo base (0/144) depende del prompt concreto y de la interfaz de movimientos legales construida a mano.
- El test de exploración de ruinas mide preferencias sobre tableros alcanzados por Water70 y no cuantifica cuántas victorias provoca ese comportamiento.
- El modelo está limitado al dominio de Polytopia (versión de juego 124, lógica 28) y no se documentan capacidades fuera del juego.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdityaKhowal/PolyTopia-inkling-mini-2-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Versión anterior (Summit v1 y resultados archivados): https://huggingface.co/AdityaKhowal/Inkling-2-Mini-Base-Polytopia
- Resultados por partida (results.csv), exploración (exploration.csv) y decisión (decision.csv): referenciados en la model card del repositorio.
