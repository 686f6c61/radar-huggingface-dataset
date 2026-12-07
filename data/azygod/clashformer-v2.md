# azygod/clashformer-v2

## Resumen

ClashFormer v2 es una red neuronal de 9,28 millones de parámetros entrenada íntegramente desde cero para jugar partidas 1v1 de Clash Royale. La desarrolla el usuario azygod y se publica bajo licencia Apache 2.0 en Hugging Face. El modelo cubre las 132 cartas base jugables (más 41 evoluciones, 173 identificadores en tiempo de ejecución) y 127 mazos meta reales de alto ladder, y se distribuye como pesos de PyTorch junto con el código de arquitectura y los catálogos de cartas y mazos.

El problema que aborda es el de la IA para juegos de estrategia en tiempo real con información parcial: en lugar de memorizar identificadores de carta, el modelo codifica cada unidad a partir de sus atributos físicos (elixir, puntos de vida, daño por segundo, número de unidades, alcance, velocidad, objetivo aéreo o terrestre, splash, etc.) combinados con un embedding residual aprendido. Sobre esa representación monta un transformer de 7 capas con codificador espacial ResNet de 18×34 y cabezas de política factorizadas.

Es relevante ahora porque demuestra que es posible entrenar un agente competitivo de Clash Royale en una única GPU de consumo profesional (una NVIDIA Tesla T4 de 16 GB) con un pipeline de dos etapas: imitación offline seguida de self-play con PPO y curriculum de búsqueda. El checkpoint principal ocupa unos 36 MB en `.pt` y la inferencia en fp16 requiere aproximadamente 2-3 GB de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Pre-Norm de 7 capas (d_model=288, 8 cabezas, d_ff=1152) con codificador/decodificador espacial ResNet 18×34 (map_ch=112) y cabezas de política factorizadas |
| Parámetros totales | 9.281.044 (9,28 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera sobre estados de partida, no sobre secuencias de texto) |
| Tipos de cuantización | No disponible (se distribuye checkpoint `.pt`; la model card menciona inferencia en fp16) |
| Idiomas soportados | No disponible (modelo de juego, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`v2_stage2_best.pt`, `v2_stage1_best.pt`, `v1_stage2_best.pt`) |

## Arquitectura y entrenamiento

La arquitectura combina cuatro bloques. Un codificador de atributos de carta que proyecta un vector de 24 dimensiones de estadísticas físicas más un embedding residual aprendido sobre 173 identificadores en tiempo de ejecución. Un backbone transformer Pre-Norm de 7 capas sobre entidades, mano y ciclo de oponente, con dimensión de modelo 288, 8 cabezas de atención y feed-forward de 1152. Un codificador/decodificador espacial ResNet que procesa mapas de ocupación y puntos de vida de 18×34 con 112 canales. Y una cabeza de política factorizada con máscara de acciones legales: primero elige ranura de carta en la mano (0 a 3, más 4 para NO-OP) y después una distribución de colocación condicionada a la carta sobre 612 celdas (18×34). Incorpora además cabezas auxiliares para estimación de valor de partida (probabilidad de victoria con tanh) y regresión del elixir oculto del oponente.

El entrenamiento tiene dos etapas. La etapa 1 es imitación offline sobre 1.800.025 transiciones de entrenamiento y 120.678 de validación del dataset `azygod/clash-royale-aligned-replays`, durante 5 épocas (unos 148,5 minutos en una Tesla T4). Los mejores resultados de validación (época 4) fueron: pérdida 4,0152, precisión de elección de carta 58,8%, top-1 de colocación en 612 celdas 23,8% y top-5 56,7%, error medio de colocación 4,24 celdas, precisión de signo del valor 55,0% y error absoluto medio del elixir oculto del oponente de 0,54 elixires. La etapa 2 aplica self-play con PFSP (prioritized fictitious self-play) y PPO con curriculum de búsqueda sobre 506.880 pasos de entorno, con un 50% de mazos meta validados y un 50% de mazos aleatorios legales, enfrentándose a RandomLegalBot, HeuristicBot, un LookaheadSearchBot en C++ de 30 ticks, el modelo congelado de la etapa 1 y una bolsa PFSP de snapshots históricos. Opcionalmente se puede añadir búsqueda lookahead de 1 ply con rollouts de 35 ticks en el simulador C++.

## Capacidades

- Juego 1v1 de Clash Royale sobre las 132 cartas base y 41 evoluciones (173 identificadores en tiempo de ejecución).
- Selección de carta de la mano con máscara de acciones legales (4 ranuras más NO-OP).
- Colocación espacial de cartas sobre una rejilla de 612 celdas (18×34).
- Estimación de probabilidad de victoria mediante cabeza de valor (tanh).
- Estimación del elixir oculto del oponente mediante cabeza de regresión auxiliar.
- Generalización a cartas no vistas previamente gracias a la codificación por atributos físicos en lugar de por identificador.
- Búsqueda lookahead opcional de 1 ply combinando priors de política y estimaciones de valor con rollouts del simulador.
- No dispone de capacidades de generación de texto, código, matemáticas, visión, audio ni tool calling: es un agente de juego, no un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por refuerzo para juegos de información parcial: el modelo sirve como banco de pruebas reproducible de un pipeline imitación + PPO + PFSP sobre una única GPU T4, con logs de entrenamiento por época y por actualización incluidos en el repositorio.
- Entrenamiento de bots de Clash Royale para simuladores o entornos de investigación: el checkpoint `v2_stage2_best.pt` actúa como oponente de referencia con una tasa de victoria del 85% frente a RandomBot y del 75% frente a HeuristicBot.
- Evaluación comparativa de agentes: el repositorio incluye el baseline `v1_stage2_best.pt` (6,72 M) y los checkpoints de etapa 1 y etapa 2, lo que permite medir la contribución de la imitación offline y del self-play PPO de forma aislada.
- Construcción de una interfaz jugable o arena de IA: la model card menciona una UI de arena interactiva; el modelo puede integrarse en un front-end que consulte la política en cada turno.
- Estudio de representaciones por atributos frente a identificadores: al codificar cartas por estadísticas físicas, permite analizar la transferencia a cartas o evoluciones nuevas sin reentrenamiento.
- Docencia y divulgación sobre RL: el tamaño reducido (9,28 M de parámetros, checkpoint de unos 36 MB) y la VRAM de 2-3 GB en fp16 hacen viable ejecutar y modificar el modelo en portátiles con GPU modesta.
- Investigación sobre estimación de información oculta: la cabeza de regresión del elixir del oponente es un ejemplo concreto de modelado de estado latente en juegos con información imperfecta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre 60 parejas de mazos fijas (30 aleatorias con todas las cartas y 30 meta validadas de alto ladder); los benchmarks con búsqueda usan 30-40 partidas.

| Modelo | vs RandomBot | vs HeuristicBot | vs LookaheadSearchBot | vs v1 Stage 2 (6,72 M) | vs v2 Stage 1 |
|---|---:|---:|---:|---:|---:|
| `v1_stage2_best.pt` (6,72 M PPO) | — | 63,3% (38V-22D) | — | 50,0% | — |
| `v2_stage1_best.pt` (9,28 M offline) | 80,0% (48V-12D) | 68,3% (41V-19D) | — | — | 50,0% |
| `v2_stage2_best.pt` (9,28 M PFSP PPO) | 85,0% (51V-8D-1E) | 75,0% (45V-15D) | 45,0% (18V-22D) | 73,3% (44V-16D) | 66,7% (40V-20D) |
| `v2_stage2_best.pt` + lookahead 1 ply | — | 93,3% (28V-2D) | 66,7% (20V-10D) | — | — |

Métricas de validación de la etapa 1 (mejor época, la 4): pérdida 4,0152, precisión de elección de carta 58,8%, top-1 de colocación 23,8%, top-5 56,7%, error medio de colocación 4,24 celdas, precisión de signo del valor 55,0% y MAE de elixir oculto 0,54.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en fp16 según la model card; el checkpoint pesa unos 36 MB.
- GPU de entrenamiento utilizada: una NVIDIA Tesla T4 de 16 GB; la etapa 1 completa 5 épocas en unos 148,5 minutos.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para inferencia; T4, RTX 3060 o superiores para reentrenamiento; A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 4 GB o más de VRAM en fp16 (por ejemplo GTX 1650, RTX 3050 en adelante).
- Opciones de despliegue: PyTorch nativo con `model_arch.py` y `config.json`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo indica que la búsqueda lookahead usa rollouts de 35 ticks en un simulador C++ y que el LookaheadSearchBot de referencia opera a 30 ticks.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClashFormer v2 (este modelo) | 9,28 M | No aplica | 85% vs RandomBot; 75% vs HeuristicBot; 66,7% vs LookaheadSearchBot con lookahead 1 ply | Apache 2.0 | Hugging Face (`azygod/clashformer-v2`) |
| ClashFormer v1 | 6,72 M | No aplica | 63,3% vs HeuristicBot; 50,0% vs v2 Stage 2 | Apache 2.0 (presumible, mismo autor) | Incluido en el mismo repositorio (`v1_stage2_best.pt`) |
| ClashFormer v2 Stage 1 (ablación) | 9,28 M | No aplica | 80,0% vs RandomBot; 68,3% vs HeuristicBot; 50,0% vs v2 Stage 2 | Apache 2.0 | Incluido en el mismo repositorio (`v2_stage1_best.pt`) |

No se dispone de información sobre otros agentes de Clash Royale comparables publicados con licencia abierta.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como no verificados; las partidas de evaluación son 60 (o 30-40 con búsqueda), una muestra pequeña sujeta a alta varianza.
- El modelo solo funciona dentro del simulador para el que fue entrenado; no interactúa con el cliente oficial de Clash Royale ni con la API del juego.
- La precisión de colocación top-1 en la etapa 1 es del 23,8%, lo que indica que la política base comete errores frecuentes de posicionamiento sin búsqueda.
- El rendimiento frente a LookaheadSearchBot sin búsqueda adicional cae al 45,0% (por debajo del 50%), por lo que el agente pierde contra oponentes con búsqueda si no se le añade el lookahead de 1 ply.
- Sesgos conocidos: no documentados; al entrenarse con replays alineados al simulador y mazos meta de alto ladder, puede estar sesgado hacia esos estilos de juego y rendir peor con composiciones atípicas.
- Riesgo de sobreajuste al simulador: los resultados no garantizan transferencia al juego real, cuyas reglas, temporización y emparejamientos pueden diferir.
- El modelo no procesa lenguaje natural ni tiene capacidades multilingües; no debe evaluarse con métricas de LLM.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución, pero el autor no ofrece garantías ni soporte; conviene revisar los términos del dataset de replays por separado.
- La model card está truncada en la información proporcionada (el bloque de quickstart queda incompleto), por lo que los detalles exactos de la API de inferencia deben consultarse en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azygod/clashformer-v2
- Dataset de replays alineados: https://huggingface.co/datasets/azygod/clash-royale-aligned-replays
- Repositorio del autor en Hugging Face: https://huggingface.co/azygod
