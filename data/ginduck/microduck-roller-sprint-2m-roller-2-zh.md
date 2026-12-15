# GinDuck/microduck-roller-sprint-2m-roller-2-zh

## Resumen

`GinDuck/microduck-roller-sprint-2m-roller-2-zh` es una política de control entrenada mediante aprendizaje por refuerzo para el robot microduck de Pollen Robotics, un robot pequeño con ruedas (rollers) que se desplaza en carreras de sprint sobre 2 metros. El checkpoint 2000 corresponde a una etapa temprana del entrenamiento `roller-2` y completa el recorrido en aproximadamente 1,6 segundos, lo que lo convierte en una política de velocidad media dentro de la familia de entrenamientos del mismo autor.

El modelo se publica como un fichero `policy.onnx` con el normalizador de observaciones integrado, junto con un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck. La observación tiene 61 dimensiones, la acción 14 dimensiones y el bucle de control corre a 50 Hz. Es una política perpetua: se ejecuta de forma continua hasta que se le indica lo contrario, y se carga en una ranura de política del demonio `robotctl`.

Su relevancia es acotada pero clara: es un ejemplo reproducible de entrenamiento de locomoción con RL para un robot de bajo coste, con instrucciones de reproducción completas (repositorio, rama, commit, semilla y comando exacto) y despliegue directo en hardware mediante ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de RL para control robótico, exportada a ONNX (arquitectura de red no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

Se trata de una política de aprendizaje por refuerzo entrenada con el framework `mjlab` (base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre la tarea `Mjlab-RollerSprint2m-MicroDuck`, definida en el repositorio `pollen-robotics/microduck-challenges`, rama `race-2`, commit `b44f7ffc9`. El entrenamiento usó 2048 entornos en paralelo, un máximo de 6000 iteraciones y semilla 1; el checkpoint publicado es el 2000, iniciado el 2026-11-02T13:27:08Z. La arquitectura interna de la red (número de capas, unidades, tipo de política) no se detalla en la información proporcionada.

La observación es de 61 dimensiones y la acción de 14, con frecuencia de control de 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el robot alimenta observaciones en bruto. El autor advierte que el entrenamiento no es reproducible bit a bit entre máquinas: misma configuración y semilla producen una política comparable, no idéntica. La política es perpetua y se ejecuta hasta recibir una orden de parada.

## Capacidades

- Locomoción sobre ruedas (rollers) del robot microduck: desplazamiento en línea recta de 2 metros en aproximadamente 1,6 segundos con el checkpoint 2000.
- Política reactiva continua a 50 Hz con observación de 61 dimensiones y acción de 14 dimensiones.
- Ejecución perpetua: mantiene la marcha hasta que se le indica lo contrario.
- Carga directa en el demonio del robot mediante `robotctl policy load <slot>`.
- Normalización de observaciones integrada en el ONNX, sin preprocesado adicional en el host.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües; es exclusivamente una política de control motor.

## Casos de uso

- Carreras de velocidad con el microduck: la política está entrenada específicamente para la tarea de sprint sobre 2 metros y puede usarse como contrincante o referencia de tiempo en competiciones del robot.
- Referencia base para entrenamientos posteriores: al ser un checkpoint intermedio de `roller-2`, sirve para comparar curvas de aprendizaje y evaluar si iteraciones adicionales mejoran el tiempo de 1,6 s.
- Validación de la cadena de despliegue: permite probar de extremo a extremo el flujo `robotctl policy load`, el manifiesto de políticas y la ejecución a 50 Hz en hardware real.
- Reproducción de experimentos de RL: con el commit, la semilla y el comando documentados se puede reentrenar una política comparable para estudiar sensibilidad a hiperparámetros como `num-envs` o `max-iterations`.
- Banco de pruebas de simulación a realidad: útil para medir la brecha entre el rendimiento en `mjlab` y el comportamiento real sobre rollers antes de invertir en políticas más refinadas.
- Integración en la app QuackPack: el autor enlaza el seguimiento de carreras y copas en iPhone, por lo que la política puede alimentar demostraciones o retransmisiones de carreras del robot.
- Docencia y divulgación en robótica: ejemplo compacto y reproducible de entrenamiento por refuerzo para locomoción con ruedas, con todos los artefactos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento explícito es que el checkpoint 2000 completa aproximadamente 2 metros en unos 1,6 segundos sobre rollers.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo es un ONNX de política de control, por lo que la inferencia es de muy bajo coste y cabe en CPU.
- GPU recomendadas: no se requiere GPU para inferencia; el entrenamiento documentado se realizó con RL en GPU (modelo de GPU no especificado).
- Cabe en GPU de consumo: sí, con toda probabilidad, dado el tamaño del artefacto; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime en el propio robot a través de `robotctl policy load <slot>`; el bucle de control corre a 50 Hz.
- Latencia y throughput estimados: no disponibles; la restricción práctica es sostener los 50 Hz de control en el hardware del microduck.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-roller-sprint-2m-roller-2-zh | Política RL para microduck (checkpoint 2000) | 61-D / 14-D, 50 Hz | ~1,6 s en 2 m | no disponible | Hugging Face |
| Otras políticas de la familia `roller-2` del mismo autor | Políticas RL para microduck | 61-D / 14-D, 50 Hz | no disponible | no disponible | no disponible |
| Políticas de referencia de `microduck-challenges` | Políticas RL para microduck | 61-D / 14-D, 50 Hz | no disponible | no disponible | GitHub (pollen-robotics/microduck-challenges) |

No hay datos públicos suficientes para una comparativa cuantitativa con alternativas de otros autores; las políticas comparables son las del propio repositorio de retos de microduck.

## Limitaciones y advertencias

- Es un checkpoint intermedio (2000 de hasta 6000 iteraciones): su rendimiento es inferior al de etapas posteriores del mismo entrenamiento.
- El entrenamiento no es reproducible bit a bit; reentrenar con la misma semilla produce pesos distintos y un rendimiento comparable, no idéntico.
- La licencia no está indicada en la información disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- El modelo está especializado en una única tarea (sprint de 2 m sobre rollers); no generaliza a otros terrenos, tareas ni morfologías.
- No se documentan sesgos, riesgos de alucinación ni comportamiento fuera de distribución; el riesgo principal es de seguridad física del robot si se ejecuta en entornos no previstos.
- El despliegue depende del demonio `robotctl` y del esquema 2 del manifiesto de políticas; versiones distintas del daemon pueden no ser compatibles.
- El repositorio figura con 0 descargas y 0 likes, y sin métricas de evaluación publicadas; la validación en hardware real no está documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-zh
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack (seguimiento de carreras): https://www.imundo.ch/quackpack/
