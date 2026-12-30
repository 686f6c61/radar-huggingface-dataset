# Heave123/qwen-chess

## Resumen

`Heave123/qwen-chess` es un adaptador LoRA (entrenado con QLoRA en 4 bits NF4) sobre el modelo base Qwen2.5-1.5B, publicado por el usuario Heave123 como parte del proyecto ChessLM. Su tarea es concreta: recibir una posicion de ajedrez en notacion FEN y predecir el movimiento en notacion UCI (por ejemplo, `e7e5`, `g1f3` o `e7e8q`), siguiendo el formato de prompt `FEN: <posicion>` y `Move:`.

El adaptador se ha entrenado con una muestra local de 50.000 posiciones extraidas del fichero `lichess_db_standard_rated_2014-08.pgn`, divididas en 39.386 ejemplos de entrenamiento, 4.438 de validacion y 6.176 de test. El modelo base Qwen2.5-1.5B aporta una ventana de contexto de 32.768 tokens y licencia Apache 2.0, lo que permite redistribuir y usar el adaptador comercialmente sin restricciones adicionales conocidas.

Es relevante como ejemplo reproducible de ajuste fino de un LLM pequeno para una tarea estructurada de dominio (prediccion de movimientos de ajedrez), con metricas de evaluacion publicadas y scripts de carga. No es un motor de ajedrez: el propio autor advierte de que no debe presentarse como sustituto de Stockfish y de que toda salida debe validarse con `python-chess` antes de usarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA PEFT; LoRA rank 8, alpha 16, dropout 0.05 |
| Parametros totales | Modelo base Qwen2.5-1.5B: 1.500 millones (aproximado, dato del base); parametros del adaptador: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-1.5B; durante el entrenamiento del adaptador se uso longitud de secuencia 128 |
| Tipos de cuantizacion | Entrenamiento QLoRA 4-bit NF4 con doble cuantizacion; inferencia documentada con el base en float16/float32 y opcion 4-bit NF4 via bitsandbytes |
| Idiomas soportados | Principalmente ingles para interpretar el texto FEN; salida restringida a movimientos UCI |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (`adapter_model.safetensors`) con configuracion PEFT (`adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-1.5B, un transformer decoder-only de 1.500 millones de parametros, mediante PEFT. La configuracion LoRA usa rank 8, alpha 16 y dropout 0.05, con modulos objetivo todos los modulos lineales elegibles. El entrenamiento se realizo con QLoRA en 4 bits NF4 con doble cuantizacion, batch size por dispositivo de 1, acumulacion de gradientes de 16, batch efectivo de 16, longitud de secuencia 128, tasa de aprendizaje 0,0002, optimizador AdamW (`adamw_torch`), gradient checkpointing activado, 3 epocas y semilla 42.

Los datos provienen de una muestra de 50.000 posiciones del fichero `lichess_db_standard_rated_2014-08.pgn`, procesadas por partidas y con la etiqueta igual al movimiento UCI jugado en la partida original. El split final fue de 39.386 ejemplos de entrenamiento, 4.438 de validacion y 6.176 de test. El entrenamiento se ejecuto en una NVIDIA GeForce RTX 4050 Laptop GPU y duro aproximadamente 49,9 horas. El repositorio guarda el adaptador final seleccionado por validacion, sin checkpoints intermedios.

## Capacidades

- Generacion de texto condicionada a una posicion FEN para predecir un movimiento en notacion UCI.
- Prediccion de movimientos legales e ilegales: el propio autor documenta que el 60,82% de las salidas generadas en test fueron legales, por lo que la validacion posterior es obligatoria.
- Generacion de hasta cinco candidatos mediante beam search (`num_beams=5`, `num_return_sequences=5`) para seleccionar una jugada valida.
- Salida en formato UCI, incluyendo promociones (`e7e8q`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no mantiene historial de jugadas salvo que se incluya manualmente en el prompt FEN.
- Capacidades multilingues: limitadas al texto FEN y a la salida UCI; el author indica que el idioma principal es el ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de ajedrez con LLM: integrar el adaptador en un bucle de juego donde el tablero se serializa a FEN, se genera un candidato y se valida con `python-chess`. Es adecuado porque la tarea FEN-a-UCI esta acotada y el coste de inferencia de un modelo de 1.5B es bajo.
- Evaluacion de tecnicas de ajuste fino: usar el adaptador como punto de partida para comparar QLoRA, LoRA y otros metodos sobre el mismo conjunto de posiciones historicas de Lichess.
- Generacion de candidatos para ranking: pedir cinco propuestas con beam search y filtrar por legalidad antes de puntuarlas con una heuristica o un motor externo.
- Demostracion educativa de imitacion de movimientos: mostrar como un LLM aprende la relacion posicion-jugada a partir de PGN historico, con un test set de 6.176 posiciones documentado.
- Deteccion de posiciones problematicas: analizar en que tipos de posicion falla mas el modelo (por ejemplo, promociones o finales) para mejorar el conjunto de entrenamiento.
- Componente de respaldo en una aplicacion de ajedrez: usar el adaptador para proponer jugadas cuando no hay motor disponible, siempre con validacion de legalidad y fallback aleatorio documentado.
- Investigacion sobre alucinacion en tareas estructuradas: medir la tasa de movimientos ilegales generados (39,18% en test) como indicador de fiabilidad en un dominio cerrado.

## Benchmarks y rendimiento

El autor publica la evaluacion sobre el split de test de 6.176 posiciones held-out, usando busqueda por haces con cinco candidatos y validacion con `python-chess`:

| Metrica | Resultado |
|---|---|
| Ejemplos de test | 6.176 |
| Precisión de coincidencia exacta (exact match) | 6,49% |
| Coincidencias exactas | 401 |
| Movimientos legales generados por el modelo | 60,82% |
| Movimientos generados por el modelo | 3.756 |
| Movimientos de fallback aleatorios | 39,18% |
| Movimientos de fallback | 2.420 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni Elo) en la informacion disponible. El autor indica explicitamente que el adaptador no se ha evaluado contra un motor para medir Elo ni balance de victorias, derrotas y tablas.

## Requisitos de hardware

- VRAM estimada para el modelo base Qwen2.5-1.5B: aproximadamente 3 GB en float16 y alrededor de 1 GB en 4-bit NF4; el adaptador anade una cantidad despreciable de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente; se ha entrenado y probado en una NVIDIA GeForce RTX 4050 Laptop GPU.
- Cabe en GPU de consumo: si, en cualquiera con 4 GB o mas (RTX 3050, RTX 4050, RTX 4060, GTX 1660 Super, etc.) usando float16 o cuantizacion 4-bit.
- Opciones de despliegue: carga documentada con `transformers` + `peft` + `accelerate`; cuantizacion 4-bit con `bitsandbytes`; no se documenta soporte directo con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo duro aproximadamente 49,9 horas en una RTX 4050 Laptop con 3 epocas sobre 39.386 ejemplos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. A modo de contexto estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Heave123/qwen-chess | Base 1.5B + adaptador LoRA | 32.768 (base) | FEN a UCI | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B | 1.5B | 32.768 | Generacion de texto general | Apache 2.0 | Hugging Face |
| Modelos chess-LM publicos | no disponible | no disponible | FEN a UCI | no disponible | no disponible |
| Stockfish | no aplica (motor heuristico) | no aplica | Ajedrez de fuerza | GPLv3 | stockfishchess.org |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo no es un motor de ajedrez y no debe presentarse como sustituto de Stockfish.
- Genera movimientos sintacticamente plausibles pero ilegales: en test, solo el 60,82% de las salidas generadas fueron legales.
- Un movimiento legal puede ser debil materialmente; no hay evaluacion de fuerza de juego ni Elo.
- La precision de coincidencia exacta es del 6,49%, limitada porque existen muchos movimientos validos distintos del jugado en la partida historica.
- El rendimiento puede variar segun el tipo de posicion, el historial de jugadas y el formato del prompt.
- Depende de validacion externa con `python-chess` y de un fallback aleatorio cuando ningun candidato es legal.
- Licencia Apache 2.0 heredada del base; se permite uso comercial, pero conviene revisar los terminos del modelo base Qwen2.5-1.5B si se redistribuye.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere una publicacion reciente sin uso comunitario verificado.
- No hay documentacion sobre soporte de cuantizaciones GGUF ni despliegue en llama.cpp/Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Heave123/qwen-chess
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Ficheros del repositorio: `adapter_config.json`, `adapter_model.safetensors`, `test_evaluation.json`, `training_config.json`
- Dataset fuente citado: `lichess_db_standard_rated_2014-08.pgn` (Lichess, no se proporciona enlace en la informacion disponible)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
