# jmclean/esp32-tiny-quest

## Resumen

ESP32 Tiny Quest game masters es un conjunto de dos redes neuronales muy pequenas desarrolladas por jmclean que actuan como "game master" del juego Tiny Quest, una aventura corta para el dispositivo M5Stack CoreS3 SE basado en ESP32-S3. Su proposito es adaptar la dificultad del juego al jugador en tiempo real: los jugadores debiles no son castigados y los fuertes no avanzan sin esfuerzo.

El modelo "Road" decide que carta de evento se reparte a continuacion (clasificacion sobre 26 cartas con 76 caracteristicas de entrada) y el modelo "Dragon" decide la intensidad del ataque del dragon en cada ronda (3 clases: contenerse, normal o a por todas). Ambos son perceptrones multicapa con activacion ReLU, con 7.322 y 1.059 pesos respectivamente, lo que suma unos 33 KB en coma flotante de 32 bits.

Es relevante porque demuestra que un modelo de IA de comportamiento adaptativo puede ejecutarse integramente en un microcontrolador con recursos extremadamente limitados, sin dependencias de frameworks pesados: los pesos se serializan en JSON y la inferencia son unas pocas operaciones de suma y producto. No es un LLM ni un transformer, sino tiny-ML tabular orientado a juego embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) con ReLU en capas ocultas |
| Parametros totales | 7.322 (Road) + 1.059 (Dragon) = 8.381 en total |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada tabular de 76 caracteristicas (Road) y 15 (Dragon) |
| Tipos de cuantizacion | no disponible (pesos publicados en coma flotante de 32 bits dentro de JSON) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | JSON (capas `l1`, `l2`, `out` con `w` y `b`) |

## Arquitectura y entrenamiento

El modelo Road es una red 76-48-48-26 (76 entradas, dos capas ocultas de 48 neuronas, 26 salidas) y el Dragon una red 15-24-24-3 (15 entradas, dos capas ocultas de 24 neuronas, 3 salidas). Las capas ocultas emplean ReLU. Las salidas del modelo Road son puntuaciones para las 26 cartas (ambush, merchant, shortcut, trap, stranger, storm, chest, rival, inn, wolves, river, shrine, fortune, cave, camp, troll, thief, blacksmith, tournament, fallen knight, champion, wyvern, treasure hunt, gambler, rival returns, traveller repays) y las del Dragon corresponden a hold back, usual y all out.

El entrenamiento se realizo de forma supervisada a partir de etiquetas generadas por Claude, que actuo como game master sobre situaciones extraidas de partidas simuladas: unas 4.000 situaciones de la fase de camino y 1.500 del combate contra el dragon, guiado por los objetivos del disenador recogidos en `aims.md`. El modelo Road aprende una distribucion de probabilidad sobre la siguiente carta y el Dragon una eleccion entre tres niveles de agresividad. Como ajuste adicional, en situaciones en las que el jugador encadenaba buenas tiradas sin racha negativa reciente, las etiquetas del Road se desplazaron hacia combates y cartas mas dificiles y se alejaron de las ayudas, porque las etiquetas originales hacian el camino demasiado facil para esos jugadores. El autor reporta que el modelo Road coincide con Claude en aproximadamente el 76 % de las decisiones sobre situaciones no vistas durante el entrenamiento.

## Capacidades

- Clasificacion tabular de la siguiente carta a repartir entre 26 clases a partir de 76 caracteristicas del estado de la partida.
- Seleccion de la intensidad del ataque del dragon entre 3 niveles a partir de 15 caracteristicas.
- Adaptacion dinamica de dificultad: reparte las cartas mas duras (champion, wyvern, treasure hunt, gambler) unas tres veces mas a menudo a jugadores fuertes y les concede aproximadamente una carta de ayuda menos por partida.
- Inferencia pura en CPU sobre arrays de `float` de 32 bits, ejecutable en un ESP32-S3 sin aceleradores externos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no procesa lenguaje).
- Capacidades especiales: ninguna adicional; no hay modo de razonamiento, vision ni audio.

## Casos de uso

- Ajuste de dificultad en tiempo real en un videojuego embebido: el modelo Road muestrea la siguiente carta segun las probabilidades calculadas acerca del estado del jugador, de modo que la dificultad evoluciona sin reglas escritas a mano; es adecuado porque su inferencia cabe en unos pocos kilobytes de RAM y no requiere GPU.
- Implementacion de game masters para juegos independientes con presupuesto computacional nulo: el modelo Dragon elige en cada ronda "hold back", "usual" o "all out" segun 15 caracteristicas de la pelea, reemplazando una tabla de dificultad fija por comportamiento aprendido.
- Prototipado de IA adaptativa en microcontroladores: el proyecto sirve como referencia para integrar tiny-ML en ESP32-S3 mediante un archivo JSON de pesos y un bucle de productos escalares en C o en JavaScript, lo que lo hace util en formacion sobre IA embebida.
- Educacion y talleres de IA explicable: al publicarse los pesos como JSON legible y los features como listas de numeros, se puede abrir la red, inspeccionar capas y comparar decisiones del modelo con las de un LLM usado como anotador, como hace el propio autor dentro del space de demostracion.
- Sustitucion de arboles de decision por etiquetas aprendidas en sistemas de dificultad dinamica: el flujo de entrenamiento (simulacion mas anotacion por un LLM) es replicable en otros juegos pequenos para producir tablas de comportamiento adaptativo de tres digitos de pesos.
- Demostraciones de juego en navegador: la demo en Hugging Face Spaces ejecuta el mismo modelo en JavaScript sin backend, lo que sirve como prueba de conceptos en charlas o articulos sobre modelos minimos y su porteabilidad a hardware fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de evaluacion reportado por el autor es el acuerdo del modelo Road con las etiquetas de Claude en aproximadamente el 76 % de las situaciones no vistas durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: nula; el modelo completo ocupa unos 33 KB en coma flotante de 32 bits y puede residir en flash o en RAM interna.
- GPU recomendadas: no aplica. El modelo esta disenado para ejecutarse en el ESP32-S3 del M5Stack CoreS3 SE, sin GPU.
- Cabe en GPU de consumo: si, en cualquier GPU, y tambien en CPU, microcontroladores y ejecucion en navegador; no es necesario ningun hardware acelerador.
- Opciones de despliegue: interpretes propios en C o JavaScript leyendo el JSON de pesos; la demo usa el space de Hugging Face ejecutado en navegador con `quest.js`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ESP32 Tiny Quest (Road + Dragon) | 8.381 en total | 76 y 15 caracteristicas tabulares | MIT | Hugging Face (repo y Space) | Especializado en un juego concreto, formato JSON |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas comparables publicadas junto a la informacion del modelo |

No se dispone de una comparativa rigurosa frente a otros modelos tiny-ML de juego embebido dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es de lenguaje ni multimodal; no genera texto ni comprende instrucciones, por lo que no debe esperarse comportamiento mas alla de la clasificacion tabular para la que fue entrenado.
- Las etiquetas provienen de un LLM (Claude) y no de jugadores humanos reales; introduce sesgos del anotador y de los objetivos del disenador codificados en `aims.md`.
- El acuerdo con Claude sobre datos no vistos cae al 76 %, por lo que parte de las decisiones diferira de lo que haria el anotador, especialmente fuera de la distribucion de las simulaciones.
- El modelo Road asigna probabilidades sobre 26 cartas, pero la aplicacion solo puede repartir las cartas elegibles en cada estado; si el estado del juego cambia mucho respecto a las situaciones de entrenamiento la distribucion resultante puede ser poco fiable.
- No se reportan evaluaciones con jugadores humanos ni estadisticas de equilibrio mas alla de las mencionadas (tres veces mas cartas duras, una carta de ayuda menos para jugadores fuertes).
- Licencia MIT: permite uso comercial con aviso de copyright y licencia; conviene revisar la politica del repositorio en caso de redistribucion junto al juego.
- No hay informacion sobre cuantizacion ni sobre comportamiento con pesos reducidos; si se comprimen los pesos a enteros de 8 bits habria que validar la misma tasa de acuerdo.
- El uso en produccion exigira fijar los valores de las 76 y 15 caracteristicas exactamente como los construyen `roadFeatures()` y `fury()` en `quest.js`, ya que no se documenta un formato de entrada alternativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmclean/esp32-tiny-quest
- Demo jugable en Hugging Face Spaces: https://huggingface.co/spaces/jmclean/esp32-tiny-quest-demo
- Objetivos del disenador (aims.md): https://huggingface.co/jmclean/esp32-tiny-quest/blob/main/aims.md
- Imagen de titulo del juego: https://huggingface.co/jmclean/esp32-tiny-quest/blob/main/title.png
- Imagen de cartas dificiles: https://huggingface.co/jmclean/esp32-tiny-quest/blob/main/new-cards.png
