# DenRakEiw/microduck-sockrates-v7-4615

## Resumen

Microduck sockrates v7 (identificador 4615) es una política de control para el robot cuadrúpedo de bajo coste microduck de Pollen Robotics, empaquetada como modelo ONNX para su carga directa en el daemon del robot. El autor es DenRakEiw y se distribuye como un fine-tune (remix) de rumezhak/microduck-sock-heist-composite-v20, orientado a la tarea de "sock heist" en entorno de simulación: recorrer una pista de arena y completar la tarea en el menor tiempo posible.

La política es perpetua: una vez cargada en una ranura de política del daemon, ejecuta una marcha continua hasta que se le indique lo contrario, con observaciones de 61 dimensiones y 14 acciones a 50 Hz. Técnicamente no es una red neuronal única entrenada de cero, sino un ensamblaje de cinco cintas de acción fijas, una por cada semilla oficial del benchmark, seleccionadas reconociendo la pose inicial.

Su relevancia es acotada pero concreta: documenta el estado del arte comunitario en la tarea sock heist (mejor tiempo de 4,615 s en la semilla oficial) y muestra un patrón de trabajo colaborativo por remezcla de políticas donde cada autor mejora los tramos finales de otro. El autor advierte explícitamente de que es una entrada de arena, solo para simulación y no apta para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control de microduck; cintas de acción fijas seleccionadas por pose inicial, con red de respaldo songkran-duck_6027 para el resto de poses) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; observación fija de 61 dimensiones por paso |
| Tipos de cuantizacion | No disponible (exportación ONNX con normalizador de observaciones integrado) |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

El modelo es una política perpetua de reinforcement learning para microduck, con observación de 61 dimensiones y 14 acciones ejecutadas a 50 Hz. La exportación es ONNX e incorpora el normalizador de observaciones dentro de policy.onnx, de modo que el daemon debe alimentar observaciones en bruto. El manifest.json sigue el esquema 2 descrito en docs/policy-manifest.md del repositorio del daemon.

El entrenamiento se realizó sobre el repositorio pollen-robotics/microduck_rl, rama denrakeiw-070, commit 6c0b5d452, exportado desde un checkout con cambios sin confirmar. La política es un remix de rumezhak/microduck-sock-heist-composite-v20 que consta de cinco cintas de acción fijas, una por semilla oficial, reconocidas a partir de la pose de inicio: semillas 1, 3 y 4 (4,495 s, 4,500 s y 4,490 s) parten de los runs de composite-v20 y mejoran los remates finales mediante búsqueda propia; el remate nuevo de la semilla 3 se inicializó desde los últimos pasos del run de la semilla 4; la semilla 2 (4,935 s) se toma sin cambios de alinalabaz/microduck-sock-heist-tape-v11; y la semilla 5 (4,655 s) es un run propio derivado de Sockrates v5. Los runs de composite-v20 para las semillas 1, 2 y 4 usan a su vez los primeros tramos de Sockrates v4, derivados de los composites v18 y v19 de rumezhak. El autor cita también a bp-tsuji y HlibPlakhtii (movimiento de salida de sprint), lphatnguyen, jrubiosainz y a1rb4Ck. Para cualquier otra pose de inicio, la política recurre a su red anterior songkran-duck_6027.

## Capacidades

- Locomoción cuadrúpeda perpetua: ejecuta una marcha continua hasta recibir orden de parada.
- Selección de cinta de acción según la pose de inicio: reconoce las cinco poses de las semillas oficiales y elige la cinta correspondiente.
- Tarea de sock heist: recorre la pista de simulación y completa la tarea en 4,615 s como mejor tiempo declarado.
- Respaldo para poses no reconocidas mediante la red songkran-duck_6027.
- Carga directa en el robot con robotctl policy load en una ranura de política.
- Normalización de observaciones integrada en el artefacto ONNX, sin preprocesado externo.
- No dispone de: generación de texto, visión, tool calling, soporte de agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Evaluación de políticas en simulación: la política se carga en el entorno de simulación de microduck para medir tiempos por semilla oficial y comparar con composite-v20 o con tape-v11, sin necesidad de reentrenar.
- Reproducción de resultados del benchmark comunitario: como las cintas son fijas y están indexadas por pose de inicio, cualquier investigador puede reproducir los 4,615 s declarados sobre las mismas cinco semillas.
- Investigación sobre remezcla de políticas: el modelo documenta una traza completa de linaje (v4, v5, v7, composites v18, v19 y v20) que sirve como caso de estudio de cómo se combinan tramos de distintos autores.
- Base de partida para futuros fine-tunes: el autor deja explícita la ascendencia de cada tramo, de modo que otro grupo puede retomar el remate de una semilla concreta y mejorarlo.
- Pruebas de integración del daemon microduck: sirve para validar la carga de políticas por ranura, el esquema 2 del manifest y la integración del normalizador dentro del ONNX.
- Docencia y divulgación en robótica de bajo coste: ilustra cómo una política RL se empaqueta en ONNX y se despliega en un cuadrúpedo educativo con un solo comando.
- Referencia de seguridad operativa: el aviso explícito de que no es apta para robot real permite usarla como ejemplo de política de banco de pruebas que nunca debe promocionarse a hardware sin validación previa.

## Benchmarks y rendimiento

| Semilla oficial | Tiempo | Origen del run |
|---|---|---|
| Semilla 1 | 4,495 s | composite-v20 de rumezhak; remate mejorado en v7 |
| Semilla 2 | 4,935 s | tape-v11 de alinalabaz sin cambios |
| Semilla 3 | 4,500 s | composite-v20; remate nuevo iniciado desde el final de la semilla 4 |
| Semilla 4 | 4,490 s | composite-v20; remate mejorado en v7 |
| Semilla 5 | 4,655 s | run propio derivado de Sockrates v5 |
| Mejor global declarado | 4,615 s | Sockrates v7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible; no aplican a este tipo de modelo. Los únicos resultados disponibles son los tiempos de la tarea sock heist en simulación indicados arriba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el despliegue es en el propio robot microduck, no en GPU.
- GPU recomendadas: no aplica; la inferencia se ejecuta en la electrónica embarcada del microduck.
- Cabe en GPU de consumo: no aplica, aunque la política podría ejecutarse en CPU dado su formato ONNX y su tamaño reducido.
- Opciones de despliegue: daemon de microduck mediante sudo robotctl policy load <slot> DenRakEiw/microduck-sockrates-v7-4615; el artefacto es policy.onnx acompañado de manifest.json con esquema 2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: frecuencia de control de 50 Hz; no se publican cifras de latencia ni de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / observación | Resultado declarado | Licencia |
|---|---|---|---|---|
| DenRakEiw/microduck-sockrates-v7-4615 | Política RL remix, ONNX | 61-D observación, 14 acciones, 50 Hz | Mejor global 4,615 s en las cinco semillas oficiales | No disponible |
| rumezhak/microduck-sock-heist-composite-v20 | Política RL, modelo base del anterior | 61-D observación, 14 acciones, 50 Hz | Semillas 1, 3 y 4 con 4,495 s, 4,500 s y 4,490 s como punto de partida | No disponible |
| alinalabaz/microduck-sock-heist-tape-v11 | Política RL en cintas | 61-D observación, 14 acciones, 50 Hz | Semilla 2 en 4,935 s (sin cambios en v7) | No disponible |
| songkran-duck_6027 | Red anterior del autor de v7 | 61-D observación, 14 acciones, 50 Hz | Respaldo para poses no reconocidas | No disponible |

## Limitaciones y advertencias

- Aviso explícito del autor: entrada de arena, solo para simulación y no apta para un robot real.
- Es una política perpetua: sigue ejecutando la marcha hasta que se le indique lo contrario, lo que exige un mecanismo de parada fiable por parte del operador.
- Las cintas de acción son fijas y solo cubren cinco poses de inicio; desde cualquier otra pose se recurre a la red anterior songkran-duck_6027, con un comportamiento no caracterizado en la ficha.
- No hay licencia indicada; debe contactarse con el autor mediante discusiones antes de cualquier uso comercial o redistribución.
- El propio autor pide que se abra una discusión si alguno de los autores citados objeta, lo que indica que la cadena de atribución de los tramos reutilizados no está formalizada legalmente.
- El artefacto se exportó desde un checkout con cambios sin confirmar en la rama denrakeiw-070, commit 6c0b5d452, por lo que la reproducibilidad exacta del entrenamiento no está garantizada.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento del registro, y un tamaño declarado de 0,0 GB; no hay validación comunitaria independiente de los tiempos declarados.
- Riesgo de alucinación no aplica al no ser un modelo de lenguaje, pero los resultados numéricos son autoinformados y no consta su publicación en un ranking oficial.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v7-4615
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v20
- Modelo de semilla 2: alinalabaz/microduck-sock-heist-tape-v11 (no se proporciona URL en la información disponible)
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: pollen-robotics/microduck_rl, rama denrakeiw-070, commit 6c0b5d452 (no se proporciona URL en la información disponible)
- Documentación del manifest: docs/policy-manifest.md en el repositorio del daemon (no se proporciona URL en la información disponible)
