# jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6

## Resumen

`jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6` es una política de control para robótica simulada, publicada por el usuario jrubiosainz como entrada para la competición "Microduck Arena 1.5 m Hill Climb". No es un modelo de lenguaje, sino una policy de locomoción entrenada con aprendizaje por refuerzo (PPO) en una réplica exacta del simulador de la Arena, y empaquetada en ONNX para su reproducción determinista sobre los cinco arranques oficiales. La red es explícitamente pequeña: dos capas ocultas de 256 unidades, con observaciones que incluyen altura, velocidad y distancia.

El autor parte del modelo `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` (invitando a continuación del entrenamiento), y lo refina en tres fases: locomoción básica, velocidad en el Sprint llano de 2 m, y ascenso en pendientes de 4, 6, 7 y 8 grados. El resultado registra tiempos de 0.690–0.700 s en los cinco arranques oficiales, con una media de 0.696 s, verificado dos veces en Linux x86_64.

Su relevancia es acotada: es un ejemplo reproductible de pipeline RL+ONNX para benchmarks de robótica y de compartición abierta de políticas, pero explícitamente no es un controlador para un robot real ni un caminante general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward; dos capas ocultas de 256 unidades (perceptrón multicapa) |
| Parametros totales | no disponible (arquitectura 2×256 indicada; recuento exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robótico, no de lenguaje) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; no se documentan esquemas de cuantización) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (las fuentes declaran ausencia de licencia; no se relicencia) |
| Formato de pesos | ONNX (inferido por tags `onnx` y ejecución con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

La política es una red pequeña de tipo MLP con dos capas ocultas de 256 neuronas, entrenada mediante PPO (Proximal Policy Optimization) en una copia exacta del simulador de la arena. Su vector de observaciones amplía el de la red base con altura, velocidad y distancia, señales que la Arena no entrega directamente a las entradas (motivo por el cual la política no puede simplemente incrustarse en el fichero de replay, que en su lugar reproduce acciones). El entrenamiento se escalonó en etapas: primero imita/alcanza el comportamiento de la red incluida por dafrost22 (invitación explícita a continuar entrenando), después optimización de velocidad en el Sprint llano de 2 m y por último adaptación a pendientes de 4, 6, 7 y 8 grados.

El proceso de generación del artefacto combina la ejecución de la política y una búsqueda propia de optimización que acelera el replay (incluido el arranque). El autor cita como inspiración técnica la idea de "nearest-row lookup" de `a1rb4Ck/microduck-heist` y acredita a dafrost22 en `CREDITS`, con un `NOTICE` que fija revisiones exactas de cada fuente. No se emplea ningún registro de carreras de dafrost22 en todo o en parte, respetando su petición de no copiar, editar ni empalmar sus carreras.

## Capacidades

- Reproducción de trayectorias políticas sobre los cinco arranques oficiales de la Microduck Arena 1.5 m Hill Climb (replay de acciones grabadas).
- Locomoción simulada en superficies llanas (Sprint de 2 m) y en pendientes de 4, 6, 7 y 8 grados.
- Control reactivo con observaciones de altura, velocidad y distancia (más el resto de la observación base heredada).
- Exportación a ONNX para ejecución desacoplada con ONNX Runtime.
- Determinismo reproducible: los tiempos reportados son idénticos al ejecutarse dos veces en Linux x86_64 con el runner 5 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- No incluye tool calling, agentes, razonamiento multi-paso, multilingüismo ni percepción visual/audio; no aplica.

## Casos de uso

- Investigación en RL para locomoción simulada: usar la política como punto de partida (warm start) para continuar el entrenamiento de agentes caminantes en MuJoCo, aprovechando la invitación del autor base a seguir entrenando.
- Benchmarking de pipelines ONNX+MuJoCo: servir como caso de prueba reproducible de despliegue determinista (verificación de tiempos y trazas idénticas entre ejecuciones con runner 5 y ONNX Runtime 1.24.4).
- Competición Microduck Arena: participar en la categoría Hill Climb 1.5 m con una entrada reproductible que puntúa en 0.696 s de media en los cinco arranques oficiales.
- Evaluación de técnicas de replay/lookup: validar ideas como el "nearest-row lookup" para acelerar la recreación de trayectorias en simuladores.
- Estudio de generalización a pendientes: analizar cómo el fine-tuning de PPO desde Sprint llano escala a 4, 6, 7 y 8 grados con una red de 2×256.
- Validación científica de exportación ONNX: comprobar paridad numérica entre política entrenada y grafo ONNX bajo distintas versiones de MuJoCo/numpy.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0.695 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 2 | 0.700 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 3 | 0.690 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 4 | 0.695 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 5 | 0.700 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| Media | 0.696 | medición doble en Linux x86_64, runner 5 |

No se han publicado otros resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo).

## Requisitos de hardware

- Es una red de 2×256 neuronas: la VRAM estimada es despreciable (del orden de kilobytes en pesos en fp32) y el cuello de botella real es la simulación MuJoCo, no la inferencia.
- Funciona en CPU x86_64; el autor reporta ejecución en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso integradas) e igualmente en Raspberry Pi o contenedores ligeros, aunque no es un controlador para robot real.
- Despliegue: ONNX Runtime (versión documentada 1.24.4); compatible con el runner 5 de la Arena; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI porque no aplican a un modelo no-LLM.
- Latencia y throughput: no disponibles de forma independiente; el único dato de rendimiento es el tiempo de replay de la arena (media 0.696 s en los cinco arranques).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Uso | Observaciones |
|---|---|---|---|---|---|
| jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6 | Política RL (MLP 2×256) | no disponible (arquitectura 2×256) | no disponible | Microduck Arena Hill Climb 1.5 m | Media 0.696 s en 5 arranques; solo simulación; replay de acciones |
| dafrost22/microduck-rosscomp-sprint-get-your-own-policy | Red base caminante (Sprint) | no disponible | no disponible | Base para fine-tuning | Invita a continuar entrenamiento; el hijo parte de aquí |
| a1rb4Ck/microduck-heist | Referencia técnica (lookup de filas) | no disponible | no disponible | Inspiración técnica | Idea del "nearest-row lookup" |
| Modelos caminantes RL tipo HalfCheetah/Ant (PPO) | Políticas MuJoCo generales | típicamente 2×64 a 3×256 | variable (MIT/Apache/etc.) | Locomoción simulada | Contexto genérico; no participan en la Arena |

La comparación numérica entre estos modelos no está disponible; solo se reporta time-to-finish del modelo evaluado.

## Limitaciones y advertencias

- "Simulation only": no es un controlador para un robot real; el autor lo advierte explícitamente.
- No es un caminante general: sobre la Arena reproduce acciones grabadas en los cinco arranques oficiales, no generaliza a trayectorias o terrenos nuevos sin reentrenamiento.
- La política no está contenida en el fichero distribuido; requiere en tiempo de ejecución señales (velocidad, altura) que la Arena no proporciona, por lo que se distribuye como replay.
- Licencia: no disponible. Las fuentes declaran ausencia de licencia y ninguna se relicencia; el uso comercial está sin aclarar y debe considerarse restringido hasta que los autores se pronuncien.
- Riesgo de alucinación no aplica (no hay generación de texto); sin embargo, el determinismo depende de la versión del simulador (MuJoCo 3.10.0) y entorno (numpy 2.4.1, ONNX Runtime 1.24.4): otras versiones pueden alterar tiempos.
- Sesgos: no documentados; el comportamiento queda sesgado a las cinco trayectorias oficiales y a las pendientes entrenadas (4, 6, 7, 8 grados).
- Compatibilidad del repo: el autor indica "si algún autor presenta objeción, abrir discussion aquí"; el uso en producción está, por tanto, sujeto a disposiciones comunitarias poco claras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Inspiración técnica (lookup): https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros de verificación citados en card: `x86-replay-receipt.json`, `CREDITS`, `NOTICE` (dentro del repo)
- SHA-256 de la política: `d22fe3a64e23f905609f1fefba82976cb83a97b4fac15deca4d54ebf7204d27c`
- Licencia: no disponible
