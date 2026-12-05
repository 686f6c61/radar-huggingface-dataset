# CursedRock17/VORTEX_Spot_Deck_Stance

## Resumen

VORTEX_Spot_Deck_Stance es una política de control por aprendizaje por refuerzo (no un modelo de lenguaje) para el robot cuadrúpedo Spot de Boston Dynamics, entrenada para mantener una postura estable sobre la cubierta de un buque en movimiento. La desarrolla el usuario CursedRock17 dentro del proyecto VORTEX, un entorno de simulación construido sobre Isaac Lab 3.0 y el motor físico Newton. El problema que resuelve es concreto: el robot debe permanecer en pie cuando la cubierta se balancea con distintos estados de mar, leyendo únicamente sus propios sensores (encoders de articulación, IMU y odometría de patas), sin información directa de la cubierta.

El modelo se distribuye como política TorchScript y ONNX, entrenada con PPO (RSL-RL) hasta la iteración 1500, partiendo de la política de terreno plano de NVIDIA y aplicando un currículo de estados de mar que va desde mar en calma hasta destructor SS5 con amplitud ampliada 1,5x. Es relevante para quienes trabajan en robótica de inspección naval, logística en cubierta o transferencia de políticas simuladas a hardware real, porque el paquete incluye configuración de entorno, curvas de movimiento del buque y manifiesto reproducible.

No se trata de un transformer ni de un modelo generativo: no tiene parámetros lingüísticos, contexto textual ni capacidades de razonamiento simbólico. Su "tamaño" es el de una red neuronal pequeña de política de control, y su utilidad se mide en tasa de éxito de la tarea, no en benchmarks de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (actor-crítico asimétrico) entrenada con PPO, exportada a TorchScript y ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación estándar TorchScript y ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | `policy.pt` (TorchScript), `policy.onnx` + `policy.onnx.data` (ONNX) |
| Tarea | `Vortex-Spot-On-Deck-Stance-v0` |
| Entorno de simulación | Isaac Lab 3.0 + motor físico Newton |
| Algoritmo de entrenamiento | RSL-RL PPO, iteración 1500 |
| Observaciones de entrada | Encoders de articulación, velocidad angular IMU, dirección de gravedad, velocidad base por odometría de patas |
| Commit VORTEX | `3e16a3daf74e` (con cambios locales) |
| Fecha de guardado | 2026-12-05T07:51:47+00:00 |
| Tamaño del repo | 0.0 GB |

## Arquitectura y entrenamiento

La política es un actor-crítico asimétrico entrenado con PPO mediante RSL-RL. El actor consume únicamente el grupo de observaciones `policy` de la tarea (sensores propios de Spot: encoders de articulación, velocidad angular de la IMU, dirección de gravedad y velocidad base estimada por odometría de patas), mientras que el crítico dispone de información privilegiada durante el entrenamiento, lo que estabiliza el aprendizaje sin filtrar información de la cubierta al actor. Esta asimetría es clave para que la política sea desplegable en hardware real, donde no se dispone de la pose ni de la IMU de la cubierta.

El entrenamiento parte de la política de terreno plano de NVIDIA y aplica un currículo de estados de mar: mar en calma, SS3, SS4, destructor SS5, y finalmente amplitud ampliada hasta 1,5x. Las curvas de movimiento del buque utilizadas (`example_stewart_platform_sea_state_3.csv`, `example_sea_state_4.csv`, `example_destroyer_sea_state_5.csv`) se incluyen en el paquete, junto con los configs de entorno y agente en `params/`. El artefacto final se guarda en la iteración 1500 del entrenamiento.

## Capacidades

- Control de postura (stance) de Spot sobre una cubierta en movimiento, con realimentación exclusiva de sensores propioceptivos.
- Generalización a estados de mar no vistos durante el entrenamiento, según la evaluación reportada (carrier SS7, destroyer SS5, SS4, SS3, sin movimiento, con factores 0,5x, 1x y 1,5x).
- Inferencia en tiempo real mediante TorchScript (`torch.jit.load`) o ONNX Runtime, apta para despliegue fuera de PyTorch.
- Integración con el pipeline de VORTEX mediante el script `scripts/newton/policy.py play`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es una política de control motor.

## Casos de uso

- Inspección naval automatizada: Spot permanece estable en cubierta mientras un operador o un brazo montado realiza tareas de inspección; la política absorbe el balanceo del buque sin requerir información de la cubierta.
- Logística y transferencia de carga en cubierta: el robot mantiene la postura durante la aproximación de un buque a otro o durante maniobras de atraque, donde el movimiento es impredecible.
- Vigilancia y patrullaje en buques: despliegue de Spot en cubierta con mar moderada a gruesa (SS3-SS5) manteniendo una base estable para sensores montados.
- Validación de políticas sim-to-real: el paquete incluye configs y curvas de movimiento, lo que permite reproducir el entrenamiento y evaluar la transferencia a hardware antes de desplegar.
- Investigación en robótica con RL: base para comparar currículos de estados de mar, asimetría actor-crítico o inicialización desde políticas de terreno plano.
- Pruebas de robustez en simulación: evaluación sistemática de la política frente a amplitudes 0,5x, 1x y 1,5x de distintos estados de mar, útil para certificar límites operativos.
- Desarrollo de controladores jerárquicos: la política de stance puede servir como capa inferior sobre la que se construyan planificadores de navegación en cubierta.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (tasa de éxito, n=1024, intervalo de confianza entre paréntesis):

| Escenario | Factor | Tasa de éxito |
|---|---|---|
| Sin movimiento | x1 | 1.000 (0.996-1.000) |
| Carrier SS7 | x0.5 | 1.000 (0.996-1.000) |
| Carrier SS7 | x1 | 1.000 (0.996-1.000) |
| Carrier SS7 | x1.5 | 1.000 (0.996-1.000) |
| Destroyer SS5 | x0.5 | 1.000 (0.996-1.000) |
| Destroyer SS5 | x1 | 1.000 (0.996-1.000) |
| Destroyer SS5 | x1.5 | 1.000 (0.996-1.000) |
| SS4 | x0.5 | 1.000 (0.996-1.000) |
| SS4 | x1 | 1.000 (0.996-1.000) |
| SS4 | x1.5 | 1.000 (0.996-1.000) |
| Stewart platform SS3 | x0.5 | 1.000 (0.996-1.000) |
| Stewart platform SS3 | x1 | 1.000 (0.996-1.000) |
| Stewart platform SS3 | x1.5 | 1.000 (0.996-1.000) |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a una política de control motor.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una política de control de este tipo ocupa típicamente pocos megabytes y cabe holgadamente en cualquier GPU consumer. No se dispone de cifra exacta en la información proporcionada.
- GPU recomendadas: cualquiera compatible con PyTorch u ONNX Runtime; para simulación con Isaac Lab 3.0 se recomienda una GPU dedicada de gama media-alta (RTX 3090/4090, A100, H100) por la carga del motor físico Newton, no por la política.
- Cabe en GPU consumer: sí, la inferencia de la política es trivial; el cuello de botella es la simulación.
- Opciones de despliegue: TorchScript (`torch.jit.load`), ONNX Runtime, y el script `scripts/newton/policy.py play` dentro del Dev Container de VORTEX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VORTEX_Spot_Deck_Stance | Política RL (PPO) para Spot en cubierta | Isaac Lab 3.0 + Newton | Sensores propioceptivos de Spot | no disponible | Hugging Face (CursedRock17) |
| Política flat-terrain de NVIDIA (usada como inicialización) | Política RL para Spot en terreno plano | Isaac Lab | Sensores propioceptivos | no disponible | Referenciada, no enlazada en la información |
| Otras políticas de locomoción para cuadrúpedos (p. ej. ANYmal, Spot) | Políticas RL para locomoción | Isaac Gym / Isaac Lab | Sensores propioceptivos | variable | no disponible |

No se dispone de datos comparativos de rendimiento con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es una política de control motor, no un modelo de lenguaje: no genera texto, no razona simbólicamente y no tiene capacidades multilingües.
- La licencia no está especificada en la información disponible; no se puede asumir uso comercial sin consultar al autor.
- Los resultados de éxito (1.000 en todos los escenarios) proceden de evaluación en simulación con el mismo motor y curvas de movimiento del entrenamiento; el rendimiento en hardware real no está reportado y puede degradarse por dinámica no modelada, latencia de sensores o ruido.
- La política asume que el actor solo recibe sensores propioceptivos; si en hardware real la odometría de patas o la IMU tienen sesgos o deriva, la estabilidad puede verse afectada.
- Depende de un commit concreto de VORTEX (`3e16a3daf74e`) con cambios locales, lo que puede dificultar la reproducción exacta del entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB reportado; conviene verificar la integridad de los artefactos antes de usarlos en producción.
- No hay información sobre sesgos (no aplica en el sentido habitual) ni sobre riesgos de alucinación (no aplica), pero sí sobre riesgos de generalización fuera de los estados de mar evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/CursedRock17/VORTEX_Spot_Deck_Stance
- Repositorio VORTEX: https://github.com/CursedRock17/VORTEX
- Isaac Lab: no disponible en la información proporcionada
- Motor físico Newton: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
