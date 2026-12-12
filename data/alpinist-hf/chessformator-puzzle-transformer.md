# alpinist-HF/chessformator-puzzle-transformer

## Resumen

Chessformator Puzzle Transformer es un modelo experimental de generacion de posiciones de ajedrez desarrollado por alpinist-HF. Se trata de un transformer "board-first" de 37,8 millones de parametros que propone posiciones de tablero asociadas a seis temas tacticos concretos: ataque descubierto, horquilla, pieza colgada, ataque al flanco de rey, clavada y rayos X. El modelo no genera movimientos ni soluciones, solo posiciones candidatas que la aplicacion Chessformator valida despues con un motor Stockfish local.

El modelo es un checkpoint de 20.000 actualizaciones de un entrenamiento con retroalimentacion de resultados, exportado en fp16 dentro de un unico fichero `model.safetensors`. Su arquitectura es un transformer de 12 capas con anchura 512 y 8 cabezas de atencion que opera sobre 64 tokens de casilla en orden `a8`-`h1`, con un muestreador iterativo de tablero enmascarado. No dispone de cabeza de movimientos.

Es relevante principalmente como pieza de un ecosistema cerrado: el modelo esta marcado como obsoleto y sustituido por `chessformator-puzzle-generator-v2`, un generador de difusion unificado de 66 temas con soluciones de movimiento conjuntas. Los pesos usan un codec de tokens de casilla propio y un muestreador MLX personalizado, por lo que no son un modelo estándar de Hugging Face Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "board-first" sobre 64 tokens de casilla; 12 capas, anchura 512, 8 cabezas de atencion |
| Parametros totales | 37.843.469 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 64 tokens de casilla) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | en (metadatos del modelo; la salida es una posicion de ajedrez, no texto libre) |
| Licencia | MIT (pesos y metadatos del repositorio) |
| Formato de pesos | safetensors (fp16, `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 12 capas y 512 dimensiones con 8 cabezas de atencion que representa el tablero como una secuencia de 64 tokens, uno por casilla, en orden `a8` a `h1`. La generacion se realiza mediante un muestreador iterativo de tablero enmascarado: el modelo propone posiciones completas y no dispone de cabeza de movimientos, por lo que la solucion tactica se delega al motor de ajedrez de la aplicacion anfitriona. Los pesos se exportan en fp16 desde el checkpoint congelado de 20.000 actualizaciones identificado en `manifest.json`.

El entrenamiento parte del conjunto de puzzles CC0 de Lichess y utiliza guiado de profesor del modelo `naapeli/chess-puzzle-generator` V2, fijado en la revision `f9a8ae63a21defb9c7f207ae20f256d2ce93d504`. El manifiesto registra hashes SHA-256 del checkpoint y del contrato de entrenamiento. El autor no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; el entrenamiento se describe como "outcome-feedback" sin mas detalle.

## Capacidades

- Generacion de posiciones de tablero de ajedrez para seis temas tacticos: ataque descubierto, horquilla, pieza colgada, ataque al flanco de rey, clavada y rayos X.
- Muestreo iterativo de tableros enmascarados mediante un decoder propio (no autorregresivo clasico).
- Salida limitada a posiciones: no genera movimientos, lineas ni soluciones.
- Integracion con validacion externa: la app Chessformator comprueba legalidad, existencia de jugada ganadora, unicidad, estabilidad y coherencia tematica con Stockfish.
- Ejecucion local y offline tras la descarga inicial; no ofrece endpoint alojado.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de puzzles para entrenamiento tactico: el modelo propone posiciones candidatas por tema que, tras el filtrado con Stockfish, pueden incorporarse a un banco de ejercicios de ajedrez.
- Investigacion sobre generacion estructurada de tableros: sirve como banco de pruebas para estudiar representaciones token-a-token de un tablero de 64 casillas en lugar de representaciones FEN.
- Comparativa de paradigmas generativos: al existir una version de difusion posterior del mismo autor, permite contrastar transformer con difusion en una tarea de generacion discreta y altamente restringida.
- Prototipado en la app Chessformator para macOS: un usuario puede seleccionar el modo Transformer y generar posiciones localmente sin conexion.
- Docencia sobre validacion de salidas generativas: el flujo modelo-mas-motor ilustra como acotar un generador probabilistico con comprobaciones deterministas de legalidad y unicidad.
- Experimentacion con cuantizacion y exportacion de pesos pequenos: con 37,8 millones de parametros y 0,1 GB de repositorio, es manejable para probar pipelines de conversion y verificacion de hashes.
- Archivo y reproducibilidad: el manifiesto con hashes SHA-256 permite reproducir exactamente el checkpoint usado en un experimento publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la comparacion con el modelo de difusion sigue en curso y que no se reclama ninguna paridad de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (37,8 millones de parametros, aproximadamente 76 MB de pesos); el consumo real depende del runtime MLX y del muestreador.
- GPU recomendadas: el modelo esta pensado para ejecutarse en Apple Silicon mediante MLX dentro de la app Chessformator para macOS; no se documentan requisitos para GPU NVIDIA.
- Cabe en cualquier GPU de consumo moderna, e incluso en CPU, dado el tamano reducido.
- Opciones de despliegue: muestreador MLX personalizado de Chessformator; no es compatible de forma directa con vLLM, llama.cpp, Ollama ni TGI al usar un codec de tokens de casilla propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| chessformator-puzzle-transformer | 37,8 M | no disponible (64 tokens de casilla) | Generacion de posiciones, 6 temas | MIT | Obsoleto, sustituido |
| chessformator-puzzle-generator-v2 | no disponible | no disponible | Generacion de posiciones con soluciones, 66 temas, difusion | no disponible en la informacion | Activo |
| naapeli/chess-puzzle-generator V2 | no disponible | no disponible | Generacion de puzzles (profesor del entrenamiento) | no disponible en la informacion | Usado como teacher |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como obsoleto y archivado por el propio autor; se recomienda migrar a `chessformator-puzzle-generator-v2`.
- La salida es solo una posicion: no incluye solucion ni movimiento ganador. No debe tratarse como puzzle verificado sin pasar por las comprobaciones de Stockfish.
- Dependencia de un codec y un muestreador propietarios (MLX); no es un modelo intercambiable con la libreria Transformers estandar.
- Entrenado unicamente con puzzles CC0 de Lichess y guiado por un modelo profesor, lo que puede heredar sesgos de distribucion y estilo de ese corpus.
- Cobertura tematica limitada a seis temas; la version v2 amplia a 66.
- Idioma declarado en ingles en los metadatos, aunque la salida no es textual.
- Riesgo de alucinacion estructural: puede producir posiciones ilegales o sin solucion unica, mitigado solo por la validacion externa.
- La licencia MIT cubre unicamente los pesos y metadatos de este repositorio; los materiales de origen conservan sus propios terminos.
- No hay evidencia publica de calidad ni benchmarks; no se recomienda su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpinist-HF/chessformator-puzzle-transformer
- Modelo sucesor: https://huggingface.co/alpinist-HF/chessformator-puzzle-generator-v2
- Modelo profesor: https://huggingface.co/naapeli/chess-puzzle-generator (revision `f9a8ae63a21defb9c7f207ae20f256d2ce93d504`)
- Fuente de datos: puzzles CC0 de Lichess (https://database.lichess.org/#puzzles)
