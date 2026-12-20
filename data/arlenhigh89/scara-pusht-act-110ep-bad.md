# arlenhigh89/scara-pusht-act-110ep-BAD

## Resumen

scara-pusht-act-110ep-BAD es un modelo de política robótica basado en ACT (Action Chunking with Transformers) entrenado con la librería LeRobot para la tarea Push-T sobre un brazo SCARA de 2 ejes. Lo publica el usuario arlenhigh89 en Hugging Face y pesa aproximadamente 51,66 millones de parámetros en formato safetensors, con un repositorio de 0,2 GB. Su pipeline es `robotics` y la licencia es MIT.

El modelo está marcado explícitamente por su autor como **no recomendado**: fue entrenado durante 80.000 pasos (110 episodios) antes de descubrirse que los episodios 60-109 tenían un motor del hombro desfasado una revolución (36 grados), de modo que la mitad de los datos de entrenamiento son incorrectos. Se conserva únicamente como registro histórico, y el autor remite al modelo `act_pusht150_110ep_aug_2026-12-05` (checkpoint 080000) como sustituto.

La relevancia de esta ficha es fundamentalmente documental y de trazabilidad: muestra cómo se estructura un checkpoint ACT de LeRobot para una tarea de manipulación concreta, qué metadatos acompañan a un modelo de robótica y por qué conviene auditar la calidad de los datos de demostración antes de dar por bueno un entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación para robótica |
| Parametros totales | 51.660.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación por chunks de acción, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación basada en transformer que predice chunks de acciones futuras a partir de observaciones (imagen de cámara y estado del robot). En este caso, el estado y la acción corresponden a la posición x, y del empujador en milímetros en el marco del brazo, y la observación visual proviene de una cámara cenital (iPhone con Camo) a 640x360 y 15 fps. El robot es un SCARA de 2 ejes con motores paso a paso NEMA17 (direct-drive/geared) controlados por placas step_servo (RP2040 + TMC2209 + MT6701) que emulan un servo serie Feetech STS3215, de forma que LeRobot lo controla con su código estándar de bus Feetech.

El entrenamiento se realizó con LeRobot durante 80.000 pasos sobre 110 episodios de la tarea Push-T. El dato crítico es que los episodios 60-109 se grabaron con un motor del hombro desfasado una revolución (36 grados), por lo que aproximadamente la mitad del dataset contiene acciones y estados inconsistentes con la cinemática real del brazo. No se documenta el uso de RLHF, DPO ni técnicas de refuerzo; es imitación supervisada pura sobre demostraciones. Tampoco se detallan el número de tokens de entrenamiento (no aplica) ni innovaciones técnicas adicionales más allá de las propias de ACT (predicción de chunks de acción y agregación temporal).

## Capacidades

- Generación de acciones de control para un brazo SCARA de 2 ejes en la tarea Push-T (empujar un objeto en T hasta una posición objetivo).
- Predicción de chunks de acción (action chunking) a partir de observaciones visuales y del estado proprioceptivo.
- Control en bucle cerrado a partir de imagen cenital de 640x360 a 15 fps.
- Integración nativa con LeRobot y con el bus de servos Feetech emulado por las placas step_servo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio.

## Casos de uso

- **Registro y auditoría de experimentos de imitación**: conservar el checkpoint como evidencia de un entrenamiento defectuoso permite reproducir el fallo (desfase de 36 grados en el hombro durante los episodios 60-109) y documentar cómo afecta a la política resultante.
- **Depuración de pipelines de datos en LeRobot**: usar este modelo como caso de estudio para diseñar comprobaciones automáticas de cinemática y consistencia de estados/acciones antes de lanzar un entrenamiento.
- **Comparación con el modelo corregido**: servir de línea base negativa frente a `act_pusht150_110ep_aug_2026-12-05` para cuantificar la degradación de rendimiento que provoca un dataset parcialmente corrupto.
- **Validación de integración hardware-software**: el montaje SCARA con placas step_servo que emulan servos Feetech es reutilizable como referencia para montar bancos de pruebas de robótica de bajo coste con LeRobot.
- **Docencia e investigación en imitación robótica**: ilustra de forma concreta los riesgos de no validar las demostraciones y la importancia de la trazabilidad de versiones de dataset y checkpoint.
- **Pruebas de carga de checkpoints ACT**: permite verificar que el pipeline de carga de LeRobot, el formato safetensors y los metadatos del Hub funcionan correctamente con un checkpoint de ~51,7 M de parámetros y 0,2 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito en Push-T ni comparaciones cuantitativas; además, el propio autor desaconseja su uso por el defecto en los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,66 M de parámetros en safetensors (repo de 0,2 GB), la inferencia cabe holgadamente en cualquier GPU consumer moderna (estimación orientativa por debajo de 1 GB en fp32, menor aún en fp16).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM es suficiente, incluidas RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer con varios GB de VRAM.
- Opciones de despliegue: LeRobot (librería nativa del modelo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica.
- Latencia y throughput estimados: no disponibles; dependen del hardware de control (RP2040/TMC2209) y de la frecuencia de la cámara (15 fps).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scara-pusht-act-110ep-BAD | 51,66 M | no aplica | no publicado (marcado como no recomendado) | MIT | Hugging Face (arlenhigh89) |
| act_pusht150_110ep_aug_2026-12-05 (checkpoint 080000) | no disponible | no aplica | no disponible | no disponible | referenciado por el autor como sustituto |
| Otros checkpoints ACT de LeRobot para Push-T | no disponible | no aplica | no disponible | variable | Hugging Face (comunidad LeRobot) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Modelo no recomendado por el propio autor**: los episodios 60-109 se grabaron con un motor del hombro desfasado 36 grados, por lo que cerca de la mitad de los datos de entrenamiento son incorrectos y la política resultante no es fiable.
- **Sesgo de datos**: la política aprende de demostraciones parcialmente corruptas, lo que puede inducir comportamientos erráticos o compensaciones incorrectas en la cinemática del brazo.
- **Riesgo de fallo en producción**: no debe desplegarse en un robot real sin una validación exhaustiva; el autor indica explícitamente que se conserva solo como registro.
- **Alcance muy restringido**: entrenado únicamente para Push-T con un SCARA de 2 ejes, cámara cenital a 640x360 y 15 fps; no generaliza a otras tareas, morfologías ni configuraciones de cámara.
- **Sin capacidades lingüísticas ni de razonamiento**: no es un modelo de lenguaje, por lo que no aplican contextos largos, multilingüismo ni tool calling.
- **Licencia MIT**: permite uso comercial y modificación, pero eso no exime de la falta de fiabilidad técnica del checkpoint.
- **Metadatos incompletos**: no se documentan cuantizaciones, latencias ni métricas de éxito, lo que dificulta evaluar su comportamiento sin reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/arlenhigh89/scara-pusht-act-110ep-BAD
- LeRobot (librería): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot
- Modelo sustituto referenciado por el autor: `act_pusht150_110ep_aug_2026-12-05`, checkpoint 080000 (sin URL directa en la información disponible)
