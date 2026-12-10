# GoodStartLabs/good-settler

## Resumen

Good Settler es un agente de IA para partidas de 4 jugadores al juego de mesa Catan, desarrollado por Good Start Labs. No es un modelo de lenguaje: es una red neuronal de refuerzo (reinforcement learning) de 4.558.735 parámetros entrenada para jugar partidas completas, incluyendo el protocolo estructurado de comercio entre jugadores. El autor lo presenta como el agente de Catan a 4 jugadores más fuerte que juega el juego completo con intercambios entre jugadores.

El modelo combina un cuerpo transformer de 4 capas y anchura 192 que opera sobre 78 tokens (54 intersecciones, 19 hexágonos, 4 asientos y 1 token global), con un sesgo de atención basado en la adyacencia del tablero, y una memoria GRU de 256 unidades por asiento que se mantiene durante toda la partida. La entrada son 1147 flotantes (1084 de observación del asiento que actúa más 63 características estructurales) y la salida son 286 logits de acción más un valor escalar en [-1, 1].

Es relevante porque aborda un problema poco cubierto: la negociación multiagente en un juego de información imperfecta con recursos, y lo hace con un modelo minúsculo (18 MB en float32) ejecutable en CPU. El autor reporta un pico de 1670 de rating (Platino I) en partidas clasificatorias a 4 jugadores en Colonist.io, con las pesas liberadas jugando como política pura (argmax, sin búsqueda).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas con sesgo de atención por adyacencia del tablero + memoria GRU por asiento |
| Parametros totales | 4.558.735 (float32, 18 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia fija de 78 tokens) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

El cuerpo del modelo es un transformer de 4 capas, anchura 192 y 6 cabezas que procesa una secuencia de 78 tokens: 54 intersecciones del tablero, 19 hexágonos, 4 asientos y 1 token global. La atención incorpora un sesgo basado en la adyacencia del tablero, de modo que la geometría del mapa condiciona directamente qué tokens se atienden. A esto se suma una GRU de 256 unidades por asiento que se arrastra durante toda la partida, lo que da al agente memoria de las acciones y del estado negociador de cada jugador. Las cabezas son una política lineal sobre 286 acciones y puntuaciones acotadas para objetivos de población, ciudad, camino y ladrón, más un MLP de valor.

La entrada son 1147 flotantes: una observación de 1084 dimensiones del asiento que actúa más 63 características estructurales derivadas de ella. Las 286 acciones cubren colocación, construcción, dados, descartes, ladrón y robos, comercio con banco y puerto, cartas de desarrollo y un protocolo estructurado de comercio jugador a jugador (componer oferta, abrirla a la mesa, aceptar o rechazar, confirmar pareja). El entrenamiento se realizó con el pipeline propietario de auto-investigación de Good Start Labs; el repo incluye un script de ajuste fino por PPO de autojuego en CPU (`train/finetune.py`) que parte de estas pesas. No se detalla el número de tokens ni la composición del dataset.

## Capacidades

- Juego completo de Catan base a 4 jugadores: colocación inicial, tirada de dados, producción, descartes, construcción y victoria a 10 puntos.
- Comercio estructurado entre jugadores: composición de ofertas, apertura a la mesa, aceptación o rechazo y confirmación de pareja.
- Gestión de comercio con banco y puertos, cartas de desarrollo y movimiento del ladrón con robos.
- Memoria de partida por asiento mediante GRU, lo que permite razonar sobre el estado acumulado de cada oponente.
- Política pura argmax sin búsqueda (no hay MCTS ni decodificación especulativa).
- Capa opcional de reglas online (`rules="online"`) que restringe las acciones legales para acercarse al entorno clasificatorio de Colonist.io.
- No soporta tool calling, agentes de propósito general, visión, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Evaluación de agentes de juego: servir de referencia fuerte y reproducible para medir el rendimiento de nuevos bots de Catan, dado que el modelo gana 50 de 50 partidas contra tres jugadores aleatorios legales.
- Investigación en negociación multiagente: el protocolo estructurado de ofertas y aceptaciones permite estudiar dinámicas de comercio en juegos de información imperfecta con un modelo de 18 MB.
- Auto juego y ajuste fino: el script PPO incluido permite continuar el entrenamiento en CPU durante minutos y comparar iteraciones con las pesas base.
- Simulación de partidas para análisis de estrategia: el motor C++ incluido y la CLI `good-settler-selfplay` permiten generar grandes volúmenes de partidas para estudiar aperturas, rutas de construcción y patrones de comercio.
- Benchmark de motores de reglas: la capa `rules="online"` y las diferencias documentadas respecto a las reglas estándar sirven para validar implementaciones de motores de Catan.
- Docencia y divulgación: un agente de refuerzo pequeño y ejecutable en CPU es un ejemplo práctico de transformer aplicado a un juego de mesa con estado estructurado y memoria recurrente.
- Pruebas de robustez de clientes online: el agente puede usarse para estresar clientes de Colonist.io o similares con partidas completas a 4 jugadores.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| 1 Good Settler vs 3 jugadores aleatorios legales, 50 partidas | 50 victorias (IC 95 %: 0,93-1,00) |
| 4 Good Settlers, 100 partidas | Victorias por asiento 30 / 28 / 24 / 18; el IC 95 % de cada asiento incluye el 25 % |
| Acciones ilegales, con y sin capa de reglas | ninguna |
| Rating clasificatorio en Colonist.io (4 jugadores) | pico de 1670 (Platino I); #53 en Nueva York, #604 en Estados Unidos, #1.559 global |
| Autojuego con capa online, 300 partidas | ofertas por partida bajan de 29,8 a 15,8; intercambios completados de 11,5 a 8,9 |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el modelo pesa 18 MB en float32 y la memoria GRU por asiento es de 256 unidades, por lo que la huella es mínima.
- GPU recomendadas: no requiere GPU; el autor indica que el ajuste fino por PPO se ejecuta en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU sin problemas.
- Opciones de despliegue: paquete Python `goodsettler` instalable desde el repositorio de GitHub, con motor C++ compilado en Linux y macOS, codificadores, modelo y CLI `good-settler-selfplay`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de Catan a 4 jugadores con comercio entre jugadores. El autor afirma que, según su conocimiento, es el agente más fuerte que juega el juego completo con intercambios entre jugadores, pero no se aportan comparaciones con otros agentes publicados. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Solo cubre el juego base: 4 jugadores, 10 puntos de victoria, tablero y piezas estándar.
- El motor incluido sigue las reglas estándar con diferencias documentadas: si el banco no puede pagar a todos los acreedores de un recurso, nadie lo recibe aunque solo haya un jugador acreedor; el protocolo de comercio es estructurado (una oferta abierta a la vez, aceptar o rechazar, sin contraofertas); la partida termina en el momento en que un jugador alcanza 10 puntos.
- Política argmax pura, sin búsqueda, lo que limita la calidad frente a agentes con MCTS u otras técnicas de planificación.
- Sin chat ni lenguaje natural: no negocia mediante mensajes, y el comercio es una fortaleza contra bots, no una negociación a nivel humano.
- El código del repositorio de GitHub es privado por ahora; solo las pesas son públicas, lo que limita la reproducibilidad completa del pipeline de entrenamiento.
- El pico de rating se alcanzó con límites de comercio que la capa `rules="online"` reproduce solo en parte, y las partidas se jugaron a través de un cliente online que gestionaba contraofertas, tiempos de turno y mensajes de chat no incluidos en esta versión.
- Riesgo de alucinación no aplicable al no ser un modelo generativo de texto; el riesgo principal es de sobreajuste a las dinámicas de Colonist.io y a los bots de entrenamiento.
- Licencia Apache-2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GoodStartLabs/good-settler
- Repositorio de código (privado por ahora): https://github.com/GoodStartLabs/good-settler
- Documentación de layouts de acciones en el repo: `docs/` del repositorio de GitHub
- Gráfico de rating en Colonist.io: https://huggingface.co/GoodStartLabs/good-settler/resolve/main/assets/rating.png
