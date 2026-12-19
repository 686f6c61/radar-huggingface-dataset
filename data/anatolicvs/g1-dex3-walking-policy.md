# anatolicvs/g1-dex3-walking-policy

## Resumen

`anatolicvs/g1-dex3-walking-policy` es una política de control entrenada con aprendizaje por refuerzo (PPO) que permite a un robot humanoide Unitree G1 equipado con manos Dex3-1 caminar siguiendo comandos de velocidad (avance, desplazamiento lateral y giro). El modelo lo desarrolla el autor independiente anatolicvs y se distribuye como un único grafo ONNX de 850 KB, con observación como entrada y objetivos articulares como salida.

El problema que resuelve es la locomoción bípeda estable con perturbaciones: la política mantiene el equilibrio mientras los brazos se mueven de forma aleatoria y las manos transportan una carga. Está pensada para integrarse como capa de locomoción dentro de tareas real2sim2real más amplias, donde otras políticas controlan brazos y manos.

Es relevante porque demuestra un flujo completo de entrenamiento en simulación con Brax PPO sobre MuJoCo MJX (8.192 entornos paralelos, 600 millones de pasos) y exportación a un formato ligero y portable (ONNX) listo para inferencia. No es un modelo de lenguaje: es un controlador de robótica, por lo que las métricas de "idiomas", "contexto" o "benchmarks de NLP" no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal PPO (red de control para locomoción, exportada como grafo ONNX) |
| Parametros totales | no disponible (el grafo ONNX ocupa 850,3 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; la entrada es un vector de observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política se entrenó con Brax PPO sobre MuJoCo MJX utilizando 8.192 entornos paralelos, 600 millones de pasos de entrenamiento y randomización de dominio. Se lanzaron cuatro semillas y se seleccionó la mejor (semilla 3) evaluándola sobre episodios reservados (`eval.json`). Los ajustes de entrenamiento siguen la tarea de joystick del G1 de MuJoCo Playground.

El artefacto final es un único grafo ONNX que mapea observaciones a objetivos articulares de piernas y cintura. El repositorio incluye `obs_crosscheck.npz`, con observaciones y acciones de referencia que el grafo ONNX debe reproducir, lo que permite validar la exportación. El código de entorno, recompensa y exportación está en el repositorio `intelligentmachinevision` del autor, y el trabajo se ejecutó como job de Slurm (26304643) en estado finalizado.

## Capacidades

- Locomoción bípeda del Unitree G1 controlada por comandos de velocidad: avance, desplazamiento lateral y tasa de giro.
- Mantenimiento del equilibrio ante movimiento aleatorio de los brazos.
- Estabilidad con carga transportada en las manos Dex3-1 (hay un vídeo de demostración con 0,3 kg de payload).
- Control de piernas y cintura, dejando libres brazos y manos para que otras políticas actúen.
- Inferencia portable mediante un único grafo ONNX (observación como entrada, objetivos articulares como salida).
- Integración como capa de locomoción en tareas real2sim2real bajo políticas de brazo y mano.

## Casos de uso

- Control de locomoción en simulación: usar `policy.onnx` como capa base de caminata en entornos MuJoCo para humanoides G1, alimentándola con el layout de observación de `env.py` y obteniendo objetivos articulares para los actuadores.
- Investigación en aprendizaje por refuerzo: servir como política de referencia entrenada con PPO y como caso de estudio de exportación ONNX con verificación numérica mediante `obs_crosscheck.npz`.
- Transporte de carga en simulación: evaluar la estabilidad de la marcha con payloads en las manos usando el escenario del vídeo de 0,3 kg como punto de partida.
- Desarrollo de tareas compuestas: combinar esta política de piernas y cintura con políticas de brazo y mano en pipelines real2sim2real para tareas de manipulación mientras el robot camina.
- Validación de despliegues ONNX: emplear el grafo y los ficheros de benchmark (`bench/bench_gpu*.json`) para medir latencia y comprobar la reproducibilidad de la exportación en distintas GPUs.
- Base para transferencia a robot real: punto de partida para experimentos de sim-a-real, teniendo en cuenta que la política aún no se ha probado en hardware físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros de evaluación (`eval.json`, `results/g1_loco.json`) y de benchmark por GPU (`bench/bench_gpu0.json` a `bench_gpu3.json`), pero sus valores numéricos no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: muy baja; el grafo ONNX ocupa 850,3 KB, por lo que la inferencia cabe en cualquier GPU e incluso en CPU.
- GPU recomendadas: no se especifica un mínimo; el repositorio incluye benchmarks para cuatro GPUs distintas (`bench_gpu0` a `bench_gpu3`), lo que sugiere ejecución en equipos con varias GPU.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) para inferencia; el entrenamiento y la evaluación se realizan con MuJoCo MJX y Brax.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables de locomoción para el Unitree G1 ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Solo simulación: la política nunca se ha ejecutado en un robot real.
- Dependencia del layout de observación: espera exactamente el formato definido en `real2sim2real/robots/g1_loco/env.py`; cualquier cambio en el orden o la normalización de las observaciones invalida el control.
- Alcance limitado: controla piernas y cintura; no gestiona brazos ni manos, que deben ser controlados por otras políticas.
- Sin métricas públicas de rendimiento: los ficheros de evaluación y benchmark están en el repositorio, pero sus valores no se han publicado en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero las dependencias de entrenamiento (MuJoCo Playground, Apache-2.0) y el modelo del robot (MuJoCo Menagerie, BSD-3-Clause) tienen sus propias condiciones.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/g1-dex3-walking-policy
- Código del autor (entorno, recompensa y exportación): https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real/robots/g1_loco
- MuJoCo Playground (ajustes de entrenamiento y Brax PPO): https://github.com/google-deepmind/mujoco_playground
- MuJoCo Menagerie (modelo Unitree G1 con manos Dex3-1): https://github.com/google-deepmind/mujoco_menagerie
