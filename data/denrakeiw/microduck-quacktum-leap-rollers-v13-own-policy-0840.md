# DenRakEiw/microduck-quacktum-leap-rollers-v13-own-policy-0840

## Resumen
`microduck-quacktum-leap-rollers-v13-own-policy-0840` es una política de control para el robot microduck de Pollen Robotics, orientada a desplazarse sobre ruedas (rollers) en el entorno de simulación Arena. Lo publica el usuario DenRakEiw y se presenta como un fine-tune de `a1rb4Ck/microduck-roller-2m`. El artefacto principal es un archivo `policy.onnx` que implementa una política perpetua: se ejecuta de forma continua hasta que se le indique lo contrario, a 50 Hz, con observaciones de 61 dimensiones y 14 acciones de salida.

El modelo resuelve un problema acotado de robótica: generar una marcha estable y rápida sobre ruedas a partir de observaciones propioceptivas y de estado del robot. La red se entrenó inicialmente imitando la red de marcha del modelo base (solo como profesor) y después se optimizó para velocidad mediante PPO en una réplica GPU de la física de Arena. El resultado se exporta a ONNX con el normalizador de observaciones incluido, lo que simplifica la integración en el robot.

Su relevancia es limitada pero concreta: es un ejemplo reproducible de un flujo de reinforcement learning aplicado a un robot de bajo coste, con pesos ONNX listos para cargar en una ranura de política del robot. El autor advierte explícitamente de que el contenido es solo de simulación y no debe usarse en un robot real. Además, el archivo no contiene la red entrenada completa: reproduce cinco ejecuciones grabadas que se reconocen por la pose inicial, y ante cualquier otra pose inicial delega en una red de caminata más antigua no entrenada para ruedas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (capas ocultas de 384 y 256 neuronas) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento
La política es una red neuronal de capas densas con dos capas ocultas de 384 y 256 neuronas. Recibe una observación de 61 dimensiones que, según la model card, incluye velocidad, altura, distancia y giro de rueda además de las señales estándar del robot. Produce 14 acciones a 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, por lo que se deben alimentar observaciones en bruto. La inferencia está pensada para ejecutarse de forma perpetua hasta recibir una orden de parada.

El entrenamiento tuvo dos fases. Primero, la red aprendió a rodar imitando la red de marcha de `a1rb4Ck/microduck-roller-2m` (solo esa red actuó como profesora; no se usaron las tablas grabadas de ese repositorio). Después se entrenó para velocidad con PPO en una copia GPU de la física de Arena. Como referencia de ritmo (distancia sobre tiempo) se usó primero la entrada anterior `quacktum-leap-rollers-v1-0883`, un remix de ejecuciones públicas de jrubiosainz, rumezhak, GinDuck y alinalabaz, y más tarde la política `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`; en ningún caso se emplearon acciones grabadas de esas fuentes. Las cinco ejecuciones finales se grabaron en los cinco arranques oficiales y se aceleraron con una búsqueda propia. El repositorio de entrenamiento es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El autor indica que el código se escribió con agentes de IA.

## Capacidades
- Control de locomoción sobre ruedas a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Política perpetua: se mantiene activa de forma continua hasta que se le indica lo contrario.
- Reproducción de cinco ejecuciones grabadas, reconocidas a partir de la pose inicial, en los cinco arranques oficiales de Arena.
- Normalización de observaciones integrada en el grafo ONNX (se alimentan observaciones en bruto).
- Cambio automático a una red de caminata más antigua del autor si la pose inicial no coincide con ninguna de las cinco grabadas.
- No es un modelo de lenguaje: no tiene generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.

## Casos de uso
- Simulación de locomoción sobre ruedas en Arena: cargar la política en el simulador y ejecutar los cinco arranques oficiales para reproducir las trayectorias grabadas y medir distancia y tiempo.
- Banco de pruebas de control con RL en microduck: usar `policy.onnx` como política de referencia y comparar contra otras políticas del mismo robot en el mismo entorno.
- Docencia de reinforcement learning aplicado a robótica: ilustrar un flujo completo de imitación más PPO, con exportación a ONNX y manifiesto de política.
- Desarrollo de entornos de entrenamiento en GPU: partir del repositorio `pollen-robotics/microduck_rl` (rama `denrakeiw-070`) para reproducir la física de Arena y entrenar nuevas políticas.
- Integración en el daemon `robotctl`: probar el flujo de carga de políticas en una ranura (`sudo robotctl policy load <slot> ...`) como validación del formato de manifiesto.
- Base para destilación o entrenamiento propio: el autor permite explícitamente usar el modelo como profesor sin restricciones para entrenar políticas propias.
- Combinación de ejecuciones grabadas: el autor permite pulir, editar o empalmar sus ejecuciones grabadas, siempre que el resultado se llame "DenRakEiw's Unpaid Intern".

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un tiempo de 0,840 s asociado a la entrada v13, sin tabla comparativa de métricas ni condiciones de medición detalladas.

## Requisitos de hardware
- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB y la red es una MLP pequeña (dos capas ocultas de 384 y 256 neuronas), por lo que la inferencia en CPU es viable, aunque no se publican cifras de memoria.
- GPU recomendadas: no disponible. El entrenamiento se realizó con PPO en una copia GPU de la física de Arena, sin especificar el modelo de GPU.
- GPU de consumo: no hay datos publicados; por el tamaño de la red, no requiere GPU dedicada para inferencia.
- Opciones de despliegue: ONNX Runtime (formato `policy.onnx`), carga directa en el robot mediante `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v13-own-policy-0840`, y el entorno de entrenamiento `pollen-robotics/microduck_rl`.
- Latencia y throughput: no disponible. La frecuencia de control es de 50 Hz (20 ms por paso), pero no se publican latencias medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-rollers-v13-own-policy-0840 | Política RL para microduck (ONNX) | no disponible (MLP 384/256) | 61-D observacion, 14 acciones, 50 Hz | 0,840 s en la entrada v13; sin tabla de benchmarks | no disponible | Hugging Face, 0 descargas, 0 likes |
| a1rb4Ck/microduck-roller-2m | Política RL base para rollers (profesor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| quacktum-leap-rollers-v1-0883 | Política RL previa del mismo autor | no disponible | no disponible | referencia de ritmo para el entrenamiento | no disponible | Hugging Face |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | Política RL para rollers | no disponible | no disponible | referencia de ritmo posterior | no disponible | Hugging Face |

## Limitaciones y advertencias
- Solo simulación: el autor advierte explícitamente de que la entrada es de Arena y no debe usarse en un robot real.
- No contiene la red entrenada: el archivo reproduce cinco ejecuciones grabadas reconocidas por la pose inicial; para cualquier otra pose inicial se activa una red de caminata antigua no entrenada para ruedas.
- Dependencia de la pose inicial: el comportamiento fuera de los cinco arranques oficiales no está garantizado y puede degradarse.
- Código exportado desde un checkout con cambios sin confirmar en la rama `denrakeiw-070` (commit `6c0b5d452`), lo que limita la reproducibilidad exacta del entrenamiento.
- Licencia no disponible: no se especifican términos legales. El autor concede permiso informal para usar el modelo como profesor y para editar o empalmar sus ejecuciones, con la condición de honor de renombrar el resultado a "DenRakEiw's Unpaid Intern"; esa condición no es una licencia formal.
- Sin datos de benchmarks, VRAM, latencia ni cuantización publicados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de validación externa.
- No apto para tareas de lenguaje, visión ni razonamiento; su ámbito es exclusivamente el control locomotor del microduck en Arena.

## Enlaces
- Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v13-own-policy-0840
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- Política de referencia posterior: `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`
- Entrada previa del autor: `quacktum-leap-rollers-v1-0883` (remix de ejecuciones de jrubiosainz, rumezhak, GinDuck y alinalabaz)
