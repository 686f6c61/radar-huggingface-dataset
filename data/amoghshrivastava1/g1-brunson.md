# AmoghShrivastava1/g1-brunson

## Resumen

G1 Brunson es un controlador de cuerpo completo para el robot humanoide Unitree G1 (29 articulaciones) que ejecuta una tarea de dribbling de baloncesto entre las piernas. Lo desarrolla Amogh Shrivastava (publicado bajo el identificador AmoghShrivastava1) y se distribuye con licencia MIT. El modelo resuelve un problema concreto de robótica de locomoción y manipulación: coordinar el cuerpo completo de un humanoide para botar un balón de talla 7 alternando manos a través del hueco entre los pies, manteniendo el equilibrio dinámico.

La relevancia técnica reside en que la política se entrena con PPO en MuJoCo MJX mediante Brax, y la percepción del balón proviene exclusivamente de la cámara de la cabeza del propio robot, con un módulo de visión basado en profundidad, respaldo por color y un tracker de Kalman. Esto lo convierte en una demostración de sim2real con percepción en el bucle, no solo una política ciega con estado privilegiado.

El repositorio ocupa 0,1 GB e incluye pesos en NumPy y ONNX, checkpoint de Brax PPO para fine-tuning, entorno MJX, scripts de evaluación y evidencias de seguridad. No es un modelo de lenguaje: es una política de reinforcement learning con observaciones de 115 dimensiones y acciones de 29 articulaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política entrenada con PPO en Brax sobre entorno MuJoCo MJX; entrada obs[N,115], salida action[N,29] |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación por paso de control con estado (giroscopio, gravedad, posiciones y velocidades articulares, posición relativa del balón, cue, objetivos de postura) |
| Tipos de cuantizacion | no disponible; pesos en NumPy (.npz) y ONNX |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | policy_weights.npz (NumPy), policy.onnx (ONNX), checkpoints/g1_brunson_params.pkl (Brax PPO) |

## Arquitectura y entrenamiento

La política es una red neuronal feedforward cuya interfaz está documentada en el fichero arena-policy.json: recibe un vector de observación de 115 dimensiones y emite 29 objetivos articulares. El entrenamiento se realiza con PPO implementado en Brax, ejecutando el entorno dribble_env.py sobre MuJoCo MJX. El checkpoint g1_brunson_params.pkl permite reanudar el entrenamiento con train.py --restore.

La innovación principal es la integración de percepción en el bucle: vision.py implementa detección del balón priorizando profundidad, con respaldo por color y un tracker de Kalman que predice la posición cuando el balón queda oculto. Los resultados reportados son 97 % de detección, 2 mm de error de detección y 4 mm de error del tracker. La edición Arena se entrenó incorporando como coste cada límite del cribado de seguridad de HIM Arena, con 10 iteraciones del solver de contactos, arranque con ambas plantas en el suelo y la mayoría de episodios de práctica sin devolver el balón perdido, además de recortar las lecturas del balón al rango visto en entrenamiento.

## Capacidades

- Control de cuerpo completo de un Unitree G1 estándar de 29 articulaciones con manos de goma.
- Dribbling entre las piernas con un balón de baloncesto de talla 7 reglamentaria, alternando de mano izquierda a derecha y viceversa.
- Un bote por cada crossover a través del hueco entre los pies, con ritmo de un bote cada 0,31 s y altura máxima de 0,39 m.
- Percepción del balón mediante la cámara de la cabeza del robot: flujo de color, flujo de profundidad, máscara de píxeles ajenos al cuerpo y ajuste de esfera con tracker.
- Detección robusta con 97 % de acierto y predicción del tracker cuando el balón está oculto.
- Ejecución de la política sin JAX en tiempo de ejecución, usando los pesos NumPy o el modelo ONNX.
- Interfaz de control simple mediante Policy.act(obs) con bookkeeping de cues en DribbleTracker.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en sim2real de humanoides: la política sirve como referencia reproducible para estudiar transferencia de simulación a hardware, con receta de entrenamiento y guía de despliegue incluidas en el repositorio.
- Benchmark de control whole-body: los 12 episodios de 20 s con semillas fijas y el control do-nothing permiten comparar nuevas políticas contra una línea base cuantificada (44,3 crossovers frente a 0,0).
- Desarrollo de módulos de percepción robótica: vision.py y los vídeos de percepción (color, profundidad, máscara, detección) permiten evaluar y sustituir el pipeline de detección por alternativas propias manteniendo el resto del sistema.
- Validación de seguridad en simulador: los ficheros SAFETY.md y evaluation/safety.json documentan topes articulares, saturación de par, velocidades, inclinación y caídas, útiles para diseñar cribados de seguridad antes de probar hardware.
- Integración en pipelines ONNX: policy.onnx con contrato de observación/acción permite desplegar la política en runtimes de inferencia estándar o en entornos de competición como HIM Arena.
- Docencia y divulgación en RL: el sitio interactivo con replay 3D y fotogramas de la cámara de la cabeza facilita explicar PPO, MJX y percepción en el bucle con un caso visualmente atractivo.
- Fine-tuning con Brax: el checkpoint PPO permite reanudar el entrenamiento para adaptar la política a variantes de robot, balón o settings de motor.

## Benchmarks y rendimiento

| 12 episodios x 20 s | G1 Brunson | Control do-nothing |
|---|---|---|
| Crossovers entre piernas | 44,3 | 0,0 |
| Crossovers encadenados | 37,6 | 0,0 |
| Recepciones de la mano receptora | 40,8 | 0,0 |
| Contactos mano-balón | 49,5 | 0,2 |
| Balón reemplazado (rodó o se detuvo) | 5,3 | 2,3 |
| Caídas durante el episodio | 0 / 12 | 12 / 12 |
| Episodios con >= 6 crossovers y sin caída | 12 / 12 | 0 / 12 |

| Cámara en el bucle (6 episodios x 20 s) | Valor |
|---|---|
| Crossovers | 41,8 |
| Crossovers encadenados | 35,5 |
| Caídas | 0 |
| Detección del balón | 95 % de fotogramas |
| Error de detección | 2 mm |
| Error del tracker | 4 mm |

| Edición Arena | Valor |
|---|---|
| Cribado de seguridad HIM Arena (MuJoCo 3.3.7, 36 episodios) | 36 de 36 limpios |
| Crossovers por 20 s (simulador de entrenamiento, balón devuelto al perderse) | 17,0 |

## Requisitos de hardware

- Inferencia de la política: al ser una red de 115 a 29 dimensiones con pesos NumPy u ONNX, el coste computacional es mínimo; no se publican requisitos de VRAM y probablemente no requiere GPU para ejecutar Policy.act.
- Evaluación completa en MJX: el propio autor indica que la evaluación de 12 episodios se ejecuta en un portátil en unos 5 minutos, con pip install -r requirements-train.txt.
- GPU recomendadas: no disponibles de forma explícita; el entrenamiento con Brax/MJX se beneficia de GPU NVIDIA con soporte JAX, pero no se documentan modelos concretos.
- Cabe en GPU consumer: sí para inferencia de la política; para entrenamiento y evaluación MJX se recomienda GPU dedicada, sin cifras publicadas.
- Opciones de despliegue: Python con NumPy, ONNX Runtime mediante policy.onnx, y Brax/MuJoCo MJX para simulación y fine-tuning.
- Latencia y throughput: no disponibles; el control opera a pasos discretos con un ritmo de bote de 0,31 s, pero no se publica la frecuencia de control ni el throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Robot | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G1 Brunson | Política RL (PPO/Brax) | Unitree G1 (29 articulaciones) | Dribbling entre piernas con percepción por cámara de cabeza | MIT | Hugging Face y GitHub |
| Políticas humanoides whole-body genéricas | Política RL | Humanoides diversos | Locomoción y manipulación general | variable | no disponible comparación numérica en la información proporcionada |
| Controladores clásicos de dribbling | Control basado en modelo | no especificado | Dribbling de balón | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer una comparación numérica con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado y validado únicamente en simulación (MuJoCo MJX); el propio autor indica que no está listo para hardware.
- La edición principal usa los settings de motor de despliegue de Unitree en simulación, pero no se ha probado en un robot físico.
- La tarea está acotada a un balón de talla 7 y a la postura y geometría del Unitree G1 de 29 articulaciones; no generaliza a otros robots o tamaños de balón sin reentrenamiento.
- La percepción depende de la cámara de la cabeza y del tracker de Kalman; cuando el balón se oculta, la política opera con predicciones que pueden acumular error.
- En la edición principal el balón se devuelve al perderse en la mayoría de episodios de entrenamiento, lo que puede enmascarar fallos de recuperación; la edición Arena corrige parcialmente esto y baja a 17,0 crossovers por 20 s.
- Riesgo de sobreajuste a las semillas y condiciones de evaluación fijas (12 episodios de 20 s); no se publican evaluaciones con perturbaciones externas, cambios de iluminación o superficies distintas.
- No es un modelo de lenguaje: no tiene sesgos lingüísticos, alucinaciones textuales ni capacidades de razonamiento simbólico; los riesgos son de control físico (caídas, saturación de par, colisiones).
- Licencia MIT permite uso comercial, pero la ausencia de validación en hardware traslada toda la responsabilidad de seguridad al integrador.

## Enlaces

- Hugging Face: https://huggingface.co/AmoghShrivastava1/g1-brunson
- Sitio interactivo con replay 3D y cámara de cabeza: https://dribble.tenacelabs.com
- Repositorio GitHub con código, receta de entrenamiento y guía de despliegue: https://github.com/AmoghShrivastava/g1-brunson
- Entrada en HIM Arena: https://arena.himrobotics.com/uploads/source_a1a943e9badf36278d4e
- Listado de la edición Arena: https://arena.himrobotics.com/uploads/source_8f9737bb56084365b887
- Vídeo de demostración: https://huggingface.co/AmoghShrivastava1/g1-brunson/resolve/main/demo.mp4
- Vídeo compuesto de percepción: https://huggingface.co/AmoghShrivastava1/g1-brunson/resolve/main/perception/perception_composite.mp4
