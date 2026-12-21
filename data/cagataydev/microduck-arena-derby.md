# cagataydev/microduck-arena-derby

## Resumen

Derby es una política de control para robótica simulada publicada por el usuario cagataydev dentro del ecosistema MicroDuck Arena de Pollen Robotics. Se trata de un modelo de tipo "microduck-policy" entrenado específicamente para la prueba Roller Sprint de 2 metros, una carrera de velocidad sobre un robot simulado con ruedas pasivas. El modelo se distribuye como grafo ONNX y no como pesos de un transformer: recibe observaciones de 61 valores y emite 14 consignas articulares a 50 Hz.

El modelo parte de la política upstream jrubiosainz/microduck-game-roller (licencia Apache 2.0) y se ha refinado mediante búsqueda de trayectorias y un controlador PPO independiente entrenado en 4.096 entornos paralelos de mjlab. En la evaluación oficial de la Arena registra un tiempo medio de 1,010 s con 5/5 llegadas a meta, y en validación independiente sobre 256 salidas distintas obtiene 255/256 llegadas con una media de 1,605 s.

Su relevancia es acotada pero clara: es un ejemplo reproducible de política de control entrenada con RL para una competición concreta, con artefactos de reconstrucción (script de rebuild, checksums, manifiesto) y una advertencia explícita de que no debe usarse en hardware real. No es un modelo de lenguaje ni un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control (grafo ONNX) con controlador PPO auxiliar; no es un transformer |
| Parametros totales | No disponible (el repo ocupa 0.0 GB; no se publica recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 valores por paso a 50 Hz |
| Tipos de cuantizacion | No disponible; exportación en ONNX en precisión nativa |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (policy.onnx), con script de reconstrucción en Python |

## Arquitectura y entrenamiento

La política es un grafo ONNX que mapea gravedad proyectada, posiciones articulares y la acción previa a 14 consignas de articulación a 50 Hz. El grafo funciona en dos regímenes: si la distancia ponderada a una trayectoria registrada es inferior a 0,003, aplica la moción correspondiente; en caso contrario, delega en un controlador PPO denominado Snap, entrenado en 4.096 entornos paralelos de mjlab hasta la actualización 2500. El grafo no recibe semilla aleatoria como entrada.

El entrenamiento se apoyó en trayectorias de Freewheel derivadas de jrubiosainz/microduck-game-roller bajo Apache 2.0. Se probaron lanzamientos nuevos, aceleración en lazo cerrado con la red Roller licenciada y control lineal cuadrático iterativo con diferencias finitas sobre un modelo MuJoCo con cuatro ruedas pasivas y actuadores con retardo. La búsqueda se ejecutó en Hugging Face Jobs y el refinamiento de intentos fallidos se hizo en local, seleccionando movimientos por tiempo de cruce y orientación del tronco. El suavizado servo aplicado reduce el cambio cuadrático medio de ángulos solicitados por paso a 0,806 radianes, frente a 1,011 radianes de la política original licenciada; varias peticiones superan los límites articulares y la simulación recorta el par aplicado.

## Capacidades

- Control de locomoción simulada para la prueba Roller Sprint de 2 m sobre cinco salidas estándar.
- Ejecución de trayectorias registradas con conmutación automática a un controlador PPO en estados no familiares.
- Generalización medida: 64/64 llegadas adicionales en Apple silicon y 255/256 en el panel de validación Linux de 256 salidas.
- Sin capacidades de generación de texto, visión, audio, código ni matemáticas.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso.
- Sin capacidades multilingües (no es un modelo de lenguaje).
- Emisión de 14 objetivos articulares por paso a 50 Hz a partir de 61 entradas de observación.

## Casos de uso

- Evaluación reproducible de políticas de RL: el repositorio incluye `source/rebuild.py`, `manifest.json`, `evaluation.json` y `SHA256SUMS`, lo que permite reconstruir el grafo ONNX y verificar su hash frente a la evaluación oficial.
- Investigación en control de robots con ruedas pasivas: sirve como referencia para comparar búsqueda de trayectorias, LQR iterativo y PPO en un mismo entorno MuJoCo.
- Benchmarking dentro de MicroDuck Arena: la política se puntúa con `uv run arena score policy.onnx --event roller-sprint-2m`, útil para medir mejoras de otras políticas sobre las mismas cinco salidas.
- Estudio de suavizado servo y límites articulares: el modelo documenta métricas de cambio de consigna por paso (0,806 rad frente a 1,011 rad), aplicables a análisis de estabilidad de controladores.
- Docencia y divulgación sobre RL aplicado a robótica: el caso ilustra el ciclo completo de derivar una política de un modelo base, entrenar en entornos paralelos y validar con semillas independientes.
- Análisis de transferencia sim-a-real: el modelo incluye una advertencia explícita de no usar en hardware físico, lo que lo convierte en un caso de estudio sobre cuándo una política simulada no es transferible (inclinación sostenida superior a 60° en 4/5 y 5/5 ejecuciones tras la línea de meta).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tiempo medio oficial (5 salidas estándar, Arena) | 1,010 s |
| Llegadas a meta (evaluación oficial) | 5/5 |
| Validación Linux (256 salidas independientes) | 255/256 llegadas, media 1,605 s |
| Llegadas adicionales en Apple silicon | 64/64 |
| Salida 1: política inicial / reentrenada | 1,055 s / 1,020 s |
| Salida 2: política inicial / reentrenada | 1,055 s / 1,025 s |
| Salida 3: política inicial / reentrenada | 1,020 s / 0,995 s |
| Salida 4: política inicial / reentrenada | 1,035 s / 1,000 s |
| Salida 5: política inicial / reentrenada | 1,035 s / 1,010 s |
| Pasos de control actualizados (salidas 1-5) | 75, 76, 74, 75, 76 |
| Objetivos actualizados (salidas 1-5) | 758, 870, 759, 758, 766 |
| RMS de cambio de ángulo articular por paso | 0,806 rad (frente a 1,011 rad de la política original) |
| Inclinación sostenida > 60° tras la línea (comando mantenido / liberado) | 4/5 / 5/5 |

No se han publicado resultados de benchmarks en la información disponible para métricas estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: no disponible; el grafo ONNX es pequeño (el repositorio ocupa 0.0 GB) y no requiere GPU dedicada para inferencia.
- GPU recomendadas: no se especifican; la evaluación se realizó en Apple silicon y en Linux, sin requisito de acelerador concreto.
- Cabe en cualquier GPU de consumo e incluso en CPU, dado el tamaño del grafo y la frecuencia de control de 50 Hz.
- Opciones de despliegue: ejecución del grafo ONNX con ONNX Runtime; reconstrucción con NumPy 2.4.1 y ONNX 1.23.0 mediante `python source/rebuild.py`; evaluación con el CLI de la Arena (`uv run arena score policy.onnx --event roller-sprint-2m`) sobre Python 3.12 y runner versión 5.
- Latencia y throughput: no disponibles de forma explícita; el bucle de control opera a 50 Hz (14 objetivos por paso) y el tiempo de carrera medido es de 1,010 s de media.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-arena-derby | Política de control ONNX | No disponible | 61 valores de observación, 14 salidas a 50 Hz | 1,010 s medio, 5/5 llegadas; 255/256 en validación | Apache 2.0 | Hugging Face |
| jrubiosainz/microduck-game-roller | Política de control (modelo base) | No disponible | No disponible | Referencia upstream; 1,011 s medio en Apple silicon según Derby | Apache 2.0 | Hugging Face |
| cagataydev/microduck-arena-freewheel | Política de control (trayectorias) | No disponible | No disponible | 1,011 s medio en las mismas salidas | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de simulación: el autor indica explícitamente que no se ha validado en robots físicos y que debe mantenerse fuera de hardware real.
- Inestabilidad tras la línea de meta: con el comando mantenido se observa inclinación sostenida superior a 60° en 4/5 ejecuciones, y en 5/5 tras liberar el comando; la política puede volcar inmediatamente después de cruzar.
- La salida 3 se ejecuta a media velocidad según la model card, lo que afecta a la comparabilidad de tiempos entre salidas.
- El comando de avance seleccionado (0,30 m/s) es una entrada de control independiente de la velocidad real alcanzada.
- Varias consignas articulares superan los límites del robot y dependen del recorte de par de la simulación, por lo que el comportamiento fuera del simulador no está garantizado.
- El grafo no recibe semilla; la variabilidad entre ejecuciones proviene del estado inicial y del controlador PPO en estados no registrados.
- El vídeo local del repositorio está licenciado bajo CC BY-NC-SA 4.0, no bajo Apache 2.0, por lo que su uso comercial está restringido.
- Sin datos de sesgos, alucinación o cobertura idiomática: no aplican al no ser un modelo de lenguaje.
- El modelo base y el marco de entrenamiento proceden de terceros (jrubiosainz y Pollen Robotics); las obligaciones de atribución se recogen en el archivo NOTICE del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-derby
- Modelo base: https://huggingface.co/jrubiosainz/microduck-game-roller
- Revisión concreta del modelo base: https://huggingface.co/jrubiosainz/microduck-game-roller/tree/4fd7158ff64d394d0765a47ed6bc18298298e195
- Arena de evaluación: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Resultado oficial en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABNQKP35SG1SN2DFPEP
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-derby/tree/b63c4084c975a95a572b7e9e610a663d0375185f
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-derby/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-derby/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-derby/blob/main/evaluation.json
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-derby/blob/main/official.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-derby/blob/main/SHA256SUMS
- Archivos de reconstrucción: https://huggingface.co/cagataydev/microduck-arena-derby/tree/main/source
- Licencia: https://huggingface.co/cagataydev/microduck-arena-derby/blob/main/LICENSE
- Atribución y cambios: https://huggingface.co/cagataydev/microduck-arena-derby/blob/main/NOTICE
- Vídeo local: https://huggingface.co/cagataydev/microduck-arena-derby/blob/main/race.mp4
- Detalles del vídeo: https://huggingface.co/cagataydev/microduck-arena-derby/blob/main/film.json
- Política Freewheel: https://huggingface.co/cagataydev/microduck-arena-freewheel
- Marco de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Retos MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Licencia CC BY-NC-SA 4.0 del vídeo: https://creativecommons.org/licenses/by-nc-sa/4.0/
