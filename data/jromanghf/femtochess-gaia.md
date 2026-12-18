# jromanghf/femtochess-gaia

## Resumen

femtochess-gaia es una red neuronal NNUE (Efficiently Updatable Neural Network) para motores de ajedrez, publicada por el usuario jromanghf y utilizada por el motor Gaia (github.com/jromang/gaiachess). No es un modelo de lenguaje: es un evaluador de posiciones de ajedrez disenado especificamente para FemtoChess, un ordenador de ajedrez para tableros electronicos basado en el microcontrolador ESP32-P4.

La red esta dimensionada para la memoria disponible del ESP32-P4 y su SIMD entero (PIE), ya que las redes de escritorio de Gaia resultan demasiado grandes para ese entorno. La arquitectura es una NNUE clasica con 768 caracteristicas de entrada, transformador de caracteristicas de 256 unidades y una cabeza de 8 salidas seleccionadas por material. Se entrena con el entrenador propio de Gaia durante 800 superbatches (n800).

Su relevancia es de nicho: demuestra como llevar evaluacion neuronal de calidad a hardware embebido muy limitado, con pesos int8 y acumuladores int16, y con un formato binario propio que incluye footer de integridad (hash de arquitectura y de contenido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NNUE (red neuronal eficientemente actualizable) para evaluacion de ajedrez |
| Parametros totales | 3.249.248 bytes de parametros (pesos int8/int16); numero exacto de parametros no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (evaluador de posiciones, no modelo de lenguaje) |
| Tipos de cuantizacion | pesos int8, acumuladores int16 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | Binario propio de Gaia P4-B (`gaianet-p4b-n800.bin`), con footer de integridad |

## Arquitectura y entrenamiento

La red sigue el esquema NNUE: 768 caracteristicas de entrada (6 piezas x 2 colores x 64 casillas), organizadas en 16 king buckets con simetria por columna (mirrored by file). El transformador de caracteristicas tiene 256 unidades de ancho, con pesos int8 y acumuladores int16, y no incorpora entradas de amenazas (threat inputs). La cabeza de salida dispone de 8 stacks de salida seleccionados segun el material, al estilo de las redes T7 de Gaia.

El entrenamiento se realizo con el entrenador propio de Gaia durante 800 superbatches (de ahi el sufijo n800). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens o posiciones, ni sobre tecnicas de refinamiento posteriores. El archivo de pesos ocupa 3.249.264 bytes e incluye un footer de integridad con hash de arquitectura y hash de contenido, que se verifica al cargar la red.

## Capacidades

- Evaluacion estatica de posiciones de ajedrez mediante inferencia NNUE.
- Integracion con el motor Gaia mediante la caracteristica `nnue-p4`.
- Ejecucion en ESP32-P4 con kernels PIE (SIMD entero) que producen los mismos enteros que el codigo escalar de Gaia.
- Seleccion de cabeza de salida segun el material de la posicion (8 stacks).
- Verificacion de integridad de los pesos al cargar (hash de arquitectura y contenido).
- No soporta generacion de texto, codigo, vision, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Motores de ajedrez embebidos en tableros electronicos: la red evalua posiciones dentro de FemtoChess sobre ESP32-P4, aprovechando el SIMD entero del microcontrolador para mantener tiempos de respuesta bajos con solo ~3,2 MB de pesos.
- Integracion en Gaia para analisis de posiciones: Gaia carga la red con la caracteristica `nnue-p4`, permitiendo usar el mismo evaluador en escritorio y en el dispositivo embebido con resultados enteros identicos.
- Sistemas de ajedrez de bajo consumo: al usar pesos int8 y acumuladores int16, la red cabe en la memoria del ESP32-P4 y reduce el consumo energetico frente a redes de escritorio.
- Validacion de integridad en produccion: el footer con hashes permite detectar pesos corruptos o incompatibilidades de arquitectura al arrancar el motor.
- Experimentacion con NNUE en hardware limitado: sirve como referencia para dimensionar transformadores de 256 unidades y cabezas de 8 stacks en microcontroladores.
- Desarrollo de variantes de Gaia: el formato P4-B y el entrenador propio permiten generar redes alternativas (distintos numeros de superbatches) para ajustar fuerza y tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 3,25 MB para los pesos; el acumulador y estructuras auxiliares anaden una cantidad no especificada pero pequena.
- Hardware objetivo: ESP32-P4 con SIMD entero (PIE).
- GPU recomendadas: no aplica; la red esta pensada para microcontrolador, no para GPU.
- Cabe en GPU consumer: no aplica (es un evaluador de ajedrez, no un LLM).
- Opciones de despliegue: motor Gaia con la caracteristica `nnue-p4`; en ESP32-P4 mediante FemtoChess con kernels PIE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| femtochess-gaia | NNUE para ajedrez (ESP32-P4) | ~3,25 MB | no aplica | GPL-3.0 | Hugging Face (jromanghf/femtochess-gaia) |
| Redes T7 de Gaia | NNUE para ajedrez (escritorio) | mayores que P4-B (no disponible) | no aplica | GPL-3.0 (Gaia) | Repositorio Gaia |
| Redes NNUE de Stockfish | NNUE para ajedrez | no disponible | no aplica | GPL-3.0 | Repositorio Stockfish |

No se dispone de datos de rendimiento (Elo, profundidad, nodos por segundo) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde preguntas; solo evalua posiciones de ajedrez.
- Disenada especificamente para el ESP32-P4 y el formato P4-B de Gaia; no es portable a otros motores sin conversion.
- Sin entradas de amenazas (threat inputs), lo que limita la expresividad tactica frente a redes NNUE mas grandes.
- No hay benchmarks publicados que permitan estimar su fuerza (Elo) ni compararla con redes de escritorio.
- Licencia GPL-3.0: cualquier uso o distribucion debe cumplir las obligaciones de copyleft de la GPL.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; soporte y mantenimiento no garantizados.
- El archivo de pesos debe verificarse con el footer de integridad; una carga sin verificacion puede producir evaluaciones incorrectas.

## Enlaces

- Hugging Face: https://huggingface.co/jromanghf/femtochess-gaia
- Repositorio de Gaia: https://github.com/jromang/gaiachess
- Archivo de pesos: `gaianet-p4b-n800.bin` (3.249.264 bytes, SHA-256 `787315aa6820996db6ecf5c646f83390e300b7adb4a9efeceb3e54b8c97843d9`)
