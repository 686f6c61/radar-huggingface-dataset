# cagataydev/microduck-102-roll-credits

## Resumen

`microduck-102-roll-credits` es una política de control entrenada con aprendizaje por refuerzo (PPO) para un robot bípedo tipo pato (geometría 3D de Pollen Robotics), distribuida en formato ONNX y pensada exclusivamente para simulación en MuJoCo/mjlab. El autor, `cagataydev`, la publica como artefacto experimental dentro de la familia "microduck" y con la etiqueta `robotics`. No es un modelo de lenguaje: es un controlador de 15 salidas que, a partir de 65 observaciones a 50 Hz, ejecuta una rutina concreta de "roll credits": mantenerse erguido, girar la cabeza y hacer una reverencia.

La relevancia es acotada pero clara para quien trabaja en locomoción y control con RL: el repositorio incluye el código de entrenamiento, los datos de evaluación, el checkpoint seleccionado y una comparación contra un control con la corrección aprendida desactivada. La política reporta 100/100 aprobados en el conjunto de test retenido, aunque el propio autor advierte que esos resultados caracterizan un entorno de simulación estrecho y no demuestran beneficio en hardware real.

El repositorio pesa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal para control (actor PPO); el repositorio no detalla capas ni dimensiones internas |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 65 valores a 50 Hz con estado recurrente (`h_in`, `c_in`) |
| Tipos de cuantización | no disponible (exportación ONNX) |
| Idiomas soportados | no aplica (modelo de robótica); la model card está en inglés |
| Licencia | Apache 2.0 para código y política; medios renderizados bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política es un actor entrenado con PPO en mjlab. El bucle de entrenamiento consistió en una prueba de humo de 64 mundos seguida de 128 actualizaciones PPO sobre 1.024 mundos, con 32 decisiones por rollout. El checkpoint desplegado, denominado `p96`, se seleccionó con 16 semillas de desarrollo y una prueba de ensayo en el panel antes de abrir el conjunto de test fresco. El control comparativo utiliza las mismas señales, temporización y pesos congelados, pero con la corrección aprendida desactivada.

La inferencia requiere 65 observaciones a 50 Hz y produce 15 salidas con escala de acción 1,0. Los estados recurrentes `h_in` y `c_in` se inicializan como tensores float32 de ceros de forma 1 × 1 × 1 y se realimentan en cada paso. El control de la boca lo gestiona el runtime, no la política. La puerta determinista de activación exige 30 observaciones consecutivas a 50 Hz con inclinación de gravedad inferior a 4,5° y velocidad angular inferior a 0,22 rad/s; una caída, un aborto lateral negativo o 92 ticks sin estabilización bloquean la reverencia. La evaluación se realizó sobre el modelo CAD completo en MuJoCo con retardos de motor simulados, alimentación de 6,8–8,1 V y fricción del suelo variada hasta un 12 %.

## Capacidades

- Control de postura erguida y activación condicionada por una puerta de estabilidad determinista.
- Ejecución de una rutina fija de reverencia: giro de cabeza de 17° o más y descenso del pico de al menos 21 mm con menos de 22 mm de desplazamiento del cuerpo.
- Gestión de estado recurrente mediante celdas `h_in`/`c_in` realimentadas paso a paso.
- Detección de condiciones de aborto: caída, estado límbico, robot transportado u observaciones con más de 75 ms de antigüedad.
- Salida en ONNX lista para integrarse en un runtime de simulación.
- No soporta tool calling, agentes, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Validación de pipelines de control RL en simulación: la política sirve como referencia reproducible para comprobar que un entorno mjlab/MuJoCo produce políticas que superan una puerta de estabilidad antes de ejecutar una maniobra.
- Desarrollo de guardas de seguridad en tiempo de ejecución: el código incluido implementa comprobaciones de antigüedad de observación (75 ms), caída y estado límbico que pueden reutilizarse como plantilla en otros controladores.
- Investigación en detección de activaciones prematuras: el conjunto de 100 secuencias sintéticas perturbadas con 0 arranques tempranos y 60 cancelaciones enganchadas es un banco de pruebas para estudiar disparos falsos.
- Comparación de políticas con y sin corrección aprendida: el control con pesos congelados y corrección desactivada permite aislar el efecto de la componente aprendida en una tarea concreta.
- Integración en el entorno "Duck the Mini": la model card describe el uso en la ranura de marcha, velocidad normal y dirección hacia delante durante cuatro segundos con el disparador `[0.10, 0, 0]`.
- Reproducción de experimentos de entrenamiento: el directorio `evidence/source` incluye actor, recompensas de tarea y código de evaluación para relanzar el entrenamiento PPO con 1.024 mundos y 128 actualizaciones.
- Docencia y divulgación de RL aplicado a robótica: el repositorio incluye vídeo, manifiesto de panel, datos de ensayos y sumas de verificación, lo que facilita auditar el flujo completo.

## Benchmarks y rendimiento

| Test retenido | Aprobados primarios | Incluyendo estilo | Inclinación máxima | Margen articular mínimo |
|---|---:|---:|---:|---:|
| PPO | 100/100 | 100/100 | 2,2° | 16,80° |
| Misma rutina sin corrección aprendida | 100/100 | 100/100 | 2,2° | 16,80° |

Datos adicionales de la evaluación:

| Métrica | Valor |
|---|---:|
| Arranques tempranos en 100 secuencias sintéticas | 0 |
| Cancelaciones enganchadas en la prueba de puerta | 60 |
| Inclinación máxima con el comando por defecto | 1,5° |
| Desviación del test con comando cero | 1,3 mm |
| Movimiento máximo en el último medio segundo | 6 mm |
| Retardo de observación considerado inválido | > 75 ms |

Los totales de aprobados empatan entre PPO y el control; según la model card, la diferencia se observa en pruebas emparejadas concretas (solo PPO superó 0 ensayos emparejados y solo el control superó 0). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no publica el tamaño del grafo ONNX ni el número de parámetros. Por la naturaleza de la tarea (65 entradas, 15 salidas, estado recurrente 1 × 1 × 1) es esperable que quepa en cualquier GPU consumer, pero no hay cifra confirmada.
- GPU recomendadas: no disponible. El entrenamiento se ejecutó en un job de Hugging Face con dispositivo CUDA y 1.024 mundos en paralelo; no se especifica el modelo de GPU.
- GPU consumer: no confirmado explícitamente; el tamaño del repositorio (0,0 GB) y la dimensión de las entradas sugieren que sí cabe en tarjetas consumer, pero es una inferencia, no un dato publicado.
- Opciones de despliegue: runtime ONNX (por ejemplo, ONNX Runtime) dentro del simulador; el código de entrenamiento y evaluación usa mjlab y MuJoCo con Python 3.12 y `uv`.
- Latencia y throughput: no disponibles. La política opera a 50 Hz (20 ms por paso) y el guard de simulación invalida observaciones con más de 75 ms de antigüedad.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables de la misma familia ni referencias a otros controladores con los que contrastar parámetros, contexto, rendimiento o licencia. El único punto de comparación interno es el control con la corrección aprendida desactivada, cuyos resultados se recogen en la sección de benchmarks.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only" y que no se usó entrada Bluetooth ni ensayo en hardware.
- La política no realiza un giro real, no endereza el robot ni certifica una transición desde un giro físico; el nombre "roll credits" describe la rutina de reverencia, no una maniobra de rodadura.
- Los resultados 100/100 caracterizan un entorno de simulación estrecho y no establecen beneficio en hardware real.
- El host debe señalar estado obsoleto: el guard incluido trata como inválidas las observaciones de más de 75 ms, una caída, un estado límbico o un robot transportado.
- El control de la boca queda fuera de la política y lo gestiona el runtime.
- Los resultados pueden variar entre ejecuciones de entrenamiento; el repositorio documenta cómo se eligió el checkpoint liberado.
- Licencia: el código y la política son Apache 2.0, pero los medios renderizados están bajo CC BY-NC-SA 4.0, lo que restringe su uso comercial. Los componentes upstream conservan sus propios términos.
- Los datos de entrenamiento y evaluación están limitados a inglés en la documentación; no hay información sobre sesgos porque no es un modelo de lenguaje.
- No se publican métricas de latencia, throughput ni tamaño del grafo ONNX, lo que dificulta presupuestar recursos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-102-roll-credits
- Política ONNX: https://huggingface.co/cagataydev/microduck-102-roll-credits/blob/main/policy.onnx
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-102-roll-credits/blob/main/media/preview.mp4
- Ensayo 1302022: https://huggingface.co/cagataydev/microduck-102-roll-credits/blob/main/clip.json
- Manifiesto del panel: https://huggingface.co/cagataydev/microduck-102-roll-credits/blob/main/manifest.json
- Evidencia de ensayo en panel: https://huggingface.co/cagataydev/microduck-102-roll-credits/blob/main/evidence/dashboard.json
- Evidencia de la prueba de puerta: https://huggingface.co/cagataydev/microduck-102-roll-credits/blob/main/evidence/gate.json
- Datos del test fresco PPO: https://huggingface.co/cagataydev/microduck-102-roll-credits/blob/main/evidence/fresh-p96.json
- Datos del control: https://huggingface.co/cagataydev/microduck-102-roll-credits/blob/main/evidence/fresh-base.json
- Registro de selección de checkpoint: https://huggingface.co/cagataydev/microduck-102-roll-credits/blob/main/evidence/selection.json
- Código fuente de entrenamiento: https://huggingface.co/cagataydev/microduck-102-roll-credits/tree/main/evidence/source
- Créditos: https://huggingface.co/cagataydev/microduck-102-roll-credits/blob/main/NOTICE.md
- Sumas de verificación: https://huggingface.co/cagataydev/microduck-102-roll-credits/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/cagataydev/microduck-102-roll-credits/blob/main/LICENSE-APACHE-2.0.txt
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
