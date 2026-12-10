# diasAiMaster/unitree-go2-walk-rough-isaaclab

## Resumen

`unitree-go2-walk-rough-isaaclab` es una política de locomoción para el robot cuadrúpedo Unitree Go2, entrenada con aprendizaje por refuerzo (PPO) para seguir comandos de velocidad y superar escalones y terreno irregular sin usar percepción exteroceptiva. La desarrolla el usuario diasAiMaster y se publica bajo licencia BSD-3-Clause. Su característica definitoria es que es "ciega": no emplea cámara, lidar ni mapa de altura, únicamente observa el estado propio del robot (posiciones y velocidades articulares e IMU).

El modelo resuelve el problema de la locomoción robusta en escaleras de hasta 12 cm y terreno irregular manteniendo un control de velocidad preciso, con un error medio de seguimiento de 0,17 m/s. Se entrenó en Isaac Lab 3.0 sobre el motor físico Newton (MuJoCo-Warp) con 4096 robots en paralelo durante 4000 iteraciones (unas 5 horas). Es relevante para quienes despliegan controladores de bajo coste computacional en robots reales, ya que la política exportada a ONNX es ligera y no requiere sensores adicionales.

La arquitectura del controlador es una MLP actor-critic de 512-256-128 con activaciones ELU, con 45 entradas y 12 salidas, que opera a 50 Hz. Aunque el repositorio figura con tamaño 0,0 GB y sin descargas ni likes, los artefactos publicados incluyen el checkpoint rsl_rl, la política exportada a ONNX y los YAML de configuración de entorno y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP actor-critic 512-256-128 (ELU), entrenada con PPO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación ONNX en FP32) |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoint rsl_rl (`model_3999.pt`), ONNX (`exported/policy.onnx` + `.data`), TorchScript (`exported/policy.pt`) |
| Entradas | 45: velocidad angular de la base (3), gravedad proyectada (3), comando de velocidad (3), posiciones articulares (12), velocidades articulares (12), última acción (12) |
| Salidas | 12: objetivos de posición articular, escala 0,25 respecto a la pose por defecto |
| Frecuencia de control | 50 Hz |
| Ganancias PD | 25 / 0,5 |
| Comandos de velocidad | Avance hasta 1,5 m/s, retroceso 1,0 m/s, lateral ±0,4 m/s, giro ±1,0 rad/s |

## Arquitectura y entrenamiento

La política es una red neuronal densa con capas de 512, 256 y 128 neuronas y activación ELU, entrenada mediante PPO con un esquema actor-critic. El actor se exporta de forma independiente para despliegue, de modo que la inferencia solo requiere evaluar la MLP sobre las 45 observaciones y aplicar los 12 objetivos articulares con control PD a 50 Hz. Esta estructura es intencionadamente ligera para permitir ejecución en tiempo real en la electrónica del robot.

El entrenamiento se realizó sobre la tarea propia `Unitree-Go2-Velocity-Rough`, construida sobre el repositorio `unitree_rl_lab`, en Isaac Lab 3.0 con el motor Newton (MuJoCo-Warp). El terreno de entrenamiento combina un 20 % de suelo plano con terreno irregular aleatorio, cajas y escaleras de subida y bajada de 2,5 a 12 cm, aplicando un currículo de terreno. Se simularon 4096 robots en paralelo durante 4000 iteraciones, con un coste aproximado de 5 horas en una NVIDIA GB10 (clase DGX Spark). No se documenta el uso de RLHF ni DPO, algo esperable en un modelo de control y no de lenguaje.

## Capacidades

- Seguimiento de comandos de velocidad: avance hasta 1,5 m/s, retroceso hasta 1,0 m/s, desplazamiento lateral de ±0,4 m/s y giro de ±1,0 rad/s.
- Locomoción en suelo plano con velocidades efectivas de 0,47, 0,99 y 1,51 m/s para comandos de 0,5, 1,0 y 1,5 m/s.
- Subida y bajada de escalones de hasta 12 cm en simulación, con buen rendimiento en bajadas de 4 a 12 cm y en subidas de 4 a 10 cm.
- Locomoción sobre terreno irregular, cajas y superficies aleatorias gracias al currículo de terreno del entrenamiento.
- Política ciega: funciona sin cámara, sin lidar y sin mapa de altura, dependiendo solo de propiocepción (articulaciones e IMU).
- Intercambiabilidad con la política de suelo plano del mismo autor (`unitree-go2-walk-flat-isaaclab`), ya que comparten interfaz de 45 entradas y 12 salidas.
- Exportación a ONNX y TorchScript para integración en controladores estilo Unitree.

## Casos de uso

- Locomoción básica en robot real: la política puede integrarse en un controlador de bajo nivel que traduzca comandos de velocidad del operador en objetivos articulares, al no requerir percepción exteroceptiva y ser una MLP ligera ejecutable a 50 Hz.
- Navegación en interiores con escalones moderados: adecuada para entornos con peldaños de hasta 12 cm, como oficinas o viviendas, donde el robot debe subir y bajar bordillos o escalones bajos sin sensores adicionales.
- Investigación en aprendizaje por refuerzo: sirve como referencia reproducible de entrenamiento PPO en Isaac Lab con Newton, con YAML de entorno y agente publicados para replicar o modificar el experimento.
- Base para comparativas de políticas ciegas frente a políticas con percepción: permite evaluar el coste de prescindir de cámara o lidar en tareas de escaleras y terreno irregular.
- Despliegue en plataformas con recursos limitados: al exportarse a ONNX, puede ejecutarse en hardware embebido sin GPU dedicada, reduciendo el coste del sistema de control.
- Pruebas de robustez en simulación: útil para validar controladores y pipelines de simulación a realidad antes de transferir a hardware, dado el volumen de datos de simulación (4096 robots, 4000 iteraciones).
- Sustitución modular en controladores existentes: al compartir interfaz con la política de suelo plano, puede intercambiarse en un mismo controlador según el terreno previsto.

## Benchmarks y rendimiento

Resultados en simulación (Isaac Lab, Newton), 40 robots por prueba, un intento de 20 s cada uno, escaleras de cinco peldaños:

| Escalones | 0,5 m/s | 1,0 m/s | 1,5 m/s |
|---|---|---|---|
| Bajada 4–12 cm | 40 de 40 | 40 de 40 | 40 de 40 |
| Subida 4–10 cm | 37–40 de 40 | 37–40 de 40 | 37–40 de 40 |
| Subida 12 cm | 17 de 40 | 35 de 40 | 32 de 40 |

Datos adicionales declarados por el autor: error medio de seguimiento de velocidad de 0,17 m/s y entre un 1 y un 2 % de caídas durante el entrenamiento. Los escalones de 16 cm o más quedan fuera del alcance de esta política ciega.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, al tratarse de una MLP de 512-256-128; el modelo es exportable a ONNX y ejecutable en CPU.
- GPU recomendadas: no requiere GPU para inferencia; para reentrenamiento se empleó una NVIDIA GB10 (clase DGX Spark) durante unas 5 horas.
- Cabe en cualquier GPU de consumo e incluso en hardware embebido; no se especifican requisitos mínimos.
- Opciones de despliegue: ONNX Runtime, TorchScript, o integración directa en el controlador del robot mediante los YAML de despliegue (`params/deploy.yaml`).
- Latencia y throughput: control a 50 Hz; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Percepción | Escalones máx. | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unitree-go2-walk-rough-isaaclab | Política PPO, MLP 512-256-128 | Ciega (propiocepción) | 12 cm (parcial) | BSD-3-Clause | Hugging Face |
| unitree-go2-walk-flat-isaaclab | Política PPO, misma interfaz | Ciega (propiocepción) | No documentado (suelo plano) | BSD-3-Clause | Hugging Face |
| Políticas con percepción (cámara/lidar) | Varía | Exteroceptiva | Mayor, típicamente | Varía | Varía |

La comparativa con políticas con percepción no puede cuantificarse con los datos disponibles; no se dispone de benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo probada en simulación: no se ha validado en un Go2 real, por lo que la transferencia a hardware no está garantizada.
- Política ciega: sin cámara, lidar ni mapa de altura, no puede anticipar obstáculos ni escalones altos; los peldaños de 16 cm o más (la mayoría de escaleras reales) quedan fuera de su alcance.
- Rendimiento limitado en subidas de 12 cm: solo 17 de 40 intentos a 0,5 m/s, frente a 35 y 32 a 1,0 y 1,5 m/s.
- Tasa de caídas del 1–2 % durante el entrenamiento, que puede afectar a la fiabilidad en producción.
- Sin datos de sesgos ni alucinación por no ser un modelo generativo; el riesgo principal es el fallo de locomoción.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin garantías; conviene revisar los términos exactos antes de desplegar.
- Repositorio sin descargas ni likes y de tamaño 0,0 GB según la ficha, lo que puede indicar artefactos no verificados o incompletos.

## Enlaces

- Hugging Face: https://huggingface.co/diasAiMaster/unitree-go2-walk-rough-isaaclab
- Política de suelo plano del mismo autor: https://huggingface.co/diasAiMaster/unitree-go2-walk-flat-isaaclab
- Repositorio base de entrenamiento: https://github.com/unitreerobotics/unitree_rl_lab
