# cagataydev/microduck-ground-pick

## Resumen

MicroDuck Ground Pick es una política de control entrenada por refuerzo (reinforcement learning) para el robot bípedo con forma de pato MicroDuck de Pollen Robotics. Es un finetune del checkpoint de entrenamiento `pollen-robotics/microduck-training` que modifica el movimiento de agacharse para recoger objetos del suelo: mientras la política original se queda unos 30 mm por encima del suelo, esta versión logra que el pico toque el suelo (3 mm de altura mínima) y mantenga el contacto durante 0,7 s.

El problema que resuelve es concreto: la política de ground pick que acompaña al robot no alcanza el suelo, por lo que no puede sostener objetos pequeños. Esta política sustituye ese movimiento por uno nuevo entrenado en MuJoCo Warp con PPO, permitiendo que el pico haga contacto con el suelo y pueda sostener cubos de 25 mm, bolígrafos o calcetines arrugados en simulación. El modelo se distribuye como un fichero ONNX (`policy.onnx`) con la misma interfaz de observaciones, acciones y temporización que la política original (`alpha_ground_pick.onnx`), lo que permite intercambiarla directamente.

Es relevante ahora porque es un ejemplo de sim-to-real finetune muy específico y bien documentado para robótica de bajo coste, con métricas cuantitativas de evaluación y un proceso de integración claro en el ecosistema Quack/MicroDuck. No obstante, el propio autor advierte de que aún no se ha probado en un pato real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control entrenada con PPO (reinforcement learning); red no especificada en detalle, interfaz ONNX de 61 observaciones y 14 acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; horizonte temporal de 2,8 s, control a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

Se trata de una política de control para robótica, no de un modelo de lenguaje. Recibe un vector de observaciones de 61 dimensiones que incluye velocidad angular del cuerpo (3), dirección de la gravedad en el marco del cuerpo (3), posiciones articulares relativas a la pose de pie (14, sin la boca), velocidades articulares (14), salida anterior (14), tiempo dentro del movimiento codificado como coseno y seno de 2πt/4 más un cero (3), pose de la cabeza (4) y pose del cuerpo (6). Produce 14 offset articulares en radianes respecto a la pose de pie, a 50 Hz, con un movimiento de hasta 2,8 s de duración. La pose de referencia y el orden de las articulaciones están en los metadatos del fichero ONNX.

El entrenamiento se realizó con PPO en MuJoCo Warp, partiendo del checkpoint de Pollen `ground_pick/4ly1pcxj_2750`. La innovación clave respecto al entrenamiento original es la colisión: en el entrenamiento de Pollen solo los pies podían tocar el entorno, por lo que el pico nunca entraba en contacto con el suelo; en este finetune la cabeza y el pico también colisionan. La evaluación se hizo en MuJoCo estándar con tensiones de batería de 6,4 a 8,45 V, suelos entre 0 y 10 mm más altos delante del pato, cargas de hasta 40 g en el pico y retardos medidos en un pato real. El tronco se inclina hasta unos 48 grados en el punto más bajo.

## Capacidades

- Ejecución de un movimiento de agacharse y levantarse para recoger objetos del suelo con el pico.
- Contacto con el suelo: 3 mm de altura mínima del pico (frente a 30 mm de la política original) y 0,7 s con el pico por debajo de 6 mm.
- Estabilidad: 1 caída en 400 agachamientos simulados (frente a 9 de la política original).
- Prehensión en simulación: sostiene un cubo de 25 mm en 53 de 96 intentos, un bolígrafo transversal en 33 de 96 y un calcetín arrugado en 12 de 40.
- Interfaz compatible con `alpha_ground_pick.onnx`: mismas entradas, salidas y temporización.
- Control de la boca delegado a quien pilote: abrir al inicio del movimiento y cerrar 1,5 s después.
- Integración con Quack (Care → How it moves → Ground pick → Replace).
- Capacidades multilingües: no aplica (es una política de control, no un modelo de lenguaje).
- No soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Recogida de objetos pequeños en simulación: usar la política para que el MicroDuck recoja cubos de 25 mm colocados a 4,4 cm por delante de los dedos de los pies, aprovechando que el pico baja hasta 3 mm del suelo.
- Investigación en sim-to-real para robótica de bajo coste: servir como punto de partida para estudiar cómo el finetune con colisiones del pico mejora la precisión de alcance respecto a la política original.
- Evaluación comparativa de políticas de RL: usar las métricas publicadas (altura mínima, tiempo de contacto, caídas, tasas de prehensión) como referencia para comparar políticas candidatas en MuJoCo.
- Integración en el ecosistema Quack: sustituir el ground pick original desde la interfaz Care → How it moves para probar el nuevo movimiento en el robot o en el simulador.
- Desarrollo de pipelines de manipulación con el pico: combinar esta política con la de `microduck-sock-pick` para tareas de recogida con reintento cuando el pico vuelve vacío.
- Benchmarking de robustez ante perturbaciones: reproducir los escenarios de evaluación (tensiones de 6,4 a 8,45 V, suelos elevados hasta 10 mm, cargas de 40 g, retardos reales) para medir la degradación del control.
- Prototipado de control en ONNX Runtime: cargar `policy.onnx` con `onnxruntime` y alimentar observaciones sintéticas para validar la interfaz antes de integrarla en un bucle de control a 50 Hz.

## Benchmarks y rendimiento

| Metrica | Ground pick de Pollen | Esta politica |
|---|---|---|
| Altura del pico sobre el suelo en el punto mas bajo (mediana) | 30 mm | 3 mm |
| Tiempo con el pico en el suelo (menos de 6 mm) | 0 s | 0,7 s |
| Caidas en 400 agachamientos | 9 | 1 |
| Sostiene un cubo de 25 mm | 0 de 96 | 53 de 96 |
| Sostiene un boligrafo transversal | 0 de 96 | 33 de 96 |
| Sostiene un calcetin arrugado | 0 de 40 | 12 de 40 |
| Sostiene un calcetin extendido | 0 de 40 | 0 de 40 |

Los datos corresponden a patos simulados con pequeños fallos, desde batería vacía hasta llena, sobre suelo duro y moqueta. El autor indica que aún no se ha ejecutado en un pato real; en su pato real, la política de Pollen se queda entre 23 y 42 mm por encima del suelo, igual que en simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el fichero ONNX es muy pequeño, pero el tamaño del repo figura como 0.0 GB y no se detalla el número de parámetros).
- GPU recomendadas: no disponible; al ejecutarse con ONNX Runtime puede correr en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamaño reducido del fichero ONNX.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), integración en Quack, y evaluación en MuJoCo / MuJoCo Warp para simulación.
- Latencia y throughput estimados: no disponible; la política está pensada para inferencia a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Contacto con el suelo | Licencia | Disponibilidad |
|---|---|---|---|---|
| cagataydev/microduck-ground-pick | Politica RL finetune (ONNX) | Si, pico a 3 mm | no disponible | Hugging Face |
| Pollen `alpha_ground_pick.onnx` (ground_pick/4ly1pcxj_2750) | Politica RL original | No, pico a 30 mm | no disponible | Hugging Face (pollen-robotics/microduck-training) |
| cagataydev/microduck-sock-pick | Politica RL con reintento | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No se ha probado en un pato real: todos los resultados son de simulación.
- El calcetín extendido no se sostiene en ningún intento (0 de 40).
- La tasa de prehensión del cubo depende mucho de la posición: dentro de 4 mm del punto objetivo se sostiene en 25 de 30 intentos, pero a 4-12 mm de desviación baja a 28 de 66.
- La boca no la controla la política: hay que abrirla al inicio del movimiento y cerrarla 1,5 s después.
- El anillo alrededor de la cámara puede tocar ligeramente el suelo; se recomienda supervisar el primer intento.
- Licencia no disponible en la información proporcionada; hay que consultarla antes de uso comercial. Los modelos 3D de Pollen usados en el vídeo son CC BY-NC-SA 4.0.
- Solo soporta inglés como idioma declarado (etiqueta de la model card), aunque al ser una política de control el idioma no es relevante para su funcionamiento.
- Riesgo de alucinación: no aplica; es una política de control, no un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-ground-pick
- Modelo base: https://huggingface.co/pollen-robotics/microduck-training
- Checkpoint de partida: https://huggingface.co/pollen-robotics/microduck-training/tree/main/bundles/ground_pick/4ly1pcxj_2750
- Política de calcetines: https://huggingface.co/cagataydev/microduck-sock-pick
- Repositorio MicroDuck: https://github.com/pollen-robotics/microduck
- Quack: https://github.com/cagataycali/quack-the-microduck
- Vídeo de demostración: https://huggingface.co/cagataydev/microduck-ground-pick/resolve/main/media/ground-pick.mp4
