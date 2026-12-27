# jrubiosainz/microduck-hill-d40-own-policy-d8c5abaf

## Resumen

`jrubiosainz/microduck-hill-d40-own-policy-d8c5abaf` es una política de control para robótica simulada dentro del ecosistema Microduck Arena, concretamente una entrada para la prueba de ascenso de colina de 1,5 m (Hill Climb). Lo publica el usuario `jrubiosainz` como un fine-tune de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`, entrenado con refuerzo (PPO) en una réplica exacta del simulador de la Arena y sobre los cinco arranques oficiales de la prueba.

El artefacto no contiene la red neuronal entrenada, sino una grabación de acciones reproducidas (replay) sobre ONNX: la política original necesita altura, velocidad y distancia que la Arena no expone a las entradas, por lo que el fichero replica las trayectorias ya calculadas. La red subyacente es más pequeña que la base (dos capas ocultas de 256 unidades) y reporta un tiempo medio de 0,704 s en los cinco arranques oficiales, medido con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) sobre Linux x86_64.

El modelo es relevante únicamente como referencia de una entrada de competición simulada: no es un controlador utilizable en un robot físico ni un walker general. La licencia no está declarada y el autor advierte de que los materiales de terceros no se relicencian.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (dos capas ocultas de 256 unidades) entrenado con PPO; el repositorio publica un replay en ONNX, no los pesos de la política |
| Parametros totales | No disponible (el fichero entregado contiene la traza de acciones; la red de 2x256 no se distribuye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de control robótico, no de lenguaje) |
| Tipos de cuantizacion | No disponible (distribución en ONNX) |
| Idiomas soportados | No disponible (sin capacidades lingüísticas) |
| Licencia | No disponible (ningún autor de las fuentes declara licencia) |
| Formato de pesos | ONNX (replay de acciones); el tamaño del repositorio figura como 0.0 GB |
| Modelo base | dafrost22/microduck-rosscomp-sprint-get-your-own-policy (relación: finetune) |
| Tarea (pipeline) | robotics |
| Librería | microduck |
| Versión de runner | Arena runner 5 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, Linux x86_64) |
| Hash SHA-256 de la política | d8c5abaf487a1592f2dde8aa73475629e0981971e176fdfb474fe0ad9a11c64c |

## Arquitectura y entrenamiento

La política subyacente es una red neuronal pequeña (dos capas ocultas de 256 unidades) que recibe observaciones ampliadas respecto a la política base: incluye altura, velocidad y distancia. Fue entrenada con aprendizaje por refuerzo (PPO) en una copia exacta del simulador de la Arena, restringida a los cinco arranques oficiales de la prueba. El proceso partió de la política de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`, entrenada primero para caminar, y después se optimizó la velocidad en el Sprint plano de 2 m, en pendientes de 4, 6 y 7 grados y en los 8 grados de la prueba.

El repositorio, sin embargo, no contiene los pesos de la política. Como la Arena no expone a las entradas la velocidad y la altura que la red necesita, el autor grabó las ejecuciones de su política en los cinco arranques oficiales y publicó una reproducción de las acciones; una búsqueda propia aceleró esas trazas, incluyendo el arranque. La idea de consulta por fila más cercana sigue el enfoque de `a1rb4Ck/microduck-heist`. No se usan partes ni carreras grabadas por `dafrost22`, cuya model card pide no copiarlas, editarlas ni empalmarlas.

## Capacidades

- Reproducción de trayectorias: ejecuta acciones grabadas para recorrer la colina de 1,5 m en los cinco arranques oficiales de la Arena.
- Uso en el simulador de la Arena: está pensado para el runner 5 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Observación de variables extendidas durante el entrenamiento: la red usada para generar la traza tiene en cuenta altura, velocidad y distancia.
- No es un walker general: no generaliza a arranques no oficiales ni a recorridos fuera de la prueba.
- No es un controlador de robot real: el propio autor indica "simulation only".
- No dispone de funciones de lenguaje, visión, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Reproducción de resultados de competición: cargar el ONNX en el runner 5 de la Arena para verificar el tiempo medio de 0,704 s declarado en la model card, con la traza y los tiempos observados en Linux x86_64.
- Comparativa de entradas en la prueba Hill Climb: usar la traza como línea base reproducible al evaluar otras políticas sobre los cinco arranques oficiales con el mismo runner.
- Análisis de trayectorias: extraer las acciones registradas para estudiar la longitud de paso y el arranque en pendientes de 4, 6, 7 y 8 grados.
- Validación de infraestructura de simulación: comprobar que un entorno con MuJoCo 3.10.0 y ONNX Runtime 1.24.4 reproduce exactamente los tiempos y la traza declarados.
- Integración en pipelines de evaluación: incorporar el fichero como candidato congelado en un proceso de scoring de la Arena para detectar regresiones cuando cambia la versión del runner.
- Conservación de una entrada histórica: servir como referencia documental de una solución entrenada desde cero sobre la política base de `dafrost22`.

## Benchmarks y rendimiento

Resultados de la prueba Hill Climb (1,5 m) sobre los cinco arranques oficiales, medidos dos veces en Linux x86_64 con el runner 5 de la Arena:

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0.700 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 2 | 0.705 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 3 | 0.705 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 4 | 0.705 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 5 | 0.705 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| Media | 0.704 | medido dos veces con idénticos tiempos y traza (`x86-replay-receipt.json`) |

No se han publicado resultados de benchmarks de otros conjuntos (MMLU, HumanEval, GSM8K u otros) en la información disponible, por tratarse de un modelo de control robótico.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio figura con un tamaño de 0.0 GB y el artefacto es un replay ONNX de acciones, no una red de gran tamaño.
- GPU recomendadas: no disponible. La infraestructura de medida declarada es Linux x86_64 en CPU con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- GPU de consumo: la carga de inferencia es un replay de acciones; no requiere GPU. No se especifica compatibilidad con A100, H100 ni RTX 4090.
- Opciones de despliegue: runner 5 de Microduck Arena con ONNX Runtime; no se enumeran vLLM, llama.cpp, Ollama ni TGI, que no aplican a este objeto.
- Latencia y throughput: no se publican tiempos por paso; los únicos tiempos reportados son los de recorrido completo de la prueba (0,700–0,705 s por arranque).
- Requisitos de tiempo de ejecución: numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre Linux x86_64, según la medición declarada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Tiempo en Hill Climb | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-hill-d40-own-policy-d8c5abaf | Replay ONNX sobre red 2x256 | PPO en simulador réplica, cinco arranques oficiales | Media 0.704 s | No disponible | Repositorio de 0.0 GB, 0 descargas, 0 likes |
| dafrost22/microduck-rosscomp-sprint-get-your-own-policy | Política base para Microduck Arena | No disponible en esta ficha | No disponible | No disponible | Modelo base declarado; no se copian sus carreras |
| a1rb4Ck/microduck-heist | Referencia metodológica (consulta por fila más cercana) | No disponible en esta ficha | No disponible | No disponible | Fuente de la idea de lookup |

No se han encontrado en la información disponible otros modelos comparables de la misma tarea con métricas publicadas que permitan una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Solo simulación: el autor lo declara explícitamente "simulation only" y "not a controller for a real robot".
- No es un walker general: únicamente reproduce los cinco arranques oficiales de la prueba; no se comporta bien fuera de ese conjunto.
- No contiene la política: el ONNX almacena un replay de acciones, no los pesos de la red; la red no se puede reentrenar ni inspeccionar a partir del fichero.
- Dependencia del estado no observable: la política original usa altura, velocidad y distancia que la Arena no proporciona a las entradas, lo que motivó el enfoque de grabación y reproducción.
- Riesgo de sobreajuste a los arranques: el entrenamiento se hizo sobre los cinco arranques oficiales y una búsqueda posterior aceleró las trazas, incluido el arranque.
- Sin licencia declarada: las fuentes no declaran licencia y el autor no relicencia el trabajo de terceros; el uso comercial queda sin cobertura clara.
- Restricciones sobre el modelo base: la model card de `dafrost22` pide no copiar, editar ni empalmar sus grabaciones, y este repositorio afirma no usar ninguna.
- Sin idiomas ni benchmarks de propósito general: no aplica ninguna evaluación de MMLU, HumanEval u otras, y el autor no publica métricas fuera del tiempo de recorrido.
- Verificación condicionada al runner: los tiempos corresponden al runner 5 con versiones concretas de numpy, MuJoCo y ONNX Runtime; otras versiones pueden variar.
- Repositorio con tamaño 0.0 GB, 0 descargas y 0 likes: no se proporciona un artefacto de gran volumen y la reproducibilidad depende de los ficheros de recibo (`x86-replay-receipt.json`, `CREDITS`, `NOTICE`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-hill-d40-own-policy-d8c5abaf
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia metodológica (`a1rb4Ck/microduck-heist`): https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros de créditos y avisos citados en la model card (`CREDITS`, `NOTICE`, `x86-replay-receipt.json`): disponibles en el propio repositorio del modelo.
