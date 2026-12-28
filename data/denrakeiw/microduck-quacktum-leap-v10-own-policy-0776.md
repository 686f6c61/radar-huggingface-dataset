# DenRakEiw/microduck-quacktum-leap-v10-own-policy-0776

## Resumen

Microduck Quacktum Leap v10 (identificador `quacktum-leap-v10-own-policy-0776`) es una política de control para el robot bípedo de código abierto microduck de Pollen Robotics, publicada por el usuario DenRakEiw. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo entrenada con PPO que genera comandos de locomoción a 50 Hz a partir de una observación de 61 dimensiones y produce 14 acciones. El autor reporta un tiempo de 0,776 s en la prueba de la "Arena" simulada, con cinco arranques oficiales grabados y reproducidos.

El modelo deriva por ajuste fino de `dafrost22/microduck-rosscomp-hill-get-your-own-policy`. La red propia es más pequeña que la original (dos capas ocultas de 256 neuronas) y añade como entradas altura, velocidad y distancia. La particularidad relevante es que el archivo publicado no contiene la red entrenada, sino una reproducción de las cinco carreras grabadas, reconocidas por la pose de inicio; para arranques distintos se recurre a una red anterior del mismo autor (`songkran-duck_6027`).

Es relevante ahora porque ilustra un patrón incipiente en robótica abierta: políticas pequeñas, exportadas a ONNX, con normalizador de observaciones embebido y manifiesto de carga compatible con el demonio `robotctl`, lo que permite desplegar comportamientos de locomoción en hardware de bajo coste sin infraestructura de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (MLP, dos capas ocultas de 256 neuronas) entrenada con PPO; exportada a ONNX |
| Parametros totales | No disponible (el tamaño del repo es 0,0 GB y el archivo publicado no contiene la red entrenada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la política es perpetua y procesa observaciones de 61 dimensiones a 50 Hz |
| Tipos de cuantizacion | No disponible; exportación en ONNX con normalizador de observaciones embebido |
| Idiomas soportados | No aplica (modelo de robótica, no de texto) |
| Licencia | No disponible en los metadatos; la model card solo incluye una norma informal de atribución ("DenRakEiw's Unpaid Intern") para quien edite o empalme las carreras grabadas |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La política es una red densa pequeña con dos capas ocultas de 256 unidades, más compacta que la red de referencia de `dafrost22`. Recibe 61 dimensiones de observación que incluyen, además de las entradas estándar, altura, velocidad y distancia, y emite 14 acciones a 50 Hz de forma continua (política perpetua que se ejecuta hasta recibir orden de parada). El entrenamiento se hizo en dos fases: primero imitando el comportamiento de la red base incluida por dafrost22 (que invita explícitamente a continuar el entrenamiento), y después optimizando velocidad con PPO en una réplica en GPU de la física de la Arena.

Durante parte del entrenamiento se usó como referencia de ritmo (distancia sobre tiempo) las políticas `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605` y `jrubiosainz/microduck-sprint-d61-own-policy-3c183e89`, sin utilizar acciones grabadas de estas. El autor declara que no se ha empleado ninguna carrera grabada de dafrost22, ni total ni parcialmente. Las cinco carreras oficiales se grabaron y después se aceleraron con una búsqueda propia. El código del repositorio de entrenamiento es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar; el autor indica que el código se escribió con agentes de IA.

## Capacidades

- Locomoción bípeda perpetua a 50 Hz para el robot microduck: 61 observaciones de entrada, 14 acciones de salida.
- Reconocimiento de pose de inicio: reproduce las cinco carreras grabadas cuando detecta uno de los cinco arranques oficiales.
- Reserva para arranques no reconocidos: delega en la red anterior `songkran-duck_6027`.
- Inferencia en despliegue mediante ONNX con normalizador de observaciones integrado (se alimentan observaciones en bruto).
- Carga directa en el robot con `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v10-own-policy-0776`.
- Reutilización como profesor: la model card permite entrenar políticas propias a partir de ella sin condiciones.
- No dispone de generación de texto, visión, tool calling, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Demostración de locomoción en simulación: ejecutar las cinco carreras grabadas en la Arena para reproducir el registro de 0,776 s sin necesidad de reentrenar.
- Banco de pruebas de políticas en microduck: usar la política como línea base de velocidad frente a la que comparar políticas nuevas entrenadas con `pollen-robotics/microduck_rl`.
- Arranque de entrenamiento propio por imitación: cargar la política como profesor en la fase inicial de entrenamiento de otro controlador, ya que la card autoriza ese uso sin condiciones.
- Validación de la cadena de despliegue `robotctl` y del manifiesto de políticas (esquema 2): comprobar la carga de políticas ONNX con normalizador embebido en el demonio del robot.
- Investigación en control con RL: estudiar el efecto de añadir altura, velocidad y distancia a la observación sobre el rendimiento en velocidad de marcha.
- Didáctica de robótica abierta: mostrar de extremo a extremo cómo se pasa de una política entrenada en PPO a un artefacto ONNX ejecutable en un robot real.
- Comparación de ritmos entre políticas: emplear las métricas de la Arena para contrastar esta política con las de `jrubiosainz` usadas como referencia de ritmo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo en la Arena (simulacion) | 0,776 s |
| Arranques evaluados | 5 arranques oficiales |
| Frecuencia de control | 50 Hz |
| Entrenamiento | PPO en replica GPU de la fisica de la Arena |

No se han publicado resultados de benchmarks en la información disponible (no hay cifras de MMLU, HumanEval, GSM8K ni equivalentes, al no ser un modelo de lenguaje). No se han publicado métricas de latencia, consumo o rendimiento con carga.

## Requisitos de hardware

- VRAM estimada: mínima, al tratarse de una red de dos capas ocultas de 256 neuronas; no se especifica cifra.
- GPU recomendadas: no disponible; el entrenamiento se realizó en GPU (réplica de la física de la Arena) y la inferencia puede ejecutarse en CPU por el tamaño de la red.
- Cabe en GPU de consumo: previsiblemente sí, en cualquier GPU consumer e incluso en CPU; el repositorio pesa 0,0 GB.
- Opciones de despliegue: runtime ONNX y el demonio `robotctl` del proyecto microduck; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput estimados: no disponibles; la política opera a 50 Hz de forma perpetua.

## Comparativa con modelos similares

| Modelo | Tamano | Entrada / salida | Resultado en Arena | Licencia | Relacion |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-v10-own-policy-0776 | MLP 2x256 (red no incluida en el repo) | 61 obs / 14 acciones, 50 Hz | 0,776 s | No disponible | Modelo evaluado |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | No disponible | 61 obs / 14 acciones | No disponible | No disponible | Modelo base (finetune) |
| jrubiosainz/microduck-sprint-d60-own-policy-2d36c605 | No disponible | 61 obs / 14 acciones | No disponible | No disponible | Referencia de ritmo |
| jrubiosainz/microduck-sprint-d61-own-policy-3c183e89 | No disponible | 61 obs / 14 acciones | No disponible | No disponible | Referencia de ritmo |
| DenRakEiw songkran-duck_6027 | No disponible | No disponible | No disponible | No disponible | Red anterior, usada como reserva |

No hay datos públicos de rendimiento de las alternativas en la información disponible, por lo que la comparación cuantitativa de resultados no es posible.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que es una entrada de Arena y que no está pensada para un robot real.
- El archivo no contiene la red entrenada. Los 0,776 s se obtienen reproduciendo cinco carreras grabadas reconocidas por la pose de inicio, no ejecutando la política en línea; la Arena no proporciona altura, velocidad y distancia en la entrada.
- Fuera de esas cinco poses de inicio, no se usa la red descrita: actúa la red anterior `songkran-duck_6027`, de la que no se publican métricas.
- Entrenado y exportado desde un checkout con cambios sin confirmar, lo que compromete la reproducibilidad exacta del resultado.
- Licencia no declarada en los metadatos; la atribución "DenRakEiw's Unpaid Intern" es una norma de honor sin efecto legal, por lo que el uso comercial queda sin marco claro.
- Sin datos de sesgos, robustez ante perturbaciones, estabilidad en pendientes ni comportamiento ante fallos de sensores.
- Riesgo de sobreajuste a la física concreta de la réplica de la Arena usada en entrenamiento.
- Advertencia de atribución: si se editan o empalman las carreras grabadas, la card pide nombrar a la política "DenRakEiw's Unpaid Intern".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v10-own-policy-0776
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo 1: https://huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605
- Referencia de ritmo 2: https://huggingface.co/jrubiosainz/microduck-sprint-d61-own-policy-3c183e89
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (no se proporciona URL directa)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio (no se proporciona URL directa)
