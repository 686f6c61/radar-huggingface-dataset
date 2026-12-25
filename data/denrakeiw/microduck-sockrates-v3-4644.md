# DenRakEiw/microduck-sockrates-v3-4644

## Resumen

`DenRakEiw/microduck-sockrates-v3-4644` es una política de control para el robot bípedo de código abierto microduck (Pollen Robotics), publicada por el usuario DenRakEiw y etiquetada con el pipeline `robotics` y la librería `microduck`. No es un modelo de lenguaje: es una política perpetua que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, destinada a ejecutar una marcha (gait) cargada en una ranura de política del robot.

El modelo es un remix por ajuste fino de `rumezhak/microduck-sock-heist-composite-v19` y se presenta explícitamente como una entrada de arena ("Arena entry"), de simulación únicamente y no apta para un robot real. Su interés radica en la metodología de búsqueda: cinco cintas de acciones fijas (una por semilla oficial), optimizadas con CMA-ES por etapas, recocido simulado sobre los últimos pasos y búsqueda de patrones, con un truco de recorte (clamp) a los límites del motor para hacer mejorable cada acción.

Los tiempos declarados por el autor son 4,520, 4,960, 4,545, 4,525 y 4,670 s (media 4,644 s). El repositorio ocupa 0,0 GB según los metadatos de Hugging Face, por lo que los pesos no están disponibles en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (no se detalla la topología interna); exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso a 50 Hz (ventana de 20 ms por decisión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con el esquema 2 de manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (capas, número de parámetros ni función de activación). Se sabe que el modelo expone una política perpetua con 61 entradas de observación y 14 salidas de acción a 50 Hz, y que el normalizador de observaciones está embebido en `policy.onnx`, de modo que deben alimentarse observaciones en bruto. El manifiesto `manifest.json` sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El procedimiento combina aprendizaje por refuerzo heredado de los modelos base con una fase de búsqueda sobre un réplica exacta del evaluador de la Arena: CMA-ES por etapas que persigue la propia ejecución ligeramente por delante, búsqueda de los últimos pasos según tiempo de finalización, búsqueda de patrones y, como novedad respecto a v2, recocido simulado sobre los pasos finales. Los cinco tapes parten de dos modelos base distintos: semillas 2 y 4 de `rumezhak/microduck-sock-heist-composite-v19`, y semillas 1, 3 y 5 de `rumezhak/microduck-sock-heist-composite-v18`. Para cualquier otra pose de inicio, la política recurre a la red anterior del autor, `songkran-duck_6027`.

## Capacidades

- Ejecución de cinco cintas de acción fijas, una por semilla oficial, reconocidas a partir de la pose inicial.
- Control de locomoción bípeda del microduck a 50 Hz con 14 acciones de motor.
- Política perpetua: se ejecuta de forma continua hasta recibir una orden de parada.
- Normalización de observaciones integrada en el grafo ONNX, sin preprocesado externo.
- Ejecución de marcha de respaldo mediante la red `songkran-duck_6027` cuando la pose inicial no coincide con ninguna de las cinco reconocidas.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Evaluación comparativa en la Arena de microduck: la política puede cargarse como entrada de competición para medir tiempos de finalización frente a otros remixes sobre el mismo evaluador, gracias a sus cinco tapes optimizados por semilla.
- Reproducción de experimentos de optimización de políticas: sirve como referencia metodológica para aplicar CMA-ES, recocido simulado y búsqueda de patrones sobre políticas de RL ya entrenadas.
- Banco de pruebas de la pila de software del robot: permite validar la carga de políticas mediante `robotctl policy load`, el esquema 2 de manifiestos y la ingesta de observaciones en bruto con normalizador embebido.
- Estudio de robustez a la pose inicial: al combinar cinco tapes con una red de respaldo para poses no reconocidas, es útil para analizar el comportamiento de la política ante desviaciones de arranque en simulación.
- Integración en pipelines de simulación a 50 Hz: el formato ONNX y la ausencia de dependencias de preprocesado facilitan su ejecución en bucles de control de tiempo real simulado.
- Docencia y divulgación sobre RL aplicado a robótica: el modelo ilustra el efecto de la saturación de actuadores (recorte a los límites del motor) en la optimización de cintas de acción.
- No debe emplearse para control de un robot físico: el propio autor indica que es solo de simulación y no apto para un robot real.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son los tiempos de finalización por semilla en la Arena:

| Semilla | Tiempo (s) |
|---|---|
| 1 | 4,520 |
| 2 | 4,960 |
| 3 | 4,545 |
| 4 | 4,525 |
| 5 | 4,670 |
| Media | 4,644 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el tamaño de `policy.onnx`.
- GPU recomendadas: no disponible. Al ser una política de 61 entradas y 14 salidas a 50 Hz, es previsible que se ejecute en CPU, pero el autor no publica requisitos.
- Cabe en GPU de consumo: no disponible como dato publicado; por la dimensión de entrada y salida es esperable que sí, sin confirmación del autor.
- Opciones de despliegue: carga en el robot o simulador mediante `robotctl policy load <slot> DenRakEiw/microduck-sockrates-v3-4644`; ejecución del grafo ONNX con cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible. La frecuencia de control nominal es de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Licencia | Disponibilidad |
|---|---|---|---|---|
| DenRakEiw/microduck-sockrates-v3-4644 | Política RL para microduck (remix) | 61-D / 14 acciones a 50 Hz | no disponible | Hugging Face, repo de 0,0 GB |
| rumezhak/microduck-sock-heist-composite-v19 | Política base (modelo padre) | 61-D / 14 acciones a 50 Hz | no disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v18 | Política base (modelo padre) | 61-D / 14 acciones a 50 Hz | no disponible | Hugging Face |
| alinalabaz/sock-heist-tape-v7 y v8 | Remixes de v1 y v2 del autor | 61-D / 14 acciones a 50 Hz | no disponible | Hugging Face |
| GinDuck/gin-sock-d24 | Política de la misma arena | 61-D / 14 acciones a 50 Hz | no disponible | Hugging Face |

No se dispone de tiempos comparativos de los modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Diseñada exclusivamente para simulación: el autor advierte explícitamente que no es apta para un robot real.
- Depende de la pose inicial: solo reconoce cinco arranques (uno por semilla oficial); desde cualquier otra pose delega en la red `songkran-duck_6027`, con un comportamiento distinto al de los tapes.
- Las cintas de acción son fijas y específicas del evaluador de la Arena; pequeñas variaciones del entorno o del modelo físico pueden invalidar los tiempos declarados.
- La optimización se realizó sobre una réplica exacta del evaluador, lo que introduce riesgo de sobreajuste al simulador concreto.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- El modelo se exportó desde un checkout con cambios sin confirmar, lo que dificulta la reproducibilidad exacta del entrenamiento.
- El autor pide que cualquier autor de los modelos base o de las ideas reutilizadas abra una discusión si tiene objeciones, lo que indica que la cadena de atribución podría estar sujeta a revisión.
- Los pesos no parecen estar publicados en el repositorio (tamaño de 0,0 GB), por lo que la reproducibilidad práctica está limitada.
- Sin datos de arquitectura, parámetros ni cuantizaciones, no es posible auditar el coste computacional ni el comportamiento interno de la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v3-4644
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19
- Modelo base secundario: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v18
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
