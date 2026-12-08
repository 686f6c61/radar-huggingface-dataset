# HannesVonEssen/microduck-swing

## Resumen

microduck-swing es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) para un robot cuadrúpedo articulado denominado MicroDuck. El modelo resuelve una tarea muy concreta: partiendo en reposo en el fondo del arco de un columpio de dos cuerdas elásticas, el robot debe bombear con la cabeza y las patas para ganar amplitud hasta alcanzar un balanceo de gran recorrido angular. Lo desarrolla HannesVonEssen y se publica bajo licencia Apache 2.0.

No se trata de un modelo de lenguaje ni de un transformer generativo: es una política neuronal de 61 entradas y 14 salidas que se ejecuta a 50 Hz y se distribuye como grafo ONNX listo para despliegue, junto con un checkpoint PyTorch para continuar el entrenamiento. Su relevancia radica en que documenta de forma rigurosa el contrato de observación, el procedimiento de evaluación determinista y los límites de simulación a realidad, algo poco habitual en políticas de refuerzo publicadas.

El resultado principal es una política que alcanza 173,20° de recorrido completo en su mejor rollout estricto de 36 segundos, con 71 de 100 semillas aleatorias superando todas las puertas de validez física. Es, por tanto, un resultado de simulación, no una política validada en hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (PPO), sin arquitectura de transformer especificada |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de observación fija de 61 dimensiones |
| Tipos de cuantización | no disponible (se distribuye ONNX en float32) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) y checkpoint PyTorch (`checkpoint.pt`) |

## Arquitectura y entrenamiento

La política se entrena con PPO en el entorno Mjlab-SwingPump-MicroDuck, sobre el robot MicroDuck revisión 1, equipado con 14 servos Dynamixel XL330. La observación de 61 dimensiones se compone de velocidad angular de la base (3), gravedad proyectada (3), posiciones articulares (14), velocidades articulares (14), acciones previas (14), una señal de plano de balanceo (3) y dos bloques de ceros (4 y 6). La acción es un vector de 14 dimensiones con escala de 0,7 rad sobre posiciones articulares relativas a la pose HOME, recortado a [-1, 1] y con normalizador de observaciones embebido en el ONNX.

El modelo liberado corresponde a una interpolación de capa final alpha-0,50 entre dos endpoints, seleccionada por validez mecánica y no solo por ángulo alcanzado. El checkpoint incluye el actor exacto y un crítico copiado del endpoint de origen, con momentos del optimizador vacíos, tasa de aprendizaje de 1e-7 y desviación estándar de exploración de 0,02. El modelado de simulación incorpora comportamiento eléctrico de los servos (voltaje, fuerza contraelectromotriz y corriente), variación de batería, caída de par dependiente de carga, retardo de control, fricción variable, sesgo de encoder, ruido de IMU y encoder, y dos cuerdas elásticas independientes de 380 mm que solo trabajan a tracción.

Una innovación destacable es la reutilización de las tres ranuras de comando de velocidad como señal de realimentación del plano de balanceo, codificada como `[0, body_y_axis_world.x, body_y_axis_world.z]` a partir de la orientación de la IMU relativa al marco de inicio en reposo. Esto hace incompatible la política con runtimes de marcha estándar sin un pequeño adaptador de observación.

## Capacidades

- Generación de acciones de control articular a 50 Hz para el robot MicroDuck revisión 1.
- Bombeo autónomo de un columpio de dos cuerdas elásticas partiendo desde el reposo.
- Control basado exclusivamente en señales disponibles a bordo: IMU, encoders y historial de acciones.
- Estabilización del plano de balanceo mediante la señal de realimentación derivada de la IMU.
- Evaluación determinista reproducible mediante un evaluador incluido en el repositorio de origen.
- Continuación del entrenamiento desde el checkpoint liberado con configuración PPO documentada.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en aprendizaje por refuerzo para locomoción y control rítmico: sirve como caso de referencia reproducible con semillas, métricas y evaluador determinista para comparar variantes de PPO.
- Estudio de simulación a realidad en robótica de bajo coste: el modelado de servos XL330, batería y cuerdas elásticas permite analizar qué fenómenos físicos deben retenerse antes de transferir una política a hardware.
- Benchmark de políticas de control en cuadrúpedos pequeños: sus 71/100 pases estrictos sobre 100 semillas y 36 segundos ofrecen una línea base cuantitativa para nuevas políticas.
- Desarrollo de adaptadores de observación: el caso de las tres ranuras de comando reutilizadas es un ejemplo práctico para construir capas de compatibilidad entre políticas y runtimes de despliegue.
- Docencia y divulgación en robótica: el repositorio incluye mallas imprimibles, asiento, correas y cascos de colisión, lo que permite montar una réplica física del montaje.
- Validación de infraestructura de simulación: la incorporación de ruido de IMU y encoder, retardo de control y fricción variable permite probar pipelines de evaluación robusta antes de invertir en hardware.
- Pruebas de integración ONNX en sistemas embebidos: el grafo de 61 a 14 entradas con normalizador embebido es un caso ligero para validar runtimes de inferencia en CPU.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---:|
| Evaluación aleatorizada | 100 semillas × 36 s |
| Pases estrictos de horizonte completo | 71/100 |
| Pases sin deuda geométrica | 73/100 |
| Recorrido pico a pico mediano | 163,03° |
| Recorrido mediano del último medio ciclo (seis) | 161,09° |
| Mejor rollout estricto | semilla 27, 173,20° |
| Envolvente de cuerdas en semilla 27 | 370,38–392,02 mm |
| Desplazamiento lateral máximo en semilla 27 | 10,35 mm |
| Penalización máxima de alineación de anclaje en semilla 27 | 0,02037 |

El cribado estricto rechaza un rollout por desplazamiento lateral excesivo, desalineación de anclaje, holgura profunda de cuerda, sobreextensión, valores NaN, reinicio o deuda geométrica acumulada. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia muy ligera: el grafo ONNX procesa una observación de 61 valores float32 y produce 14 acciones; cabe holgadamente en CPU, como demuestra el comando de evaluación con `--device cpu`.
- No requiere GPU para inferencia; una GPU solo aporta ventaja en el entrenamiento o en la reproducción masiva de rollouts.
- VRAM estimada para inferencia: no disponible, pero por el tamaño del grafo es del orden de decenas de megabytes o menos.
- GPU recomendadas para reentrenamiento: no disponible en la documentación; cualquier GPU compatible con PyTorch y Mjlab debería ser suficiente.
- Cabe en cualquier GPU de consumo e incluso en sistemas embebidos con runtime ONNX.
- Opciones de despliegue: ONNX Runtime para el grafo `policy.onnx`; PyTorch para el checkpoint `checkpoint.pt`; el flujo de evaluación y entrenamiento usa `uv` y los scripts del repositorio microduck-playground.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms); no se publican cifras de latencia por inferencia.
- Requisitos mecánicos: asiento de columpio retenido, cuerdas de 380 mm, marco rígido adecuado y robot MicroDuck revisión 1 con 14 servos XL330.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables de la misma categoría (control de columpio en cuadrúpedos pequeños) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Es un resultado de simulación, no una política validada en hardware; la transferencia real no está demostrada.
- El modelo no captura por completo nudos de cuerda, flexión del marco, contacto de la correa textil, acolchado del asiento, geometría real de colisión, temperatura de los servos, tolerancias de montaje ni calibración del marco de IMU.
- Requiere el adaptador de observación descrito: un runtime de marcha estándar que introduzca comandos de velocidad en las tres ranuras es incompatible.
- Depende del asiento retenido, de cuerdas de 380 mm y de un marco rígido adecuado; desviarse de ese montaje invalida el contrato de despliegue.
- Los checkpoints PyTorch usan pickle internamente; deben cargarse solo desde repositorios y revisiones de confianza.
- Riesgo de alucinación no aplica; el riesgo análogo es la extrapolación fuera de la distribución de entrenamiento, que puede producir acciones inválidas o inestabilidad.
- Para cualquier prueba física se recomienda cuerda de seguridad independiente, límites de corriente, parada de emergencia, zona de exclusión despejada y pruebas incrementales conservadoras.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantía sobre el comportamiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HannesVonEssen/microduck-swing
- Repositorio de origen: https://github.com/Vottivott/microduck-playground
- Commit de referencia: https://github.com/Vottivott/microduck-playground/commit/c5fcc50219fef01ac9931d0079c583ccbb29b689
- Asiento imprimible y hardware: https://github.com/Vottivott/microduck-playground/tree/c5fcc50219fef01ac9931d0079c583ccbb29b689/hardware/swing-seat
- Visor del modelo: https://hfviewer.com/HannesVonEssen/microduck-swing
