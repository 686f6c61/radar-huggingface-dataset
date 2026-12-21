# cagataydev/microduck-arena-night-shift

## Resumen

Night Shift es una política de control entrenada por el usuario cagataydev para la competición MicroDuck Arena, evento "6 m Sock Heist", dentro del ecosistema de simulación de robótica de Pollen Robotics. No es un modelo de lenguaje: es un controlador neuronal exportado en formato ONNX que recibe observaciones numéricas (61 valores) y produce 14 consignas de articulación a 50 Hz para un robot simulado.

El modelo resuelve una tarea concreta de control reactivo: correr al ponerse el semáforo en verde, frenar antes del rojo y permanecer inmóvil durante la fase de congelación, gestionando cualquier secuencia de luces. Se entrenó continuando un actor PPO (paso 850) mediante aprendizaje por refuerzo con 4.096 entornos paralelos en mjlab sobre una GPU H200, y se publica como checkpoint 1800.

Su relevancia es acotada pero clara: sirve como referencia reproducible para la comunidad de robótica simulada, con resultados oficiales verificables en la Arena (8,405 s y 5/5 finalizaciones en los cinco arranques estándar) y artefactos de evaluación y checksums incluidos. El repositorio ocupa 0,0 GB y está pensado exclusivamente para simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (actor PPO) exportada a ONNX; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 valores por paso |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en metadatos; el vídeo local se licencia bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (policy.onnx) |

## Arquitectura y entrenamiento

Se trata de un actor de PPO entrenado con aprendizaje por refuerzo en el framework microduck_rl de Pollen Robotics, sobre el simulador mjlab con 4.096 entornos paralelos en una GPU H200. El objetivo de recompensa premia la velocidad en verde, el frenado antes del rojo y la inmovilidad durante la congelación. El entrenamiento parte del paso 850 del actor original y llega al checkpoint 1800, tras barrer 11 velocidades de petición verde en diez arranques distintos.

La innovación destacable es el escalado de la consigna hacia delante: el controlador final multiplica las peticiones positivas de avance por 1,75 hasta un máximo de 1,80, mientras que con comando cero el actor original permanece inalterado. La política usa la observación actual y el comando en cada paso, con entrada de 61 valores y salida de 14 objetivos articulares a 50 Hz. El ONNX puntuado se regeneró desde el checkpoint congelado y se verificó su SHA-256 antes de la publicación.

## Capacidades

- Control reactivo de locomoción en simulación: sprint en verde, frenado ante rojo y congelación bajo observación.
- Generalización a cualquier secuencia de luces con un único controlador entrenado.
- Seguimiento de comandos de velocidad hacia delante (comando seleccionado de 1,20 m/s en la evaluación; escalado interno hasta 1,80).
- Operación a 50 Hz con 14 consignas de articulación por paso.
- Compatibilidad con el evaluador Arena de Pollen Robotics (runner versión 5, Python 3.12).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible en la Arena: ejecutar `uv run arena score policy.onnx --event sock-heist-6m` para obtener una puntuación verificable frente a otros participantes del evento Sock Heist 6 m.
- Referencia de línea base para RL en robótica simulada: comparar nuevas políticas PPO contra el resultado oficial de 8,405 s y 5/5 finalizaciones en los cinco arranques estándar.
- Estudio de generalización a secuencias de semáforo: analizar cómo una única política gestiona cambios de luz no vistos durante el entrenamiento.
- Validación de pipelines de exportación ONNX: usar el modelo y sus checksums (SHA256SUMS) para verificar la reproducibilidad de la conversión desde checkpoint a ONNX.
- Investigación en control reactivo con comandos de velocidad: estudiar el efecto del escalado de consigna (factor 1,75, tope 1,80) sobre el rendimiento en carrera.
- Docencia y demostración de aprendizaje por refuerzo: el repositorio incluye vídeos, manifiesto, datos de evaluación y registro de barrido para ilustrar el flujo completo de entrenamiento y selección de checkpoint.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Puntuación oficial Arena (5 arranques estándar) | 8,405 s |
| Finalizaciones en evaluación oficial | 5/5 |
| Validación independiente (Linux) | 64/64 finalizaciones, media 8,272 s |
| Validación en Apple silicon | 64/64 finalizaciones, media 8,168 s (incluye penalizaciones de tiempo) |
| Comando de avance seleccionado | 1,20 m/s (entrada de control, no velocidad real) |

No se han publicado resultados de benchmarks adicionales ni comparativas con otras políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política es un ONNX de tamaño reducido, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no se especifican para inferencia; el entrenamiento se realizó en una H200.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier GPU moderna, dado el tamaño del artefacto, aunque no hay datos publicados.
- Opciones de despliegue: evaluador Arena de Pollen Robotics con Python 3.12 y runner versión 5; ejecución local del ONNX mediante el comando `uv run arena score policy.onnx --event sock-heist-6m`.
- Latencia y throughput: no disponibles; la política opera a 50 Hz en el bucle de simulación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Night Shift (cagataydev) | Política PPO ONNX para Sock Heist 6 m | no disponible | no aplica (observación de 61 valores) | 8,405 s oficial, 5/5 finalizaciones | no disponible | Hugging Face |
| Actor PPO paso 850 (referencia citada) | Política base del mismo entrenamiento | no disponible | no aplica | Comparado en la model card; sin cifras publicadas | no disponible | Citado en la model card |
| Otras políticas del MicroDuck Arena | Políticas de la competición | no disponible | no aplica | No disponible | no disponible | Arena de Pollen Robotics |

No hay datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Validada únicamente en simulación: la model card indica explícitamente que no se ha validado para robots físicos.
- Licencia no disponible en los metadatos del repositorio; el vídeo local se publica bajo CC BY-NC-SA 4.0, lo que introduce incertidumbre sobre el uso comercial de los artefactos.
- El rendimiento depende de la configuración del evaluador: la CLI de carreras busca velocidades de comando y puede seleccionar un ajuste distinto al de 1,20 m/s.
- El comando de avance es una entrada de control, no una medida de velocidad real; no debe interpretarse como velocidad física del robot.
- La puntuación oficial solo la determina la Arena; las validaciones independientes (Linux y Apple silicon) son complementarias.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, visión ni multilingües.
- La corrección del digest del padre en el registro de barrido original se documenta en la evaluación; conviene verificar los checksums antes de reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-arena-night-shift
- Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABAWM8Q100DZ2TG04RJ
- Framework de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Reto de la competición: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-night-shift/tree/658ed59ad43e89431a7c4c3f9500ae2f4ce0a5cd
- Licencia del vídeo (CC BY-NC-SA 4.0): https://creativecommons.org/licenses/by-nc-sa/4.0/
