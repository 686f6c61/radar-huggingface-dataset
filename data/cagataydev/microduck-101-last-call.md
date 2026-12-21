# cagataydev/microduck-101-last-call

## Resumen

`cagataydev/microduck-101-last-call` es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) para un robot bípedo de pequeño tamaño denominado Microduck. El modelo no genera texto ni imágenes: es un controlador de movimiento que produce comandos articulares a 50 Hz a partir de 65 observaciones (estado del robot y consignas de mando), con 15 salidas a escala 1.0. Su tarea concreta es ejecutar una secuencia de locomoción con dos balanceos irregulares, una parada abrupta y un pequeño giro lateral de cabeza, manteniendo la estabilidad tras el frenado.

Lo desarrolla el usuario `cagataydev` dentro de una serie experimental de políticas "microduck" (la número 101, "Last Call"), construida sobre la política congelada `microduck-002-drunk-duck` del update 999. El entrenamiento se realizó en mjlab con 1.024 mundos paralelos y 128 actualizaciones de PPO, tras un smoke test de 64 mundos; el checkpoint desplegado (`p96`) se seleccionó con 16 semillas de desarrollo antes de abrir el conjunto de test.

Su relevancia es acotada pero clara: documenta de forma reproducible un flujo completo de RL para robótica simulación-primero (MuJoCo/mjlab, exportación a ONNX, evaluación con criterios medibles y datos crudos publicados), con resultados verificables (100/100 en el criterio principal, 92/100 incluyendo estilo) y con la advertencia explícita de que no se ha validado en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (actor PPO con estado recurrente: entradas `h_in` y `c_in` de 1×1×1 float32; arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 65 entradas a 50 Hz con realimentación de estado paso a paso |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de control robótico); la documentación está en inglés (`en`) |
| Licencia | Apache 2.0 para código y política; medios renderizados bajo CC BY-NC-SA 4.0; componentes upstream conservan sus términos |
| Formato de pesos | ONNX (`policy.onnx`); el cargador público lee tensores del actor desde un archivo NumPy local del modelo padre |

## Arquitectura y entrenamiento

El controlador es una política PPO que ajusta velocidad de aproximación, dirección lateral, movimiento del tronco y acentos de cabeza sobre una marcha base congelada (Drunk Duck 999). La interfaz de inferencia está completamente especificada: 65 observaciones a 50 Hz, 15 salidas con escala de acción 1.0, estados recurrentes `h_in` y `c_in` inicializados a ceros float32 de forma 1×1×1 y realimentados en cada paso. Un reloj independiente a 50 Hz inicia el gesto de cierre tras la ventana de frenado, y el runtime controla la boca.

El entrenamiento se ejecutó en un job de Hugging Face: smoke test de 64 mundos seguido de 128 actualizaciones PPO en mjlab sobre 1.024 mundos, con 32 decisiones por rollout. El checkpoint `p96` se bloqueó usando 16 semillas de desarrollo y un ensayo en el dashboard antes de evaluar sobre el conjunto de test fresco. La evaluación se hizo sobre el modelo CAD completo en MuJoCo con retardos de motor simulados, alimentación de 6,8–8,1 V y fricción de suelo variada hasta un 12 %. El control compara la misma rutina con la corrección aprendida desactivada y pesos congelados idénticos.

## Capacidades

- Control de locomoción bípeda en simulación: marcha hacia delante con consigna por defecto `[0.10, 0, 0]` y reset a `[0, 0, 0]`.
- Parada controlada: frenado abrupto con criterio de menos de 5° de inclinación y 0,04 m/s de velocidad planar en 600 ms, sostenido durante 0,5 s.
- Gesto de cabeza: barrido de guiñada de al menos 35° antes del frenado y acento de rollo de cabeza de 3° o más.
- Estilo corporal: rango de rollo de tronco de 8° y apoyo de ambos pies durante al menos el 96 % de la ventana del acento.
- Control lateral: comando lateral a 0,10 para parada temprana con latch hasta liberar la orden.
- Interfaz recurrente con estado explícito (`h_in`, `c_in`) para inferencia paso a paso.
- Exportación a ONNX para despliegue fuera del entorno de entrenamiento.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un controlador de movimiento.

## Casos de uso

- Replicación de experimentos de RL en robótica: el repositorio incluye código de actor, recompensas y evaluación, además de los comandos exactos (`duck.py setup`, `nextgen_task.py 101 1024 128`) para relanzar el entrenamiento PPO en mjlab con GPU CUDA.
- Evaluación de políticas con criterios medibles: sirve como plantilla de test held-out con fases de parada cada 20 ms durante un segundo, dos repeticiones y muestreo físico cada 5 ms, exigiendo al menos 95 paradas completas de 100.
- Control de un robot bípedo pequeño en simulador MuJoCo: carga del `policy.onnx` con 65 observaciones a 50 Hz y 15 acciones para conducir la marcha, el frenado y el gesto de cabeza del modelo CAD.
- Integración en un dashboard de ensayos: el manifiesto (`manifest.json`) y los datos de ensayo permiten reproducir la reproducción visual y comparar política frente a control en la misma interfaz.
- Estudio de ablación de correcciones aprendidas: comparar PPO (100/100 principal, 92/100 con estilo) frente a la misma rutina sin corrección aprendida (98/100 y 97/100) para cuantificar el efecto real de la política sobre una base congelada.
- Base para transferencia a hardware: aunque no validada en robot físico, la especificación de observaciones, acciones, reloj de 50 Hz y estados recurrentes permite portar la política a un runtime embebido con entrada Bluetooth o equivalente.
- Docencia y divulgación de RL aplicado: el material incluye vídeo de la simulación, gráfica de movimiento medido frente a control y registro de selección de checkpoint, útil para explicar el ciclo completo de entrenamiento y validación.

## Benchmarks y rendimiento

| Test held-out | Pases primarios | Incluyendo estilo | Inclinación máxima | Margen articular mínimo |
|---|---:|---:|---:|---:|
| PPO | 100/100 | 92/100 | 9,0° | 8,44° |
| Misma rutina sin corrección aprendida | 98/100 | 97/100 | 9,4° | 8,22° |

La corrección aprendida cambió la tasa de pase en +2,0 puntos porcentuales. Solo la versión PPO superó 2 ensayos emparejados; solo el control superó 0. En el ensayo de física del dashboard, la inclinación máxima fue de 7,9° con el comando por defecto, y la prueba con comando cero se mantuvo a menos de 1,3 mm de su posición inicial. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se publica el número de parámetros, aunque por la interfaz (65 entradas, 15 salidas, estado 1×1×1) el modelo es de tamaño muy reducido y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento requiere un dispositivo CUDA para mjlab con 1.024 mundos paralelos, lo que en la práctica exige una GPU de gama alta (A100/H100 o similar), aunque no se indica el modelo exacto.
- Cabe en GPU consumer: sí, para inferencia; el entrenamiento completo no está cuantificado.
- Opciones de despliegue: runtime ONNX (el artefacto distribuido es `policy.onnx`), cargador público que lee los tensores del actor desde un archivo NumPy local, y el entorno de simulación MuJoCo/mjlab para reproducción.
- Latencia y throughput estimados: no disponibles; la política opera a 50 Hz (paso de 20 ms) con 32 decisiones por rollout durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / interfaz | Rendimiento | Licencia |
|---|---|---|---|---|---|
| microduck-101-last-call | Política PPO para bípedo en simulación | no disponible | 65 obs. a 50 Hz, 15 acciones, estado recurrente | 100/100 principal, 92/100 con estilo | Apache 2.0 (medios CC BY-NC-SA 4.0) |
| microduck-002-drunk-duck | Política padre congelada (update 999) | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Misma rutina sin corrección aprendida (control) | Control de referencia | no disponible | idéntica a la política | 98/100 principal, 97/100 con estilo | no aplica |

No se dispone de comparación con políticas de terceros (por ejemplo, controladores de locomoción de otros proyectos) en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: no se ha realizado ninguna prueba en hardware ni se ha usado entrada Bluetooth; los resultados caracterizan un entorno de simulación estrecho y no establecen beneficio en un robot físico.
- El conjunto de test es reducido (100 ensayos) y el resultado con estilo (92/100) es inferior al del control sin corrección aprendida (97/100), por lo que la mejora de la política no es uniforme en todas las métricas.
- La política depende de la marcha congelada Drunk Duck 999; no es un controlador de propósito general y solo cubre la secuencia de movimiento descrita.
- Riesgo de sobreajuste al setup de simulación: fricción variada hasta un 12 %, alimentación de 6,8–8,1 V y retardos de motor simulados; condiciones fuera de ese rango no están caracterizadas.
- Restricciones de licencia: el código y la política son Apache 2.0, pero los medios renderizados están bajo CC BY-NC-SA 4.0 (no comercial) y los componentes upstream conservan sus propios términos; hay que revisar `NOTICE.md` antes de uso comercial de los vídeos o renders.
- Los resultados pueden variar entre ejecuciones de entrenamiento, según advierte el propio autor.
- Documentación y etiquetas únicamente en inglés; no hay versión en castellano.
- Sin datos publicados de número de parámetros, latencia ni requisitos de VRAM, lo que dificulta estimar costes de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-101-last-call
- Política padre: https://huggingface.co/cagataydev/microduck-002-drunk-duck
- Vídeo de previsualización: https://huggingface.co/cagataydev/microduck-101-last-call/resolve/main/media/preview.mp4
- Política ONNX: https://huggingface.co/cagataydev/microduck-101-last-call/blob/main/policy.onnx
- Ensayo seleccionado: https://huggingface.co/cagataydev/microduck-101-last-call/blob/main/clip.json
- Manifiesto del dashboard: https://huggingface.co/cagataydev/microduck-101-last-call/blob/main/manifest.json
- Datos de test PPO: https://huggingface.co/cagataydev/microduck-101-last-call/blob/main/evidence/fresh-p96.json
- Datos de control: https://huggingface.co/cagataydev/microduck-101-last-call/blob/main/evidence/fresh-base.json
- Selección de checkpoint: https://huggingface.co/cagataydev/microduck-101-last-call/blob/main/evidence/selection.json
- Código fuente del entrenamiento: https://huggingface.co/cagataydev/microduck-101-last-call/tree/main/evidence/source
- Créditos: https://huggingface.co/cagataydev/microduck-101-last-call/blob/main/NOTICE.md
- Checksums: https://huggingface.co/cagataydev/microduck-101-last-call/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/cagataydev/microduck-101-last-call/blob/main/LICENSE-APACHE-2.0.txt
- Licencia de medios CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
