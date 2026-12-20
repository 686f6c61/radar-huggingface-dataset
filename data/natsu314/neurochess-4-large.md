# natsu314/NeuroChess-4-Large

## Resumen

NeuroChess 4 Large es un modelo neuronal especializado en ajedrez desarrollado por el usuario natsu314 (repositorio GitHub ddy314/NeuroChess). Se trata de un transformer de 27,3 millones de parametros que evalua posiciones de ajedrez y propone movimientos legales, pensado para integrarse en un motor de busqueda tipo MCTS o UCI. Su relevancia radica en que mejora en +100 a +143 Elo a su predecesor (NeuroChess V3) siendo 5,7 veces mas pequeno, y alcanza la fuerza del tier High de V3 (8.192 simulaciones) con 4 veces menos simulaciones.

El modelo se distribuye como checkpoint PyTorch con pesos EMA y configuracion embebida (preset `medium`), con un unico archivo de aproximadamente 0,1 GB. No es un modelo de lenguaje general: su dominio es exclusivamente el ajedrez, y su salida son probabilidades de victoria, tablas y derrota junto con priors de movimientos legales y valores de accion.

La evaluacion publicada se basa en 1.408 partidas por pares de colores (22 enfrentamientos x 64 partidas, 32 aperturas balanceadas) con ajuste conjunto Bradley-Terry MLE, anclado en Stockfish 18 a 8.000 nodos por jugada como referencia de 0 Elo. En el tier Max (16.384 simulaciones) alcanza +262 Elo sobre esa referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (checkpoint PyTorch con configuracion embebida, preset `medium`) |
| Parametros totales | 27.330.343 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (exportacion nativa para busqueda UCI con `--quant int8`) |
| Idiomas soportados | no disponible (dominio ajedrez, sin capacidades de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`, checkpoint EMA) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un transformer orientado a tableros de ajedrez, con 27,3 millones de parametros y un preset de configuracion denominado `medium`. El checkpoint liberado es un EMA (exponential moving average) de PyTorch que incluye la configuracion del modelo embebida. Para la exportacion al motor UCI nativo se indica `--loops 4 --quant int8`, lo que sugiere un mecanismo de iteracion o refinamiento en bucle y cuantizacion a 8 bits para inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni sobre innovaciones tecnicas concretas mas alla de la cuantizacion INT8 y los `--loops`. La evaluacion se realizo con busqueda MCTS en cinco niveles (Minimal, Low, Medium, High, Max: 1.024, 2.048, 4.096, 8.192 y 16.384 simulaciones por jugada) y el escalado observado es de +59,4 Elo por cada duplicacion de busqueda. En la model card se mencionan benchmarks propios: STS (1.500 posiciones estrategicas), ZPTS, Iron Gate (policy top-1 en paso unico con INT8) y pruebas de fortalezas silenciosas.

## Capacidades

- Evaluacion de posiciones de ajedrez: devuelve probabilidades de victoria, tablas y derrota.
- Generacion de priors de movimientos legales y valores de accion por movimiento.
- Inferencia sobre cualquier estado del tablero mediante FEN (`--fen "<FEN>"`).
- Integracion con busqueda arbol UCI en cinco tiers de simulaciones (1.024 a 16.384).
- Ejecucion en CPU (el ejemplo de inicio rapido usa `--device cpu`).
- Exportacion a motor nativo con cuantizacion INT8 y `--loops 4`.
- Razonamiento estrategico medido en benchmarks especificos (STS, ZPTS, Iron Gate).
- No dispone de capacidades de lenguaje natural, vision, audio ni tool calling.

## Casos de uso

- Motor de ajedrez para analisis de partidas: cargando una FEN concreta con `--fen`, el modelo devuelve probabilidades W/D/L y priors de movimientos legales, lo que permite construir un analizador de posiciones que senale errores y alternativas sin depender de un motor clasico.
- Integracion en un motor UCI propio: mediante la guia de compilacion nativa del repositorio, el modelo se expone por el protocolo UCI con busqueda MCTS en cinco niveles, util para GUI de ajedrez, plataformas de torneos o bots.
- Entrenamiento de agentes de ajedrez: los priors de politica y los valores de accion sirven como funcion de evaluacion o como politica inicial en algoritmos de RL o de busqueda tipo AlphaZero.
- Investigacion en escalado de busqueda: el modelo permite reproducir el escalado documentado (+59,4 Elo por duplicacion de simulaciones) y comparar curvas de fuerza frente a Stockfish 18 a 8.000 nodos.
- Evaluacion de posiciones estrategicas: con los benchmarks STS (1.500 posiciones) y ZPTS, se puede medir la calidad estrategica del modelo en temas concretos y comparar checkpoints.
- Clasificacion de posiciones en pipelines offline: al ser un modelo de 27,3 M de parametros y ~0,1 GB, cabe en CPU y permite procesar lotes de posiciones (por ejemplo, bases de datos de partidas) para etiquetar o filtrar posiciones de interes.
- Seleccion de checkpoint y validacion de cuantizacion: Iron Gate se uso como benchmark de seleccion de checkpoint y permite verificar que la exportacion INT8 mantiene la precision (73,2 % top-1 frente al 69,8 % de V3).

## Benchmarks y rendimiento

Fuerza de juego por tier de busqueda (Elo con Stockfish 18 @ 8.000 nodos = 0 Elo):

| Tier | Simulaciones / jugada | 4 Large Elo | V3 Elo | Ganancia vs V3 |
|---|---:|---:|---:|---:|
| Minimal | 1.024 | +39 | — | — |
| Low | 2.048 | +84 | −16 | +100 |
| Medium | 4.096 | +180 | +38 | +142 |
| High | 8.192 | +232 | +89 | +143 |
| Max | 16.384 | +262 | — | — |

Enfrentamiento directo a tier Low (2.048 simulaciones): 61,7 % para 4 Large (20W–39D–5L) frente a V3.

Otros resultados publicados:

| Benchmark | 4 Large | V3 |
|---|---|---|
| STS (1.500 posiciones) | 12.276 / 15.000 (81,8 %) | lidera en 13 de 15 temas frente a V3 |
| ZPTS | 20 / 30 | 20 / 30 (empate) |
| Iron Gate, policy top-1 INT8 paso unico | 73,2 % | 69,8 % |
| Fortalezas silenciosas | 65 / 158 (41,1 %) | 73 / 158 (46,2 %) |

Mejoras en Iron Gate: +9,0 pp en posiciones post-apertura y +4,7 pp en el medio juego.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 27,3 M de parametros el checkpoint ocupa ~0,1 GB en disco y la inferencia cabe holgadamente en memoria de CPU o de cualquier GPU consumer.
- GPU recomendadas: no se especifican; el ejemplo oficial de inicio rapido usa CPU (`--device cpu`), y la busqueda UCI nativa con cuantizacion INT8 esta pensada para despliegue ligero.
- Cabe en GPU consumer: si, dado el tamano del modelo (27,3 M de parametros); no hay requisitos especificos publicados.
- Opciones de despliegue: inferencia directa con `python -m neurochess.predict` (PyTorch), y motor UCI nativo compilado segun la guia del repositorio con `--loops 4 --quant int8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste dominante es la busqueda MCTS (de 1.024 a 16.384 simulaciones por jugada), no la inferencia del transformer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fuerza / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroChess 4 Large | 27,3 M | no disponible | +262 Elo vs Stockfish 18 @ 8.000 nodos (tier Max); 81,8 % STS | no disponible | Hugging Face + GitHub |
| NeuroChess V3 | 27,3 M x 5,7 (inferido de "5,7x smaller", no disponible el valor exacto) | no disponible | +89 Elo en tier High; 73/158 en fortalezas silenciosas | no disponible | Referenciado en el repo |
| Stockfish 18 @ 8.000 nodos | no disponible (motor clasico) | no disponible | 0 Elo (referencia de anclaje) | no disponible | Motor clasico externo |

No se dispone de datos de otros modelos neuronales de ajedrez comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: no es un modelo de lenguaje; no genera texto, codigo ni responde preguntas fuera del ajedrez.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de desplegarlo en produccion.
- Rendimiento inferior a V3 en fortalezas silenciosas (65/158 frente a 73/158), por lo que puede fallar en posiciones de tipo fortaleza.
- La fuerza depende fuertemente del tier de busqueda: en Minimal (1.024 simulaciones) solo alcanza +39 Elo, muy por debajo de los tiers superiores.
- Los Elo publicados estan anclados a Stockfish 18 a 8.000 nodos y provienen de 1.408 partidas con aperturas balanceadas; no son directamente comparables con ratings de motores en condiciones de torneo.
- El modelo se distribuye como checkpoint PyTorch con preset `medium`; la exportacion nativa requiere `--loops 4 --quant int8` y compilar el motor, lo que anade complejidad de despliegue.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones independientes fuera del repositorio del autor.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/natsu314/NeuroChess-4-Large
- Repositorio GitHub: https://github.com/ddy314/NeuroChess
- Informe completo y registros PGN: https://github.com/ddy314/NeuroChess/tree/main/docs/4-large
- Articulo de lanzamiento (chino): https://ddy314.github.io/myblog/posts/neurochess-4-large/
- Guia de compilacion del motor nativo UCI: https://github.com/ddy314/NeuroChess#play-over-uci
