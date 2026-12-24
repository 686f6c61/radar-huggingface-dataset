# goodmai/basalt-ts-v3-solver

## Resumen

`goodmai/basalt-ts-v3-solver` es un solver unificado de dominio especifico construido sobre la arquitectura TS-LAJEPA-MoE v3 y entrenado por el autor goodmai. No es un modelo de lenguaje generalista: es un world model que resuelve tareas de planificacion y busqueda sobre dominios combinatorios concretos, principalmente cubos de Rubik de 2x2 a 7x7, damas (draughts100) y ajedrez (incluida la variante Chess960). El repositorio se publica como checkpoint `ckpt-98-ts20` (identificador interno `v20_ts20_rubik_100`), acompanado de adaptadores DoRA de rango 64 por dominio.

El modelo combina un backbone MoE con modulos de condicionamiento (`D=512`, `op=128`, `cond_layers=6`, `goal_layers=3`, `experts=6+4`) con tecnicas de busqueda neural: Weighted A* batcheado en GPU con simetria SO(3) para ejes paralelos canonicos, beam search neural de ancho progresivo, busqueda PUCT de tipo Gumbel MuZero para juegos de tablero y una reduccion por etapas verificada para el cubo de Rubik en siete buckets canonicos. La relevancia practica esta en que demuestra un solver de planificacion con tasa de exito cercana al 100% en dominios de alta profundidad combinatoria con solo unos 50 millones de parametros base, lo que lo hace desplegable incluso en hardware modesto o en Apple Silicon via MLX.

La model card reporta tasas de resolucion del 98,21% (275/280) en el benchmark retenido de 7 buckets y del 98,61% (355/360) en el de 9 buckets, con un 100,00% neural-only en todos los buckets de Rubik (2x2 a 7x7, 240/240 episodios). En ajedrez contra Stockfish (UCI Elo 1500) el resultado es claramente desfavorable (0W-2D-14L), lo que acota su utilidad real a la resolucion de puzzles y planificacion de Rubik/damas mas que al juego competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TS-LAJEPA-MoE v3 (MoE; `D=512`, `op=128`, `cond_layers=6`, `goal_layers=3`, `experts=6+4`) |
| Parametros totales | 50.162.835 (base; los adaptadores DoRA por dominio son adicionales) |
| Parametros activos | no disponible (la card separa `experts=6+4` sin indicar routing) |
| Longitud de contexto | no disponible (dominio de busqueda, no ventana de lenguaje) |
| Tipos de cuantizacion | no disponible (inferencia reportada en FP16) |
| Idiomas soportados | no disponible (modelo no orientado a texto libre) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch / MLX para Apple Silicon) |

## Arquitectura y entrenamiento

La arquitectura es un MoE denominada TS-LAJEPA-MoE v3 con dimension latente `D=512`, un `op=128`, seis capas de condicionamiento (`cond_layers=6`) y tres capas orientadas a objetivo (`goal_layers=3`). El backbone se complementa con adaptadores DoRA de rango 64 por dominio, con rsLoRA y LoRA+, lo que permite especializar el modelo en cada bucket (`rubik_2x2` a `rubik_7x7`, `draughts100`, `chess`, `chess960`) sin reentrenar el backbone completo. La card indica `Identity Bypass Adapters: []`, es decir, ningun adaptador marcado como bypass de identidad en el checkpoint publicado.

Sobre el backbone se apoya un motor de busqueda neural: Weighted A* batcheado en GPU con eje paralelo canonico y equivarianza SO(3), beam search neural de ancho progresivo, y busqueda PUCT estilo Gumbel MuZero para tableros. Para el cubo de Rubik, el solver aplica una reduccion por etapas verificada sobre siete buckets canonicos (mas dos extendidos, 6x6 y 7x7), lo que asegura completitud al precio de mas pasos (mediana de 49,5 y p95 de 236 pasos en scrambles arbitrarios de profundidad 30-60). No se detallan en la informacion disponible el volumen exacto de tokens o episodios de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; la inferencia reportada es en precision FP16 sobre NVIDIA L4.

## Capacidades

- Resolucion de scrambles de cubo de Rubik de 2x2 a 7x7 en modo neural-only y en modo completo con reduccion por etapas verificada.
- Busqueda de soluciones en damas (draughts100) y ajedrez, incluyendo Chess960.
- Planificacion de secuencias de acciones en dominios combinatorios de alta profundidad (hasta 60 movimientos de scramble probados).
- Busqueda neural con Weighted A* batcheado en GPU, beam search de ancho progresivo y PUCT (Gumbel MuZero) para juegos de tablero.
- Specializacion por dominio mediante adaptadores DoRA de rango 64 intercambiables sin cambiar el backbone.
- Exposicion como servicio local compatible con las APIs de OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP mediante el runtime Basalt.
- Capacidades de lenguaje natural, vision, audio, matematica general o tool calling: no disponibles en la informacion proporcionada (modelo orientado a planificacion, no a texto libre).

## Casos de uso

- Resolucion offline de cubos de Rubik hasta 7x7: el modelo resuelve scrambles arbitrarios con reduccion por etapas verificada (100% en 80/80 cubos de profundidad 30-60), por lo que puede integrarse en apps de cubos o entrenadores de speedcubing.
- Benchmark de algoritmos de busqueda neural: sirve como referencia reproducible al publicar checkpoints escalonados (`ckpt-50` a `ckpt-98-ts20`) y benchs retenidos de 280/360 episodios con metricas de distancia MAE y optimalidad de ruta.
- Investigacion en world models combinatorios: la combinacion de MoE, adaptadores DoRA por dominio y busqueda PUCT permite estudiar generalizacion entre dominios y transferencia entre buckets.
- Generacion de datasets sinteticos de soluciones: en modo neural-only con 100% de exito en Rubik, el modelo puede generar rutas de referencia o datos de anotacion para entrenar otros solvers.
- Asistente de planificacion en juegos de tablero: en damas (draughts100) el modelo alcanza 100% neural-only sobre el bench retenido y 0,944 de ratio de optimalidad, por lo que es util como generador de candidatos de movimiento en un motor de analisis.
- Prototipado local en Apple Silicon: la distribucion Basalt expone el modelo via MLX con una sola orden (`basalt serve --model goodmai/basalt-ts-v3-solver --rest`) y una API compatible con clientes OpenAI/Anthropic/MCP.
- Verificacion en pipelines de investigacion: la combinacion de inferencia neural con reduccion verificada sirve como capa de comprobacion en pipelines de resolucion de puzzles, con las etapas de reduccion auditables.

## Benchmarks y rendimiento

Resultados publicados en la model card para el conjunto retenido fijo de 40 episodios por bucket (280 episodios en 7 buckets, 360 en 9 buckets):

| Bucket | Neural-only (`ckpt-98-ts20`) | Episodios | Distancia MAE | Optimalidad de ruta | ms/ep |
|---|---:|---:|---:|---:|---:|
| `rubik_2x2` | 100,0% (40/40) | 40 | 1,429 | 1,000 | 130,3 |
| `rubik_3x3` | 100,0% (40/40) | 40 | 0,950 | 0,991 | 1.203,9 |
| `rubik_4x4` | 100,0% (40/40) | 40 | 0,963 | 0,997 | 2.108,2 |
| `rubik_5x5` | 100,0% (40/40) | 40 | 0,888 | 1,000 | 8.444,0 |
| `draughts100` | 100,0% (40/40) | 40 | 1,801 | 0,944 | 1.029,6 |
| `chess` | 95,0% (38/40) | 40 | 0,676 | 0,942 | 1.914,7 |
| `chess960` | 92,5% (37/40) | 40 | 0,759 | 0,966 | 2.125,0 |
| `rubik_6x6` (ext) | 100,0% (40/40) | 40 | 0,573 | 0,991 | 5.085,1 |
| `rubik_7x7` (ext) | 100,0% (40/40) | 40 | 0,657 | 0,994 | 12.553,6 |

Agregados reportados: 98,21% (275/280) en 7 buckets, 98,61% (355/360) en 9 buckets, 100,00% (240/240) neural-only en Rubik 2x2-7x7, y 100,00% completo con reduccion verificada.

Stress benchmark de scrambles arbitrarios (80 cubos, profundidad 30-60, `seed=20261208`): 100,0% de resolucion completa (80/80), mediana de 49,5 pasos y p95 de 236 pasos; neural-only 25,00% (20/80), con 100% neural-only en `rubik_2x2` (20/20).

Verificacion externa de ajedrez contra Stockfish UCI Elo 1500: 16 partidas, 0W-2D-14L, ACPL 178,6 y delta Elo SPRT de -470,4.

## Requisitos de hardware

- Inferencia de referencia: NVIDIA L4 en FP16 (paridad FP16 segun la card).
- VRAM estimada: la informacion proporcionada no la indica. Los parametros base son 50,16 M, pero el repositorio pesa 13,0 GB (adaptadores DoRA por dominio y artefactos del checkpoint incluidos), por lo que el tamaño real de pesos cargados no se puede inferir de la card.
- GPU recomendadas: no especificadas por el autor. Por tamaño del repo y compatibilidad con MLX, el despliegue cubre desde GPUs de datacenter (L4 reportada, A100/H100 razonables) hasta Apple Silicon via Basalt/MLX; RTX 4090 u otras consumer no han sido verificadas por el autor.
- Opciones de despliegue: runtime Basalt v0.23.0 (Apple Silicon, Swift 6.4 / MLX), con `basalt serve --model goodmai/basalt-ts-v3-solver --rest` y soporte MCP via `basalt serve --mcp`. Cycroz vLLM, llama.cpp, Ollama o TGI no estan soportados en la informacion disponible (formatos GGUF no listados).
- Latencia y throughput: latencias por episodio reportadas entre 130,3 ms (`rubik_2x2`) y 12.553,6 ms (`rubik_7x7`) por episodio; throughput no indicado.

## Comparativa con modelos similares

No hay comparativas publicadas por el autor contra modelos de la misma categoria. La tabla siguiente confronta los checkpoints de la propia familia (datos extraidos de la model card):

| Modelo | Parametros | Rubik 2x2-7x7 neural-only | 7-Bucket resolve % | 9-Bucket resolve % |
|---|---:|---:|---:|---:|
| `ckpt-95` | no disponible | 89,58% (215/240) | 95,00% | 92,22% |
| `ckpt-90` | no disponible | no disponible | 91,43% | no disponible |
| `ckpt-80` | no disponible | no disponible | 83,57% | no disponible |
| `ckpt-50` | no disponible | no disponible | 55,71% | no disponible |
| **`ckpt-98-ts20` (publicado)** | 50.162.835 (base) | **100,00% (240/240)** | **98,21%** | **98,61%** |

Frente a solvers clasicos como Kociemba (IDDFS de dos fases) o solvers especificos de Rubik 4x4-7x7, o frente a motores de ajedrez como Stockfish, la informacion disponible no incluye una comparacion directa mas alla del resultado 0W-2D-14L contra Stockfish Elo 1500; se indica como no disponible.

## Limitaciones y advertencias

- El benchmark de ajedrez contra Stockfish Elo 1500 (0W-2D-14L, ACPL 178,6, delta Elo SPRT -470,4) muestra un nivel de juego bajo en partidas completas; el modelo es util en resolucion de puzzles y planificacion, no en juego competitivo.
- La tasa neural-only cae al 25% (20/80) en scrambles arbitrarios de profundidad 30-60; la resolucion completa al 100% depende de la reduccion por etapas verificada, no del modelo por si solo.
- Sesgos conocidos: no se documentan sesgos de datos; al ser un solver de dominio especifico no aplican sesgos de lenguaje, pero si sesgos de distribucion (los buckets de entrenamiento y los rangos de profundidad de scramble probados).
- Riesgo de alucinacion en el sentido de rutas no validas: la card solo garantiza tasas altas sobre los conjuntos retenidos y el stress benchmark descrito; fuera de esos dominios o profundidades el comportamiento no esta verificado.
- Idiomas y contexto: no disponibles; el modelo no genera texto libre ni dispone de ventana de contexto conversacional.
- Licencia Apache-2.0, sin restricciones de uso comercial conocidas; la card advierte de que cada repositorio de modelo lleva su propia licencia de pesos.
- Caveat de produccion: el autor no documenta soporte de vLLM, llama.cpp u otros motores comunes; el despliegue se ciñe al runtime Basalt (MLX en Apple Silicon). La latencia por episodio llega a ~12,6 s en `rubik_7x7`, lo que puede ser limitante para casos interactivos.
- Numero de descargas cero y creado recientemente (2026-12-03): conviene tratar el checkpoint con cautela ante ausencia de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/basalt-ts-v3-solver
- Repositorio Basalt (release v0.23.0): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Basalt Agent Index (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- Basalt ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador 1-Click: https://goodmai-run-with-basalt.static.hf.space/
