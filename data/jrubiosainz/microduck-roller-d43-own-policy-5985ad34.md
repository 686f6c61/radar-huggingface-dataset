# jrubiosainz/microduck-roller-d43-own-policy-5985ad34

## Resumen

`jrubiosainz/microduck-roller-d43-own-policy-5985ad34` es una entrada de política para la Microduck Arena, una competición de simulación de robótica con el pipeline `robotics`. Lo publica el usuario `jrubiosainz` como un fine-tuning del modelo base `a1rb4Ck/microduck-roller-2m`, orientado a la prueba Roller Sprint de 2 m. No es un controlador para un robot real: es una política entrenada en simulación que reproduce acciones grabadas sobre los cinco arranques oficiales de la Arena.

El modelo se entrenó con aprendizaje por refuerzo (PPO) en una réplica exacta del simulador de la Arena, partiendo de una red de dos capas ocultas de 256 unidades que además observa altura, velocidad y distancia. La política en sí no se incluye en el repositorio: el artefacto publicado reenvía las acciones registradas, porque la política necesita señales (velocidad y altura) que la Arena no proporciona a las entradas.

Su relevancia es acotada pero concreta: documenta un resultado reproducible de 0,853 s de media (0,845–0,855 s) en los cinco arranques oficiales, verificado dos veces en Linux x86_64 con el runner 5 de la Arena (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1). El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward con dos capas ocultas de 256 unidades (política de control entrenada con PPO) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de política robótica, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible en la información proporcionada |
| Formato de pesos | ONNX (etiqueta `onnx`; ejecutado con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

La política es una red pequeña de tipo feed-forward con dos capas ocultas de 256 unidades. A diferencia de la red contenida en `microduck-roller-2m`, esta observa también altura, velocidad y distancia. El entrenamiento se realizó con PPO en una copia exacta del simulador de la Arena, sobre los cinco arranques oficiales. El proceso fue en dos fases: primero aprendió a "patinar" imitando el estilo de la red de `a1rb4Ck/microduck-roller-2m` (Apache-2.0), y después se optimizó para velocidad.

Las ejecuciones finales se grabaron y una búsqueda propia del autor las aceleró, incluido el arranque. El archivo publicado no contiene la política: reenvía las acciones registradas, ya que la política requiere velocidad y altura que la Arena no expone a las entradas. La verificación se hizo con el runner 5 de la Arena y el hash SHA-256 de la política es `5985ad34af1f1890772204819d9b3da9e251d46a97fb7247715ea34ae6621176`.

## Capacidades

- Control de locomoción en simulación: ejecuta una secuencia de patinaje en un entorno MuJoCo durante la prueba Roller Sprint de 2 m.
- Reproducción determinista: reenvía las acciones grabadas sobre los cinco arranques oficiales de la Arena.
- Observación ampliada durante el entrenamiento: altura, velocidad y distancia (solo en la fase de política, no en el artefacto publicado).
- Salida compatible con ONNX Runtime para evaluación en el runner de la Arena.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de razonamiento, visión ni audio.

## Casos de uso

- Evaluación en la Microduck Arena: se carga como entrada con el runner 5 y se comparan tiempos en los cinco arranques oficiales; el resultado declarado es 0,853 s de media.
- Reproducibilidad de resultados: el `x86-replay-receipt.json` y el hash de la política permiten verificar que las ejecuciones son idénticas bajo MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Investigación en RL aplicado a locomoción: sirve como referencia de una política PPO de dos capas de 256 entrenada en una réplica del simulador.
- Estudio de imitación y optimización de políticas: documenta la transición de imitar un estilo de patinaje a maximizar velocidad con búsqueda posterior.
- Benchmarking de pipelines de simulación: útil para medir el rendimiento de runners de la Arena con un caso de acciones pregrabadas y carga ONNX.
- Docencia en simulación robótica: ejemplo mínimo de un artefacto de política basado en ONNX para ilustrar el flujo de entrenamiento y evaluación en MuJoCo.

## Benchmarks y rendimiento

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0.855 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 2 | 0.855 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 3 | 0.845 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 4 | 0.855 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 5 | 0.855 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| Media | 0.853 | medida dos veces en Linux x86_64 con el runner 5 de la Arena |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; la red de dos capas de 256 unidades es de tamaño reducido, pero el repositorio no indica requisitos concretos.
- GPU recomendadas: no disponible; el modelo se ejecuta en CPU con ONNX Runtime 1.24.4 y MuJoCo 3.10.0 en Linux x86_64.
- Compatibilidad con GPU de consumo: no disponible, aunque por el tamaño declarado de la red no se esperan requisitos elevados.
- Opciones de despliegue: ONNX Runtime 1.24.4 con el runner 5 de la Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato de rendimiento es el tiempo de la prueba (0,853 s de media).

## Comparativa con modelos similares

| Modelo | Tipo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| jrubiosainz/microduck-roller-d43-own-policy-5985ad34 | Política de simulación | MLP de dos capas de 256 | No disponible | No aplica | Media 0,853 s en 5 arranques | No disponible | Hugging Face |
| a1rb4Ck/microduck-roller-2m | Política de simulación base | No disponible | No disponible | No aplica | No disponible | Apache-2.0 | Hugging Face |
| a1rb4Ck/microduck-heist | Política de simulación (referencia metodológica de búsqueda por filas más cercanas) | No disponible | No disponible | No aplica | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: no es un controlador para un robot real.
- No es un caminante general: reenvía acciones grabadas únicamente sobre los cinco arranques oficiales de la Arena.
- La política no está incluida en el archivo; los tiempos publicados provienen de acciones pregrabadas y aceleradas por búsqueda, no de inferencia en tiempo real de la política.
- Licencia no disponible en la información proporcionada; los demás trabajos citados en `CREDITS` declaran no tener licencia, y el autor señala que no se relicencia nada de ellos.
- El modelo depende de las versiones exactas del entorno de evaluación (runner 5, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) para reproducir los tiempos y la traza.
- Sesgos, riesgo de alucinación y limitaciones de idioma no aplican por la naturaleza del artefacto, pero no hay información para determinarlos.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-roller-d43-own-policy-5985ad34
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Referencia metodológica de búsqueda por filas más cercanas: https://huggingface.co/a1rb4Ck/microduck-heist
- Archivos citados en la model card, en el repositorio: `x86-replay-receipt.json`, `CREDITS`, `NOTICE`
