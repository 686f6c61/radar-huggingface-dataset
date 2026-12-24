# cagataydev/microduck-walk

## Resumen

MicroDuck Walk es una política de locomoción entrenada con aprendizaje por refuerzo para el robot cuadrúpedo educativo MicroDuck de Pollen Robotics. Lo desarrolla el usuario de Hugging Face cagataydev como un ajuste fino (finetune) sobre el checkpoint `velstand/8l6w5drh_3998` del repositorio oficial `pollen-robotics/microduck-training`. Resuelve un problema concreto y muy visible en robótica de bajo coste: el robot puede medir su velocidad angular pero no su orientación absoluta, de modo que pequeñas asimetrías mecánicas hacen que la marcha se curve. Esta política integra una memoria recurrente que lleva la cuenta de su propio giro y corrige la trayectoria para caminar en la dirección ordenada.

Se distribuye como un único archivo `policy.onnx` pensado para ejecutarse con ONNX Runtime a 50 Hz dentro del firmware del robot (por ejemplo, en la aplicación Quack). Frente a la marcha predeterminada de Pollen, reduce la deriva en línea recta de 43° por metro a 2,5° por metro y alcanza casi por completo las velocidades comandadas hacia delante, atrás, de lado y en giros rápidos. Es relevante ahora porque el MicroDuck está entrando en manos de aficionados e investigadores y este tipo de políticas se pueden sustituir en caliente sin reflashear el robot, aunque la política todavía no se ha probado en un MicroDuck físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal recurrente (entrada/salida con estado oculto `h` y estado de celda `c`, tamaño 1×1×5), inferida a partir de la firma del ONNX; arquitectura exacta no disponible |
| Parámetros totales | No disponible (el repositorio ocupa 0,0 GB y no se publica el recuento) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; evalúa una observación de 65 valores y 5 estados recurrentes por paso, 50 pasos por segundo) |
| Tipos de cuantización | No disponible; se distribuye directamente como ONNX en precisión flotante (entradas `float32` en el ejemplo) |
| Idiomas soportados | Inglés (`en`) en documentación; el modelo no procesa texto |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`), ejecutable con ONNX Runtime |

## Arquitectura y entrenamiento

La política es un controlador de extremo a extremo que mapea observaciones de 65 dimensiones a desplazamientos articulares en radianes respecto a la pose de pie. Las observaciones incluyen velocidad angular del cuerpo (índices 0–2), dirección de la gravedad en el marco del cuerpo (3–5), posiciones articulares relativas a la pose de pie (6–20), velocidades articulares (21–35), la salida anterior (36–50), comandos de velocidad adelante/lateral/giro (51–53), pose de la cabeza (54–57), pose del cuerpo (58–63) y ángulo de la boca (64, cerrada en −0,0873). Las dos entradas adicionales respecto a la política base son los estados `h_in` y `c_in`, que aportan la memoria del giro acumulado para corregir la deriva.

El entrenamiento se realizó con PPO en MuJoCo Warp, partiendo del checkpoint de Pollen `velstand/8l6w5drh_3998`. La política está entrenada para velocidades de hasta 0,45 m/s hacia delante, 0,35 m/s hacia atrás, 0,3 m/s lateral y 1,5 rad/s de giro, y además mantiene la postura de pie sin necesidad de una política de equilibrio separada. La evaluación se hizo en MuJoCo estándar con motores más débiles, sensor de movimiento inclinado, holgura en los engranajes, retardos y suelos deslizantes o en pendiente, lo que actúa como aproximación de sim-to-real. El software del robot multiplica las salidas por 0,9 y las suaviza antes de aplicarlas. Los detalles de tamaño de red, número de pasos de entrenamiento y composición del dataset no están disponibles.

## Capacidades

- Marcha dirigida: mantiene la dirección comandada con una deriva de 2,5° por metro, frente a 43° por metro de la política predeterminada de Pollen.
- Seguimiento de comandos de velocidad en tres ejes: adelante (hasta 0,45 m/s), atrás (hasta 0,35 m/s), lateral (hasta 0,3 m/s) y giro (hasta 1,5 rad/s).
- Medición implícita del rumbo mediante memoria recurrente para compensar la ausencia de sensor de orientación absoluta.
- Postura de pie autónoma, sin política de equilibrio independiente.
- Recuperación tras caída: 96 % de éxito en la evaluación simulada.
- Resistencia a empujones durante la marcha: 83 % de éxito, igual que la política por defecto.
- Ejecución en tiempo real a 50 Hz mediante ONNX Runtime, con inferencia ligera apta para hardware embebido.
- No soporta tool calling, agentes, visión, audio ni procesamiento de lenguaje natural: es exclusivamente un controlador de locomoción.

## Casos de uso

- Robots educativos en aulas y talleres: el MicroDuck es un robot de bajo coste y esta política se puede sustituir desde la aplicación Quack (Care → How it moves → Walking → Replace) para que el robot camine en línea recta al pulsar adelante, lo que evita que los alumnos tengan que corregir el rumbo manualmente.
- Investigación en sim-to-real con hardware barato: el modelo se entrenó en MuJoCo Warp y se evaluó con perturbaciones (motores débiles, retardos, holgura de engranajes, suelos resbaladizos), por lo que sirve como referencia reproducible para estudiar la transferencia de políticas de locomoción a robots reales de bajo coste.
- Pruebas de control de trayectorias sin sensores de orientación: el estado recurrente permite mantener el rumbo usando solo IMU y encoders, útil en plataformas donde añadir un magnetómetro no es viable por interferencias.
- Demostraciones y prototipado rápido: el archivo ONNX se carga con ONNX Runtime y se ejecuta a 50 Hz sin recompilar firmware, lo que acelera la iteración sobre políticas de locomoción alternativas.
- Plataforma de comparación de políticas: permite evaluar empíricamente una política fine-tuned frente a la de Pollen en métricas objetivas (deriva, velocidad alcanzada, caídas, recuperación), útil para validar metodologías de ajuste fino en robótica.
- Robótica de acompañamiento y exhibición: la capacidad de mantener la postura de pie y recuperarse tras caídas sin política adicional facilita despliegues largos en entornos con público donde los empujones son habituales.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 580 ejecuciones en patos simulados con pequeñas averías, no utilizados en entrenamiento ni en selección de política:

| Métrica | Marcha por defecto de Pollen | Esta política |
|---|---|---|
| Deriva al ordenar línea recta | 43° por metro | 2,5° por metro |
| Velocidad alcanzada al ordenar 0,3 m/s | 42 % | 101 % |
| Velocidad alcanzada atrás / lateral | 2 % / 2 % | 98 % / 113 % |
| Velocidad alcanzada en giro rápido | 23 % | 90 % |
| Caídas | 4 | 1 |
| Se mantiene de pie al ser empujado caminando | 83 % | 83 % |
| Permanece quieto tras parar | 93 % | 88 % |
| Se levanta tras caer | 96 % | 96 % |

No se han publicado resultados de benchmarks estandarizados de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en el propio robot: el archivo `policy.onnx` se ejecuta a 50 Hz con ONNX Runtime desde la aplicación Quack; el MicroDuck es un robot de bajo coste, aunque no se publica la plataforma de cómputo exacta ni el consumo de memoria.
- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la red es de tamaño reducido (estado recurrente 1×1×5), por lo que cabe en memoria de dispositivo embebido y en cualquier CPU o GPU.
- GPU recomendadas: no aplica; ninguna GPU es necesaria para inferencia, aunque el entrenamiento con PPO en MuJoCo Warp se benefició presumiblemente de aceleración GPU (modelo concreto no disponible).
- Cabe en GPU de consumo: sí, en cualquier GPU o incluso solo CPU; no es un requisito del autor.
- Opciones de despliegue: ONNX Runtime (`ort.InferenceSession`), la aplicación Quack del MicroDuck; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no publicados; el ciclo de control es de 50 Hz (20 ms por paso) según el ejemplo del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-walk | Política RL recurrente (ONNX) para MicroDuck | No disponible | No aplica | Deriva 2,5°/m; caídas 1 de 580 | No disponible | Hugging Face |
| pollen-robotics/microduck-training (velstand/8l6w5drh_3998) | Política RL base para MicroDuck | No disponible | No aplica | Deriva 43°/m; caídas 4; permanece quieto 93 % frente a 88 % | No disponible | Hugging Face |
| Otras políticas de locomoción para MicroDuck | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se ha probado en un MicroDuck físico: todos los resultados proceden de simulación (MuJoCo), por lo que el rendimiento real puede diferir.
- Exceso de velocidad a comandos bajos: camina entre un 20 % y un 30 % demasiado rápido cuando se le ordena 0,1 o 0,2 m/s.
- Parada menos limpia: permanece quieto tras parar en el 88 % de los casos frente al 93 % de la política original.
- Resistencia a empujones sin mejora: 83 % frente al 83 % de la política por defecto, no hay ganancia en esta métrica.
- Sesgos conocidos: no se documentan sesgos en el sentido demográfico, pero depende fuertemente de la calibración de sensores y de la definición de la pose de pie y del orden de articulaciones almacenados en los metadatos del archivo ONNX; un cambio de firmware o de robot puede invalidarla.
- Riesgo de fallo por distribución: el entrenamiento cubre hasta 0,45 m/s hacia delante, 0,35 m/s atrás, 0,3 m/s lateral y 1,5 rad/s de giro; comandos fuera de ese rango no están garantizados.
- Licencia: no disponible; deben aclararse los términos de uso y redistribución, especialmente porque el modelo base es de Pollen Robotics. Los modelos 3D del vídeo son CC BY-NC-SA 4.0 (no comercial).
- Uso en producción: al tratarse de un ajuste fino de un usuariо individual con 0 descargas y 0 likes, conviene validar en el hardware objetivo antes de cualquier despliegue, y mantener accesible la política original de Pollen para revertir desde la propia aplicación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cagataydev/microduck-walk
- Política base en Hugging Face: https://huggingface.co/pollen-robotics/microduck-training
- Checkpoint de partida: https://huggingface.co/pollen-robotics/microduck-training/tree/main/bundles/velstand/8l6w5drh_3998
- Proyecto MicroDuck de Pollen Robotics: https://github.com/pollen-robotics/microduck
- Aplicación Quack: https://github.com/cagataycali/quack-the-microduck
- Vídeo de demostración: https://huggingface.co/cagataydev/microduck-walk/resolve/main/media/walk.mp4
- Licencia de los modelos 3D del vídeo: https://creativecommons.org/licenses/by-nc-sa/4.0/
