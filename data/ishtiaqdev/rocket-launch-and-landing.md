# Ishtiaqdev/Rocket-Launch-and-Landing

## Resumen

Rocket Launch and Landing es un conjunto de dos politicas neuronales (MLP) entrenadas para controlar la mision completa de un cohete de clase Falcon 9 en simulacion: la red `booster` gestiona el vuelo desde el despegue hasta el aterrizaje en la zona de alunizaje y la red `upper` lleva la etapa superior a orbita. Lo desarrolla Ishtiaq Ahmed (usuario Ishtiaqdev en Hugging Face) y se publica bajo licencia MIT con pesos en formato safetensors y una copia de los mismos pesos en JavaScript (`flight-policy.js`) para ejecutar la inferencia directamente en el navegador.

El modelo no es un LLM ni un modelo de vision: es una politica de control entrenada mediante imitation learning con DAgger a partir de un profesor clasico que no se distribuye. La relevancia practica reside en que demuestra control extremo a extremo sin guiado scriptado ni controlador de respaldo, con resultados declarados de 1.300/1.300 misiones held-out completadas y 399/400 aterrizajes exitosos tras un fallo forzado de motor en el simulador.

Las redes son pequenas: un MLP de 4 capas y 384 unidades con activacion SiLU y 52 entradas para el booster, y un MLP de 3 capas y 128 unidades con 26 entradas para la etapa superior. No hay informacion sobre parametros totales, longitud de contexto ni idiomas, ya que no aplican a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) para control; booster 4x384 con SiLU, upper 3x128 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`booster.safetensors`, `upper.safetensors`) y JavaScript (`flight-policy.js`) |

## Arquitectura y entrenamiento

Cada red es un perceptron multicapa denso. La red `booster` recibe 52 entradas y tiene 4 capas ocultas de 384 neuronas con activacion SiLU; la red `upper` recibe 26 entradas y tiene 3 capas de 128 neuronas. El orden de las entradas y la decodificacion de las salidas estan definidos en la funcion `neuralController` del archivo `frontend/index.html` del repositorio asociado.

El entrenamiento se realizo con DAgger (Dataset Aggregation), un algoritmo de imitation learning iterativo en el que la politica aprende de un profesor clasico que actua sobre los estados visitados por la propia politica. El profesor no se distribuye junto con los pesos. El simulador y el codigo de entrenamiento estan publicados en el repositorio `github.com/ishtiaq-ahmed-dev/rocket-mission-lab`. No se especifica el numero de episodios de entrenamiento, la composicion del dataset ni si hubo tecnicas adicionales como RL posterior o ajuste fino.

## Capacidades

- Control de vuelo completo del booster: desde el despegue hasta el aterrizaje en la zona de alunizaje, sin guiado scriptado.
- Control de la etapa superior hasta orbita.
- Tolerancia a perturbaciones: el modelo card indica que se variaron viento, empuje, arrastre y masa durante la evaluacion.
- Recuperacion ante fallo: 399/400 aterrizajes exitosos tras un fallo forzado de motor en el simulador.
- Inferencia en navegador mediante los mismos pesos en JavaScript (`flight-policy.js`).
- No dispone de capacidades de generacion de texto, codigo, vision, audio ni tool calling.

## Casos de uso

- Simulacion educativa de misiones de cohete: el modelo puede integrarse en un simulador web para mostrar como una politica neuronal aprende a aterrizar un booster, usando `flight-policy.js` para ejecutar la inferencia en el navegador sin backend.
- Investigacion en imitation learning: sirve como ejemplo reproducible de DAgger aplicado a control continuo con dos politicas coordinadas y un profesor clasico no distribuido.
- Benchmark de control robusto: los escenarios con viento, empuje, arrastre y masa variados permiten evaluar la robustez de politicas neuronales frente a incertidumbre de modelo.
- Estudio de recuperacion ante fallos: el escenario de fallo forzado de motor es un caso de prueba concreto para tecnicas de control tolerante a fallos.
- Base para transferencia a otros dominios de control: la arquitectura MLP pequena y el pipeline DAgger son reutilizables en problemas de control con estado continuo y acciones continuas.
- Demostracion de despliegue ligero: los pesos en JavaScript permiten prototipar inferencia de politicas de control en entornos web sin infraestructura de servidor.
- Comparacion de estrategias de control: puede usarse como referencia frente a controladores clasicos (PID, LQR, MPC) en el mismo simulador.

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| Misiones held-out | 1.300 / 1.300 |
| Aterrizaje tras fallo forzado de motor | 399 / 400 |
| Aterrizaje por defecto | 1,44 m/s, 1,4 m del centro de la plataforma |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a un modelo de control.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; las redes son MLP de 4x384 y 3x128 neuronas, por lo que caben en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (por ejemplo RTX 3060 o superior) es mas que suficiente, y la inferencia en CPU es viable.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: PyTorch para los pesos safetensors; JavaScript en navegador con `flight-policy.js`; integracion en el simulador del repositorio `rocket-mission-lab`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de control de cohetes entrenados con imitation learning publicados con pesos abiertos.

## Limitaciones y advertencias

- Es una simulacion de un vehiculo de clase Falcon 9 construida con datos publicos; no esta afiliada a SpaceX ni es software de vuelo.
- El profesor clasico utilizado en DAgger no se distribuye, lo que limita la reproducibilidad completa del entrenamiento.
- Los resultados (1.300/1.300, 399/400) son en simulacion; no hay evidencia de transferencia a hardware real.
- No se especifican sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a un modelo de control.
- La licencia MIT permite uso comercial, pero el modelo card advierte explicitamente que no es software de vuelo.

## Enlaces

- Hugging Face: https://huggingface.co/Ishtiaqdev/Rocket-Launch-and-Landing
- Repositorio del simulador y entrenamiento: https://github.com/ishtiaq-ahmed-dev/rocket-mission-lab
- Perfil del autor: https://github.com/ishtiaq-ahmed-dev
