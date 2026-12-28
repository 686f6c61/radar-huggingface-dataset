# jrubiosainz/microduck-hill-d69-own-policy-7773f7cb

## Resumen

`microduck-hill-d69-own-policy-7773f7cb` es una política de control entrenada para la competición Microduck Arena 1.5 m Hill Climb, un entorno de simulación robótica. La publica el usuario `jrubiosainz` como fine-tuning de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`, con librería `microduck` y pipeline `robotics`. No es un modelo de lenguaje ni un controlador para un robot real: es una entrada de competición que replica en simulación las acciones registradas de una política propia.

La política se entrenó con refuerzo (PPO) en una copia exacta del simulador de la Arena, sobre los cinco arranques oficiales. La red es más pequeña que la base: dos capas ocultas de 256 neuronas, y observa altura, velocidad y distancia. Primero aprendió a caminar a partir de la red de `dafrost22`, después se optimizó para velocidad en el Sprint llano de 2 m y, por último, en pendientes de 4, 6, 7 y 8 grados.

El interés es acotado pero técnico: documenta el flujo completo de entrenamiento por RL, grabación de trayectorias y búsqueda posterior para acelerar los tiempos, con un resultado de 0,690 s de media en los cinco arranques oficiales. El repositorio ocupa 0,0 GB, no declara licencia ni idiomas y no contiene la política en sí, solo la reproducción de sus acciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña (MLP) con dos capas ocultas de 256 neuronas; entrenada con PPO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación ONNX) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia) |
| Formato de pesos | ONNX (librería `microduck`); el archivo replica acciones, no contiene la política |
| Pipeline | robotics |
| Modelo base | `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` (fine-tune) |
| SHA-256 de la política | `7773f7cba0f50d996aa6ad3d0e17d92f193c2f00feaf912617acb2604488c37d` |

## Arquitectura y entrenamiento

La política es una MLP de dos capas ocultas de 256 unidades, más pequeña que la red incluida en el modelo base de `dafrost22`. A diferencia de esa red, observa tres magnitudes adicionales: altura, velocidad y distancia. Se entrenó por refuerzo con PPO en una copia exacta del simulador de la Arena, limitada a los cinco arranques oficiales.

El entrenamiento fue secuencial: primero imitó el comportamiento de la red de `dafrost22` en el Sprint llano de 2 m, después se optimizó para velocidad en ese mismo recorrido y finalmente se adaptó a pendientes de 4, 6, 7 y 8 grados. Tras entrenar, se registraron las trayectorias en las cinco salidas oficiales y se aplicó una búsqueda propia para reducir tiempos, incluido el arranque. El autor señala que la idea de búsqueda por vecino más cercano sigue el trabajo de `a1rb4Ck/microduck-heist` y que no se usó ninguna carrera registrada de `dafrost22`.

## Capacidades

- Control de locomoción en simulación sobre los cinco arranques oficiales del Hill Climb de 1,5 m.
- Observación de altura, velocidad y distancia durante la ejecución.
- Reproducción determinista de acciones registradas en el entorno ONNX de la Arena.
- Tiempo de 0,690 s por arranque, medido con el runner 5 de la Arena.
- No es un modelo de lenguaje ni un controlador general: no genera texto, no hace razonamiento simbólico y no transfiere a un robot real.
- No soporta tool calling, agentes, multilingüismo ni modalidades adicionales.

## Casos de uso

- Reproducción de una entrada de competición: sirve para verificar en el runner de la Arena que el archivo ONNX reproduce los tiempos y la traza registrados.
- Comparación de baselines en el Hill Climb: permite contrastar una política PPO de dos capas de 256 con la red del modelo base y con otras entradas de la competición.
- Evaluación reproducible: el `x86-replay-receipt.json` y el SHA-256 de la política fijan una referencia exacta para montar un banco de pruebas en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Estudio de currículo de entrenamiento en RL: documenta una secuencia concreta (sprint llano, luego 4, 6, 7 y 8 grados) reutilizable como referencia metodológica.
- Validación de técnicas de post-búsqueda: el autor muestra que una búsqueda posterior sobre trayectorias grabadas reduce tiempos, incluido el arranque; sirve para experimentar con ese enfoque.
- Reproducción de entornos de simulación: útil para quien quiera comprobar que una copia exacta del simulador produce las mismas trayectorias con las versiones fijadas en el `NOTICE`.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0,690 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 2 | 0,690 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 3 | 0,690 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 4 | 0,690 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 5 | 0,690 | política propia, grabada y acelerada por búsqueda, arranque incluido |

Media: 0,690 s, medida dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con los mismos tiempos y traza.

## Requisitos de hardware

- Inferencia en CPU: al ejecutarse con ONNX Runtime sobre numpy, no requiere GPU; el runner está validado en Linux x86_64.
- VRAM estimada: no disponible; por el tamaño del archivo (repositorio de 0,0 GB) y la naturaleza del artefacto, no es un factor relevante.
- GPU recomendadas: no aplica.
- Despliegue: el runner 5 de la Arena con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; los tiempos publicados (0,690 s por arranque) miden el recorrido, no el coste de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entorno | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-hill-d69-own-policy-7773f7cb` | Política RL (MLP, 2x256) | no disponible | Hill Climb 1,5 m de Microduck Arena | 0,690 s de media en 5 arranques | no disponible |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Política RL, modelo base | no disponible | Sprint llano de 2 m | no disponible | no disponible |
| `a1rb4Ck/microduck-heist` | Política RL, referencia de búsqueda por vecino más cercano | no disponible | Microduck Arena, entorno no especificado | no disponible | no disponible |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- No es un caminante general: replica acciones grabadas en los cinco arranques oficiales del Hill Climb de 1,5 m.
- El archivo no contiene la política: la red necesita velocidad y altura, datos que la Arena no entrega a las entradas, por lo que el archivo reproduce lo que hizo.
- Licencias sin resolver: las fuentes no declaran licencia y el autor no relicencia nada de terceros; antes de reutilizar código o datos hay que consultar los repositorios originales.
- Dependencia de versiones exactas: los tiempos se validaron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otros entornos no están verificados.
- Riesgo de sobreajuste a las semillas: el rendimiento se mide solo en los cinco arranques oficiales.
- Sesgos, alucinación y cobertura lingüística: no aplican ni hay datos al respecto.
- Antes de usar en producción o publicar comparativas, debe verificarse la compatibilidad de licencias y versiones y contactar con los autores de las fuentes si hubiera objeción.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-hill-d69-own-policy-7773f7cb
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia de búsqueda por vecino más cercano: a1rb4Ck/microduck-heist
- Ficheros citados en la model card: `x86-replay-receipt.json`, `CREDITS`, `NOTICE`
- Otros enlaces: no disponible
