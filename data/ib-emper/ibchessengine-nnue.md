# IB-Emper/IBChessEngine-NNUE

## Resumen

IBChessEngine-NNUE es una red neuronal de evaluacion de posiciones de ajedrez (NNUE, *Efficiently Updatable Neural Network*) publicada por el usuario IB-Emper en Hugging Face el 31 de diciembre de 2026 bajo licencia MIT. No es un modelo de lenguaje, sino un componente de inferencia destinado a integrarse en un motor de ajedrez tipo UCI para sustituir o acompanar a la funcion de evaluacion clasica.

Su relevancia es limitada y muy especifica: se trata de un artefacto recien subido, con cero descargas y cero "likes" en el momento de la consulta, y cuya model card se reduce a dos frases que indican que fue entrenado con datos de entrenamiento de Leela Chess Zero (Lc0), disponibles bajo Open Database License (ODbL), en el formato de ficheros "bullet" de linrock. No se documenta arquitectura concreta, numero de parametros, capas, caracteristicas de entrada ni resultados de fuerza (Elo).

Al no existir pipeline declarado ni idiomas, y al no tratarse de un modelo generativo, las secciones habituales sobre contexto, tool calling o razonamiento no aplican; se documentan como "no disponible" o se reinterpretan en clave de evaluacion ajedrecistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal NNUE (Efficiently Updatable Neural Network) para evaluacion de posiciones de ajedrez; estructura de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la "entrada" es una posicion de tablero codificada como caracteristicas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; el dominio es notacion de ajedrez) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se especifica en la model card si es binario propietario de motor, .nnue ni safetensors) |

## Arquitectura y entrenamiento

La model card solo indica que el modelo fue entrenado con datos de entrenamiento de Leela Chess Zero, publicados bajo Open Database License (ODbL), y que se emplearon ficheros en formato "bullet" de linrock (una herramienta de conversion de datos de entrenamiento de Lc0 a un formato binario compacto). No se detalla si la red sigue el esquema clasico de evaluacion (red de politica y valor de Lc0) o un esquema NNUE halfkp/halfka propio de motores alfa-beta como Stockfish, ni se indican el numero de capas, el tamano de las capas ocultas, el numero de caracteristicas de entrada ni la funcion de perdida.

Tampoco se documenta el proceso de entrenamiento (epocas, learning rate, hardware, si hubo destilacion de la red de Lc0 o ajuste supervisado sobre evaluaciones), ni si el modelo esta pensado para ser usado dentro de Lc0 o dentro de un motor alfa-beta compatible con NNUE. Toda esta informacion esta no disponible.

## Capacidades

- Evaluacion estatica de posiciones de ajedrez a partir de una representacion de tablero (inferencia NNUE), segun la finalidad declarada de la model card.
- Integracion potencial en motores de ajedrez como funcion de evaluacion, si el formato de pesos es compatible con algun motor concreto (no especificado).
- Entrenamiento derivado de datos de Leela Chess Zero, lo que sugiere (sin confirmacion documental) capacidad de aproximar la evaluacion de Lc0 en posiciones de partida.
- Generacion de texto: no disponible / no aplica.
- Razonamiento en lenguaje natural, codigo, matematicas: no disponible / no aplica.
- Tool calling / function calling: no disponible / no aplica.
- Soporte de agentes y razonamiento multi-paso: no disponible / no aplica.
- Capacidades multilingues: no disponible / no aplica.
- Capacidades especiales (modo thinking, vision, audio): no disponible / no aplica.

## Casos de uso

- Motor de ajedrez local de baja latencia: insertar la red como evaluador en un motor UCI alfa-beta compatible con NNUE para sustituir la evaluacion heuristica en busquedas de profundidad media; el modelo solo tendria que devolver un valor de centipeones por posicion, con inferencia muy rapida en CPU.
- Analisis de partidas y revision post-partida: usar la red para puntuar cada posicion de una partida y detectar errores (blunders, imprecisiones) comparando la evaluacion antes y despues de cada jugada.
- Entrenamiento y ajuste de motores propios: emplear los datos y la red como inicializacion o como referencia en experimentos de evaluacion NNUE, dado que el entrenamiento parte de datos de Lc0 bajo ODbL.
- Aplicaciones educativas de ajedrez: explicar por que una posicion es favorable o desfavorable usando la evaluacion numerica de la red como indicador objetivo.
- Filtrado y curacion de datasets de ajedrez: puntuar grandes volumenes de posiciones extraidas de bases de partidas para seleccionar ejemplos equilibrados o detectar posiciones anomalas.
- Evaluacion comparativa de modelos de ajedrez: servir como linea base para comparar con otras redes NNUE o con evaluaciones de Lc0, siempre que se documente el formato y se valide la fuerza real del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de fuerza (Elo) frente a motores de referencia, ni tiempos de inferencia, ni comparaciones con redes NNUE conocidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. En modelos NNUE de ajedrez el requisito suele ser minimo (una red de tamano moderado cabe en CPU), pero al desconocerse el numero de parametros no se puede estimar.
- GPU recomendadas: no disponible; el consumo habitual de NNUE se da en CPU, aunque no hay confirmacion para este modelo.
- Cabe en GPU consumer: no se puede determinar (no disponible).
- Opciones de despliegue: no disponible; no se especifica si los pesos son compatibles con motores habituales (Stockfish NNUE, Lc0, otros motores UCI). Existen motores UCI que soportan redes NNUE y, para redes de tipo Lc0, la propia Lc0 puede cargar ficheros de pesos en su formato, pero no consta que estos pesos esten en un formato reconocido.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion de la model card no permite identificar la arquitectura exacta ni el tamano, por lo que no es posible compararla de forma rigurosa con redes NNUE de motores como Stockfish.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IBChessEngine-NNUE | no disponible | no disponible (no es modelo de texto) | MIT | Hugging Face IB-Emper/IBChessEngine-NNUE |
| Redes NNUE de Stockfish | no disponible en la informacion proporcionada | no disponible | GPL-3.0 (para el motor; licencia de pesos no detallada aqui) | Distribuidas con el motor |
| Redes de Leela Chess Zero | no disponible en la informacion proporcionada | no disponible | GPL-3.0 (motor); datos Lc0 bajo ODbL | Distribuidas en el proyecto Lc0 |

## Limitaciones y advertencias

- Trazabilidad y documentacion nula: la model card no especifica arquitectura, tamano, formato de pesos ni procedimiento de entrenamiento; usar el modelo en produccion sin verificacion previa es arriesgado.
- Sin validacion de fuerza: no hay resultados de Elo ni comparaciones que permitan saber si la red mejora a una evaluacion heuristica.
- Compatibilidad desconocida: no se indica con que motores o formatos de NNUE es compatible; los ficheros pueden no cargar en ningun motor sin conversion previa.
- Licencia y datos: los pesos se publican con MIT, pero los datos de Leela Chess Zero estan bajo Open Database License (ODbL), que impone obligaciones de atribucion y share-alike sobre las bases de datos derivadas; el "bullet" de linrock se cita sin detallar su licencia. Conviene revisar esas obligaciones antes de redistribuir derivados.
- Riesgo de sesgo de la fuente: la red puede heredar sesgos y estilos de juego de la distribucion de datos de Lc0 y de la version de datos empleada (no especificada).
- Proyecto minimo: cero descargas y cero likes en el momento de la consulta; es un artefacto recien publicado, sin comunidad ni mantenimiento demostrable.
- No es un modelo de lenguaje: no genera texto ni soporta tool calling; cualquier uso como LLM no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/IB-Emper/IBChessEngine-NNUE
- Perfil del autor: https://huggingface.co/IB-Emper
- Leela Chess Zero (origen de los datos de entrenamiento): https://github.com/LeelaChessZero/lc0
- Leela Chess Zero training data (ODbL): https://storage.lczero.org/files/training_data/
- Herramienta "bullet" de linrock (formato de datos citado): https://github.com/linrock/lczero-training-tools
