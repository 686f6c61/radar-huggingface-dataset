# appssy3/connectailab-rl-solo-build-H-MicroDuck-100k

## Resumen

MicroDuck-100k es un checkpoint de aprendizaje por refuerzo (PPO) para el control de locomoción de un robot bípedo denominado MicroDuck, desarrollado por ConnectAI Lab dentro de su serie SoloBuild. No se trata de un modelo de lenguaje ni de un transformer generativo: es una política neuronal (actor-critic) entrenada en el simulador físico MuJoCo para que un robot de dos patas con pies planos aprenda a mantenerse erguido y a caminar hacia delante. El autor reporta más de 10.750 iteraciones de entrenamiento (con hasta 17.500 en el checkpoint de equilibrio) y lo describe como «más de mil millones de intentos» de caída y recuperación.

El modelo resuelve el problema clásico de control de locomoción bípeda: mantener una velocidad de avance objetivo (1,2 m/s) minimizando la oscilación lateral, el gasto de par motor y el impacto de contacto, con capacidad de recuperación ante empujones aleatorios. Es relevante para quienes trabajan en sim2real y robótica de bajo coste, porque se distribuye tanto en PyTorch (`.pt`) como en ONNX (`.onnx`) para inferencia ligera en tiempo real, con un bucle de control a 50 Hz.

Arquitectura MLP de tres capas [256, 256, 128] para política y valor, acción continua de par, licencia declarada MIT en la model card (aunque el campo de licencia del repositorio aparece como no disponible). El repositorio tiene un tamaño declarado de 0,0 GB, lo que sugiere que los pesos podrían no estar efectivamente alojados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP actor-critic (política [256, 256, 128] y valor [256, 256, 128]) para PPO con espacio de acciones continuo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en fp32 PyTorch y ONNX) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | MIT según la model card; el campo de licencia del repositorio figura como no disponible |
| Formato de pesos | `.pt` (PyTorch) y `.onnx` (ONNX Runtime) |

## Arquitectura y entrenamiento

La política es una red MLP de tres capas ocultas [256, 256, 128] que produce la media y desviación de una distribución gaussiana sobre acciones de par continuo; el crítico es otra MLP de la misma topología que estima el valor de estado. Se entrena con PPO con recorte (clip ratio 0,2), factor de descuento 0,99, GAE con lambda 0,95, Adam con tasa de aprendizaje 3e-4 y decaimiento lineal. El bucle de control opera a 50 Hz (0,02 s), pensado para servocontrol de baja latencia.

El entrenamiento se realiza en MuJoCo con pies planos (calzado, sin ruedas) y una función de recompensa multiobjetivo: velocidad de avance (objetivo 1,2 m/s), penalización de velocidad lateral, recompensa de supervivencia, penalización cuadrática del par motor y recompensa por recuperación tras empujones aleatorios. La model card menciona dos checkpoints principales: `duck_walk_10750.pt` (10.750 iteraciones, con normalizador de observaciones) y `duck_velstand_17500.pt` (17.500 iteraciones, equilibrio y recuperación ante fuerzas externas), además de dos exportaciones ONNX (`alpha_walking.onnx` y `alpha_stand.onnx`). No se detalla el número exacto de tokens ni de muestras, ni la composición del dataset (no aplica en el sentido de LLM), ni si hubo fases de ajuste fino adicionales.

## Capacidades

- Locomoción bípeda hacia delante a velocidad objetivo de 1,2 m/s sobre pies planos con fricción de contacto estándar.
- Mantenimiento de postura erguida y equilibrio estático mediante el checkpoint `alpha_stand.onnx`.
- Recuperación de la postura tras perturbaciones externas (empujones) gracias a la recompensa de resistencia y restauración.
- Minimización de oscilación lateral y de gasto de par para reducir calentamiento de actuadores.
- Inferencia en tiempo real a 50 Hz mediante ONNX Runtime, apta para despliegue sim2real.
- Control continuo de par en las articulaciones (no discreto), con política gaussiana.
- No soporta tool calling, agentes multi-paso, visión, audio ni capacidades multilingües: es un controlador de robot, no un modelo fundacional.

## Casos de uso

- Control de locomoción de un robot bípedo de bajo coste: la política ONNX se ejecuta a 50 Hz en un microcontrolador o SBC para generar consignas de par en cada articulación, sustituyendo controladores analíticos por una política aprendida.
- Investigación en sim2real: el par de checkpoints (caminar y mantenerse erguido) permite estudiar la transferencia de MuJoCo a hardware real y medir la brecha de dominio.
- Pruebas de robustez ante perturbaciones: el checkpoint `duck_velstand_17500.pt` sirve para evaluar la recuperación ante empujones laterales y frontales en banco de pruebas.
- Benchmarking de algoritmos de RL: al publicar hiperparámetros y recompensa, se puede reproducir el entrenamiento y comparar PPO frente a SAC o TD3 en la misma tarea.
- Educación y divulgación en robótica: los archivos `replay.mp4` y el canal de YouTube permiten ilustrar el proceso de entrenamiento y los fallos intermedios.
- Prototipado rápido de políticas de marcha: la exportación ONNX facilita integrar el controlador en simuladores o gemelos digitales sin dependencia de PyTorch.
- Validación de funciones de recompensa: el diseño multiobjetivo documentado sirve como plantilla para experimentar con pesos y términos de penalización en otras plataformas bípedas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de recompensa final, distancia recorrida, tasa de caídas ni comparación con líneas base.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, coherente con una MLP de tres capas; no se dispone de cifra exacta al no publicarse el número de parámetros.
- GPU recomendadas: no es necesaria GPU; una CPU moderna basta para inferencia ONNX a 50 Hz. Para entrenamiento, cualquier GPU consumer reciente (RTX 3060 o superior) es suficiente por el tamaño reducido de la red.
- Cabe en GPU consumer: sí, con amplio margen; también en SBC tipo Raspberry Pi o Jetson Nano para el bucle de control.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor), PyTorch nativo para reevaluación o reentrenamiento, y MuJoCo para simulación.
- Latencia y throughput estimados: el bucle de control está fijado a 50 Hz (20 ms por paso); no se publican cifras de latencia real por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|
| MicroDuck-100k (este) | Política PPO MLP para bípedo con pies planos | MuJoCo | MIT según model card | Pesos `.pt` y `.onnx`; repositorio de 0,0 GB |
| Políticas de locomoción de MuJoCo Playground / Gymnasium | Políticas RL de referencia para humanoides y cuadrúpedos | MuJoCo | MIT/Apache según el proyecto | Públicas en repositorios de referencia |
| Isaac Lab / legged_gym | Entornos y políticas para locomoción con PPO | Isaac Sim | BSD-3 | Públicas en GitHub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada; la comparación se limita a tipo de tarea, entorno y licencia.

## Limitaciones y advertencias

- El repositorio declara un tamaño de 0,0 GB, por lo que conviene verificar que los pesos `.pt` y `.onnx` estén realmente disponibles antes de integrarlos.
- La licencia figura como MIT en la model card, pero el campo de licencia del repositorio aparece como no disponible; conviene confirmar los términos antes de uso comercial.
- El modelo está entrenado exclusivamente en simulación (MuJoCo) con pies planos; el rendimiento en hardware real puede degradarse por dinámicas no modeladas, latencias de servo y fricción distinta.
- La velocidad objetivo (1,2 m/s) y la morfología están fijadas al robot MicroDuck; no es directamente transferible a otras plataformas sin reentrenamiento.
- No hay métricas publicadas de robustez, tasa de caídas ni varianza entre semillas, lo que dificulta evaluar la fiabilidad en producción.
- Al ser una política de RL, puede presentar comportamientos no deseados fuera de la distribución de observaciones de entrenamiento (por ejemplo, ante terrenos irregulares o cargas externas no vistas).
- No dispone de capacidades de lenguaje, visión ni razonamiento simbólico; no debe presentarse como un modelo fundacional.

## Enlaces

- Hugging Face: https://huggingface.co/appssy3/connectailab-rl-solo-build-H-MicroDuck-100k
- Hub de desarrollo del autor: https://appssy3-art.github.io/solo-build-studio/
- Canal de YouTube: https://www.youtube.com/@solobuild.studio
