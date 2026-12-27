# jrubiosainz/microduck-roller-d44-own-policy-619675da

## Resumen

`microduck-roller-d44-own-policy-619675da` es una política de simulación para robótica creada por el usuario jrubiosainz y publicada en Hugging Face. Se trata de una entrada preparada para la competición Microduck Arena 2 m Roller Sprint, no de un controlador para un robot real. El repositorio contiene un artefacto en formato ONNX que reproduce, sobre los cinco arranques oficiales del simulador, las acciones grabadas de una política propia entrenada mediante aprendizaje por refuerzo.

La política subyacente se entrenó con PPO en una copia exacta del simulador de la Arena, partiendo de la red de `a1rb4Ck/microduck-roller-2m` (Apache-2.0) para aprender primero a patinar y optimizando después la velocidad. Es una red más pequeña que la original, con dos capas ocultas de 256 neuronas, que además observa altura, velocidad y distancia.

El resultado declarado es un tiempo medio de 0,850 s sobre los cinco arranques oficiales (entre 0,840 s y 0,855 s por seed), medido dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). El modelo tiene 0 descargas y 0 likes en el momento de la consulta y el tamaño del repositorio figura como 0.0 GB, por lo que la distribución de pesos reales debe verificarse antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa con dos capas ocultas de 256 neuronas (política de control entrenada con PPO); el archivo publicado es una réplica de acciones en ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible (el modelo base `a1rb4Ck/microduck-roller-2m` es Apache-2.0; el resto de fuentes declaran no tener licencia y no se relicencia ninguna) |
| Formato de pesos | ONNX (librería declarada: `microduck`; `pipeline_tag`: robotics) |

## Arquitectura y entrenamiento

La política es una red neuronal pequeña con dos capas ocultas de 256 neuronas. A diferencia de la red de referencia, su vector de observación incluye altura, velocidad y distancia, datos que la Arena no proporciona a las entradas en competición; por ese motivo la política no se incrusta en el archivo y el artefacto ONNX reenvía las acciones grabadas.

El entrenamiento se realizó con refuerzo (PPO) en una copia exacta del simulador de la Arena, sobre los cinco arranques oficiales. En una primera fase la red aprendió a patinar imitando el estilo de la red de `a1rb4Ck/microduck-roller-2m` (Apache-2.0); en una segunda fase se optimizó la velocidad. Posteriormente se grabaron los recorridos en los cinco arranques y se aplicó una búsqueda propia para reducir los tiempos, incluido el arranque. La idea de búsqueda por fila más cercana sigue la de `a1rb4Ck/microduck-heist`.

## Capacidades

- Control de locomoción en simulación (patinaje) sobre los cinco arranques oficiales de la Microduck Arena 2 m Roller Sprint.
- Reproducción determinista de acciones grabadas en formato ONNX sobre el runner oficial de la Arena.
- Observación de altura, velocidad y distancia en la política original (no en el archivo publicado, que solo reenvía acciones).
- Sin capacidades de lenguaje, visión, tool calling, agentes ni multilingüismo: no es un modelo de propósito general.
- No es un controlador válido para un robot físico ni un caminante general.

## Casos de uso

- Reproducción de una entrada de la Microduck Arena 2 m Roller Sprint: cargar el ONNX en el runner 5 y ejecutar los cinco arranques oficiales para verificar los tiempos declarados (0,840-0,855 s).
- Auditoría de resultados de competición: el repositorio incluye un recibo de repetición (`x86-replay-receipt.json`) con el SHA-256 de la política, útil para comprobar que el artefacto evaluado coincide con el publicado.
- Línea base reproducible en investigación de refuerzo: permite comparar políticas propias frente a los tiempos de esta entrada en el mismo entorno de MuJoCo 3.10.0 y numpy 2.4.1.
- Experimentos de optimización de trayectorias: el enfoque de grabación más búsqueda posterior sobre acciones es reutilizable para estudiar reducción de tiempos en tareas simuladas.
- Pruebas de integración del stack `microduck`: validar que el pipeline de ONNX Runtime 1.24.4 y la librería `microduck` cargan correctamente artefactos pequeños.
- Docencia sobre políticas de control: ejemplo mínimo de red de dos capas para ilustrar entrenamiento PPO y empaquetado ONNX en un entorno de arena.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los tiempos de la propia competición, medidos con el runner 5 de la Arena en Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, dos repeticiones con tiempos y traza idénticos).

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0.855 | Política propia, grabada y acelerada por búsqueda, arranque incluido |
| 2 | 0.855 | Política propia, grabada y acelerada por búsqueda, arranque incluido |
| 3 | 0.840 | Política propia, grabada y acelerada por búsqueda, arranque incluido |
| 4 | 0.845 | Política propia, grabada y acelerada por búsqueda, arranque incluido |
| 5 | 0.855 | Política propia, grabada y acelerada por búsqueda, arranque incluido |
| Media | 0.850 | - |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio figura con 0.0 GB y la red descrita tiene dos capas de 256 neuronas, lo que sugiere un consumo mínimo en CPU.
- GPU recomendadas: no se especifican; la evaluación oficial se declara en Linux x86_64 con ONNX Runtime 1.24.4 y no menciona GPU.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño de la red es plausible su ejecución en CPU sin aceleración dedicada.
- Opciones de despliegue: runner 5 de la Microduck Arena (ONNX Runtime 1.24.4, MuJoCo 3.10.0, numpy 2.4.1); no se detallan otras opciones como vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; los únicos datos temporales son los tiempos de recorrido por seed (0,840-0,855 s).

## Comparativa con modelos similares

| Modelo | Lugar | Licencia | Relación | Rendimiento disponible |
|---|---|---|---|---|
| `jrubiosainz/microduck-roller-d44-own-policy-619675da` | Competición Microduck Arena 2 m Roller Sprint | No disponible | Política propia (2 capas de 256), acciones grabadas en ONNX | Media 0,850 s en los 5 arranques oficiales |
| `a1rb4Ck/microduck-roller-2m` | Modelo base de este artefacto | Apache-2.0 | Red de referencia del estilo de patinaje | No disponible en la información proporcionada |
| `a1rb4Ck/microduck-heist` | Referencia metodológica | No disponible | Idea de búsqueda por fila más cercana | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el propio autor indica que no es un controlador para un robot real.
- No es un caminante general: solo reproduce acciones sobre los cinco arranques oficiales de la Arena.
- El archivo publicado no contiene la política: reenvía acciones grabadas, porque la política necesita velocidad y altura que la Arena no entrega a las entradas. Por tanto, no es reentrenable ni transferible tal cual.
- Licencia del artefacto no disponible; las fuentes distintas del modelo base no declaran licencia y no se relicencian, lo que introduce incertidumbre para uso comercial.
- Cero descargas y cero likes; el tamaño del repositorio figura como 0.0 GB, un dato inconsistente con la existencia de un artefacto ONNX que debe verificarse.
- La evaluación se declara conforme a un runner concreto (runner 5) y versiones exactas de numpy, MuJoCo y ONNX Runtime; cambios de versión pueden alterar la reproducibilidad.
- Sesgos y riesgo de alucinación: no aplican en el sentido habitual por no ser un modelo de lenguaje; el riesgo relevante es de sobreajuste a los cinco arranques oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-roller-d44-own-policy-619675da
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Referencia metodológica: https://huggingface.co/a1rb4Ck/microduck-heist
