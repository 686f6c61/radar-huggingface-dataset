# muacha/robotum-act-dk1-peg-insertion

## Resumen

ACT (Action Chunking Transformer) entrenado por el autor muacha para la tarea de inserción de clavijas (peg insertion) en simulación sobre el robot DK1. El modelo forma parte de una línea de trabajo sobre control robótico "embodiment-free": en lugar de consumir observaciones ligadas a un robot concreto, utiliza únicamente las tres cámaras de máscara de efector (embomask, 320×240) y un estado canónico de 20 dimensiones del TCP (tool center point), y predice acciones también canónicas (posición, rotación 6D y cierre por brazo) que cada robot ejecuta a través de su propia cinemática inversa.

El interés del modelo no está en su tamaño (51,6 millones de parámetros, 0,2 GB de pesos) sino en la hipótesis que explora: desacoplar la política del cuerpo del robot para permitir transferencia zero-shot entre plataformas. Los resultados publicados son, sin embargo, muy modestos: 10 % de éxito en el propio DK1 y 0 % en transferencia zero-shot a SO-101, lo que lo convierte en una pieza de investigación más que en un componente listo para producción.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatible con la librería LeRobot, lo que facilita su reproducción y su uso como línea base en experimentos de cross-embodiment.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.646.100 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; ventana de observación definida por el dataset, no documentada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que predice secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación en tareas de manipulación de precisión. En esta variante "embodiment-free", la entrada se restringe a tres flujos de cámara embomask de 320×240 y a un vector canónico de 20 dimensiones del TCP; la salida es una acción canónica compuesta por posición, rotación en representación 6D y señal de cierre por brazo. El modelo no consume estado articular ni parámetros específicos de un robot, y delega la ejecución en la cinemática inversa de cada plataforma.

El entrenamiento se realizó sobre los 50 episodios de entrenamiento del dataset `muacha/robotum-sim-dk1-peg-insertion`, generados en simulación con el robot DK1. No se documentan en la información disponible el número de tokens, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste posterior; tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. La evaluación publicada emplea 10 escenas de test retenidas por robot.

## Capacidades

- Control robótico de manipulación: inserción de clavijas (peg insertion) en simulación mediante imitación.
- Predicción de acciones canónicas (posición + rotación 6D + cierre por brazo) desacopladas del robot.
- Entrada visual vía tres cámaras embomask a 320×240 y estado canónico del TCP de 20 dimensiones.
- Ejecución cross-embodiment: el mismo modelo puede ejecutarse en DK-1 o SO-101 a través de la IK de cada plataforma.
- Inferencia en tiempo real: el pipeline completo (embomask + ACT + IK) corre a ≥10 Hz con tres cámaras en una GPU de portátil RTX A3000.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión general, audio ni capacidades multilingües.

## Casos de uso

- Línea base de investigación en cross-embodiment: sirve para medir cuánto de la política aprendida en un robot transfiere a otro sin reentrenamiento; sus resultados (10 % in-embodiment, 0 % zero-shot) son un punto de partida reproducible para comparar variantes.
- Estudio de representaciones canónicas: permite evaluar si el estado TCP de 20 dimensiones y las máscaras de efector son suficientes para tareas de precisión, aislando el efecto de la representación del de la arquitectura.
- Prototipado de pipelines LeRobot: al estar empaquetado con `library_name: lerobot` y safetensors, se integra directamente en flujos de entrenamiento y evaluación de LeRobot para experimentos de imitación.
- Benchmark de inserción de precisión en simulación: la tarea de peg insertion es un estándar de manipulación fina; el modelo puede usarse como referencia débil en comparativas de políticas.
- Validación de despliegue en hardware modesto: el pipeline a ≥10 Hz en una RTX A3000 demuestra la viabilidad de ejecutar políticas ACT con tres cámaras en GPUs de portátil, útil para prototipos de laboratorio.
- Reproducción de experimentos de simulación: junto con el repositorio de código y el dataset, permite reproducir el montaje completo (entrenamiento, evaluación y runner de robot real) para formación o auditoría metodológica.

## Benchmarks y rendimiento

Resultados de closed-loop en simulación publicados en la model card (10 escenas de test retenidas por robot):

| Ejecutado en | Ajuste | Éxito |
|---|---|---|
| dk1 | in-embodiment | 10 % |
| so101 | zero-shot cross-embodiment | 0 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni métricas de latencia o throughput más allá del régimen de ≥10 Hz indicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 millones de parámetros y pesos safetensors en el repo de 0,2 GB, la huella de pesos es de aproximadamente 0,2 GB en FP32, holgada para cualquier GPU moderna.
- GPU recomendadas: el autor reporta funcionamiento a ≥10 Hz con tres cámaras en una RTX A3000 de portátil; GPUs de gama media o superior (RTX 3060/4060, A100, H100) son suficientes por capacidad de cómputo.
- Cabe en GPU de consumo: sí, con margen amplio; el cuello de botella es el procesamiento de las tres cámaras y la frecuencia de control, no el tamaño del modelo.
- Opciones de despliegue: LeRobot como librería principal; el repositorio del autor incluye pipeline de inferencia (embomask + ACT + IK) y runner para robot real. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: ≥10 Hz con tres cámaras en RTX A3000 según el autor; no se publican cifras de latencia por paso ni de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muacha/robotum-act-dk1-peg-insertion | 51,6 M | no disponible | 10 % in-embodiment, 0 % zero-shot (sim) | Apache 2.0 | Hugging Face + repo GitHub |
| ACT estándar (LeRobot) | del orden de decenas de millones (no disponible en la información) | no disponible | no disponible | Apache 2.0 (LeRobot) | Hugging Face / GitHub |
| Políticas de difusión para manipulación (p. ej. Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de cifras comparables de otros modelos sobre la misma tarea y dataset, por lo que la comparación cuantitativa queda limitada a la variante estándar de ACT y a familias de políticas de imitación sin datos numéricos verificables.

## Limitaciones y advertencias

- Rendimiento muy bajo incluso en su dominio de entrenamiento: 10 % de éxito in-embodiment y 0 % en transferencia zero-shot a SO-101; no es apto para producción.
- Entrenado exclusivamente en simulación sobre DK1; no hay evidencia de transferencia a robot real ni de robustez ante variaciones de iluminación, fricción o calibración.
- La hipótesis "embodiment-free" no se valida empíricamente con los resultados publicados: la transferencia cross-embodiment falla en la evaluación reportada.
- Dataset pequeño (50 episodios de entrenamiento) y evaluación con solo 10 escenas de test por robot, lo que limita la significación estadística de las cifras.
- Riesgo de sobreajuste a la distribución visual de las cámaras embomask y al estado canónico del dataset; no se documentan análisis de sesgo ni de alucinación (no aplica en el sentido lingüístico, pero sí en cuanto a predicciones erróneas de acción).
- Sin capacidades de lenguaje, tool calling ni agentes; no debe evaluarse con benchmarks de texto.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo y sus métricas desaconsejan cualquier despliegue real sin reentrenamiento y validación adicional.
- No se documentan requisitos de calibración de las cámaras ni de la IK del robot destino, lo que puede afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/robotum-act-dk1-peg-insertion
- Dataset de entrenamiento: https://huggingface.co/datasets/muacha/robotum-sim-dk1-peg-insertion
- Código, evaluación y runner de robot real: https://github.com/muayad-chalabi/robotum-embodiment-free-sim
- LeRobot (librería): https://github.com/huggingface/lerobot
