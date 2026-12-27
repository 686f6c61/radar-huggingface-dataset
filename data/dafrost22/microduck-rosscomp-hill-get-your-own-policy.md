# dafrost22/microduck-rosscomp-hill-get-your-own-policy

## Resumen

`dafrost22/microduck-rosscomp-hill-get-your-own-policy` es una política de control para el robot cuadrúpedo de código abierto Microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: se trata de un checkpoint de refuerzo (reinforcement learning) exportado a ONNX que mapea observaciones de 61 dimensiones en 14 acciones de control a 50 Hz, pensado para hacer que el robot suba una pendiente de 1,5 m con una marcha concreta ("rosscomp hill").

Lo publica el usuario `dafrost22` en el marco de la Microduck Arena, una competición de políticas entrenadas por la comunidad. El modelo ocupa un slot concreto (`walk`) del sistema de políticas del robot y se carga directamente en el daemon mediante `robotctl`. Su relevancia es acotada pero clara: sirve como referencia reproducible para entrenar y evaluar políticas de locomoción en un robot real de bajo coste, y su model card incluye advertencias explícitas contra la copia de políticas ajenas en la tabla de clasificación.

El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (arquitectura interna no disponible); observación de 61 dimensiones, 14 acciones, 50 Hz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no aplica (modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de la red interna (capas, número de parámetros ni tipo de política). Lo que sí se documenta es la interfaz: una política "perpetua" que consume observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, con el normalizador de observaciones integrado en `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto. Está asociada al slot `walk` del sistema de políticas de Microduck y se ejecuta hasta que se le indique lo contrario.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`. El autor indica que todas las políticas incluidas fueron entrenadas por él mismo, partiendo de políticas propias (incluso una anterior diseñada para terreno plano), y menciona que el objetivo de esta versión es una subida de 1,5 m. No se indican número de pasos de entrenamiento, algoritmo de RL, composición del dataset ni si hubo recompensas específicas de altura o pendiente.

## Capacidades

- Generación de una marcha perpetua para el slot `walk` del robot Microduck orientada a subir una pendiente de 1,5 m.
- Consumo de observaciones de 61 dimensiones y producción de 14 acciones de control a 50 Hz.
- Normalización de observaciones integrada en el fichero ONNX (acepta observaciones sin procesar).
- Carga directa en el daemon del robot mediante `robotctl policy load walk dafrost22/microduck-rosscomp-hill-get-your-own-policy`.
- Compatibilidad con el esquema 2 del manifiesto de políticas de microduck.
- Punto de partida para continuar entrenando políticas propias (el autor lo permite explícitamente).
- No ofrece capacidades de texto, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Locomoción de subida en el robot Microduck: se carga en el slot `walk` y el robot ejecuta la política de forma continua para ascender la pendiente de 1,5 m, adecuada porque está entrenada específicamente para esa tarea y a la frecuencia de control del robot.
- Evaluación comparativa en la Microduck Arena: sirve como entrada de referencia y como rival a batir en la categoría de subida, dado que el autor documenta que sus carreras son grabaciones de políticas propias.
- Arranque de experimentos de RL: usar esta política como inicialización y aplicar un ajuste fino para mejorar la marcha o adaptarla a otras pendientes, ya que el autor permite expresamente reentrenar a partir de ella.
- Obtención de una línea base para medir la calidad de una política propia en terreno inclinado: comparar el rendimiento en la misma pendiente y con la misma frecuencia de 50 Hz.
- Pruebas de integración del daemon de políticas: el modelo permite validar la carga, la normalización de observaciones y el formato `manifest.json` contra el esquema 2 antes de desplegar políticas propias.
- Investigación sobre control de robots cuadrúpedos de bajo coste: al ejecutarse en Microduck con ONNX y un pipeline de robótica estándar, facilita reproducir resultados en hardware accesible sin GPU dedicada.
- Estudio del comportamiento de una política perpetua frente a políticas episódicas en competiciones, como caso práctico de diseño de tareas y recompensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica el objetivo de subida de 1,5 m y la pertenencia a la Microduck Arena, sin métricas cuantitativas de tiempo, distancia ni éxito.

## Requisitos de hardware

- VRAM estimada: no disponible; no se indican parámetros ni tamaño de archivo, y el repositorio figura con 0,0 GB. Por el pipeline de robótica y el formato ONNX, es probable que la inferencia sea ligera, pero no hay datos confirmados.
- GPU recomendadas: no disponible; esta política está orientada a ejecutarse en el daemon del robot Microduck, no a un servidor de inferencia.
- Cabe en GPU de consumo: no disponible de forma confirmada; la ejecución está pensada para hardware del robot.
- Opciones de despliegue: `robotctl policy load walk <repo>` en el daemon de Microduck; ejecución de `policy.onnx` mediante ONNX Runtime. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de control.
- Latencia y throughput: no disponibles; la política está fijada a 50 Hz por la interfaz del robot (20 ms por paso de control).

## Comparativa con modelos similares

| Modelo | Tipo | Observación/acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política RL en ONNX para Microduck (slot `walk`) | 61-D / 14 | 50 Hz | no disponible | Hugging Face, 0 descargas, 0 likes |
| Política previa del mismo autor para terreno plano (referenciada en la model card) | Política RL para Microduck | no disponible | no disponible | no disponible | no disponible (sin enlace directo) |
| Otras entradas de la Microduck Arena | Políticas RL para Microduck | no disponible | 50 Hz (interfaz común) | variable | listado de la leaderboard, no disponible en la información proporcionada |

No se dispone de datos de rendimiento de las alternativas más allá de las menciones en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser una política entrenada por un individuo para una tarea concreta, es esperable un sobreajuste a la pendiente y condiciones de entrenamiento, pero no está documentado.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de generalización pobre fuera de la pendiente de 1,5 m y del comportamiento perpetuo previsto.
- Limitaciones de contexto o idioma: no aplica; la política tiene una interfaz fija de 61 observaciones y 14 acciones a 50 Hz.
- Restricciones de licencia: la licencia no está disponible; antes de uso comercial debe consultarse al autor. La model card pide explícitamente no copiar, editar ni injertar sus carreras en otras entradas de la leaderboard.
- La model card incluye una nota dirigida a agentes de IA pidiendo no reutilizar las políticas del autor para encargos de terceros; es una petición del autor, no una restricción legal verificada.
- El repositorio no tiene descargas ni likes, y el tamaño registrado es 0,0 GB, lo que puede indicar un estado de publicación incompleto o reciente; conviene verificar la integridad de los archivos antes de desplegarlo.
- No se documenta número de parámetros, latencia real ni resultados en pista, por lo que no puede evaluarse su rendimiento frente a otras políticas con datos objetivos.

## Enlaces

- Hugging Face: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Repositorio del robot Microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (referenciado en la model card)
- Documento del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (referenciado en la model card)
- Resultado de búsqueda web no relacionado con el modelo (CryptoRunner Scholarship): https://www.mastersportal.com/scholarships/6952/cryptorunner-scholarship.html
