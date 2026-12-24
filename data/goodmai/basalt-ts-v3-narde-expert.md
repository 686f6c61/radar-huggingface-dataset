# goodmai/basalt-ts-v3-narde-expert

## Resumen

`goodmai/basalt-ts-v3-narde-expert` es un modelo experto en juegos de mesa de la familia backgammon, publicado por el usuario `goodmai` bajo la arquitectura `TS-LAJEPA-MoE-v3` y licencia Apache 2.0. Cubre dos variantes concretas: backgammon corto (`backgammon_short` / `narde_short`) y narde largo (`narde_long`), y se construye como un conjunto de adaptadores DoRA de rango 64 sobre el backbone congelado `goodmai/basalt-ts-v3-solver`.

El modelo no es un LLM de texto general: es un solucionador neuronal especializado que predice políticas de acción (4672 acciones posibles), valores afterstate y un equity estocástico sin cubo de 5 resultados (`pWin`, `pGammon`, `pBackgammon`, `pLoseGammon`, `pLoseBackgammon`). Su relevancia radica en el mecanismo de injerto modular `9 -> 11` buckets, que añade dos dominios nuevos con 0 claves sin emparejar y preservación byte a byte de los 9 buckets previos (`rubik_2x2..7x7`, `draughts100`, `chess`, `chess960`).

Está pensado para ejecutarse en Apple Silicon mediante la librería `basalt` (Swift 6.4 / MLX), con servidor local compatible con las APIs de OpenAI y Anthropic y con MCP. El repositorio ocupa 0,3 GB e incluye checkpoints, adaptadores, cabeza de equity y manifiestos de injerto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TS-LAJEPA-MoE-v3 (MoE con condicionamiento; `D=512`, `op=128`, `cond_layers=6`, `goal_layers=3`) |
| Parametros totales | no disponible (el recuento de parametros de la model card no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada fija: `obs=160`, `goal=154`, `vocab=128`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; adaptadores DoRA rango 64) |
| Idiomas soportados | no disponibles (modelo de dominio, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `adapter_backgammon_short.safetensors`, `adapter_narde_long.safetensors`, `stochastic_equity_head.safetensors`) |
| Espacio de acciones | 4672 acciones |
| Cabeza de valor | equity estocastico sin cubo de 5 resultados |
| Libreria de ejecucion | basalt (Swift 6.4 / MLX, Apple Silicon) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `TS-LAJEPA-MoE-v3` con dimensión `D=512`, `op=128`, 6 capas de condicionamiento (`cond_layers=6`) y 3 capas orientadas a objetivo (`goal_layers=3`). La entrada se codifica con `obs=160` y `goal=154`, sobre un vocabulario de 128 símbolos, y la salida de política cubre 4672 acciones legales. Sobre el backbone congelado `goodmai/basalt-ts-v3-solver` se injertan adaptadores DoRA de rango 64 (`alpha=64.0`) junto con deltas de embedding y posicionales (147 capas lineales/clasificador + 6 capas de embedding/posición), más una cabeza de equity jerárquica de 5 resultados.

El entrenamiento se realiza sobre el backbone congelado, de modo que ambos adaptadores (`adapter_backgammon_short.safetensors` y `adapter_narde_long.safetensors`) se injertan con 0 claves sin emparejar y preservación byte a byte de los 9 buckets existentes de `TS-20` (`rubik_2x2..7x7`, `draughts100`, `chess`, `chess960`), pasando de 9 a 11 buckets. No se detallan en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO; tampoco se especifican innovaciones de decodificación especulativa o atención lineal.

## Capacidades

- Predicción de política de acción sobre 4672 acciones legales en backgammon corto y narde largo.
- Evaluación de valor afterstate y equity estocástico sin cubo con 5 resultados (`pWin`, `pGammon`, `pBackgammon`, `pLoseGammon`, `pLoseBackgammon`).
- Búsqueda de 1 y 2 plies (evaluaciones H2H contra políticas random, pip y heurísticas).
- Injeto modular de dominios con preservación byte a byte del backbone congelado y 0 claves sin emparejar.
- Ejecución en Apple Silicon vía MLX con el runtime `basalt`.
- Exposición como servidor local compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- No dispone de capacidades de visión, audio, generación de texto libre ni tool calling genérico más allá de la interfaz MCP del runtime.

## Casos de uso

- Analizador de posiciones de backgammon corto: el modelo evalúa el estado (`obs=160`) y devuelve política sobre 4672 acciones más equity de 5 resultados, útil para motores de análisis de partidas y revisión de errores.
- Entrenamiento de jugadores de narde largo: la cabeza de equity permite cuantificar ventaja esperada por jugada y comparar alternativas con criterio probabilístico.
- Bots de juego en producción: integrable como servidor local OpenAI/Anthropic con `basalt serve --rest`, permitiendo que un cliente existente consulte el experto sin cambiar su capa de integración.
- Agentes MCP para juegos de mesa: el soporte MCP (`basalt serve --mcp`) permite exponer el experto como herramienta a un orquestador de agentes.
- Investigación en aprendizaje por refuerzo y búsqueda: la combinación de política, valor afterstate y equity de 5 resultados sirve como oráculo para estudiar búsqueda a 1 y 2 plies.
- Plataformas multijuego con backbone compartido: el injerto `9 -> 11` con 0 claves sin emparejar permite añadir backgammon y narde a un solver que ya cubre Rubik, damas y ajedrez sin reentrenar los dominios previos.
- Evaluación comparativa de políticas heurísticas: los informes H2H (200 partidas) permiten contrastar políticas neurales contra referencias pip y heurísticas.

## Benchmarks y rendimiento

Resultados medidos en la model card (H2H de 200 partidas y validación held-out):

| Variante | Neural 1-Ply vs Random (200g) | Neural 1-Ply vs Pip 1-Ply (200g) | Neural 1-Ply vs Heur 1-Ply (200g) | Neural 2-Ply vs Heur 1-Ply (200g) | Neural 2-Ply vs Heur 2-Ply (100g) | Afterstate Top-1 vs profesor 2-Ply | Policy Top-1 legal | Equity MAE vs 2-Ply |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Backgammon corto (`backgammon_short`) | 98,0 % (196W-4L, +2,37 pts/g) | 95,0 % (189W-10L, +1,61 pts/g) | 49,5 % (99W-101L, +0,26 pts/g) | 54,0 % (108W-92L, +0,39 pts/g) | 40,0 % (40W-60L, -0,27 pts/g) | 63,2 % (Top-2: 82,0 %) | 56,7 % | 0,2655 |
| Narde largo (`narde_long`) | 92,5 % (185W-15L, +1,23 pts/g) | 82,5 % (165W-35L, +0,79 pts/g) | 55,5 % (111W-89L, +0,14 pts/g) | 58,0 % (116W-84L, +0,18 pts/g) | 44,0 % (44W-56L, -0,17 pts/g) | 43,7 % (Top-2: 62,0 %) | 41,1 % | 0,3779 |

No se han publicado en la información disponible resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K), dado que el modelo no es un LLM de texto.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,3 GB en disco y no se ha verificado el tamaño de pesos.
- Hardware objetivo: Apple Silicon con MLX (Swift 6.4), según la model card; el runtime `basalt` está orientado a esa plataforma.
- GPU NVIDIA: no disponible (no hay referencias a CUDA en la información proporcionada).
- Consumer GPU: no confirmada; la ejecución documentada es en Apple Silicon.
- Despliegue: `basalt serve --model goodmai/basalt-ts-v3-narde-expert --rest`, con endpoints locales OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`); también hay un launcher de un clic enlazado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dominios | Cabeza de salida | Licencia | Runtime |
|---|---|---|---|---|---|
| `goodmai/basalt-ts-v3-narde-expert` (`TS-22`) | Experto MoE sobre `TS-LAJEPA-MoE-v3` | Backgammon corto y narde largo | Policy 4672 acciones + equity de 5 resultados | Apache 2.0 | basalt / MLX (Apple Silicon) |
| `goodmai/basalt-ts-v3-solver` | Backbone congelado base | 9 buckets (`rubik_2x2..7x7`, `draughts100`, `chess`, `chess960`) | Policy y valor del solver base | Apache 2.0 (según repositorio) | basalt / MLX |
| `TS-20` (referencia interna citada) | Estado previo de 9 buckets | 9 dominios anteriores | no disponible | no disponible | no disponible |

No se dispone de modelos externos comparables en la información proporcionada; la comparativa se limita a los artefactos de la propia familia.

## Limitaciones y advertencias

- Modelo de dominio cerrado: no genera texto libre ni admite prompts conversacionales; la interfaz OpenAI/Anthropic del runtime solo facilita la integración de clientes.
- Ventaja modesta frente a heurísticas de 1 ply (49,5 % en backgammon corto, 55,5 % en narde largo) y caída en 2-ply vs 2-ply heurística (40,0 % y 44,0 %); el rendimiento decae cuando aumenta la profundidad del adversario.
- Precisión Top-1 legal de política limitada (56,7 % y 41,1 %) y MAE de equity de 0,2655 y 0,3779 frente al profesor de 2 plies.
- No se han documentado sesgos, composición del dataset ni procedencia de datos; la transparencia sobre el entrenamiento es parcial.
- La información de idiomas, parámetros activos y cuantizaciones no está disponible; no se debe inferir tamaño ni VRAM a partir del recuento de parámetros de la model card.
- La model card advierte de que cada repositorio de modelo lleva su propia licencia de pesos; verificar la licencia aplicable en integraciones de terceros.
- El injerto `9 -> 11` está verificado con 0 claves sin emparejar y preservación byte a byte, pero cualquier modificación del backbone o de los adaptadores puede invalidar esa garantía.
- Uso en producción: el ecosistema depende de `basalt` sobre Apple Silicon; no hay soporte documentado para despliegue en GPUs NVIDIA ni en entornos x86, lo que restringe la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/basalt-ts-v3-narde-expert
- Backbone base referenciado: https://huggingface.co/goodmai/basalt-ts-v3-solver
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- ModelScope Index (Basalt): https://www.modelscope.ai/models/goodmai/Basalt
- Launcher de un clic: https://goodmai-run-with-basalt.static.hf.space/
- Referencia de injerto modular: `goodmai/basalt#1324` (`ExpertMergeGraft`) y `goodmai/basalt#1323` (`TS-22`)
