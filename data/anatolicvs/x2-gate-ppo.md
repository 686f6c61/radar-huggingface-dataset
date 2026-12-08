# anatolicvs/x2-gate-ppo

## Resumen

X2 Gate PPO es una política de aprendizaje por refuerzo entrenada con PPO que controla un cuadricóptero Skydio X2 (modelo de MuJoCo Menagerie) para atravesar tres puertas en un entorno simulado. El modelo lo publica el usuario anatolicvs como parte del repositorio `intelligentmachinevision` y se distribuye en formato ONNX con los pesos del actor también en safetensors. No es un modelo de lenguaje: es un controlador de bajo nivel que emite empuje colectivo y velocidades angulares del cuerpo (CTBR) a 50 Hz.

La red es un perceptrón multicapa de 2 capas de 128 unidades con activación LeakyReLU (0,2), con 23.140 parámetros en total. Recibe un vector de observación de 46 dimensiones y devuelve una acción de 4 dimensiones en el rango [-1, 1]. El entrenamiento consta de dos fases: una etapa A sobre una pista nominal fija y una etapa B con pistas y condiciones aleatorizadas, sumando 100.024.320 pasos de política.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de control neuronal para vuelo de drones en simulación, con un test held-out de 256 episodios y comparación explícita frente a un controlador PID clásico. Es un artefacto de investigación, no un componente listo para producción ni para vuelo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas de 128 unidades, LeakyReLU 0,2; salida como media de una gaussiana |
| Parametros totales | 23.140 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observación de 46 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (exportado en ONNX float32) |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17) y safetensors |

## Arquitectura y entrenamiento

La política es un MLP pequeño (2 × 128, LeakyReLU 0,2) que implementa la media de una distribución gaussiana; el archivo publicado contiene únicamente el actor. La normalización de observaciones está embebida en el grafo ONNX. La observación tiene 46 dimensiones y la acción 4, correspondientes a empuje colectivo y velocidades angulares del cuerpo (CTBR), que un controlador de tasas y el mezclador del X2 convierten en cuatro empujes de rotor a 250 Hz. La política opera a 50 Hz.

El entrenamiento usa PPO en dos etapas: la etapa A sobre una pista nominal fija y la etapa B con pistas rotadas aleatorias y condiciones variables (masa, inercia, empuje, retardo de motor, arrastre de rotor, latencia, viento y ruido de sensor). En total se ejecutaron 100.024.320 pasos de política (50M por etapa, semilla 0). El simulador es MuJoCo 4.1.0 con el modelo Skydio X2 de MuJoCo Menagerie (commit `526cc49`). El autor documenta además un archivo `parity.json` con la diferencia máxima absoluta de acción entre PyTorch, onnxruntime y NumPy, lo que facilita verificar la exportación.

## Capacidades

- Control de vuelo de un cuadricóptero en simulación mediante empuje colectivo y velocidades angulares a 50 Hz.
- Seguimiento de trayectorias a través de tres puertas en pistas rotadas aleatoriamente.
- Robustez frente a variaciones de masa, inercia, empuje, retardo de motor, arrastre de rotor, latencia, viento y ruido de sensor dentro de los rangos de entrenamiento.
- Inferencia en CPU mediante onnxruntime (proveedor `CPUExecutionProvider`), sin necesidad de GPU.
- Exportación ONNX con dos variantes de lote (batch arbitrario y batch 1).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Banco de pruebas de control neuronal para vuelo de drones: usar la política como referencia frente a controladores clásicos (PID) en el mismo entorno MuJoCo, replicando el test held-out de 256 episodios.
- Investigación en robustez de políticas RL: evaluar cómo degrada el éxito al ampliar los rangos de viento, latencia o ruido de sensor más allá de los vistos en entrenamiento.
- Estudio de curriculum y fases de entrenamiento: el autor compara "A then B" frente a "B from scratch", lo que permite reproducir experimentos sobre el efecto del preentrenamiento en pista fija.
- Integración en pipelines de simulación a gran escala: al ser ONNX de 23.140 parámetros, se puede ejecutar en CPU en paralelo para barridos de hiperparámetros o evaluaciones masivas.
- Docencia y divulgación de RL aplicado a robótica: ejemplo completo y reproducible con código, configuración, especificación de E/S y test held-out.
- Base para transferencia sim-a-real en laboratorio: punto de partida para estudiar qué percepción adicional (estimación de esquinas de puerta) necesitaría un dron real, dado que la observación actual incluye las esquinas verdaderas con ruido.

## Benchmarks y rendimiento

Test held-out `heldout_v1` con 256 pistas rotadas aleatorias y condiciones aleatorizadas por episodio (intervalos de confianza al 95 %):

| Politica | Exito | Choque | Puertas pasadas (de 3) | Tiempo de vuelta (s) |
|---|---|---|---|---|
| Esta politica | 78,9 % [73,5; 83,5] | 21,1 % [16,5; 26,5] | 2,66 [2,56; 2,75] | 2,15 [2,12; 2,17] |
| Baseline PID | 40,2 % [34,4; 46,3] | 59,8 % [53,7; 65,6] | 2,00 | 4,91 |
| Solo A, en S_A (3 semillas) | 4,4 % [1,5; 7,4] | 95,6 % | 0,80 | 2,07 |
| Solo A, en S_A + S_B (3 semillas) | 5,2 % [0,6; 9,8] | 94,8 % | 0,77 | 1,97 |
| A luego B (3 semillas) | 78,0 % [76,0; 80,0] | 22,0 % | 2,67 | 2,18 |
| B desde cero (3 semillas) | 85,9 % [79,2; 92,7] | 14,1 % | 2,83 | 1,79 |
| B desde cero, en S_A (3 semillas) | 81,4 % [74,8; 88,0] | 18,6 % | 2,76 | 1,81 |

En la pista fija rotada sin perturbaciones (`nominal_fixed_v1`, episodio determinista) esta política choca tras 2 puertas; las políticas de la etapa A completan esa pista en 1,84–1,94 s. La diferencia "A luego B" menos "B desde cero" es de −7,9 puntos de éxito [−11,2; −4,7] (bootstrap emparejado).

## Requisitos de hardware

- VRAM estimada: despreciable; el modelo tiene 23.140 parámetros y se ejecuta en CPU con onnxruntime.
- GPU recomendadas: no necesarias; cualquier CPU moderna sirve. Una GPU solo aportaría ventaja en evaluaciones masivamente paralelas.
- Cabe en cualquier GPU de consumo y en entornos sin GPU.
- Opciones de despliegue: onnxruntime (proveedores CPU o CUDA), PyTorch cargando `model.safetensors`. No aplica llama.cpp, vLLM, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. A 50 Hz el presupuesto por paso es de 20 ms, holgado para un MLP de este tamaño en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / observacion | Rendimiento | Licencia |
|---|---|---|---|---|---|
| X2 Gate PPO | MLP PPO para cuadricóptero | 23.140 | obs. 46 dim, acción 4 dim | 78,9 % éxito en held-out | Apache-2.0 |
| Baseline PID (incluido en la model card) | Controlador clásico | no aplica | misma observación/acción | 40,2 % éxito | no disponible |
| Políticas "B desde cero" (mismo autor) | MLP PPO | no disponible | misma obs./acción | 85,9 % éxito | no disponible |

No se dispone de comparación con otras políticas RL públicas de control de cuadricópteros en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la política nunca ha volado un dron real. El modelo del X2 no incluye caída de tensión de batería, aerodinámica de hélice más allá del arrastre lineal ni sesgo de sensores.
- La observación contiene las esquinas verdaderas de las puertas con ruido; un dron real necesitaría un stack de percepción para obtenerlas.
- Fuera de rango: viento superior a 3 m/s y latencia superior a 40 ms no están cubiertos por el entrenamiento.
- Degradación en la pista nominal fija: choca tras 2 puertas, mientras que las políticas de la etapa A la completan; el entrenamiento con aleatorización no garantiza buen rendimiento en el caso nominal.
- La acción requiere el controlador de tasas y el mezclador de `physics.py` y los marcos de referencia de `x2_gate_env.py`; no es utilizable de forma aislada.
- Sin datos de sesgos, alucinación o multilingüismo: no aplica a este tipo de modelo.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de seguridad para aplicaciones físicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/x2-gate-ppo
- Repositorio de código: https://github.com/anatolicvs/intelligentmachinevision
- MuJoCo Menagerie (modelo Skydio X2, commit `526cc49`): https://github.com/google-deepmind/mujoco_menagerie
- MuJoCo 4.1.0: https://github.com/google-deepmind/mujoco
- Paper o blog del modelo: no disponible
