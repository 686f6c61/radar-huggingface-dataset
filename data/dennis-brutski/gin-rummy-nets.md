# dennis-brutski/gin-rummy-nets

## Resumen

`dennis-brutski/gin-rummy-nets` es un conjunto de cuatro redes neuronales pequeñas (MLP con activación ReLU) entrenadas para jugar al gin rummy a dos jugadores, un juego de información imperfecta. El autor, Dennis Brutski, las publica como los pesos que utiliza su aplicación [Gin Rummy vs Local AI](https://github.com/dennis-brutski/gin-rummy-vs-llm), ubicados en `app/assets/net/` del repositorio. Dos redes eligen jugada (`net512-r1.bin` y `net1024-r4.bin`) y otras dos estiman las cartas ocultas del rival (`hand-deal.bin` y `hand-guess.bin`).

El interés de este repositorio no está en el tamaño —el mayor de los modelos ronda los 1,87 millones de pesos— sino en que documenta un pipeline completo de entrenamiento por auto juego y aprendizaje a partir de los valores hallados por búsqueda, con resultados medidos sobre 20.000 partidas. Es un caso práctico de cómo redes muy pequeñas, ejecutables en CPU, pueden superar a un bot basado en reglas y servir de base para un motor de búsqueda en juegos de cartas.

El formato de pesos es propietario (`GNN1`, little-endian, float32) y no emplea safetensors ni GGUF. La licencia es MIT y el repositorio no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP denso con activación ReLU entre capas (4 redes independientes) |
| Parametros totales | 672.928 (`net512-r1`), 1.869.984 (`net1024-r4`), 880.180 (`hand-deal`), 853.044 (`hand-guess`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es un vector de estado fijo, no una secuencia de tokens) |
| Tipos de cuantizacion | No disponible (pesos en float32 sin cuantizar) |
| Idiomas soportados | No aplica (modelo de juego, sin entrada ni salida de texto) |
| Licencia | MIT, Copyright (c) 2026 Dennis Brutski |
| Formato de pesos | Binario propietario `GNN1` (little-endian, float32) |

Dimensiones de cada red según la model card:

| Fichero | Función | Capas | Pesos |
|---|---|---|---|
| `net512-r1.bin` | Elige jugada (bots de nivel 1 y 2) | 640 → 512 → 512 → 160 | 672.928 |
| `net1024-r4.bin` | Elige jugada (bot de nivel 3, el más fuerte) | 640 → 1.024 → 1.024 → 160 | 1.869.984 |
| `hand-deal.bin` | Reparte manos probables del rival carta a carta, para la búsqueda de niveles 2 y 3 | 1.153 → 512 → 512 → 52 | 880.180 |
| `hand-guess.bin` | Probabilidad de que el rival tenga cada carta | 1.100 → 512 → 512 → 52 | 853.044 |

## Arquitectura y entrenamiento

Las cuatro redes son perceptrones multicapa densos con activación ReLU entre capas y salida de 160 unidades para las redes de selección de jugada y de 52 para las de estimación de mano (una por carta de la baraja). La entrada es un vector de estado codificado según los layouts definidos en el repositorio (`engine/lib/src/bots/net_layout.dart` para las redes de jugada y `engine/lib/src/guess_layout.dart` para las de estimación). En la selección de jugada solo se consideran movimientos legales. El formato `GNN1` almacena, en little-endian, la firma de cuatro letras, un uint32 con el número de capas y, por capa, uint32 de salidas, uint32 de entradas, los pesos fila a fila y los sesgos, todo en float32.

El entrenamiento se describe con detalle en la model card y en `docs/training/2026-12-learning-from-search.md` del repositorio. `net512-r1` partió de [gin-rummy-mlp](https://huggingface.co/dennis-brutski/gin-rummy-mlp), mejoró mediante auto juego y después aprendió de los valores que encontró la búsqueda en 18.000 partidas. `net1024-r4` es una copia más ancha de la anterior tras tres rondas adicionales de 18.000 partidas. `hand-guess` se entrenó con 75.000 partidas de bots de estilos mixtos, y `hand-deal` con 75.000 partidas de `net512-r1` y 20.000 contra otros cinco bots de gin rummy. No se menciona uso de RLHF ni DPO; el mecanismo de mejora es auto juego más destilación de valores de búsqueda.

## Capacidades

- Selección de jugada en gin rummy a dos jugadores: `net512-r1` y `net1024-r4` eligen entre movimientos legales dado el estado de la mano y la mesa.
- Estimación de información oculta: `hand-guess` devuelve, para cada una de las 52 cartas, la probabilidad de que la tenga el rival.
- Muestreo de manos del rival: `hand-deal` genera repartos plausibles carta a carta, que alimentan la búsqueda de los bots de nivel 2 y 3.
- Integración con búsqueda: los bots de nivel 2 y 3 juegan sus mejores jugadas contra manos generadas por `hand-deal`, lo que los hace más fuertes que las redes por separado.
- Inferencia sin búsqueda: una sola pasada por jugada, suficiente para los bots de nivel 1 y 2.
- No dispone de generación de texto, razonamiento en lenguaje natural, código, matemáticas, visión, audio, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Bot local para aplicación de escritorio o móvil: los cuatro ficheros pesan menos de 2 MB en total y se ejecutan en CPU, por lo que encajan en el bundle de una app (como hace `Gin Rummy vs Local AI`) sin dependencias de GPU ni de runtime de inferencia externo.
- Oponente de dificultad escalonada: `net512-r1` para niveles 1 y 2 y `net1024-r4` para el nivel 3 permiten ofrecer tres niveles de dificultad con dos redes de jugada y una misma interfaz de inferencia.
- Motor de búsqueda en juegos de información imperfecta: `hand-deal` y `hand-guess` sirven para construir un determinizador de manos (muestreo de mundos consistentes) que alimente un search tipo expectimax o MCTS sobre el juego real.
- Evaluación de bots de cartas: el repositorio documenta protocolos de 20.000 partidas (10.000 en un caso) frente a bots de referencia, útiles como banco de pruebas para comparar agentes propios contra una línea base publicada.
- Investigación sobre destilación de búsqueda: el pipeline descrito (auto juego, luego aprendizaje de los valores hallados por búsqueda en 18.000 partidas por ronda) es replicable con estas redes como punto de partida para estudiar la mejora por destilación en juegos de cartas.
- Enseñanza de redes pequeñas para juegos: con 640 entradas y 160 salidas, las redes son lo bastante pequeñas para inspeccionar pesos, medir ablaciones y comparar arquitecturas en un entorno académico sin recursos de GPU.
- Análisis de probabilidades de mano: `hand-guess` puede exponerse en la interfaz (la model card menciona que la app muestra esas probabilidades mediante un ajuste) como ayuda visual o para depurar el comportamiento del bot.

## Benchmarks y rendimiento

Resultados publicados en la model card, sin búsqueda, una pasada por jugada:

| Red | Oponente | Victorias | Partidas |
|---|---|---|---|
| `net512-r1` | Careful (bot basado en reglas del repositorio) | 64,9% ± 0,9 | 10.000 |
| `net1024-r4` | Careful | 67,0% ± 0,7 | 20.000 |
| `net1024-r4` | `net512-r1` | 55,1% ± 0,7 | 20.000 |

La model card indica que los bots de nivel 2 y 3 de la aplicación añaden una búsqueda sobre manos repartidas por `hand-deal` y son más fuertes que las redes por separado, pero no se publican cifras concretas para esas variantes con búsqueda.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB por red en float32 (el mayor, `net1024-r4`, tiene 1.869.984 pesos, unos 7,5 MB); las cuatro redes juntas ocupan menos de 20 MB.
- GPU recomendadas: ninguna en particular; el modelo está pensado para ejecutarse en CPU. Cualquier GPU, incluida una iGPU o una RTX 4090, es sobrada.
- Cabe en cualquier GPU de consumo y en microcontroladores con suficiente memoria; no requiere aceleración.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. El motor de referencia es el del repositorio `gin-rummy-vs-llm`, que lee los ficheros con `NetWeights`; en Dart/Flutter la app los carga desde `app/assets/net/`.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño de las redes (dos capas ocultas de 512 o 1.024 unidades) se espera latencia de microsegundos a milisegundos por jugada en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `dennis-brutski/gin-rummy-nets` | MLP para gin rummy (4 redes) | 672.928 a 1.869.984 por red | No aplica (vector de estado) | 64,9%–67,0% vs bot de reglas; 55,1% entre redes | MIT | Hugging Face y GitHub |
| `dennis-brutski/gin-rummy-mlp` | MLP predecesor para gin rummy | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| Bot "Careful" del repositorio | Basado en reglas | 0 (sin pesos) | No aplica | Pierde 64,9%–67,0% frente a las redes | MIT (mismo repositorio) | GitHub |

No se han identificado en la información proporcionada otros modelos públicos comparables de gin rummy con pesos abiertos.

## Limitaciones y advertencias

- Dominio muy restringido: las redes solo son válidas para gin rummy a dos jugadores con la codificación de entrada definida en el repositorio; no son reutilizables para otros juegos ni tareas sin reentrenar.
- Formato propietario: los ficheros `GNN1` no se cargan con bibliotecas estándar (safetensors, ONNX, GGUF); requieren el lector `NetWeights` del proyecto o una implementación propia del formato.
- Sin cuantización documentada: los pesos están en float32 y no se ofrecen versiones reducidas; el impacto en fuerza de una eventual cuantización no está medido.
- Sesgos de entrenamiento: las redes se entrenaron contra bots concretos (Careful, `net512-r1` y cinco bots adicionales), por lo que su comportamiento frente a oponentes humanos o estrategias no representadas en esos datos no está evaluado.
- Riesgo de explotación: al ser redes pequeñas entrenadas por auto juego, cabe la posibilidad de estrategias explotables no detectadas en los benchmarks publicados; no hay evaluación contra jugadores humanos.
- Licencia MIT: permite uso comercial y modificación con atribución; no hay restricciones adicionales conocidas, pero el aviso de copyright debe conservarse.
- Sin soporte de texto ni de instrucciones: no debe tratarse como un modelo de lenguaje; no hay pipeline, tokenizador ni API conversacional.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de mantenimiento o soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dennis-brutski/gin-rummy-nets
- Modelo predecesor: https://huggingface.co/dennis-brutski/gin-rummy-mlp
- Repositorio de la aplicación y el motor: https://github.com/dennis-brutski/gin-rummy-vs-llm
- Documentación de entrenamiento: https://github.com/dennis-brutski/gin-rummy-vs-llm/blob/master/docs/training/2026-12-learning-from-search.md
- Layout de entradas de las redes de jugada: `engine/lib/src/bots/net_layout.dart` (en el repositorio anterior)
- Layout de entradas de las redes de estimación de mano: `engine/lib/src/guess_layout.dart` (en el repositorio anterior)
