# jamierytlewski/microduck-sprint-2m-sprint-warm1

## Resumen

`microduck-sprint-2m-sprint-warm1` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario `jamierytlewski`. No es un modelo de lenguaje: se trata de un artefacto de inferencia robótica exportado en ONNX que mapea observaciones de 61 dimensiones a 14 acciones discretas/continuas a 50 Hz, pensado para ser cargado directamente en un slot de la política del demonio `robotctl` del robot.

La política es de tipo "perpetual": no tiene condición de terminación implícita y mantiene la marcha indefinidamente hasta que el sistema la descarga. Se entrenó con el framework `mjlab` (versión 0.1.0) sobre la tarea `Mjlab-Sprint2m-MicroDuck`, con 4096 entornos paralelos, 1000 iteraciones máximas y semilla 1, partiendo del checkpoint 300.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de un pipeline completo de entrenamiento RL para un robot pequeño (2 millones de pasos, marcha de sprint) y demuestra el formato de manifiesto v2 y de normalización de observaciones embebida en el propio grafo ONNX. El repositorio ocupa 0,0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para RL (arquitectura exacta no disponible); artefacto ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control sin contexto textual) |
| Tipos de cuantizacion | no disponible (exportado en ONNX; no se documentan variantes) |
| Idiomas soportados | no aplica (modelo robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

Dimensiones de interfaz declaradas: observación de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz.

## Arquitectura y entrenamiento

La model card no detalla la topología de la red (capas, anchura, función de activación ni si es MLP o incorpora memoria recurrente); solo indica que el normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que la política consume observaciones crudas sin preprocesado externo. El modelo se enmarca en el ecosistema `microduck` y se exporta junto a un `manifest.json` conforme al esquema 2 descrito en `docs/policy-manifest.md` del repositorio del demonio.

El entrenamiento se realizó con `mjlab-microduck 0.1.0` (commit `1efd853be`) sobre la tarea `Mjlab-Sprint2m-MicroDuck`, en la rama `main` del repositorio `jamierytlewski/microduck-challenges` (commit `28525ff08`), con `--env.scene.num-envs 4096`, `--agent.max-iterations 1000`, semilla 1 y registro en TensorBoard bajo el nombre de ejecución `sprint-warm1`. El checkpoint publicado es el 300. El autor advierte explícitamente de que el entrenamiento RL en GPU no es reproducible bit a bit entre máquinas: repetir el comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no idéntica. No se documentan datos de recompensa, currículo, dominio de aleatorización ni técnicas de RL concretas (PPO, SAC, etc.).

## Capacidades

- Generación de una marcha de tipo sprint (gait) para el robot microduck a 50 Hz.
- Política "perpetual": se ejecuta de forma continua sin condición de parada propia hasta que se le indique lo contrario.
- Consumo de observaciones crudas de 61 dimensiones gracias al normalizador embebido en el ONNX.
- Emisión de 14 acciones por paso de control.
- Carga directa en un slot de política del demonio `robotctl` mediante `sudo robotctl policy load <slot> jamierytlewski/microduck-sprint-2m-sprint-warm1`.
- Compatibilidad con el manifiesto de políticas esquema 2 de microduck.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Despliegue de una marcha rápida en un microduck físico: cargar la política en un slot con `robotctl policy load` y ejecutarla a 50 Hz para obtener un patrón de locomoción de sprint sin entrenamiento adicional en el robot.
- Banco de pruebas de locomoción en simulación: usar la política como referencia o línea base frente a políticas propias entrenadas con `mjlab-microduck`, comparando estabilidad y velocidad de avance en el mismo escenario.
- Reproducción de experimentos de RL: clonar `microduck-challenges` en el commit `28525ff08`, ejecutar `uv sync` y relanzar el comando de entrenamiento con 4096 entornos y semilla 1 para validar el pipeline completo.
- Validación del formato de manifiesto v2: servir como ejemplo funcional de `manifest.json` y de normalizador embebido en ONNX para quien implemente o audite el cargador de políticas del demonio.
- Integración en pipelines de evaluación automatizada: al ser un único `policy.onnx` autocontenido, se puede insertar en un bucle de evaluación por lotes que alimente observaciones sintéticas de 61 dimensiones y registre las 14 acciones resultantes.
- Demostración educativa de RL aplicado a robótica: ilustra el ciclo completo (tarea, entrenamiento masivamente paralelo, exportación a ONNX y despliegue en hardware) con un robot de bajo coste.
- Pruebas de estrés de control continuo: al no tener condición de terminación, permite ejecuciones largas para medir deriva, consumo y comportamiento ante perturbaciones en el robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, velocidad de avance, tasa de caídas ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se indica el número de parámetros, por lo que el modelo es presumiblemente muy pequeño (orden de megabytes o menos).
- GPU recomendadas: no aplica para inferencia, ya que la política se ejecuta en el propio robot a 50 Hz; para el entrenamiento se emplearon 4096 entornos paralelos, lo que exige una GPU de gama alta (modelo concreto no disponible).
- Cabe en GPU consumer: no confirmado; por el tamaño declarado del artefacto es esperable que la inferencia quepa en CPU, pero no hay dato explícito.
- Opciones de despliegue: demonio `robotctl` de microduck (carga en slot de política) y runtime ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles; la única cifra conocida es la frecuencia de control objetivo de 50 Hz.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas publicadas para microduck ni sobre modelos comparables en la información proporcionada.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-2m-sprint-warm1 | Política RL (ONNX) para microduck | no disponible | no aplica | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no hay información sobre permisos de uso comercial, modificación o redistribución; debe consultarse con el autor antes de cualquier uso productivo.
- Ausencia total de métricas: no se publican recompensas, tasas de éxito ni velocidad alcanzada, por lo que no es posible evaluar la calidad de la marcha sin ejecutarla.
- Entrenamiento no reproducible bit a bit: el propio autor advierte de que relanzar el entrenamiento produce pesos distintos aunque la política resultante sea comparable.
- Estado del checkpoint: es el checkpoint 300 de un entrenamiento con hasta 1000 iteraciones, lo que sugiere una política no necesariamente convergida.
- Dependencia fuerte del entorno: la política se entrenó en una tarea y un simulador concretos (`Mjlab-Sprint2m-MicroDuck`, `mjlab-microduck 0.1.0`); el rendimiento en el robot físico o con perturbaciones no documentadas es incierto.
- Sin condición de terminación: al ser "perpetual", la seguridad depende por completo del sistema de supervisión del demonio; no hay parada autónoma ante caída o fallo.
- Documentación mínima: no se describe la arquitectura de red, el algoritmo de RL ni el esquema de recompensas, lo que dificulta el análisis técnico y la depuración.
- Sesgo de simulación a realidad: no se mencionan técnicas de aleatorización de dominio, por lo que puede existir brecha sim-to-real.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/jamierytlewski/microduck-sprint-2m-sprint-warm1
- Repositorio de retos y entrenamiento: https://github.com/jamierytlewski/microduck-challenges
- Proyecto microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio de microduck (ruta citada en la model card; URL exacta no disponible)
