# jromanghf/femtochess-gaia

## Resumen

FemtoChess GaiaNet P4-B es una coleccion de dos redes neuronales NNUE (red de evaluacion eficiente para ajedrez) entrenadas por el autor jromanghf para su proyecto Gaia, un motor de ajedrez open source. Las redes estan disenadas especificamente para ejecutarse en FemtoChess, un ordenador de ajedrez para tableros electronicos basado en el microcontrolador ESP32-P4, cuyas limitaciones de memoria y de SIMD entero obligan a redes mucho mas pequenas que las de escritorio.

El repositorio incluye dos variantes con la misma arquitectura: `gaianet-p4b-n3200.bin`, la recomendada para FemtoChess, entrenada con 3.200 superbatches de unos 100 millones de posiciones cada uno, y `gaianet-p4b-n800.bin`, la primera red entrenada para la placa, con 800 superbatches. Cada fichero ocupa aproximadamente 3,25 MB e incluye un footer de integridad con hash de arquitectura y hash de contenido que se verifica al cargar.

La relevancia es acotada pero clara: demuestra que es posible entrenar y desplegar evaluacion NNUE de calidad competitiva en un microcontrolador con aritmetica entera, sin GPU ni redes de escritorio, y sirve como referencia para desarrolladores de ajedrez embebido que necesiten integrar evaluacion neuronal en hardware muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NNUE (Efficiently Updatable Neural Network), feature transformer de 256 neuronas y cabeza con 8 stacks de salida |
| Parametros totales | 3.249.248 bytes de parametros por fichero (int8 en el transformer, int16 en acumuladores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de evaluacion de posiciones de ajedrez, no de texto) |
| Tipos de cuantizacion | int8 con acumuladores int16 en el feature transformer; formato propietario P4-B |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.bin` propietario de Gaia (formato P4-B, 3.249.264 bytes por fichero con footer de integridad) |

## Arquitectura y entrenamiento

La red sigue el diseno NNUE: una capa de entrada de 768 features (6 tipos de pieza x 2 colores x 64 casillas) con 16 king buckets simetricos por fichero, seguida de un feature transformer de 256 neuronas con pesos int8 y acumuladores int16. No utiliza threat inputs. La cabeza de salida emplea 8 stacks seleccionados segun el material de la posicion, siguiendo el esquema de las redes T7 de Gaia.

El entrenamiento se realizo con el entrenador propio de Gaia, usando superbatches de aproximadamente 100 millones de posiciones. La variante n3200 acumula 3.200 superbatches y alcanza una perdida final de 0,006198; la n800 usa 800 superbatches con una perdida final de 0,006329. Ambas comparten arquitectura identica y difieren unicamente en el numero de iteraciones de entrenamiento. En el ESP32-P4, FemtoChess ejecuta la evaluacion con kernels PIE (SIMD entero) que producen exactamente los mismos resultados enteros que el codigo escalar de Gaia.

## Capacidades

- Evaluacion de posiciones de ajedrez mediante red neuronal NNUE, disenada para integrarse en motores de busqueda alfa-beta.
- Ejecucion en hardware embebido con aritmetica entera (SIMD PIE del ESP32-P4), sin necesidad de coma flotante.
- Compatibilidad con el motor Gaia mediante el flag `nnue-p4`.
- Verificacion de integridad al cargar: hash de arquitectura y hash de contenido en el footer del fichero.
- No dispone de generacion de texto, razonamiento simbolico general, tool calling, capacidades multilingues ni vision: es exclusivamente un evaluador de ajedrez.

## Casos de uso

- Ordenadores de ajedrez embebidos: integrar `gaianet-p4b-n3200.bin` en un motor alfa-beta sobre ESP32-P4 para obtener evaluacion neuronal de calidad dentro de un presupuesto de 3,25 MB de memoria, algo inviable con redes de escritorio.
- Desarrollo de motores de ajedrez para microcontroladores: usar la variante n800 como red ligera de referencia y la n3200 como red de produccion, comparando perdidas de entrenamiento (0,006329 frente a 0,006198) y coste de carga.
- Investigacion sobre NNUE embebido: emplear la arquitectura (768 features, 16 king buckets, 256 neuronas, 8 stacks por material) como punto de partida reproducible para experimentos de cuantizacion int8/int16 en hardware restringido.
- Validacion de pipelines de entrenamiento: comparar dos redes de misma arquitectura con distinto numero de superbatches para estudiar el efecto de la cantidad de datos en la perdida final.
- Verificacion de integridad en produccion: el footer con hashes permite comprobar que el fichero cargado en la placa no ha sido alterado antes de usarlo en un torneo o competicion.
- Integracion en tableros electronicos con Gaia: usar el flag `nnue-p4` del motor Gaia para cargar las redes y obtener evaluacion consistente entre escritorio y placa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva proporcionada es la perdida final de entrenamiento: 0,006198 para `gaianet-p4b-n3200.bin` y 0,006329 para `gaianet-p4b-n800.bin`. No hay datos de Elo, profundidad de busqueda ni tasa de aciertos en posiciones de prueba.

## Requisitos de hardware

- Memoria: cada red ocupa 3.249.264 bytes (aproximadamente 3,25 MB) en almacenamiento y debe residir en la RAM del dispositivo durante la inferencia; el ESP32-P4 es el objetivo declarado.
- GPU: no requiere GPU; la inferencia es enteramente en CPU con aritmetica entera.
- Consumer GPU: no aplica; el modelo esta pensado para microcontroladores, no para tarjetas graficas.
- Despliegue: motor Gaia (escritorio, con `nnue-p4`) y FemtoChess sobre ESP32-P4 con kernels PIE. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otras redes NNUE comparables (por ejemplo, redes de Stockfish o de otros motores embebidos) con los que contrastar parametros, rendimiento o licencia.

## Limitaciones y advertencias

- Es un evaluador de ajedrez, no un modelo de lenguaje: no admite prompts, generacion de texto ni ninguna tarea fuera de la evaluacion de posiciones.
- El formato de pesos es propietario de Gaia (P4-B); solo puede cargarse con el flag `nnue-p4` de Gaia o con implementaciones compatibles como FemtoChess.
- La licencia GPL-3.0 impone obligaciones de copyleft: cualquier distribucion de software que incorpore estas redes debe publicarse bajo GPL-3.0, lo que puede condicionar su uso en productos comerciales cerrados.
- La arquitectura esta fijada a las dimensiones de entrada (768 features, 16 king buckets) y a 8 stacks de salida; no es extensible sin reentrenar.
- No hay datos publicados de fuerza de juego (Elo) ni de comportamiento en posiciones tacticas; la unica evidencia de calidad es la perdida de entrenamiento.
- El rendimiento real depende de los kernels PIE del ESP32-P4; en otros microcontroladores sin SIMD entero equivalente la latencia no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jromanghf/femtochess-gaia
- Repositorio del motor Gaia: https://github.com/jromang/gaiachess
