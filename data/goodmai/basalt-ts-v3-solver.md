# goodmai/basalt-ts-v3-solver

## Resumen

`goodmai/basalt-ts-v3-solver` es un modelo de tipo world model y solver de planificación desarrollado por el usuario goodmai, publicado en Hugging Face bajo licencia Apache 2.0. Implementa la arquitectura TS-LAJEPA-MoE v3, un modelo de mezcla de expertos (MoE) con 50.162.835 parámetros base y adaptadores DoRA de rango 64 por dominio, orientado a la resolución de problemas de búsqueda y planificación en dominios estructurados: cubos de Rubik de 2x2 a 7x7, damas (draughts100), ajedrez y ajedrez960.

El modelo combina búsqueda A* ponderada en GPU con paralelismo por eje canónico y equivalencia SO(3), búsqueda neural por haz de anchura progresiva y búsqueda PUCT estilo Gumbel MuZero para juegos de tablero. Su relevancia radica en que alcanza una tasa de resolución neural pura del 98,61% en el benchmark de 9 buckets (355/360 episodios) y del 100% en los seis buckets de cubo de Rubik (2x2–7x7), con una tasa de resolución completa del 100% cuando se combina con reducción verificada por etapas.

El repositorio ocupa 13,0 GB en formato safetensors, se ejecuta con la librería `basalt` y está optimizado para inferencia en FP16 en una NVIDIA L4. No es un modelo de lenguaje generalista: no dispone de pipeline estándar de Hugging Face ni de idiomas declarados, y su ámbito es exclusivamente la resolución de problemas de planificación y juegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TS-LAJEPA-MoE v3 (D=512, op=128, cond_layers=6, goal_layers=3, experts=6+4) |
| Parametros totales | 50.162.835 (parámetros base); adaptadores DoRA de rango 64 por dominio adicionales |
| Parametros activos | no disponible (MoE con 6+4 expertos; no se detalla el reparto activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia en FP16 documentada) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `basalt`, PyTorch) |

## Arquitectura y entrenamiento

La arquitectura TS-LAJEPA-MoE v3 es un modelo de mezcla de expertos con dimensión D=512, 6 capas de condicionamiento y 3 capas de objetivo, con 6+4 expertos y adaptadores DoRA de rango 64 con rsLoRA y LoRA+ por dominio. El modelo integra tres mecanismos de búsqueda: A* ponderada en GPU con paralelismo por eje canónico y equivalencia SO(3), búsqueda neural por haz de anchura progresiva, y búsqueda PUCT estilo Gumbel MuZero para juegos de tablero. El checkpoint publicado es `ckpt-98-ts20` (identificador `v20_ts20_rubik_100`).

No se dispone de información sobre el número de tokens o episodios de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card documenta una escalera de hitos de checkpoints (de `ckpt-50` a `ckpt-98-ts20`) que muestra una progresión de la tasa de resolución del 55,71% al 98,21% en el benchmark de 7 buckets, lo que indica un entrenamiento iterativo por checkpoints. El modelo está optimizado para inferencia en FP16 en NVIDIA L4.

## Capacidades

- Resolución de cubos de Rubik de 2x2 a 7x7 mediante búsqueda neural y reducción verificada por etapas en 7 buckets canónicos.
- Resolución de damas (draughts100) y ajedrez (chess y chess960) mediante búsqueda PUCT estilo Gumbel MuZero.
- Búsqueda A* ponderada en GPU con paralelismo por eje canónico y equivalencia SO(3).
- Búsqueda neural por haz de anchura progresiva.
- Planificación multi-paso y razonamiento de búsqueda en dominios estructurados.
- Adaptadores DoRA de rango 64 específicos por dominio.
- No dispone de generación de texto, visión, audio, tool calling, function calling ni capacidades multilingües documentadas.

## Casos de uso

- Resolución automática de cubos de Rubik de 2x2 a 7x7: el modelo logra el 100% de resolución neural pura en los seis buckets de cubo (240/240 episodios) y el 100% de resolución completa con reducción verificada por etapas, lo que lo hace adecuado para sistemas de verificación de soluciones y generación de secuencias de movimientos.
- Benchmarking de algoritmos de búsqueda y planificación: la escalera de checkpoints y los benchmarks por bucket permiten evaluar el impacto de mejoras en búsqueda A* y búsqueda neural por haz en un entorno reproducible.
- Investigación en world models y planificación con MoE: la arquitectura TS-LAJEPA-MoE v3 con adaptadores DoRA por dominio sirve como base para experimentos de planificación multi-dominio.
- Motores de juego para damas y ajedrez: el modelo resuelve el 100% de los episodios de draughts100 y el 95% de chess en el benchmark de 9 buckets, con búsqueda PUCT estilo Gumbel MuZero.
- Evaluación de robustez ante scrambles arbitrarios: en el stress benchmark de 80 cubos con profundidad 30–60, el modelo alcanza el 100% de resolución completa (80/80) con una mediana de 49,5 pasos, útil para validar robustez en condiciones no controladas.
- Integración en pipelines de verificación de soluciones: la combinación de búsqueda neural y reducción verificada por etapas permite generar y validar soluciones de forma determinista en dominios de planificación.

## Benchmarks y rendimiento

| Bucket | ckpt-95 Neural-Only % | ckpt-98-ts20 Neural-Only % | Episodios | Distance MAE | Route Opt. | Avg ms/ep |
|---|---:|---:|---:|---:|---:|---:|
| rubik_2x2 | 100,0% | 100,0% (40/40) | 40 | 1,429 | 1,000 | 130,3 |
| rubik_3x3 | 90,0% | 100,0% (40/40) | 40 | 0,950 | 0,991 | 1203,9 |
| rubik_4x4 | 90,0% | 100,0% (40/40) | 40 | 0,963 | 0,997 | 2108,2 |
| rubik_5x5 | 92,5% | 100,0% (40/40) | 40 | 0,888 | 1,000 | 8444,0 |
| draughts100 | 100,0% | 100,0% (40/40) | 40 | 1,801 | 0,944 | 1029,6 |
| chess | 95,0% | 95,0% (38/40) | 40 | 0,676 | 0,942 | 1914,7 |
| chess960 | 97,5% | 92,5% (37/40) | 40 | 0,759 | 0,966 | 2125,0 |
| rubik_6x6 (ext) | 80,0% | 100,0% (40/40) | 40 | 0,573 | 0,991 | 5085,1 |
| rubik_7x7 (ext) | 85,0% | 100,0% (40/40) | 40 | 0,657 | 0,994 | 12553,6 |

Resumen agregado: tasa de resolución neural pura del 98,21% en el benchmark de 7 buckets (275/280) y del 98,61% en el de 9 buckets (355/360). Los seis buckets de cubo de Rubik (2x2–7x7) alcanzan el 100,00% neural puro (240/240) y el 100,00% de resolución completa con reducción verificada por etapas.

Stress benchmark de scrambles arbitrarios (80 cubos, profundidad 30–60, seed=20261208): resolución completa del 100,0% (80/80, mediana de 49,5 pasos, p95 de 236,0 pasos); resolución neural pura del 25,00% (20/80), 6,67 veces superior a ckpt-95 (3,75%, 3/80). El bucket rubik_2x2 alcanza el 100,0% neural puro (20/20) frente al 15,0% de ckpt-95; rubik_3x3, rubik_4x4 y rubik_5x5 alcanzan el 100,0% de resolución completa (20/20 cada uno).

Verificación externa de ajedrez frente a Stockfish UCI (Elo=1500): 0 victorias, 2 tablas, 14 derrotas en 16 partidas; ACPL de 178,6; SPRT Elo Delta de -470,4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 13,0 GB en safetensors y la model card indica inferencia en FP16 en NVIDIA L4.
- GPU recomendadas: NVIDIA L4 documentada como acelerador de referencia; no se especifican otras GPU.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repositorio (13,0 GB) sugiere que requiere GPU de gama alta o profesional, pero no se confirma.
- Opciones de despliegue: librería `basalt` (PyTorch) con pesos en safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempos medios por episodio documentados en el benchmark, desde 130,3 ms/ep en rubik_2x2 hasta 12553,6 ms/ep en rubik_7x7.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo pertenece a una categoría específica (world models y solvers de planificación con MoE) para la que no se han facilitado alternativas con parámetros, contexto, rendimiento, licencia y disponibilidad comparables.

## Limitaciones y advertencias

- Modelo no lingüístico: no soporta generación de texto, visión, audio ni capacidades multilingües; su ámbito se limita a planificación y juegos estructurados.
- Rendimiento débil en ajedrez frente a motores externos: 0W-2D-14L frente a Stockfish Elo=1500, con ACPL de 178,6 y SPRT Elo Delta de -470,4.
- Resolución neural pura limitada en scrambles arbitrarios de profundidad 30–60: solo el 25,00% (20/80) se resuelve sin reducción verificada por etapas.
- Ligera regresión en chess960 respecto a ckpt-95 (92,5% frente a 97,5%) y en chess sin mejora (95,0% en ambos).
- Tiempos de inferencia elevados en cubos grandes: 8444,0 ms/ep en rubik_5x5 y 12553,6 ms/ep en rubik_7x7.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribución específicas.
- No se dispone de información sobre sesgos, riesgo de alucinación en el sentido lingüístico, ni limitaciones de contexto o idioma, al no ser un modelo de lenguaje.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/basalt-ts-v3-solver
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
