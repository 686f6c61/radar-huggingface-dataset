# jrubiosainz/microduck-hill-d44-own-policy-7f30c381

## Resumen
`microduck-hill-d44-own-policy-7f30c381` es una entrada para la competición Microduck Arena 1.5 m Hill Climb, un entorno de simulación de robótica. Lo publica el usuario `jrubiosainz` y se deriva por ajuste fino (*finetune*) del modelo base `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`. No es un controlador para un robot real: reproduce acciones grabadas sobre los cinco puntos de partida oficiales, por lo que funciona como una política especializada y no como un caminante general.

La política subyacente se entrenó con refuerzo (PPO) dentro de una copia exacta del simulador de la Arena, primero imitando el comportamiento del modelo de dafrost22, después optimizando velocidad en el Sprint plano de 2 m y finalmente en pendientes de 4, 6, 7 y 8 grados. La red tiene dos capas ocultas de 256 neuronas y observa altura, velocidad y distancia. El artefacto publicado no contiene la política: reproduce lo que ésta hizo.

El resultado son cinco tiempos registrados entre 0,690 s y 0,705 s, con una media de 0,699 s medida con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) en Linux x86_64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con dos capas ocultas de 256 neuronas; el repositorio publica únicamente un artefacto ONNX de reproducción de acciones |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible; según la model card, las fuentes declaran "no licence" y ninguna obra se relicencia |
| Formato de pesos | ONNX (requiere ONNX Runtime; también se cita un fichero `x86-replay-receipt.json`) |

## Arquitectura y entrenamiento
La política se entrenó con aprendizaje por refuerzo mediante PPO en una réplica exacta del simulador de la Microduck Arena. El proceso partió del modelo de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` como inicialización (imitando su forma de caminar) y se ajustó por fases: primero velocidad en el Sprint plano de 2 m, después pendientes de 4, 6 y 7 grados y finalmente la pendiente de 8 grados del evento.

La red resultante es más pequeña que la del modelo base: dos capas ocultas de 256 neuronas. Además de las observaciones habituales, consume altura, velocidad y distancia. El autor señala que la política no se distribuye en el archivo, porque necesita la velocidad y la altura que la Arena no proporciona a las entradas; el archivo publicado simplemente reproduce las acciones registradas, que su búsqueda posterior optimizó para acelerar las ejecuciones. La idea de búsqueda por fila más cercana (*nearest-row lookup*) se atribuye a `a1rb4Ck/microduck-heist`.

## Capacidades
- Reproducción de acciones grabadas sobre los cinco puntos de partida oficiales de la Microduck Arena 1.5 m Hill Climb.
- Ejecución en simulación con MuJoCo y ONNX Runtime (verificado con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64).
- Tiempos registrados: semilla 1 → 0,700 s; semilla 2 → 0,700 s; semilla 3 → 0,690 s; semilla 4 → 0,705 s; semilla 5 → 0,700 s. Media: 0,699 s.
- No es un caminante general ni un controlador de robot real.
- No dispone de generación de texto, razonamiento, código, visión ni llamadas a herramientas.
- No tiene capacidades multilingües aplicables (no es un modelo de lenguaje).

## Casos de uso
- Evaluación de la política en la Microduck Arena: se usa el artefacto ONNX con el runner oficial para reproducir los cinco tiempos declarados y comprobar la coherencia con el recibo `x86-replay-receipt.json`.
- Referencia de comparación en clasificaciones de la Arena: sirve como entrada de referencia para contrastar tiempos con otras políticas del Hill Climb 1.5 m.
- Reproducción determinista de trayectorias: al reproducir acciones registradas con la misma semilla y el mismo runner, permite auditar la estabilidad de la evaluación.
- Punto de partida para otras políticas derivadas: la model card detalla la metodología (PPO sobre copia exacta del simulador, pendientes de 4, 6, 7 y 8 grados) que otros equipos pueden replicar.
- Validación de entorno de simulación: comparar tiempos entre versiones del runner (por ejemplo, runner 5) y versiones de MuJoCo u ONNX Runtime para detectar regresiones.
- Estudio de pipelines de búsqueda sobre acciones: la idea de búsqueda por fila más cercana tomada de `a1rb4Ck/microduck-heist` sirve como ejemplo reproducible de optimización post-hoc de trayectorias.
- Integración en pruebas de CI de simuladores: ejecutar el replay con una matriz de versiones de numpy, MuJoCo y ONNX Runtime para verificar compatibilidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks sobre lenguajes o tareas genéricas (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento disponibles son los tiempos de la Arena:

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0,700 | política propia, grabada y acelerada por búsqueda, incluyendo la salida |
| 2 | 0,700 | política propia, grabada y acelerada por búsqueda, incluyendo la salida |
| 3 | 0,690 | política propia, grabada y acelerada por búsqueda, incluyendo la salida |
| 4 | 0,705 | política propia, grabada y acelerada por búsqueda, incluyendo la salida |
| 5 | 0,700 | política propia, grabada y acelerada por búsqueda, incluyendo la salida |

Media: 0,699 s. Medición repetida dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), obteniendo los mismos tiempos y la misma traza. SHA-256 de la política: `7f30c38157b81820a7c93f752998c9e485462370d09051a3c0cbd70a3c38b964`.

## Requisitos de hardware
- VRAM estimada: no disponible. El artefacto es un ONNX de reproducción de acciones y el tamaño del repositorio figura como 0.0 GB.
- GPU recomendadas: no disponibles ni necesarias según la información publicada; las mediciones se realizaron en Linux x86_64 sin GPU mencionada.
- Cabida en GPU de consumidor: no se dispone de datos; por el tamaño del artefacto y el uso de ONNX Runtime, la inferencia parece orientada a CPU.
- Opciones de despliegue: el runner 5 de la Microduck Arena con MuJoCo y ONNX Runtime 1.24.4. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma directa; el tiempo total de episodio registrado es de 0,699 s de media por semilla en la Arena.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Arena | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-hill-d44-own-policy-7f30c381` | Red de dos capas ocultas de 256; total no disponible | No aplica | Media 0,699 s en los 5 starts oficiales | No disponible / fuentes sin licencia | ONNX en Hugging Face |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | No disponible | No aplica | No disponible (su red se usó como inicialización en este finetune) | No disponible | Hugging Face |
| `a1rb4Ck/microduck-heist` | No disponible | No aplica | No disponible (solo se cita su idea de nearest-row lookup) | No disponible | Hugging Face |

## Limitaciones y advertencias
- Uso exclusivamente en simulación: la model card indica explícitamente "Simulation only" y "Not a controller for a real robot".
- Reproduce acciones grabadas en los cinco puntos de partida oficiales; no es un caminante general y previsiblemente fallará fuera de esos escenarios.
- La política no está incluida en el archivo: depende de las observaciones de velocidad y altura que la Arena no expone, por lo que no puede reentrenarse ni inspeccionarse directamente a partir del artefacto.
- Licencia no declarada: ni este modelo ni las fuentes citadas (dafrost22, a1rb4Ck) declaran licencia, y el autor indica que no se relicencia ninguna obra. No hay permiso explícito de uso comercial.
- Reglas de atribución: el autor pide que, si algún autor original objeta, se abra una discusión en la página del modelo.
- Sin datos de sesgo, alucinación o limitaciones lingüísticas aplicables por no ser un modelo de lenguaje, pero tampoco hay datos sobre robustez ante variaciones del simulador ni sobre generalización a otros puntos de partida.
- Riesgo de inconsistencia si cambia el runner, la versión de MuJoCo o la de ONNX Runtime: los tiempos declarados corresponden a versiones concretas (runner 5, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

## Enlaces
- Hugging Face: https://huggingface.co/jrubiosainz/microduck-hill-d44-own-policy-7f30c381
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia de la idea de búsqueda por fila más cercana: https://huggingface.co/a1rb4Ck/microduck-heist
- Recibo de reproducción citado: `x86-replay-receipt.json` (en el repositorio del modelo)
- Ficheros de créditos y atribución citados: `CREDITS` y `NOTICE` (en el repositorio del modelo)
