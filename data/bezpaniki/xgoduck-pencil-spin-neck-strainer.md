# BezPaniki/xgoduck-pencil-spin-neck-strainer

## Resumen

XgoDuck Pencil Spin — Neck Strainer (v8) es una política de control robótico entrenada por BezPaniki mediante aprendizaje por refuerzo para el robot bípedo XgoDuck, de la familia MicroDuck y basado en el actuador HLS1910. La política ejecuta una pirueta de patinador artístico: parte de la posición de pie, genera momento angular con una patada amplia, se coloca invertida sobre la coronilla de la cabeza en una pose vertical compacta y recta, gira varias vueltas sin interrupción y vuelve a la posición de pie.

El modelo resuelve un problema concreto de control dinámico: mantener un giro rápido y estable sobre la cabeza sin recurrir al bombeo o agitación de piernas que usaban versiones anteriores de headspin. La variante v8 es la de máxima velocidad de la familia, con un pico medio de 24,5 rad/s y una media de giro sin interrupciones de 914 grados en la auditoría de simulación. Se distribuye como política ONNX de 61 observaciones a 14 acciones, pensada para integrarse en un bucle de control a 50 Hz.

Es relevante ahora porque documenta de forma inusualmente detallada las métricas de estrés en simulación (seis condiciones, 384 episodios) y porque su autor advierte explícitamente de que solo se ha validado en MuJoCo y no en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada por refuerzo (reinforcement learning) para robótica, exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones a 50 Hz) |
| Tipos de cuantizacion | no disponible (pesos ONNX en precisión estándar) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, normalización incluida y horneada en el grafo) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (capas, número de parámetros ni tipo de red neuronal), aunque la etiqueta `reinforcement-learning` y el flujo de trabajo con `mjlab` y `mujoco` indican un entrenamiento por refuerzo en simulación física con MuJoCo, en el entorno de laboratorio `mjlab`. La política consume un vector de observación de 61 dimensiones con el diseño estándar de XgoDuck/MicroDuck (`lin_vel/ang_vel`, `projected_gravity`, `joint_pos`, `joint_vel`, `prev_action`, `command`, `foot_air_time`, `foot_contact`, `foot_contact_forces`, `head_cmd`, `body_cmd`) y produce 14 acciones a 50 Hz. El contrato de comandos (`model_api: 1`) fija en `obs[48]` la orden de giro: `1.0` ejecuta la pirueta (unos 1,8 s) y `0.0` frena y recupera la posición de pie (unos 3,5 s); `obs[49:61]` queda sin uso (ceros).

El entrenamiento se orientó a la física de patinador: el momento angular se genera en la patada inicial y no durante el giro, con una fase de recogida vertical sobre la coronilla y piernas rectas y simétricas. La auditoría de estrés en simulación se realizó con seis condiciones y 64 entornos por condición (384 episodios) bajo torsión de cuello `condim=4` (0,0015–0,006), holgura de engranajes de ±1,5 grados y latencia de comando de 5–30 ms, con 1,8 s de giro y 3,5 s de recuperación. La paridad entre ONNX y PyTorch reportada es de error absoluto máximo de 1,00e-05, con normalizador integrado y `sha256: 4b72a3523fa8...`.

## Capacidades

- Control de locución robótica bípeda: ejecución completa de pirueta desde posición de pie, giro sobre la cabeza y recuperación a posición de pie con un 100% de ciclos completos en las seis condiciones de estrés evaluadas.
- Generación de momento angular mediante patada inicial amplia y transición a pose vertical compacta sobre la coronilla.
- Giro sostenido sin bombear piernas: extensión de pierna de 0,87 en condición nominal y 0,91 en el rollout de previsualización.
- Control de simetría de piernas y de recogida en el eje vertical (`dz_sym = 0,76 cm` en el rollout mostrado; radio de pie de 4,15 cm en nominal).
- Soporte de variaciones de fricción: condiciones con superficies de cabeza y pies resbaladizas o adherentes, con medias de giro entre 753 y 903 grados y picos entre 21,1 y 24,5 rad/s.
- Tolerancia a perturbaciones intermedias: condición de empuje a mitad del giro de 0,18 m/s con 95,3% de giros de al menos 360 grados.
- Interfaz determinista y repetible basada en vector de observación de 61 dimensiones y contrato `model_api: 1` a 50 Hz.
- No disponible: generación de texto, visión, audio o capacidades lingüísticas, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Demostración de acrobacia robótica: la política ejecuta una secuencia completa de pirueta desde posición de pie con retorno a posición de pie en unos 5,3 s (1,8 s de giro más 3,5 s de recuperación), lo que permite grabar vídeos de referencia en simulación antes de modelos de presentación en pista.
- Evaluación de resistencia estructural del cuello: al medirse un RMS de cuello de 0,219–0,253 Nm en las seis condiciones, la política sirve para dimensionar tornillos, soportes y tolerancia de flexión de la carcasa del actuador HLS1910.
- Prueba de robustez a fricción y latencia: la auditoría con superficies de μ=0,20 y μ=0,65 y latencias de 5–30 ms permite validar controladores antes de trasladar el modelo a una superficie real de espuma.
- Entrenamiento de bucle de control a 50 Hz: el vector de observación y la salida de 14 acciones encajan en el esquema estándar de MicroDuck, de modo que se puede integrar como política de reemplazo en un controlador existente sin rediseñar la interfaz.
- Investigación en aprendizaje por refuerzo para robots bípedos: la política y sus métricas de recuperación al 100% sirven de línea base para comparar variantes de estilo (neck-saver, leg-pumped) y para estudiar generación de momento angular en el despegue frente al bombeo en el aire.
- Validación de exportación ONNX y paridad numérica: el error abs máximo de 1,00e-05 entre ONNX y PyTorch permite usar el modelo como caso de prueba de pipelines de despliegue (exportación, normalización horneada, verificación de hash).
- Proyecto de documentación de seguridad para acrobacias en abdomen: la información del modelo describe velocidades de impacto sobre la coronilla de 1,13–1,55 m/s, útil para definir protocolos de arranque sobre colchoneta gruesa y corte de emergencia.

## Benchmarks y rendimiento

La model card no presenta comparativas con modelos de lenguaje ni con benchmarks estándar (MMLU, HumanEval, GSM8K). En su lugar publica una auditoría de estrés en una simulación física con 6 condiciones × 64 entornos = 384 episodios.

| Condición (64 envs) | Ciclo completo | Giro medio / máximo (debounced) | ≥360° | ≥720° | Pico ωz | Extensión de pierna | Radio de pie | RMS de cuello |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nominal DR | 100,0% | 914° / 1556° | 98,4% | 71,9% | 24,5 rad/s | 0,87 | 4,15 cm | 0,221 Nm |
| Cabeza resbaladiza (μ=0,20) | 100,0% | 845° / 1939° | 81,2% | 62,5% | 22,9 rad/s | 0,72 | 7,04 cm | 0,253 Nm |
| Cabeza adherente (μ=0,65) | 100,0% | 779° / 1313° | 98,4% | 57,8% | 23,3 rad/s | 0,88 | 4,01 cm | 0,219 Nm |
| Pies resbaladizos (μ=0,22) | 100,0% | 753° / 1361° | 82,8% | 57,8% | 21,1 rad/s | 0,77 | 5,93 cm | 0,239 Nm |
| CoM pesado + inclinación ±3° | 100,0% | 903° / 1645° | 96,9% | 64,1% | 23,2 rad/s | 0,85 | 4,62 cm | 0,225 Nm |
| Empuje a mitad de giro (0,18 m/s) | 100,0% | 839° / 1624° | 95,3% | 62,5% | 23,6 rad/s | 0,83 | 5,11 cm | 0,234 Nm |

Rollout grabado en la previsualización: pico ωz de 28,26 rad/s, giro sin interrupciones de 1110,8°, RMS de quietud de piernas de 2,26 rad/s, deriva de `head_yaw` de 1,97 rad/s, extensión de pierna de 0,91, error de simetría de 0,76 cm, 0 recontactos de pie y recuperación calificada como PASS. Paridad ONNX frente a PyTorch: error absoluto máximo de 1,00e-05.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el artefacto principal es un `policy.onnx` con vector de observación de 61 dimensiones y salida de 14 acciones, por lo que el consumo de memoria del grafo debe ser reducido, aunque no se publican cifras concretas.
- GPU recomendadas: no disponible. No se indican aceleradores empleados ni requisitos mínimos.
- Cabe en GPU de consumo: no confirmado; no se publican requisitos de GPU ni de CPU. Por el tamaño declarado del repositorio (0,0 GB) no se espera un modelo de gran huella, pero es una inferencia no verificada.
- Opciones de despliegue: exportación a ONNX con normalización horneada, integrable en runtime de inferencia ONNX con bucle de control a 50 Hz; el entrenamiento se realizó en MuJoCo con `mjlab`. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de robótica.
- Latencia y throughput: no disponible. El contrato fija 50 Hz de frecuencia de control, equivalente a un periodo de 20 ms, pero no se reportan latencias medidas en hardware.

## Comparativa con modelos similares

| Modelo | Estilo | Pico ωz | Giro medio | Recuperación | Uso recomendado |
|---|---|---:|---:|---:|---|
| `BezPaniki/xgoduck-pencil-spin-neck-strainer` (este modelo) | Pirueta de patinador a alta velocidad | 24,5 rad/s | 914° | 100% | Máxima velocidad de giro y momento angular |
| `BezPaniki/xgoduck-pencil-spin-neck-saver` | Pirueta de precisión y bajo par | 23,4 rad/s | 825° | 100% | Carga de cuello más suave (0,213 Nm RMS) y deslizamiento de piernas rectas más limpio |
| `BezPaniki/xgoduck-headspin-leg-pumped` | Headspin continuo con bombeo de piernas | no disponible | ~2540° en 5 s (~7,1 vueltas) | 100% | Giro continuo de varios segundos alimentado por bombeo de piernas |

Las tres variantes comparten licencia Apache 2.0 y están orientadas al mismo robot XgoDuck/MicroDuck. Frente a `pivivi96/microduck-headspin`, citado por el autor como inspiración, no se dispone de cifras comparativas en la información proporcionada.

## Limitaciones y advertencias

- Solo validada en simulación: el autor advierte de que la política no se ha probado en un robot real y que las pruebas en hardware se harán cuando finalice el montaje del XgoDuck físico.
- Fricción, calentamiento de servos y flexión de la carcasa pueden diferir respecto a MuJoCo, con lo que las métricas de giro y la recuperación podrían degradarse.
- Riesgo de daño físico por impacto: la velocidad de impacto sobre la coronilla se sitúa entre 1,13 y 1,55 m/s según la maniobra, por lo que deben inspeccionarse los tornillos de cuello del HLS1910, los soportes y la carcasa.
- Protocolo de seguridad recomendado: colchoneta gruesa, zona despejada de bordes de mesa y personas, y corte de corriente o parada de emergencia inmediata.
- Contrato de comandos estricto: `obs[49:61]` debe enviarse a ceros; no se documenta comportamiento si se rellenan esos huecos con valores distintos.
- Sensibilidad a la superficie: en cabeza resbaladiza (μ=0,20) el porcentaje de giros de al menos 360 grados cae al 81,2%; en pies resbaladizos (μ=0,22) baja al 82,8%, y en ambos casos el radio de pie aumenta hasta 7,04 cm y 5,93 cm respectivamente.
- Sesgos y alucinación: no aplica un juicio de sesgo lingüístico, pero no se han publicado métricas de dominio real (sim-to-real) ni de generalización a masas o geometrías fuera de las seis condiciones auditadas.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; no se especifican restricciones adicionales de seguridad para uso en robots cerca de personas.
- No hay información disponible sobre cuantización, parámetros del modelo ni compatibilidad con otros robots fuera de la familia MicroDuck/HLS1910.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BezPaniki/xgoduck-pencil-spin-neck-strainer
- Vídeo de previsualización (tiempo real, 1×, 50 fps): https://huggingface.co/BezPaniki/xgoduck-pencil-spin-neck-strainer/resolve/main/replay.mp4
- Vídeo en cámara lenta (0,5×, 25 fps): https://huggingface.co/BezPaniki/xgoduck-pencil-spin-neck-strainer/resolve/main/media/preview_slowmo.mp4
- Imagen de portada: https://huggingface.co/BezPaniki/xgoduck-pencil-spin-neck-strainer/resolve/main/media/preview.png
- Variante de bajo par: https://huggingface.co/BezPaniki/xgoduck-pencil-spin-neck-saver
- Variante de headspin con bombeo de piernas: https://huggingface.co/BezPaniki/xgoduck-headspin-leg-pumped
- Modelo de referencia citado por el autor: https://huggingface.co/pivivi96/microduck-headspin
