# jrubiosainz/microduck-tug-cup9-13-c7893293

## Resumen

`jrubiosainz/microduck-tug-cup9-13-c7893293` es una política de control entrenada para la competición Tug of War de Microduck Arena, un entorno de simulación robótica basado en MuJoCo y publicado por Pollen Robotics. No es un modelo de lenguaje ni un controlador de robot real: es una red neuronal que genera acciones de tracción en un simulador, empaquetada en formato ONNX y etiquetada con el pipeline `robotics` y la librería `microduck`.

El modelo es un remix fusionado (`base_model_relation: merge`) a partir de catorce políticas publicadas por otros participantes (alinalabaz, DenRakEiw y el propio jrubiosainz). La model card documenta cinco "rating bouts" con distancias de 169,79 cm a 170,77 cm y una media de 169,8455 cm, obtenidas combinando bouts ya publicados con una búsqueda propia que modifica únicamente las últimas acciones de cada episodio. El resto de bouts (los de copa) se juegan con una red propia entrenada con PPO en una copia exacta del simulador de la Arena.

Su relevancia es acotada pero ilustrativa: muestra un flujo de trabajo de *policy merging* más refinamiento por RL sobre un benchmark comunitario reproducible, con verificación de trazas en dos procesos Linux independientes y hash SHA-256 de la política (`c7893293...d1168f`). Resulta útil como referencia metodológica para quien investigue optimización de políticas en entornos de control continuo de bajo coste computacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (red de política neuronal; la model card no detalla capas ni tipo de red) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No aplica (política de control por episodio; no es un modelo de secuencia) |
| Tipos de cuantización | No disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible (los orígenes declaran "no licence"; el autor no relicencia el trabajo de terceros) |
| Formato de pesos | ONNX (runtime ONNX Runtime 1.24.4 documentado) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna de la política más allá de que se sirve como grafo ONNX y se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1. El proceso de construcción tiene dos componentes diferenciados. Por un lado, los cinco *rating bouts* parten del mejor bout publicado para cada semilla (semillas 1 a 5), provenientes de modelos de alinalabaz, DenRakEiw y jrubiosainz, y sobre ellos se aplica una búsqueda local que altera unas pocas acciones al final de cada episodio; el cambio se conserva solo si la puntuación mejora al reproducirlo con el código oficial de la Arena. Las primeras 26 acciones de cada bout no se tocan. Las ganancias documentadas van de 0,001049 cm (semilla 5) a 0,459200 cm (semilla 4); en las semillas 2 y 3 no hubo mejora.

Por otro lado, los bouts de copa utilizan una red propia entrenada con refuerzo por PPO en una réplica exacta del simulador de la Arena, enfrentada a las políticas publicadas para el evento y a versiones anteriores de sí misma. El punto de partida del entrenamiento es la red de `DenRakEiw/microduck-git-pull-force-v19-169841158`, de modo que la habilidad base de tracción procede de ese autor. La model card no reporta número de pasos de entrenamiento, hiperparámetros de PPO, tamaño del lote ni duración del entrenamiento.

## Capacidades

- Generación de acciones de tracción en el simulador Microduck Arena (tarea Tug of War).
- Participación en bouts de rating y de copa dentro de la competición.
- Ejecución determinista verificada: dos procesos Linux x86_64 independientes produjeron los mismos cinco resultados y la misma traza, con recibo en `x86-replay-receipt.json`.
- Integración mediante ONNX Runtime sobre el runner 5 de la Arena.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, multilingüismo ni modo de razonamiento explícito.

## Casos de uso

- Reproducción del benchmark de la Microduck Arena: cargar el ONNX y ejecutar los cinco seeds de rating para verificar localmente la media de 169,845545 cm frente a las trazas del recibo de replay.
- Línea base para experimentos de búsqueda local de acciones: el método descrito (modificar solo las últimas acciones y conservar la mejora tras replay) sirve como plantilla para optimizar políticas existentes en entornos MuJoCo.
- Punto de partida para nuevos ciclos de PPO: iniciar el entrenamiento desde esta política o desde `git-pull-force-v19-169841158` y replicar el esquema de auto-juego contra políticas del evento.
- Estudio de *policy merging* en robótica simulada: analizar la composición de catorce modelos base fusionados y medir la contribución marginal de cada uno a la distancia media.
- Pruebas de determinismo de inferencia: usar los cinco bouts y el recibo `x86-replay-receipt.json` como caso de test de reproducibilidad entre procesos, versiones de ONNX Runtime y plataformas.
- Docencia y demostración de RL en control continuo: el pipeline completo (simulador MuJoCo, PPO, Arena, ONNX) es de bajo coste y permite ilustrar el ciclo entrenamiento-evaluación-verificación sin infraestructura GPU.
- Auditoría de trazabilidad de modelos comunitarios: el fichero `NOTICE` y la lista de `base_model` con revisiones exactas permiten reconstruir el linaje de pesos de una política derivada.

## Benchmarks y rendimiento

Los únicos resultados publicados son las distancias de los cinco rating bouts (no son benchmarks generales de IA):

| Bout | Semilla | Distancia (cm) | Origen del bout | Ganancia de la búsqueda propia (cm) |
|---|---|---|---|---|
| Rating | 1 | 169,79110 | alinalabaz `tug-rating-v123` (169,71912) | 0,071985 |
| Rating | 2 | 169,23400 | jrubiosainz `tug-r806-21fea38e` (169,23400) | sin cambios |
| Rating | 3 | 170,02033 | alinalabaz `tug-rating-v205` (170,02033) | sin cambios |
| Rating | 4 | 170,77109 | alinalabaz `tug-rating-v157` (170,31189) | 0,459200 |
| Rating | 5 | 169,41121 | alinalabaz `tug-rating-v206` (169,41016) | 0,001049 |
| Media | — | 169,845545 | — | — |

No se han publicado resultados de benchmarks en la información disponible para métricas de MMLU, HumanEval, GSM8K u otras propias de modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB y la inferencia se ejecuta con ONNX Runtime sobre CPU según el runner documentado (Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- GPU recomendadas: no se documenta ninguna; el entorno de verificación es CPU x86_64.
- Cabe en GPU de consumo: no disponible, aunque por el tamaño del artefacto no parece requerir aceleración dedicada.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4) junto con MuJoCo 3.10.0 para el simulador; integración en el runner de la Microduck Arena.
- Latencia y throughput: no disponibles. Solo se documenta la reproducibilidad bit a bit de resultados y trazas entre dos procesos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-cup9-13-c7893293` | Política de control (ONNX) | No disponible | No aplica | Media 169,845545 cm en 5 rating bouts | No disponible | Hugging Face, 0 descargas |
| `DenRakEiw/microduck-git-pull-force-v19-169841158` | Política de control (origen del entrenamiento) | No disponible | No aplica | No disponible en la información | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política de control (origen del bout de seed 1) | No disponible | No aplica | 169,71912 cm en seed 1 | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política de control (origen del bout de seed 2) | No disponible | No aplica | 169,23400 cm en seed 2 | No disponible | Hugging Face |

No se dispone de comparativas con modelos de la misma categoría fuera de la Microduck Arena.

## Limitaciones y advertencias

- Solo para simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Licencia no disponible: los modelos de origen no declaran licencia y el autor no relicencia su trabajo; el uso comercial queda sin marco claro.
- El autor reconoce que no solicitó permiso a los autores de las políticas de origen antes de publicar el remix y ofrece abrir discusión si alguno se opone.
- Las mejoras sobre los bouts de origen son muy pequeñas (entre 0,001 y 0,459 cm) y en dos de las cinco semillas son nulas.
- El alcance de la búsqueda está restringido: las primeras 26 acciones de cada bout no se modifican.
- La evaluación se limita a cinco seeds de rating y a los bouts de copa del evento; cualquier generalización fuera del simulador y de los escenarios de la Arena no está respaldada.
- No hay información sobre sesgos, alucinación o cobertura lingüística porque el artefacto no es un modelo de lenguaje; esas categorías no aplican.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de uso o validación independiente.
- La fecha de creación y actualización del repositorio es 2027-01-01, lo que limita la trazabilidad temporal del linaje de fusiones.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-cup9-13-c7893293
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v19-169841158
- Repositorios de otros participantes citados: https://huggingface.co/alinalabaz, https://huggingface.co/DenRakEiw, https://huggingface.co/jrubiosainz
- Ficheros citados en el repositorio: `NOTICE`, `x86-replay-receipt.json` (disponibles en el propio repositorio de Hugging Face)
