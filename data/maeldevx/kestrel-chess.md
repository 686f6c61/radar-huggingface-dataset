# maeldevx/kestrel-chess

## Resumen

Kestrel es un transformer ajedrecístico bidireccional con profundidad recurrente ("looped"), desarrollado por Emanuel Soares (publicado bajo el usuario maeldevx), que resuelve el problema de la planificación amortizada en ajedrez con un presupuesto de parámetros extremadamente reducido: 983.979 parámetros (1,977 MB en FP16). El modelo se entrena desde cero sobre representaciones crudas del tablero de 64 casillas, sin características ajedrecísticas hechas a mano ni convoluciones espaciales, y excluye estrictamente las 56.488 claves FEN de los rompecabezas de test de DeepMind para evitar contaminación del benchmark.

La relevancia del modelo reside en su relación entre rendimiento y coste computacional: con menos de 1 millón de parámetros alcanza un 77,95% de precisión en el conjunto de 10.000 rompecabezas de DeepMind en régimen 0-ply con una sola pasada hacia delante (R=4), y un 87,05% en régimen 1-ply con búsqueda híbrida Top-8, superando ligeramente el checkpoint público AC-9M de DeepMind (86,2% ± 0,7%) con 9,1 veces menos parámetros y aproximadamente 4,2 veces menos FLOPs.

El modelo aplica escalado en tiempo de test latente: incrementar el número de bucles recurrentes (R) en inferencia mejora el rendimiento incluso fuera de distribución (R=5, 6 y 8), lo que demuestra una forma de planificación amortizada aprendida dentro de un presupuesto de 2 MB. La licencia es MIT y los pesos se distribuyen en formato safetensors junto con variantes (base, v1 y un profesor denso de 12 capas con 8,9 millones de parámetros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional con profundidad recurrente (looped), sin convoluciones espaciales, sobre representacion cruda de 64 casillas |
| Parametros totales | 983.979 (modelo campeon); variante v1: 926.731; profesor denso 12 capas: 8.899.379 |
| Parametros activos | No aplica (no es MoE); el profesor denso de 12 capas se usa como teacher |
| Longitud de contexto | No disponible (entrada fija de tablero de 64 casillas) |
| Tipos de cuantizacion | No disponible; pesos publicados en FP16 |
| Idiomas soportados | No aplica (modelo especifico de ajedrez); no disponible en la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

Kestrel es un transformer bidireccional con profundidad recurrente: el mismo bloque se aplica repetidamente un numero configurable de veces (R), lo que permite escalar el computo en inferencia sin aumentar el numero de parametros. La entrada es una representacion cruda del tablero de 64 casillas, sin features de ajedrez hechas a mano ni convoluciones espaciales; esto contrasta con alternativas como chessformer, que usa convoluciones depthwise 5x5 de caballo y rey. El modelo se entrena desde cero y adopta convenciones de representacion y exclusion de datos del proyecto MIT d3xvn/pawn, excluyendo estrictamente las 56.488 claves FEN de los rompecabezas de test de DeepMind.

El entrenamiento incluye una fase de "cooldown" (de ahi la variante Kestrel-Base previa al cooldown) y produce un modelo campeon con R=4 como configuracion entrenada. La innovacion principal es el escalado en tiempo de test latente: aumentar R en inferencia (hasta R=8) mantiene o mejora ligeramente el rendimiento en distribucion y degrada de forma suave fuera de distribucion (77,89% con R=5, 77,40% con R=6 y 75,59% con R=8 frente a 77,95% con R=4). Ademas, el modelo soporta dos regimenes de inferencia: 0-ply (una pasada, 371,58 MFLOPs con R=4) y 1-ply con busqueda (Top-5 PureVal o Top-8 Hybrid con beta=4,5, hasta 3,344 GFLOPs). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Seleccion de jugadas de ajedrez a partir de una posicion dada, devolviendo jugada en formato UCI y probabilidad de victoria estimada.
- Razonamiento posicional sin features hechas a mano: el modelo infiere directamente de la representacion cruda del tablero.
- Escalado en tiempo de test latente: el usuario puede aumentar el numero de bucles recurrentes (R) en inferencia para ganar precision a costa de FLOPs.
- Dos regimenes de inferencia: 0-ply (una sola pasada) y 1-ply con busqueda sobre candidatos (Top-5 PureVal o Top-8 Hybrid).
- Evaluacion de posiciones mediante probabilidad de victoria (win probability) devuelta junto con la jugada.
- Implementaciones en PyTorch y JAX con resultados verificados en ambos frameworks (75,14%/75,10% con R=2; 77,95%/78,10% con R=4).
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues: es un modelo especializado exclusivamente en ajedrez.

## Casos de uso

- Analisis de posiciones en tiempo real en aplicaciones de ajedrez: el modelo devuelve jugada y probabilidad de victoria con una sola pasada de 371,58 MFLOPs (R=4), adecuado para entornos con presupuesto computacional muy limitado como moviles o dispositivos embebidos.
- Motores de ajedrez ligeros embebidos: con 1,977 MB en FP16 y menos de 1 millon de parametros, puede integrarse en aplicaciones de escritorio o web sin infraestructura GPU dedicada.
- Generacion de puzzles y evaluacion de dificultad: el modelo clasifica posiciones por probabilidad de victoria, lo que permite calibrar la dificultad de ejercicios para jugadores de distintos niveles (rendimiento medido del 44,46% en el rango 2000-2399 y 18,58% en 2400-2799).
- Investigacion en planificacion amortizada y escalado en tiempo de test: sirve como banco de pruebas reproducible (codigo MIT, pesos abiertos) para estudiar como el computo recurrente en inferencia sustituye a la busqueda explicita.
- Benchmarking de modelos ajedrecisticos de bajo presupuesto: su conjunto de resultados verificados en PyTorch y JAX y la exclusion documentada de los puzzles de DeepMind lo convierten en una referencia para comparar arquitecturas sub-1M.
- Educacion y entrenamiento: la probabilidad de victoria estimada permite explicar la calidad de una jugada en herramientas de ensenanza de ajedrez, con la ventaja de un coste de inferencia minimo.
- Comparacion de regimenes de busqueda en produccion: permite alternar entre 0-ply (1 pasada) y 1-ply Top-8 Hybrid (9 pasadas, 3,344 GFLOPs) segun la latencia disponible, con una mejora documentada de 77,95% a 87,05% en los puzzles de DeepMind.

## Benchmarks y rendimiento

Resultados publicados en la model card (precision sobre el conjunto de 10.000 rompecabezas de DeepMind, verificados en PyTorch y JAX):

| Regimen | Pasadas/jugada | FLOPs/jugada | DeepMind 10k (PT / JAX) | 2000-2399 | 2400-2799 |
|---|---:|---:|---:|---:|---:|
| 0-ply 1-forward (R=2, entrenado) | 1 | 207,31 M | 75,14% / 75,10% | 38,41% | 14,20% |
| 0-ply 1-forward (R=3, entrenado) | 1 | 289,44 M | 77,64% / 77,66% | 44,17% | 19,00% |
| 0-ply 1-forward (R=4, entrenado) | 1 | 371,58 M | 77,95% / 78,10% | 44,46% | 18,58% |
| 0-ply extrapolacion OOD (R=5 / 6 / 8) | 1 | 454 / 536 / 700 M | 77,89% / 77,40% / 75,59% | no disponible | no disponible |
| 1-ply Top-5 PureVal (R=4) | 6 | 2,229 G | 86,26% / 86,28% | 63,05% | 30,27% |
| 1-ply Top-8 Hybrid (beta=4,5, R=4) | 9 | 3,344 G | 87,05% / 87,10% | 63,85% | 30,48% |

Comparaciones directas reportadas:

| Comparacion | Resultado |
|---|---|
| 0-ply vs d3xvn/pawn (942K, 112,5 MFLOPs, 74,61%) | +3,34 pp en los 10k puzzles (z=9,381, p=6,52e-21) con 3,30x FLOPs; con R=2 (1,84x FLOPs) +0,53 pp (p=0,143) |
| Partidas vs d3xvn/pawn (200 partidas con colores intercambiados) | 69W-99D-32L (59,25%, +65,0 ± 34,3 Elo trinomial) |
| 0-ply vs mehulrao/chessformer (898K, convoluciones 5x5) | chessformer autodeclara 78,90% frente a 77,95% de Kestrel |
| 0-ply vs Stockfish 16 (1600/1900/2200, 90 partidas a 20 ms/jugada) | 71,7% bruto / 66,1% ajustado por repeticion (frente a 51,7% / 43,9% de d3xvn/pawn) |
| 1-ply vs DeepMind AC-9M (9M, 18 MB, 14,2 GFLOPs) | 87,05% PT / 87,10% JAX con 3,344 GFLOPs, frente a 86,2 ± 0,7% del checkpoint publico AC-9M; 9,1x menos parametros y ~4,2x menos FLOPs |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP16 para los pesos del modelo campeon (1,977 MB); el profesor denso de 12 capas ocupa 17,82 MB. El cuello de botella es el estado de activaciones y el grafo de inferencia, no los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en CPU y en GPUs integradas. Para lotes grandes o busqueda 1-ply con muchas pasadas, una RTX 4090 o A100 resulta sobredimensionada pero ofrece latencia minima.
- Cabe en cualquier GPU de consumo, incluida la gama baja y GPUs integradas; tambien es viable en CPU.
- Opciones de despliegue: el paquete `kestrel` (PyTorch) y la implementacion JAX del repositorio github.com/maelrx/kestrel-chess; carga de pesos via `KestrelModel.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras de latencia; los costes computacionales por jugada si estan documentados (207,31 MFLOPs con R=2 hasta 3,344 GFLOPs con 1-ply Top-8 Hybrid).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento DeepMind 10k | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Kestrel (0-ply, R=4) | 983.979 | Tablero 64 casillas | 77,95% (1 pasada, 371,58 MFLOPs) | MIT | Pesos safetensors en HF |
| Kestrel (1-ply Top-8 Hybrid) | 983.979 | Tablero 64 casillas | 87,05% (9 pasadas, 3,344 GFLOPs) | MIT | Pesos safetensors en HF |
| d3xvn/pawn | 942K | Tablero 64 casillas | 74,61% (112,5 MFLOPs) | MIT (convenciones adoptadas) | Disponible |
| mehulrao/chessformer | 898K | Tablero con convoluciones 5x5 | 78,90% (autodeclarado) | No disponible en la informacion | Disponible |
| DeepMind AC-9M | 9M | No disponible | 86,2 ± 0,7% (1-ply, 14,2 GFLOPs) | No disponible en la informacion | Checkpoint publico |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en ajedrez: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues ni multimodales.
- Rendimiento limitado en posiciones de alto nivel: 18,58% en el rango 2400-2799 y 44,46% en 2000-2399 con 0-ply, muy por debajo del rendimiento en el conjunto general de puzzles.
- El escalado en tiempo de test fuera de distribucion degrada el rendimiento: R=8 cae a 75,59% frente al 77,95% de R=4, por lo que aumentar bucles no mejora indefinidamente.
- Riesgo de alucinacion en el sentido de jugadas legales pero suboptimas: al no integrar reglas explicitas en la arquitectura, la legalidad y calidad de la jugada dependen del aprendizaje, no de una validacion formal documentada.
- La comparacion con chessformer se basa en el resultado autodeclarado de este ultimo (78,90%), no en una evaluacion independiente.
- El resultado frente a Stockfish 16 se obtuvo con solo 90 partidas a 20 ms/jugada y con niveles limitados (1600/1900/2200), por lo que no debe extrapolarse a fuerzas mayores.
- No se documentan sesgos, composicion del dataset de entrenamiento ni numero de tokens; la reproducibilidad completa del entrenamiento no esta garantizada.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias; verificar la procedencia de las convenciones heredadas de d3xvn/pawn si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maeldevx/kestrel-chess
- Codigo y paper: https://github.com/maelrx/kestrel-chess
- Proyecto de referencia d3xvn/pawn: https://huggingface.co/d3xvn/pawn
- Modelo comparado mehulrao/chessformer: https://huggingface.co/mehulrao/chessformer
