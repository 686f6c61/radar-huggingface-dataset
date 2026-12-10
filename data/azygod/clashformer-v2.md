# azygod/clashformer-v2

## Resumen

ClashFormer-v2 es una red neuronal de 9,28 millones de parámetros entrenada desde cero para jugar a Clash Royale en partidas 1v1, desarrollada por el usuario azygod. No es un modelo de lenguaje: es un agente de aprendizaje por refuerzo que combina imitación offline con self-play y PPO, y que opera sobre un simulador en C++ que replica el juego. El modelo cubre las 132 cartas base jugables (más 41 evoluciones, 173 identificadores en tiempo de ejecución) y 127 mazos meta reales de alto rango, lo que lo convierte en un banco de pruebas interesante para investigación en IA de juegos con espacios de acción enormes y observación parcial.

La arquitectura es un transformer de 7 capas (d_model=288, 8 cabezas) que procesa entidades, mano y ciclo del oponente, combinado con un ResNet espacial sobre un mapa de 18×34 y cabezas de política factorizadas (carta → casilla). Se entrenó íntegramente en una única GPU NVIDIA Tesla T4 de 16 GB, lo que demuestra que es posible construir agentes de juego competitivos con recursos muy limitados.

El modelo es relevante ahora porque su pipeline completo (dataset alineado con el simulador, dos etapas de entrenamiento y búsqueda lookahead opcional) está publicado con licencia Apache 2.0, algo poco habitual en IA de juegos. Además, la model card documenta una versión posterior, ClashFormer v4 (13,38M parámetros), nativa del entorno `crforge`, con métricas locales declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Pre-Norm de 7 capas (d_model=288, 8 cabezas, d_ff=1152) para entidades/mano/oponente + ResNet espacial 18×34 (map_ch=112) + cabezas de política factorizadas |
| Parametros totales | 9.281.044 (9,28M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa estado de partida por paso) |
| Tipos de cuantizacion | No disponible (checkpoint `.pt` de ~36 MB; se menciona inferencia en fp16) |
| Idiomas soportados | No aplica (agente de juego; no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`v2_stage1_best.pt`, `v2_stage2_best.pt`; en v4, `v4_policy_best.pt` y `v4_gate_best.pt`) |

## Arquitectura y entrenamiento

El modelo codifica cada carta mediante un vector de 24 dimensiones de atributos físicos (elixir, HP, DPS, número de unidades, alcance, velocidad, aire/tierra, splash, objetivo de edificios y tipo de carta) más un embedding residual aprendido para los 173 identificadores en tiempo de ejecución. El backbone es un transformer Pre-Norm de 7 capas que procesa entidades, mano y ciclo del oponente, complementado por un ResNet espacial sobre mapas de ocupación y HP de 8 canales en una rejilla de 18×34. La cabeza de política está factorizada: primero elige una ranura de la mano (0..3 más NO-OP) con máscara de acciones legales y después una distribución sobre 612 casillas condicionada a la carta. Incorpora cabezas auxiliares para estimar la probabilidad de victoria (value) y el elixir oculto del oponente.

El entrenamiento tiene dos etapas. La etapa 1 es imitación offline durante 5 épocas (~148,5 minutos en una T4) sobre 1.800.025 transiciones de entrenamiento y 120.678 de validación del dataset `azygod/clash-royale-aligned-replays` (1.920.703 transiciones alineadas con el simulador). La etapa 2 aplica PFSP self-play con PPO y currículo de búsqueda durante 506.880 pasos de entorno, con un 50% de mazos meta reales y un 50% de mazos aleatorios legales, frente a RandomLegalBot, HeuristicBot, un LookaheadSearchBot C++ de 30 ticks, la etapa 1 congelada y una pool PFSP de snapshots históricos. Opcionalmente se puede combinar con búsqueda lookahead de 1 ply usando rollouts C++ de 35 ticks.

## Capacidades

- Juego 1v1 de Clash Royale sobre simulador, con selección de carta y colocación en casilla.
- Cobertura de las 132 cartas base jugables, 41 evoluciones y 173 identificadores en tiempo de ejecución.
- Adaptación a 127 mazos meta reales de alto rango, además de mazos aleatorios legales.
- Estimación de probabilidad de victoria (cabeza value con salida tanh).
- Estimación del elixir oculto del oponente (cabeza de regresión, MAE de 0,54 de elixir en validación).
- Búsqueda lookahead opcional de 1 ply combinando priors de política y value con rollouts del simulador.
- Entrenamiento self-play con PFSP, sin dependencia de motores de ajedrez ni de LLM.
- No soporta tool calling, agentes multi-paso en lenguaje natural, visión real, audio ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por refuerzo para juegos de cartas en tiempo real: el pipeline completo (dataset, etapa de imitación y etapa PPO con PFSP) sirve como referencia reproducible para experimentar con espacios de acción jerárquicos y observación parcial.
- Desarrollo de bots de Clash Royale para servidores privados o simuladores: el checkpoint de 9,28M parámetros se integra en el simulador C++ y ofrece una política legal enmascarada sin necesidad de GPU de gama alta.
- Banco de pruebas de evaluación de agentes: los bots de referencia (RandomLegalBot, HeuristicBot, LookaheadSearchBot) y las métricas de win rate permiten medir mejoras de forma estandarizada.
- Enseñanza de arquitecturas transformer aplicadas a juegos: el diseño de encoder de atributos más ResNet espacial y cabezas factorizadas es un caso didáctico de cómo representar cartas sin memorizar identificadores.
- Estudio de estimación de información oculta: la cabeza de elixir del oponente ejemplifica cómo modelar variables latentes en juegos con información imperfecta.
- Prototipado de búsqueda híbrida política-valor: la búsqueda lookahead de 1 ply sobre rollouts del simulador es un punto de partida para experimentar con MCTS o búsquedas más profundas.
- Generación de datos sintéticos de partidas: el agente puede jugar contra sí mismo para producir transiciones adicionales alineadas con el simulador.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Win rate vs RandomBot (60 partidas) | 85,0% |
| Win rate vs HeuristicBot (60 partidas) | 75,0% |
| Win rate vs v1 Stage 2 (60 partidas) | 73,3% |
| Win rate vs HeuristicBot con lookahead 1 ply | 93,3% |
| Win rate vs LookaheadSearchBot con lookahead 1 ply | 66,7% |

Métricas de validación de la etapa 1 (imitación, mejor época 4): val_loss 4,0152, accuracy de elección de carta 58,8%, top-1 de colocación en 612 casillas 23,8%, top-5 56,7%, error medio de colocación 4,24 casillas, accuracy de signo del value 55,0%, MAE de elixir oculto 0,54.

La model card menciona además resultados locales de ClashFormer v4 (13,38M parámetros) en el benchmark `crforge`: 92,5% contra ScriptedBot (459 Elo) y 25,0% contra Buttercup 32.6M (1135 Elo), con Elo local estimado de ~920–945. Son estimaciones locales del autor, no una calificación oficial de TowerBench.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2–3 GB en fp16 según la model card; el checkpoint `.pt` ocupa unos 36 MB.
- Entrenamiento: una única NVIDIA Tesla T4 de 16 GB (la etapa 1 tardó ~148,5 minutos en 5 épocas).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para inferencia; T4, RTX 3060 o superiores para reentrenamiento.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y similares.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) e integración con el simulador C++; en v4 existe el módulo `crforge_v4_bot.make_bot(device="cuda")` con fallback a CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: en v4 se declaran medias de 9,1 ms y 8,2 ms con p99 de 29,2 ms y 29,6 ms en el benchmark `crforge`; para v2 no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClashFormer-v2 | 9,28M | No aplica | 85% vs RandomBot, 75% vs HeuristicBot (60 partidas) | Apache 2.0 | Hugging Face |
| ClashFormer v4 | 13,38M | No aplica | 92,5% vs ScriptedBot, 25,0% vs Buttercup 32.6M (local) | Apache 2.0 | Hugging Face (mismo repo) |
| Buttercup 32.6M | 32,6M | No aplica | 1135 Elo (referencia citada por el autor) | No disponible | No disponible |

No se dispone de información sobre otros agentes de Clash Royale comparables con licencia abierta y métricas públicas.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); las partidas son solo 60 por enfrentamiento.
- El modelo depende de un simulador concreto (C++ para v2, `crforge` para v4); no funciona directamente sobre el cliente oficial del juego.
- Riesgo de sobreajuste a los 127 mazos meta del dataset; el autor mitiga parcialmente con mazos aleatorios en la etapa 2, pero la generalización a mazos nuevos no está cuantificada.
- La accuracy de colocación top-1 en imitación es baja (23,8%), lo que sugiere que la política base depende en gran medida del self-play posterior.
- No procesa lenguaje natural ni imágenes reales; no es adecuado para tareas de NLP, visión o agentes conversacionales.
- Licencia Apache 2.0 permite uso comercial, pero el uso del modelo contra los servidores oficiales de Supercell puede infringir sus términos de servicio; conviene revisarlos antes de cualquier despliegue.
- No se documentan sesgos sociales al no tratar datos humanos, pero sí puede heredar sesgos de los replays de alto rango del dataset (estrategias de un subconjunto de jugadores).
- La información sobre cuantización, idiomas y latencia de v2 es escasa; la model card está mayoritariamente centrada en v4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azygod/clashformer-v2
- Dataset: https://huggingface.co/datasets/azygod/clash-royale-aligned-replays
- Repositorio y demos: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
