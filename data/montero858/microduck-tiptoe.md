# montero858/microduck-tiptoe

## Resumen

Microduck TipToe es una política de control entrenada con aprendizaje por refuerzo para el robot bípedo de código abierto microduck de Pollen Robotics. Su tarea es concreta: llevar al robot a una postura de puntillas con los talones elevados unos 30° respecto al suelo, mantenerla el tiempo que se le indique y volver después a la postura normal. El equilibrio se consigue sobre todo desde las caderas y, cuando no basta, mediante pequeños pasos sobre las puntas.

La política es perpetua y opera a 50 Hz con una observación de 65 dimensiones y 15 acciones, en el formato `mouth-v1`, donde la boca queda bajo control del robot y no de la red. Se distribuye como un único `policy.onnx` con el normalizador de observaciones ya integrado, acompañado de un `manifest.json` conforme al esquema 2 del manifiesto de políticas del daemon.

Su relevancia radica en que demuestra el entrenamiento de habilidades de equilibrio especializadas sobre un robot de bajo coste con actuadores de tipo servo, incorporando en el entrenamiento modelos de batería, holguras de engranajes y retardos de comando. Por el momento todas las evaluaciones son en simulación y no se ha probado sobre un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de política (65 observaciones → 15 acciones), sin detalle de capas en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (inferencia por paso a 50 Hz, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (se publica únicamente en ONNX) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`, con normalizador integrado) más `manifest.json` |

## Arquitectura y entrenamiento

Se trata de una política de control entrenada con PPO mediante la librería rsl_rl sobre el simulador mjlab (MuJoCo Warp), con 4096 entornos paralelos en suelo plano. El punto de partida es un warm start desde la política de marcha ya desplegada (`velocity2/441tzs6d_3750`), de modo que el robot ya sabe dar pasos antes de especializarse en la postura de puntillas. La tarea consiste en redibujar el comando de postura tras un tiempo de permanencia aleatorio, con probabilidad 0,6 de puntillas (flag 0,1) y 0,4 de postura normal (flag 0), con transiciones mezcladas a lo largo de 1 s para aprender tanto la subida como la bajada.

Las recompensas principales sobre las puntas premian el progreso hacia los talones elevados a 30° (de forma lineal y solo mientras el robot permanece quieto), el tronco erguido con inclinación hacia delante permitida pero sin balanceo lateral, la mirada nivelada (gravedad constante en el marco de la cabeza), una penalización por cuello doblado (L1 sobre una media móvil de 1 s), y la reducción del número y tamaño de pasos y del desplazamiento. En cuanto a robustez, el entrenamiento incluye empujones aleatorios de hasta 0,1 m/s por eje, el modelo de actuador BAM XL330 con voltaje de batería de 6,5 a 8,2 V y caída dependiente de la carga, engranajes metálicos en caderas, rodillas y pitch del cuello, plásticos en el resto, y retardos de comando de 15 a 30 ms.

La fase final añade 500 iteraciones con 1° de holgura de engranajes en cada servo (vista de encoder), desde el checkpoint 4499 hasta el 4999, que es el publicado.

## Capacidades

- Control de equilibrio bípedo a 50 Hz con observación de 65 dimensiones y 15 acciones (layout `mouth-v1`).
- Transición desde la postura normal a puntillas con talones a unos 30° del suelo, y vuelta a la postura normal al retirar el comando.
- Mantenimiento indefinido de la postura mediante pasos pequeños sobre las puntas, a un ritmo de 4,0 a 4,7 pasos por segundo.
- Equilibrio mayoritario desde caderas, con inclinación del tronco hacia delante de unos 15° manteniendo la cabeza nivelada y la mirada al frente.
- Lectura del comando de postura desde el slot `vx` del twist: 0,1 significa puntillas, 0 postura normal; `vy`, `wz`, cabeza y cuerpo quedan sin uso.
- Respuesta a empujones laterales de hasta 0,15 m/s en la prueba de ensayo en CPU sin caída.
- Compatibilidad con el daemon `robotctl` y con el simulador del repositorio de entrenamiento.
- No integra capacidad de lenguaje, visión, audio ni tool calling; es exclusivamente un controlador motor.

## Casos de uso

- Investigación en locomoción y equilibrio: usar la política como referencia de equilibrio dinámico en puntillas para comparar estrategias de control (basadas en cadera frente a basadas en pasos) en el simulador mjlab antes de trasladarlas a hardware.
- Pruebas de robustez de actuadores: evaluar cómo degradan el rendimiento las holguras de engranajes, la caída de batería y los retardos de comando, ya que la política se ha entrenado y medido bajo esos modelos (por ejemplo, 1 caída en 32 episodios con engranajes de plástico a 6,5 V).
- Demostraciones y contenido audiovisual del robot: la postura de puntillas es un gesto visible y expresivo útil para vídeos y demostraciones, con la precaución de mantener espacio libre alrededor del robot por su deriva.
- Integración con gamepad en el robot físico: vincular la habilidad a un botón mediante `robotctl pad bind x tiptoe`, con `--hold 10` y `--command 0.1,0,0`, para activar y desactivar la postura de forma interactiva.
- Banco de pruebas para el daemon de políticas: sirve para validar el formato de manifiesto esquema 2, la gestión de `unwind_s` (1,5 s) y el mecanismo de comandos de postura frente a otros comandos de marcha.
- Generación de datos de simulación para entrenamiento posterior: al ser una política perpetua con cambios de postura, puede actuar como fuente de trayectorias etiquetadas para entrenar controladores de transición o destilación.
- Estudio de comportamiento emergente en robots bípedos de bajo coste: analizar el compromiso entre paso pequeño y frecuencia alta introducido por una línea de soporte estrecha (a partir de unos 2° de elevación del talón).

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| Entorno de entrenamiento, 32 episodios por modelo de servo (8,2 / 7,2 / 6,5 V, caída 0-0,2, empujones 0 o 0,1 m/s) | Caídas: engranaje metálico 0/32 · engranaje metálico + 1° de holgura 0/32 · todo plástico 1/32 (6,5 V, caída máxima) |
| Pasos sobre las puntas (modelo con holgura) | 4,0-4,7 pasos pequeños por segundo |
| Ensayo en CPU (13,5 s sobre las puntas, un empujón lateral de 0,15 m/s) | Sin caída · deriva de unos 4,5 cm/s · giro de unos 12°/s sobre el eje vertical |

Todos los resultados proceden de simulación; la política no ha sido probada aún en un robot real.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. En el ensayo de CPU con MuJoCo (modelo de servo BAM, 7,4 V) se sostienen 13,5 s sobre las puntas sin caída.
- GPU recomendadas: no son necesarias para inferencia; el entrenamiento se realizó en entorno mjlab (MuJoCo Warp) con 4096 entornos, lo que requiere aceleración gráfica, pero no se especifica el hardware empleado.
- GPU de consumo: el modelo cabe en cualquier CPU con Python y el entorno de ejecución ONNX; no se han publicado requisitos en GPU de consumo.
- Opciones de despliegue: en robot mediante el daemon `robotctl policy add`/`robotctl robot do`, y en simulación con el repositorio `pollen-robotics/microduck_rl` mediante `scripts/infer_policy.py --tiptoe` (opción disponible solo en el fork usado para el entrenamiento).
- Latencia y throughput: inferencia a 50 Hz (20 ms por paso) como requisito de control; no se han publicado cifras más detalladas de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-tiptoe | política de RL para bípedo, 65→15, 50 Hz | no disponible | no aplica | 0/32 a 1/32 caídas en simulación según servo | no disponible | ONNX + manifiesto en Hugging Face |
| Política de marcha microduck (`velocity2/441tzs6d_3750`) | política de RL para marcha | no disponible | no aplica | base del warm start; no se publican cifras aquí | no disponible | referenciada en el repositorio de entrenamiento |
| Otras políticas microduck (ecosistema Pollen) | políticas de RL para robot microduck | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Nunca permanece completamente quieto: sobre las puntas el apoyo se reduce a una línea en el borde delantero de cada planta (desde unos 2° de elevación del talón), sin margen de equilibrio hacia delante, y se mantiene con pasos rápidos de unos 4 por segundo.
- Deriva y giro: alrededor de 4,5 cm/s de desplazamiento y 12°/s de giro en el ensayo en CPU; conviene dejar suelo libre y usar valores de `--hold` cortos.
- El tronco se inclina hacia delante unos 15° debido a que la cabeza se mantiene nivelada y el cuello recto.
- Entrenada únicamente en suelo plano; no se ha entrenado en pendientes ni en terreno irregular.
- Caso más débil: engranajes de plástico con batería baja, con 1 caída en 32 episodios a 6,5 V y caída máxima de voltaje.
- El reflejo anticaldas del daemon no está activo mientras se ejecuta una habilidad, por lo que se recomienda mantener la mano cerca del robot en las primeras pruebas.
- Es obligatorio el parámetro `--command 0.1,0,0`; sin él, el daemon envía ceros y el robot permanece en la postura normal. `vy` y `wz` deben quedarse a 0 y no hay marcha en puntillas por comando.
- La opción `--tiptoe` del simulador no está en el repositorio upstream, solo en el fork de entrenamiento.
- No hay información sobre licencia ni sobre el uso comercial.
- No se han publicado idiomas, cuantizaciones ni número de parámetros.
- Alimentar el modelo con observaciones normalizadas daría resultados incorrectos: el normalizador está integrado y deben pasarse observaciones en bruto.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/montero858/microduck-tiptoe
- Archivo de pesos: https://huggingface.co/montero858/microduck-tiptoe/resolve/main/policy.onnx
- Manifiesto de la política: https://huggingface.co/montero858/microduck-tiptoe/resolve/main/manifest.json
- Vídeo de previsualización: https://huggingface.co/montero858/microduck-tiptoe/resolve/main/media/preview.mp4
- Robot microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento microduck_rl: pollen-robotics/microduck_rl
- Simulador mjlab (MuJoCo Warp): https://github.com/mujocolab/mjlab
