# arkqz/so101-pickup-among-eight-v14

## Resumen

SO-101 pickup among eight cubes es una política de control robótico desarrollada por el usuario arkqz, publicada en Hugging Face bajo el identificador `arkqz/so101-pickup-among-eight-v14`. No es un modelo de lenguaje: es un controlador neuronal para un brazo robótico SO-101 que selecciona uno de ocho cubos de 25 mm colocados aleatoriamente sobre una mesa, lo agarra y lo eleva durante una retención corta. El modelo combina movimiento derivado de demostraciones con correcciones deterministas de PPO (Proximal Policy Optimization), y se distribuye como un actor TorchScript que se ejecuta en CPU.

La relevancia del modelo reside en su enfoque de cualificación: el autor reporta 81/100 agarres estables bajo un criterio estricto y 86/100 bajo el criterio original, sobre 100 intentos sin asistencia de profesor ni cinemática inversa. La política recibe únicamente posiciones articulares, velocidades articulares, objetivos previos y una imagen RGB de la cámara de muñeca a 20 Hz, sin acceso a poses del simulador ni a flags de éxito.

El paquete está orientado a simulación (MuJoCo) y no establece fiabilidad en el mundo real, tal y como advierte el propio autor. La licencia no está disponible en la información proporcionada, lo que supone una limitación importante para cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor neuronal TorchScript con selector visual y correcciones PPO sobre movimiento nominal derivado de demostraciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (control por paso, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (exportación TorchScript para CPU) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | TorchScript (actor cargado en CPU) |

## Arquitectura y entrenamiento

La política es un actor neuronal que combina dos componentes: un selector visual que separa componentes naranjas de la imagen, estima su ubicación sobre la mesa y prefiere el componente cercano al alcance demostrado; y un actor PPO que recibe la imagen RGB completa (720 × 1280 × 3, escalada a [0,1], sin recorte, redimensionado ni historial de fotogramas) junto con las tres variables propioceptivas concatenadas y normalizadas con media y varianza congeladas de entrenamiento. El movimiento nominal proviene de demostraciones y las correcciones PPO se suman de forma acotada, con recorte de comandos normalizados y conversión a grados y porcentaje absolutos del seguidor.

El entrenamiento combina imitación a partir de demostraciones con refinamiento por refuerzo (PPO determinista). El selector visual muestrea cada cuarto píxel en cada dirección para la característica de píxeles naranjas. El actor nunca recibe poses de cubos del simulador, flags de contacto, flags de éxito ni comandos de profesor; la geometría de cámara empleada para la estimación imagen-mesa es configuración calibrada, no estado real por paso. La evaluación de cualificación se realizó el 12 de noviembre de 2026 con la cámara calibrada, 100 colocaciones frescas sin asistencia, semillas 3300000–3300099 y un máximo de 15 segundos simulados (300 comandos a 20 Hz).

## Capacidades

- Selección de un cubo visible entre ocho cubos naranjas de 25 mm colocados según la distribución del datasheet.
- Agarre y elevación con retención corta: el criterio estricto exige agarre bilateral dentro de las almohadillas, al menos 10 mm de holgura bajo el cubo, ausencia de otro soporte y velocidad del cubo ≤ 0,1 m/s durante un segundo continuo.
- Control a 20 Hz con entradas de posición articular, velocidad articular, objetivos previos e imagen RGB de muñeca.
- Estado de retención persistente tras 300 llamadas: devuelve copias frescas de los últimos seis objetivos absolutos, incluido el gripper.
- No detecta éxito ni devuelve señal de éxito; la retención temporizada se aplica también a intentos fallidos.
- No ejecuta colocación ni liberación; el host controla cuándo detener la ejecución.
- No reinicia hardware físico: el host debe restaurar la escena y el brazo antes de llamar a `reset`.
- Inferencia solo con NumPy, SciPy y PyTorch; no requiere MuJoCo, Stable-Baselines3, acceso a nube ni cinemática inversa.

## Casos de uso

- Cualificación en simulación MuJoCo: evaluar la política sobre lotes de colocaciones aleatorias de ocho cubos para medir la tasa de agarre estricto, replicando el protocolo de 100 intentos con semillas fijas.
- Investigación en imitación más refuerzo: usar el paquete como referencia de cómo combinar movimiento demostrado con correcciones PPO acotadas y un selector visual basado en características de color.
- Desarrollo de pipelines de control robótico: integrar `Policy.predict(state)` a 20 Hz en un runner que gestione el reset de escena y brazo, el timeout y las protecciones de hardware.
- Reproducción de resultados: ejecutar el replay de paridad de exportación local (semilla 3310001, agarre estricto en 118 comandos) para validar la instalación antes de desplegar variantes.
- Estudio de robustez visual: analizar cómo afectan la calibración de la cámara Innomaker U20CAM-1080p-S1 y la orientación de política (rotación de 180 grados) al rendimiento del selector de cubos.
- Benchmark de políticas de pick-and-place: comparar variantes del propio paquete (v14 frente a otras versiones del autor) bajo el mismo criterio estricto y la misma distribución de colocaciones.
- Docencia en robótica: ilustrar el ciclo percepción-decisión-acción con un caso acotado, reproducible y con métricas de éxito publicadas.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---:|
| Colocaciones frescas sin asistencia | 100 |
| Agarre estricto estable | 81/100 (81 %) |
| Criterio de agarre original | 86/100 (86 %) |
| Replay de paridad local (semilla 3310001) | Agarre estricto en 118 comandos |

Evaluación del 12 de noviembre de 2026, cámara calibrada, pose inicial fija `[0, -16.802, 3.027, 87.881, -86.664, 50.984]`, cubos de 25 mm, máximo 15 s simulados (300 comandos a 20 Hz), semillas 3300000–3300099, sin profesor ni cinemática inversa. La política superó la puerta de avance estricta definida por el usuario (80/100). No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el actor TorchScript se carga en CPU; solo requiere NumPy, SciPy y PyTorch.
- VRAM estimada: no disponible; no se especifica uso de GPU para la inferencia.
- GPU recomendadas: no disponible; el paquete no declara requisitos de GPU.
- Cabe en GPU de consumo: no disponible; el diseño apunta a ejecución en CPU.
- Despliegue: copia local del repositorio con `requirements.txt`, entrada `policy.Policy`, llamada a `predict` cada 50 ms.
- Latencia y throughput: no disponibles; el control opera a 20 Hz (actualización cada 50 ms).
- Simulación: MuJoCo necesario para el entorno de entrenamiento y cualificación, no para la inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de pick-and-place comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La muestra finita de cualificación se usó para avanzar el currículo y no establece fiabilidad en el mundo real, según advierte el propio autor.
- La política no detecta éxito ni devuelve señal de éxito; la retención temporizada tras 300 llamadas se aplica también a intentos fallidos.
- No ejecuta colocación ni liberación; el host debe gestionar el timeout y las protecciones de hardware.
- No reinicia hardware físico: el host debe restaurar la pose y la escena antes de `reset`.
- Requiere la imagen RGB distorsionada completa en orientación de política (rotada 180 grados respecto a la calibración de lente), sin enderezar ni recortar; un tratamiento incorrecto degrada la selección visual.
- Depende de una calibración de cámara y un montaje visual concretos (Innomaker U20CAM-1080p-S1, ajuste provisional del 11 de noviembre de 2026) y de un snapshot de datasheet específico.
- El selector visual se basa en componentes naranjas; cubos de otros colores o condiciones de iluminación distintas pueden no ser detectados.
- Selecciona un objetivo en el reset y no reintenta ni cambia de objetivo durante el episodio.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Sesgos conocidos y riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es fallo de agarre o selección errónea del cubo.
- Resultados de simulación en nube y local pueden diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arkqz/so101-pickup-among-eight-v14
- Resultados agregados de cualificación: ./evaluation/qualification.json
- Resultados individuales: ./evaluation/qualification-episodes.json
- Replay de paridad de exportación: ./evaluation/export-replay.json
- Perfil de cámara: ./wrist-camera.json
- Perfil de robot: ./robot-profile.json
- Alineación seguidor-simulación: ./follower-to-sim.json
- Requisitos: ./requirements.txt
- Vídeo replay local (vista de muñeca): ./media/export-replay-wrist.mp4
- Vídeo éxito en nube: ./media/cloud-success-observer.mp4
- Vídeo fallo en nube: ./media/cloud-failure-observer.mp4
