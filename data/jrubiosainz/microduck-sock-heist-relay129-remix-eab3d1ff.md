# jrubiosainz/microduck-sock-heist-relay129-remix-eab3d1ff

## Resumen

`microduck-sock-heist-relay129-remix-eab3d1ff` es una política de control para robótica simulada publicada por `jrubiosainz` en Hugging Face, pensada exclusivamente para el evento Microduck Arena 6 m Sock Heist. No es un modelo de lenguaje ni un controlador para un robot real: es una red neuronal pequeña exportada en ONNX que reproduce acciones grabadas sobre los cinco arranques oficiales de la arena y no funciona como caminante general.

El modelo es un remix que combina pesos y políticas de tres modelos base: `GinDuck/microduck-gin-sock-a01`, `jrubiosainz/microduck-sock-heist-relay127-remix-1d15eb21` y `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`. Solo el arranque 5 procede de una política entrenada específicamente por el autor mediante PPO en una copia exacta del simulador de la arena; el resto de tiempos provienen de los modelos originales sin modificar.

Su relevancia es limitada fuera del ámbito de la Microduck Arena: sirve como referencia de cómo se combinan políticas entrenadas por refuerzo en simuladores MuJoCo con reproductores deterministas, y como ejemplo de gestión de créditos y licencias ambiguas en modelos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward con dos capas ocultas de 256 neuronas |
| Parametros totales | No disponible (el autor indica "new, smaller network" sin cifra) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; exportación en ONNX |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (los modelos fuente no declaran licencia) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política es una red neuronal pequeña con dos capas ocultas de 256 neuronas cada una. Además de las observaciones estándar, la red recibe como entrada altura, velocidad y distancia, lo que le permite ajustar la marcha a la posición y a la dinámica del recorrido. El SHA-256 de la política es `eab3d1ffb57bb0ff06e76955f82dee744be716727a703d3e4dd1d0850fe7fe5c`.

El entrenamiento se realizó con refuerzo por proximidad a la política óptima (PPO) en una copia exacta del simulador de la arena, sobre los cinco arranques oficiales. El proceso fue por fases: primero aprendió a caminar imitando la red que `dafrost22` incluye en `rosscomp-sprint-get-your-own-policy`; después se entrenó para velocidad en el Sprint plano de 2 m; y finalmente para el evento Sock Heist, primero la carrera hasta la luz roja y la parada, y después la espera en el círculo y la carrera hasta la meta. El arranque 5 se grabó y posteriormente se aceleró mediante una búsqueda propia del autor; el resto de arranques proviene de los modelos base sin cambios.

## Capacidades

- Control de locomoción en simulador MuJoCo para el recorrido Sock Heist de 6 m.
- Reproducción determinista de acciones grabadas sobre los cinco arranques oficiales de la arena.
- Tiempos de referencia: 4.135 s (seed 1), 4.600 s (seed 2), 4.155 s (seed 3), 4.205 s (seed 4) y 4.250 s (seed 5).
- Media declarada de 4.269 s, medida dos veces en Linux x86_64 con el runner 5 de la arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Uso de búsqueda por vecino más cercano tomada de la idea de `a1rb4Ck/microduck-heist`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No es un caminante general: solo funciona en los arranques y el escenario definidos por la arena.

## Casos de uso

- Reproducción de una entrada de la Microduck Arena 6 m Sock Heist: el paquete incluye la política ONNX y los tiempos por arranque, de modo que cualquier evaluador con el runner 5 puede verificar la media de 4.269 s y compararla con la traza declarada.
- Comparación de políticas en el evento Sock Heist: al conservar sin cambios los arranques 1 a 4 de `gin-sock-a01` y `relay127-remix`, permite aislar el efecto del arranque 5 entrenado con PPO frente a los modelos fuente.
- Línea base en experimentos de RL para robótica simulada: la arquitectura de 2×256 neuronas con entradas adicionales de altura, velocidad y distancia sirve como punto de partida para probar fases de entrenamiento (caminar, sprint, heist) en MuJoCo.
- Auditoría de créditos y licencias en modelos derivados: el repositorio documenta en `CREDITS` y `NOTICE` las revisiones exactas de cada fuente y la ausencia de licencias declaradas, lo que constituye un caso práctico de trazabilidad en modelos fusionados.
- Verificación de reproducibilidad en CI: el archivo `x86-replay-receipt.json` y el hash de la política permiten montar una prueba automática que compruebe que el runner produce los mismos tiempos y la misma traza.
- Docencia sobre fusiones de modelos y PPO aplicado a control: el caso ilustra cómo conviven políticas entrenadas por refuerzo con acciones grabadas y cómo se documentan las fuentes cuando ninguna declara licencia.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Seed 1 (GinDuck `gin-sock-a01`, sin cambios) | 4.135 s |
| Seed 2 (GinDuck `gin-sock-a01`, sin cambios) | 4.600 s |
| Seed 3 (`sock-heist-relay127-remix-1d15eb21`, sin cambios) | 4.155 s |
| Seed 4 (`sock-heist-relay127-remix-1d15eb21`, sin cambios) | 4.205 s |
| Seed 5 (política propia, grabación acelerada por búsqueda) | 4.250 s |
| Media en el recorrido Sock Heist | 4.269 s |

Medición realizada dos veces en Linux x86_64 con el runner 5 de la arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con los mismos tiempos y la misma traza. No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB y la red declarada tiene dos capas ocultas de 256 neuronas, por lo que el consumo debería ser mínimo, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; la inferencia con ONNX Runtime puede ejecutarse en CPU, y no se especifica GPU.
- Cabe en GPU de consumo: presumiblemente sí, dado el tamaño de la red, aunque no está confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre el runner 5 de la arena con MuJoCo 3.10.0 y numpy 2.4.1; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Papel en este remix | Contexto / escenario | Licencia | Disponibilidad |
|---|---|---|---|---|
| `GinDuck/microduck-gin-sock-a01` | Aporta los arranques 1 y 2 sin cambios | Sock Heist de la Microduck Arena | No declarada | Hugging Face |
| `jrubiosainz/microduck-sock-heist-relay127-remix-1d15eb21` | Aporta los arranques 3 y 4 sin cambios | Sock Heist de la Microduck Arena | No declarada | Hugging Face |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Fuente de la red inicial de marcha (no se usan sus carreras grabadas) | Sprint de 2 m y entrenamiento posterior | No declarada | Hugging Face |
| `a1rb4Ck/microduck-heist` | Inspiración para la búsqueda por vecino más cercano | Sock Heist de la Microduck Arena | No declarada | Hugging Face |

Los cuatro modelos comparten la misma categoría (políticas para la Microduck Arena) y ninguno declara licencia ni parámetros totales en la información disponible.

## Limitaciones y advertencias

- Solo simulación: no es un controlador para un robot real, tal y como advierte la propia model card.
- No es un caminante general: reproduce acciones grabadas sobre los cinco arranques oficiales y no generaliza fuera de ellos.
- Ausencia de licencia: los modelos fuente no declaran licencia y el autor indica que no se relicencia su trabajo; corresponde a los términos de servicio de Hugging Face, sin permiso previo de los autores originales.
- Restricción expresa de `dafrost22`: su model card pide que no se copien, editen ni fusionen sus carreras grabadas; el remix declara no usar ninguna de ellas.
- Créditos: solo el seed 5 es trabajo propio; el resto de tiempos debe atribuirse a GinDuck y a `jrubiosainz` según la tabla.
- Riesgo de alucinación: no aplica (no es un modelo de lenguaje).
- Idiomas: no aplica; la ficha no declara idiomas soportados.
- Dependencia estricta del entorno: los tiempos declarados se obtuvieron con el runner 5, numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otros entornos pueden arrojar resultados distintos.
- Aviso de discordancia en la tabla: la card describe el seed 5 como «our own policy, recorded and then made faster by our search»; conviene revisar el `NOTICE` y el `CREDITS` para confirmar la procedencia exacta de cada acción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay129-remix-eab3d1ff
- Modelo base: https://huggingface.co/GinDuck/microduck-gin-sock-a01
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Modelo base: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay127-remix-1d15eb21
- Referencia de búsqueda por vecino más cercano: https://huggingface.co/a1rb4Ck/microduck-heist
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
