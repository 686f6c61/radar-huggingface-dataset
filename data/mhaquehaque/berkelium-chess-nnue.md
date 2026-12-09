# Mhaquehaque/berkelium-chess-nnue

## Resumen

Berkelium Chess NNUE (run 1) es una red neuronal de evaluacion para el motor de ajedrez Stockfish, desarrollada por el usuario Mhaquehaque (kmmohaimenulhaque-code) como experimento de reproducibilidad de la pipeline de entrenamiento NNUE. Se trata de un fine-tune de la red oficial `nn-6abd563d6cfa.nnue` que distribuye Stockfish, entrenado con nnue-pytorch sobre binpacks oficiales del proyecto Stockfish (licencia ODbL-1.0) durante 7,15 horas en dos Tesla T4 en Kaggle.

El modelo resuelve el problema de generar y validar de extremo a extremo una red NNUE compatible con Stockfish: el autor verifico un round-trip byte-exacto `.nnue -> .pt -> .nnue`, lo que demuestra que la pipeline de conversion es determinista. Sin embargo, el propio autor declara de forma honesta que la red es aproximadamente 41 Elo mas debil que la red oficial en un SPRT de mas de 483 partidas a 10+0,1 (aun en ejecucion en el momento de la subida), y que no se usa en produccion en el motor Berkelium.

Por tanto, no es un modelo de lenguaje ni un modelo multimodal: es un artefacto binario de evaluacion de posiciones de ajedrez (NNUE) de 138.360.543 bytes, pensado para integracion en Stockfish y motores derivados. Su relevancia es documental y de investigacion: sirve como prueba reproducible de pipeline y como base para futuros runs de entrenamiento, no como sustituto de la red oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal NNUE (efficiently updatable neural network) para evaluacion de ajedrez, formato Stockfish |
| Parametros totales | no disponible (el tamano del fichero es de 138.360.543 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; evalua posiciones de tablero) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.nnue` (binario nativo de Stockfish); conversion intermedia a `.pt` para entrenamiento con nnue-pytorch |
| Checksum | sha256 `bcb3963a7a7e61d7dcd36055e021d22b19cc2c0b94c2c2b98194b4eeff0a1d39` |
| Tamano del repo | 0,1 GB |
| Red base | `nn-6abd563d6cfa.nnue` (red oficial de Stockfish) |

## Arquitectura y entrenamiento

La red sigue la arquitectura NNUE de Stockfish, una red neuronal de evaluacion disenada para actualizacion incremental eficiente durante la busqueda alfa-beta: las features de entrada se actualizan de forma diferencial al mover una pieza, lo que reduce el coste computacional por nodo. El autor no detalla en la model card la topologia exacta (capas, dimensiones de embedding o numero de features), por lo que esos datos no estan disponibles.

El entrenamiento se realizo con nnue-pytorch sobre binpacks oficiales de `official-stockfish/master-binpacks` (licencia ODbL-1.0), en Kaggle con 2x Tesla T4 durante 7,15 horas. Se trata de un fine-tune de la red ya distribuida con Stockfish, no de un entrenamiento desde cero. La innovacion tecnica destacable es la verificacion del round-trip `.nnue -> .pt -> .nnue` byte-exacto (Gate 0), que valida la fidelidad de la conversion de formatos. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, ya que no aplican a este tipo de artefacto.

## Capacidades

- Evaluacion estatica de posiciones de ajedrez en formato compatible con Stockfish.
- Integracion como red de evaluacion en Stockfish y motores derivados que acepten el formato `.nnue`.
- Actualizacion incremental de features durante la busqueda (propia de la arquitectura NNUE).
- Conversion bidireccional `.nnue` <-> `.pt` con fidelidad byte-exacta verificada.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingues.

## Casos de uso

- Reproduccion de pipelines de entrenamiento NNUE: el artefacto y el round-trip byte-exacto permiten a investigadores validar sus propias pipelines de conversion y entrenamiento con nnue-pytorch antes de escalar a runs mayores.
- Benchmarking de SPRT: sirve como red de control en pruebas SPRT frente a la red oficial, util para calibrar la sensibilidad de la metodologia de test a 10+0,1.
- Desarrollo de motores derivados de Stockfish: integrable en builds experimentales que quieran comparar redes, aunque el autor advierte que es mas debil que la oficial.
- Docencia sobre NNUE: ejemplo real y pequeno (0,1 GB) para explicar la arquitectura, el formato binario y el flujo de entrenamiento en cursos de ajedrez por computadora.
- Auditoria de licencias y datos: caso practico de derivacion GPL-3.0 a partir de red Stockfish y de datos ODbL-1.0, util para estudiar obligaciones de atribucion y copyleft.
- Base para futuros runs: punto de partida para fine-tunes posteriores que corrijan la perdida de ~41 Elo observada, por ejemplo ajustando hiperparametros o ampliando datos.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| SPRT vs red oficial `nn-6abd563d6cfa.nnue` | ~41 Elo mas debil (tendencia a H0) | 483+ partidas, 10+0,1, aun en ejecucion al subir |
| Gate 0 round-trip `.nnue -> .pt -> .nnue` | Byte-exacto | Conversion con nnue-pytorch |

No se han publicado resultados de benchmarks adicionales (por ejemplo, tasas de acierto en posiciones o comparativas con otras redes NNUE) en la informacion disponible.

## Requisitos de hardware

- Inferencia: al integrarse en Stockfish, la red se ejecuta en CPU; no requiere VRAM dedicada. El coste depende del motor y del numero de hilos, no del fichero de 138 MB.
- GPU recomendadas: no aplica para inferencia en motor; para reentrenamiento, el autor uso 2x Tesla T4 (16 GB cada una) en Kaggle.
- Cabe en cualquier consumer GPU para reentrenamiento: T4, RTX 3060/4090, etc., siempre que se disponga de memoria suficiente para el binpack y el modelo en `.pt`.
- Opciones de despliegue: Stockfish (binario oficial o compilacion propia) cargando el `.nnue`; nnue-pytorch para entrenamiento y conversion.
- Latencia y throughput: no disponibles para esta red en concreto; dependen de la build de Stockfish, del hardware y de la profundidad de busqueda.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Estado |
|---|---|---|---|---|
| Berkelium Chess NNUE run 1 | NNUE (Stockfish) | 138.360.543 bytes | GPL-3.0 | Experimental, ~41 Elo mas debil que la oficial |
| `nn-6abd563d6cfa.nnue` (Stockfish oficial) | NNUE (Stockfish) | no disponible | GPL-3.0 | En produccion en Stockfish |
| Otras redes NNUE de Stockfish (master-binpacks) | NNUE (Stockfish) | no disponible | GPL-3.0 | Distribuidas con el motor |

No se dispone de datos publicos de otras redes NNUE comparables (por ejemplo, de Leela Chess Zero u otros motores) en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior: aproximadamente 41 Elo mas debil que la red oficial en SPRT a 10+0,1; no recomendada para produccion ni para juego competitivo.
- Estado experimental: el autor la publica como prueba de pipeline y reproducibilidad, no como red lista para usar.
- Datos incompletos: no se detalla la topologia, el numero de parametros ni la composicion exacta del dataset de entrenamiento.
- Licencia GPL-3.0: cualquier redistribucion o integracion en un motor derivado debe cumplir las obligaciones copyleft de la GPL, incluyendo la disponibilidad del codigo fuente.
- Datos de entrenamiento ODbL-1.0: los binpacks de Stockfish tienen obligaciones de atribucion y compartir-igual que deben respetarse.
- Sin capacidades de lenguaje: no debe confundirse con un modelo de lenguaje; no procesa texto, codigo ni imagenes.
- Riesgo de sobreajuste o sesgo de datos: al ser un fine-tune sobre binpacks oficiales, hereda las caracteristicas y posibles sesgos de esos datos, aunque no se documentan analisis especificos.
- Sin garantias de soporte: repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Mhaquehaque/berkelium-chess-nnue
- Repositorio del motor y UI: https://github.com/kmmohaimenulhaque-code/exp-stream
- Demo jugable: https://berkelium-chess-ui.onrender.com
- Binpacks oficiales de Stockfish (datos de entrenamiento): https://github.com/official-stockfish/master-binpacks
- nnue-pytorch: https://github.com/official-stockfish/nnue-pytorch
- Stockfish: https://github.com/official-stockfish/Stockfish
