# brownian-m/SnowboardMimic

## Resumen

SnowboardMimic es una política de control para el robot humanoide Unitree G1 (29 grados de libertad) entrenada mediante aprendizaje por refuerzo para ejecutar 32 maniobras de snowboard de la modalidad Big Air: grabs, giros de 180 a 720 grados, frontflips, backflips y cork 360/720. El desarrollo corre a cargo de brownian-m (código en brian-muen/snowboardmimic) y el entrenamiento se realizó en una única GPU NVIDIA L40 con el simulador MuJoCo-Warp a 500 Hz.

El modelo combina una política actor MLP (1024-512-256) que consume 614 dimensiones de observaciones totalmente a bordo —histórico de 5 frames de velocidad angular, gravedad proyectada, posiciones y velocidades articulares, acciones, poses de referencia y error de rumbo por IMU— con un world model diferenciable de estilo SuperMimic / MimicNow que emplea muestreo dirigido por fallos para seleccionar los episodios de entrenamiento más problemáticos. No usa información privilegiada del simulador (posición global, velocidad, vista previa del terreno ni estado de la nieve), lo que lo hace potencialmente desplegable en hardware real.

Su relevancia actual reside en que aborda un problema poco explorado: el control dinámico de maniobras acrobáticas con contacto discontinuo y rotaciones en vuelo sobre un humanoide comercial. El actor final ocupa 5,2 MB y el checkpoint completo resumible 128 MB, con el repositorio total en torno a 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor-critica (MLP 1024-512-256) con world model diferenciable estilo SuperMimic / MimicNow |
| Parametros totales | No disponible (el actor inference ocupa 5,2 MB en disco) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No aplica (politica de control continua con 5 frames de historico y 5 frames de referencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de control robotico, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), checkpoint resumible con actor, critico, world model, normalizadores y optimizadores |

## Arquitectura y entrenamiento

La política es una red MLP de tres capas (1024, 512 y 256) que mapea observaciones de 614 dimensiones a 29 objetivos articulares para el Unitree G1. Las observaciones son exclusivamente a bordo: 5 frames de historial de `base_ang_vel`, `projected_gravity`, `joint_pos`, `joint_vel` y `actions`; 5 frames open-loop de poses de referencia; y 2 dimensiones de error de rumbo por IMU del pelvis (`sin Δyaw`, `cos Δyaw`). El entrenamiento se realizó con aprendizaje por refuerzo sobre MuJoCo-Warp a 500 Hz (`dt = 0.002 s`) con control a 50 Hz, contacto analítico de nieve con aleatorización por episodio y penalizaciones de suavidad (`action_rate = -0.12` continuo y `air_smoothness = -0.75` en vuelo).

La versión actual (iteración 26.400) amplía la 18.412 con un simulador más realista: resistencia de la nieve al giro de la tabla bajo carga, colisiones mano-tabla (antes atravesaban el modelo), curvas par-velocidad publicadas por Unitree para los motores y la penalización de suavidad en vuelo. El world model diferenciable, al estilo SuperMimic/MimicNow, permite muestrear episodios dirigidos por fallos. El entrenamiento se llevó a cabo en una única GPU NVIDIA L40.

## Capacidades

- Generación de trayectorias articulares para el humanoide Unitree G1 (29 DoF) en tareas de snowboard Big Air.
- Ejecución de 32 maniobras distintas: grabs (indy, mute, stalefish, tamedog, wildcat, wildcat_indy), giros de 180 a 720 grados (frontside y backside), frontflips, backflips y cork 360/720.
- Control en vuelo con rotaciones multi-vuelta y aterrizaje estable: 384/384 aterrizajes y 384/384 continuaciones de deslizamiento ≥ 0,5 s en evaluación.
- Política basada en observaciones a bordo, sin estado privilegiado del simulador, lo que habilita su uso como base para despliegue real.
- Seguimiento de poses de referencia (5 frames open-loop) más corrección por IMU, lo que permite generalizar a variantes de referencia.
- Mantenimiento de grabs: 187/204 (91,7 %) con contacto dentro de 8 cm durante ≥ 0,1 s.
- No dispone de capacidades de procesamiento de lenguaje, visión, audio ni tool calling.

## Casos de uso

- Investigación en locomoción acrobática: usar la política como referencia para estudiar cómo se combina un seguimiento de referencia con corrección IMU en maniobras con contacto discontinuo (vuelo, grab, aterrizaje).
- Base para control de maniobras en el Unitree G1 real: el actor consume solo observaciones a bordo y ocupa 5,2 MB, por lo que puede integrarse en el bucle de control a bordo del robot (50 Hz) para experimentos de sim-to-real en entornos controlados.
- Entrenamiento de world models diferenciables: el checkpoint resumible (128 MB) incluye actor, crítico, world model y optimizadores, y sirve como punto de partida para entrenar simuladores diferenciables de deportes de invierno.
- Generación de vídeos de referencia y benchmarking: el repositorio incluye clips MP4 de rollouts (`method`, `bs_360_indy`, `fs_720`, `wildcat_indy`, `tamedog`) útiles como comparativa visual en papers o demos.
- Evaluación de robustez de controladores: la configuración de 32 maniobras × 4 variantes × 3 semillas (384 intentos) puede replicarse como suite de evaluación para comparar políticas de control acrobático.
- Desarrollo de tareas de snowboard para otros humanoides de 29 DoF: la estructura de observaciones (614-D), penalizaciones y protocolo de contacto en nieve son reutilizables para transferir el método a plataformas equivalentes.

## Benchmarks y rendimiento

Evaluación sobre la pista Big Air de 35 grados con 32 maniobras × 4 variantes de referencia, en tres semillas no usadas para elegir checkpoint (101, 202, 303), un total de 384 intentos ejecutados en CPU.

| Metrica | Resultado |
|---|---|
| Aterrizajes | 384 / 384 |
| Rodadas ≥ 0,5 s | 384 / 384 |
| Grabs (≥ 0,1 s dentro de 8 cm) | 187 / 204 (91,7 %) |
| Maniobras limpias | 349 / 384 (90,9 %) |
| Maniobras limpias en la semilla de selección (8642) | 118 / 128 |

21 de las 32 maniobras fueron limpias en los 12 intentos. Entre las restantes: `fs_360_tail` y `fs_360` (10/12), `tamedog`, `wildcat`, `wildcat_indy`, `bs_cork_360_indy` y `fs_cork_720` (11/12), `bs_cork_720` (8/12), `fs_180` y `stalefish` (7/12) y `mute` (0/12). No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia: el actor de inferencia (`freestyle_best_actor.pt`) ocupa 5,2 MB, por lo que puede ejecutarse en CPU o en cualquier GPU con VRAM mínima (no disponible cifra exacta).
- GPU de entrenamiento usada: una única NVIDIA L40.
- Cabe en GPU de consumo: no hay cifras de VRAM publicadas para el entrenamiento, pero el peso del actor permite inferencia en CPU y GPUs de gama baja.
- Simulación de evaluación: ejecutada en CPU con MuJoCo-Warp (el documento indica que los 384 intentos de evaluación se corrieron en CPU).
- Opciones de despliegue: PyTorch (única librería declarada); el código de rollout está en `scripts/rollout.py` del repositorio y usa `uv run`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SnowboardMimic | MLP 1024-512-256 (actor 5,2 MB) | Control continuo, 614-D obs | 349/384 maniobras limpias (90,9 %) | MIT | Repositorio público en HF |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos de control acrobático de snowboard para el Unitree G1 con los que comparar cifras. El propio proyecto cita el enfoque SuperMimic / MimicNow como inspiración metodológica, pero no se facilitan números de esos modelos.

## Limitaciones y advertencias

- Solo simulación: el modelo no ha sido probado en un G1 físico. La fricción de motores, los retardos y el calentamiento no están modelados.
- El `mute` grab recto falla siempre: la mano se queda a 10-13 cm del punto de agarre (0/12 en la evaluación). Los tres grabs mute con giro sí funcionan.
- Algunos aterrizajes aún pivotan: en 11 de 128 aterrizajes auditados, la tabla giró más de 30 grados en medio segundo mientras el desplazamiento giró menos de 10.
- Tabla rígida sobre nieve dura: no se modela la flexión de la tabla ni la nieve en polvo.
- Los resultados no son comparables con la versión anterior (iteración 18.412), que se evaluó con física más sencilla; el autor conserva los archivos antiguos en el commit `5bb68ca1`.
- Riesgo de sobreajuste al simulador: aunque las observaciones son a bordo, la generalización a entornos reales no está validada.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero no hay garantías ni soporte asociados.
- Sin idiomas ni capacidades multimodales: es un modelo de control, no genera texto, código ni visión.

## Enlaces

- Hugging Face: https://huggingface.co/brownian-m/SnowboardMimic
- Repositorio de código: https://github.com/brian-muen/snowboardmimic
- Documento de física: https://github.com/brian-muen/snowboardmimic/blob/main/PHYSICS.md
- Commit anterior (versión 18.412): https://github.com/brian-muen/snowboardmimic/commit/5bb68ca1
