# anatolicvs/r2s-kitchen-learner-comparison

## Resumen
`anatolicvs/r2s-kitchen-learner-comparison` es un repositorio de artefactos de aprendizaje por refuerzo que recoge 16 políticas para una tarea de manipulacion robotica: la pinza del brazo OpenArm 2.0 debe levantar una lata de una mesa reconstruida a partir de fotografias de una cocina real (entorno Eyeful Tower). El autor, `anatolicvs`, compara cuatro variantes de aprendizaje (PPO, PPO con parada temprana por limite de KL, SAC y TD3) con cuatro semillas cada una, asi que hay 16 políticas finales entrenadas con el mismo presupuesto: una hora en una NVIDIA H200.

El problema que aborda es metodologico, no de producto: evaluar la reproducibilidad y la robustez de los algoritmos de RL libre de politicas en una tarea de manipulacion con una sola semilla barata, midiendo no solo la tasa de exito en condiciones nominales, sino tambien la caida de rendimiento al reducir el rozamiento de los dedos (de 1,0 a 0,05). El modelo observable es una red de politica de 3 capas (512, 256 y 128 unidades) que recibe un vector de 61 numeros y devuelve una accion de 8 dimensiones; no es un modelo de lenguaje, portanto no tiene contexto, parametros en miles de millones ni capacidades multilingues.

Su relevancia ahora es de utilidad practica para investigadores que necesitan una referencia publica, reproducible y ligera (34 MB en total) que demuestre que SAC y TD3 alcanzan el 94 % de exito durante el entrenamiento pero pierden la politica aprendida al final, mientras que PPO mantiene tasas altas en la mayoria de semillas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Redes de politica y valor MLP de 3 capas (512, 256 y 128 unidades); aprendizaje por refuerzo con PPO, SAC y TD3 |
| Parametros totales | No disponible (cada `policy.pt` ocupa aproximadamente 815-820 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de 61 numeros y salida de 8 numeros) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `policy.pt` (pickle de PyTorch, requiere la clase `Policy` de `real2sim2real/rl_bench/learners.py`) |

## Arquitectura y entrenamiento
Cada politica es una red neuronal de perceptron multicapa con capas de 512, 256 y 128 unidades, entrenada con factor de descuento 0,98. La observacion agrupa 61 escalares: posiciones de articulaciones, estado de la mano, pose del objeto y reloj temporal; la accion son 8 numeros que representan cambios en los objetivos de 7 articulaciones y del dedo. La evaluacion se hace con 200 posiciones nuevas de la lata por semilla en el entorno MuJoCo en C, separado del simulador de entrenamiento.

El entrenamiento se ejecuto en MuJoCo Warp con 8.192 copias del escenario para PPO y 1.024 copias para SAC y TD3, con un curriculum de 20 niveles de dificultad. En una hora de H200 el presupuesto se traduce en 164 millones de pasos para PPO, 150 millones para PPO con parada temprana por KL, 48 millones para TD3 y 41 millones para SAC. En la tabla comparativa, con rozamiento de dedos 1,0, PPO y PPO con limite de KL aciertan 200 de 200 en las cuatro semillas; TD3 hace 0, 200, 200 y 0, y SAC 200, 0, 0 y 0. Con rozamiento 0,05 el rendimiento se degrada de forma desigual: PPO puntua 4, 200, 200 y 200; PPO con limite de KL 200, 36, 27 y 68; TD3 0, 64, 8 y 0; y SAC 0, 0, 0 y 0. Un guion sin aprendizaje logra 182, 188 y 188 en los tres valores de rozamiento.

## Capacidades
- Generacion de acciones de control de 8 dimensiones para el brazo OpenArm 2.0 (objetivos de articulaciones y del dedo).
- Percepcion directa de la pose del objeto desde el simulador (no desde camara).
- Levantamiento de una lata en una mesa reconstruida de cocina real, evaluado en 200 posiciones nuevas por semilla.
- Adaptacion bajo cambio de rozamiento de dedos (1,0, 0,1 y 0,05) sin reentrenamiento.
- Comparacion reproducible de PPO, PPO con parada por KL, SAC y TD3 bajo el mismo presupuesto de computo.
- Trazabilidad mediante `backup.json` con el hash SHA-256 de los 274 archivos del repositorio.
- No soporta generacion de texto, razonamiento simbolico, tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Evaluacion de algoritmos de RL en manipulacion: usar las 16 politicas como linea base para medir varianza entre semillas con un presupuesto fijo de una hora de H200.
- Reproduccion de resultados academicos: ejecutar `real2sim2real.rl_bench.evaluate` con las rutas `bench/ppo_seed0`, `bench/td3_seed0`, etc. para verificar las tasas de exito publicadas.
- Estudio de olvido o desestabilizacion en RL libre de politicas: comparar `curve.json` (exito durante el entrenamiento) con el resultado de las politicas finales para SAC y TD3.
- Diseno de pruebas de robustez al parametro fisico: ajustar el rozamiento de los dedos entre 1,0, 0,1 y 0,05 para estudiar la sensibilidad de politicas entrenadas en simulacion.
- Docencia y formacion: usar el escenario `scene_demo_26351505/robot` (20,9 MB, 225 archivos) como ejemplo ejecutable de real2sim con MuJoCo.
- Integracion en pipelines de investigacion: los archivos `results/rl_bench.json` y `bench/*/run.json` permiten agregar automaticamente metricas de entrenamiento y evaluacion.
- Analisis de infraestructura: y comparar el coste de muestreo masivo en MuJoCo Warp (8.192 copias para PPO frente a 1.024 para SAC y TD3) en una H200.

## Benchmarks y rendimiento
Resultados de levantamiento de la lata en 200 posiciones nuevas, expresados como aciertos por semilla en el orden 0, 1, 2 y 3:

| Aprendiz | Rozamiento 1,0 | Rozamiento 0,1 | Rozamiento 0,05 | Pasos en una hora (media) |
|---|---|---|---|---|
| PPO | 200, 200, 200, 200 | 200, 200, 200, 200 | 4, 200, 200, 200 | 164 millones |
| PPO con parada por KL | 200, 200, 200, 200 | 200, 200, 200, 200 | 200, 36, 27, 68 | 150 millones |
| TD3 | 0, 200, 200, 0 | 0, 200, 200, 0 | 0, 64, 8, 0 | 48 millones |
| SAC | 200, 0, 0, 0 | 200, 0, 0, 0 | 0, 0, 0, 0 | 41 millones |
| Guion, sin aprendizaje | 182 | 188 | 188 | No disponible |

Se indica tambien que todas las ejecuciones alcanzaron al menos el 94 % de exito en algun momento del entrenamiento (`curve.json`), pero la evaluacion toma la politica final y no la mejor. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de artefacto.

## Requisitos de hardware
- Inferencia en MuJoCo en C; cada `policy.pt` ocupa aproximadamente 815-820 KB, de modo que las 16 politicas caben en CPU y en cualquier GPU consumer, aunque el repositorio no publica requisitos minimos de GPU.
- Entrenamiento: una NVIDIA H200 por ejecucion durante una hora, con MuJoCo Warp configurado a 8.192 copias para PPO y 1.024 para SAC y TD3.
- No se documentan requisitos de VRAM para inferencia ni latencia o throughput medidos.
- Opciones de despliegue: ejecucion via `python -m real2sim2real.rl_bench.evaluate` desde el repositorio `real2sim2real/rl_bench` (SO, PyTorch, MuJoCo y NumPy). No se mencionan vLLM, llama.cpp o Ollama, que no aplican.

## Comparativa con modelos similares
| Modelo comparado | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/r2s-kitchen-learner-comparison` | No disponible (politicas de 815-820 KB) | No aplica | 200/200 con PPO en rozamiento 1,0 en 4 semillas | Apache-2.0 | Hugging Face |
| Modelos alternativos de RL para manipulacion | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion proporcionada modelos comparables publicados con la misma tarea, el mismo brazo OpenArm 2.0 y el mismo presupuesto de una hora.

## Limitaciones y advertencias
- Solo simulacion: ningun brazo real participo en el entrenamiento ni en la evaluacion.
- Un unico escenario y un unico objeto; no hay pruebas de que las politicas generalicen a otra cocina o a otra pieza.
- La politica recibe la pose exacta del objeto desde el simulador, no estimada por camara, por lo que no es directamente trasladable a un sistema real con vision.
- Cuatro semillas son pocas; la dispersion entre semillas es alta y la propia tabla del autor lo muestra.
- El presupuesto de una hora de la misma GPU hace que cada algoritmo vea numeros de pasos distintos; un entrenamiento mas largo puede cambiar el orden.
- No se eligio la mejor politica de SAC ni de TD3: guardar la mejor del entrenamiento daria puntuaciones mas altas.
- `policy.pt` es un archivo pickle de PyTorch; debe cargarse solo desde fuentes de confianza y con la clase `Policy` del repositorio de codigo.
- No se dispone de informacion sobre sesgos, alucinacion o restricciones de idioma, porque el artefacto no es un modelo de lenguaje.

## Enlaces
- Hugging Face: https://huggingface.co/anatolicvs/r2s-kitchen-learner-comparison
- Repositorio de codigo (`real2sim2real/rl_bench`): https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real/rl_bench
- Escena y fotos de cocina Eyeful Tower (MIT): https://github.com/facebookresearch/EyefulTower
- OpenArm 2.0 MJCF y mallas (Apache-2.0): https://github.com/enactic/openarm_mujoco
- MuJoCo y MuJoCo Warp (Apache-2.0): https://github.com/google-deepmind/mujoco_warp
