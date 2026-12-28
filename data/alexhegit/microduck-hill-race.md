# alexhegit/microduck-hill-race

## Resumen
`alexhegit/microduck-hill-race` es una política de control de locomoción para el robot caminante Microduck, entrenada con PPO en MuJoCo sobre una escena de ascenso con inclinación gravitatoria de 8 grados (entorno `hill-climb-1m5` de Microduck Arena). El modelo no es un LLM: es un controlador que recibe 61 observaciones y emite 14 consignas de posición articular a 50 Hz, empaquetado en un único fichero ONNX (`policy.onnx`).

Lo publica el usuario `alexhegit` y se trata de un espejo de la copia mantenida en el repositorio `alexhegit/microduck-policies` (variante `hill-race-xl330-unilab-v2`), con el mismo SHA-256. Resulta relevante para quien necesite un baseline reproducible de control robótico de bajo nivel en formato ONNX, con una latencia de bucle acotada (50 Hz) y licencia Apache 2.0.

El entrenamiento parte de la marcha `sprint_race_straight` reanudada durante 2000 iteraciones (modelo 14249), con comandos de 1,2 a 1,8 remapeados desde el rango 0,15-1,0 de Arena. El autor reporta un tiempo de 1,409 s con 5 aciertos sobre 5 (5/5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal generada por PPO (arquitectura interna no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; interfaz fija de 61 observaciones por paso |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX, precision no declarada) |
| Idiomas soportados | no aplica (modelo de control robótico, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

Datos adicionales de la ficha: pipeline `robotics`, etiquetas `onnx`, `microduck-policy`, `robotics`, `region:us`; repositorio de 0,0 GB; creado el 2026-12-02 y actualizado el 2026-12-27; 0 descargas y 0 likes.

## Arquitectura y entrenamiento
El controlador se ha entrenado con reinforcement learning (PPO) mediante el proyecto `microduck_rl_unilab` sobre simulador MuJoCo. La política parte de un entrenamiento previo de marcha denominado `sprint_race_straight`, que se reanuda durante 2000 iteraciones adicionales en una escena de ascenso con inclinación de la gravedad de 8 grados (`hill-climb-1m5`). El checkpoint publicado corresponde al modelo 14249.

El espacio de acción y observación es fijo: 61 entradas de observación y 14 salidas interpretadas como consignas de posición articular, ejecutadas a 50 Hz. Los comandos de velocidad se remapean desde el rango 0,15-1,0 del entorno Arena a un rango de 1,2-1,8. El entrenamiento se ejecutó en una GPU AMD con software ROCm; la model card no detalla la topología de red, el número de parámetros ni la composición del conjunto de entrenamiento más allá de la escena indicada.

## Capacidades
- Control de marcha para el robot caminante Microduck sobre terrenos con pendiente (inclinación gravitatoria de 8 grados).
- Ejecución de comandos de velocidad remapeados en el intervalo 1,2-1,8.
- Interfaz determinista de 61 observaciones a 14 consignas de posición articular a 50 Hz.
- Exportación en ONNX, lo que permite inferencia sin dependencias del framework de entrenamiento.
- Carga ligera: el repositorio ocupa 0,0 GB.
- No incluye capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multimodal.

## Casos de uso
- Evaluación comparativa de políticas en Microduck Arena: cargar `policy.onnx` como entrada de la competición `hill-climb-1m5` y medir tiempo de ascenso frente a otras entradas (el autor reporta 1,409 s con 5/5).
- Baseline para experimentos de RL en robótica: replicar el entrenamiento con `microduck_rl_unilab` y usar esta política como referencia cuantitativa de recompensa y tiempo de recorrido.
- Despliegue en bucle de control en PC o SBC: usar el ONNX con ONNX Runtime o TensorRT para ejecutar la inferencia dentro de un bucle de 20 ms (50 Hz) sin dependencias de PyTorch.
- Integración en simuladores: como política de referencia en MuJoCo u otro entorno que reproduzca el espacio de observación y acción del robot Microduck.
- Transferencia a hardware real: punto de partida para evaluar sim-to-real en terrenos inclinados, con la cautela de que la model card no documenta validación en robot físico.
- Regresión continua de controladores: incluir el ONNX en un pipeline de pruebas que compare la política actual frente al espejo mantenido en `microduck-policies` (mismo SHA-256) antes de actualizar versiones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible más allá de la métrica de la propia tarea reportada por el autor.

| Metrica | Valor |
|---|---|
| Tiempo de recorrido (hill-climb-1m5) | 1,409 s |
| Ratio de exito | 5/5 |
| Frecuencia de control | 50 Hz |
| Iteraciones de entrenamiento adicionales | 2000 |

## Requisitos de hardware
- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,0 GB y la entrada es un vector de 61 valores, por lo que la inferencia es factible en cualquier GPU o incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; el entrenamiento se realizó con GPU AMD y ROCm, aunque no se especifica el modelo.
- GPU de consumo: cabe en cualquier GPU de consumo y en CPU x86/ARM; no requiere accelerate, CUDA ni VRAM significativa.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, ROCm, TensorRT, OpenVINO), ejecución directa en Python con `onnxruntime` y empaquetado en el simulador MuJoCo mediante `microduck_rl_unilab`.
- Latencia y throughput: no disponible de forma explícita; el requisito de tiempo real es un paso de inferencia cada 20 ms para sostener los 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| alexhegit/microduck-hill-race | Política PPO (ONNX) | 61 obs → 14 articulaciones @ 50 Hz | Apache 2.0 | HF (espejo) | 1,409 s, 5/5 |
| alexhegit/microduck-policies / hill-race-xl330-unilab-v2 | Política PPO (ONNX, copia mantenida) | 61 obs → 14 articulaciones @ 50 Hz | Apache 2.0 | HF (repo principal) | mismo SHA-256 que el espejo |
| Otras entradas de Microduck Arena `hill-climb-1m5` | Políticas RL | no disponible | no disponible | no disponible | no disponible |

La alternativa práctica más directa es la copia mantenida en `alexhegit/microduck-policies`, que el autor indica como versión vigente para nuevas publicaciones.

## Limitaciones y advertencias
- Repositorio espejo: el autor recomienda usar `hill-race-xl330-unilab-v2` en `microduck-policies`; esta copia se conserva para entradas existentes de Arena.
- La arquitectura de red, el número de parámetros y la precisión numérica de los pesos ONNX no están documentados.
- Rendimiento reportado sobre una única escena (inclinación de 8 grados) y sin datos de generalización a otras pendientes, terrenos o perturbaciones.
- No hay evidencia publicada de transferencia a hardware real del robot Microduck.
- El espacio de observación (61) y acción (14) es fijo: cualquier cambio en la configuración del robot o del simulador invalida la política.
- Licencia Apache 2.0: permite uso comercial y modificación, con atribución y conservación de avisos.
- Sin datos de sesgo ni de idioma aplicables; las etiquetas de idioma no están disponibles porque el modelo no procesa texto.
- Riesgo de sobreajuste al rango de comandos remapeado (1,2-1,8): fuera de ese intervalo el comportamiento no está caracterizado.

## Enlaces
- Hugging Face: https://huggingface.co/alexhegit/microduck-hill-race
- Repositorio mantenido (política vigente): https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/hill-race-xl330-unilab-v2
- ONNX de la copia mantenida: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/hill-race-xl330-unilab-v2/hill-race-xl330-unilab-v2.onnx
- Repositorio de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
- Demo / arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
