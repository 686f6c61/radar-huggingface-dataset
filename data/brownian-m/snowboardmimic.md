# brownian-m/SnowboardMimic

## Resumen

SnowboardMimic es una política de control para el robot humanoide Unitree G1 de 29 grados de libertad, entrenada mediante aprendizaje por refuerzo para ejecutar 32 trucos de snowboard estilo Big Air (grabs, rotaciones de 180 a 720 grados, frontflips, backflips y cork 360/720). Lo desarrolla el autor independiente brownian-m y se publica como un checkpoint de inferencia de 4,9 MB junto a un checkpoint completo de entrenamiento de 122 MB y las trayectorias de referencia en formato `.npz`.

El modelo resuelve un problema concreto de robótica y world models: aprender a ejecutar movimientos acrobáticos complejos a partir de observaciones exclusivamente embarcadas en el robot (614 dimensiones), sin acceso a estado privilegiado del simulador, ni a la posición, ni a la vista previa del terreno. Para ello utiliza un world model diferenciable de estilo SuperMimic/MimicNow con muestreo dirigido por fallos, entrenado en MuJoCo-Warp a 500 Hz.

Es relevante porque demuestra una política con ventana de observación realista y desplegable en hardware, con tasas de éxito verificadas en simulación: el 96,9 % de aterrizajes y el 96,1 % de salidas rodando sobre 128 evaluaciones. La licencia MIT facilita su reutilización para investigación y desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política MLP 1024-512-256 (actor) entrenada con RL y world model diferenciable estilo SuperMimic/MimicNow |
| Parametros totales | No disponible (actor de 4,9 MB en disco; checkpoint completo de 122 MB incluye actor, crítico, world model, normalizadores y optimizadores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como modelo de lenguaje; ventana de observación de 5 fotogramas de historial (614-D de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (política de control robótico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), referencias en NumPy (`.npz`), vídeos de ejemplo en `.mp4` |

## Arquitectura y entrenamiento

El actor es una red MLP de capas 1024-512-256 que mapea una observación de 614 dimensiones a 29 objetivos articulares del Unitree G1. La observación es 100 % embarcada: historial de 5 fotogramas de `base_ang_vel`, `projected_gravity`, `joint_pos`, `joint_vel` y `actions`, más 5 fotogramas de pose de referencia de reloj en lazo abierto y un error de rumbo IMU pélvico de 2 dimensiones (`sin Δyaw`, `cos Δyaw`). No se usa posición ni velocidad del simulador, vista previa del terreno ni estado privilegiado de la nieve.

El entrenamiento emplea un world model diferenciable con muestreo dirigido por fallos, y la física se simula en MuJoCo-Warp a 500 Hz (`dt = 0,002 s`, control a 50 Hz) con contacto analítico anisotrópico de nieve en 27 puntos, aleatorización de dominio de nieve por episodio y una penalización `action_rate = -0,12`. Todo el entrenamiento se realizó en una única GPU NVIDIA L40. El checkpoint de inferencia corresponde a la iteración 18412 y las trayectorias de referencia de los 32 trucos se almacenan en `references.npz` (hui-sha256: `bc7e7f5ef2f927bbd7f9579a9d5fa23cf5a51289b728caa7ff684053da2c1d77`).

## Capacidades

- Ejecución de 32 trucos de snowboard Big Air: grabs (indy, mute, nose, tail, method, stalefish, melon), rotaciones frontside y backside de 180 a 720 grados, frontflips (tamedog), backflips (wildcat) y cork 360/720.
- Control de un humanoide Unitree G1 de 29 grados de libertad con objetivos articulares a 50 Hz.
- Observaciones exclusivamente embarcadas, aptas para integración en hardware real sin estado privilegiado del simulador.
- Seguimiento de referencias de pose en lazo abierto combinado con corrección de rumbo mediante IMU pélvico.
- Aterrizaje y continuación estable (salida rodando durante 0,5 s o más en el 96,1 % de las evaluaciones).
- Comportamiento dirigido por fallos durante el entrenamiento (muestreo de trayectorias problemáticas), que mejora la cobertura de trucos difíciles.
- No dispone de capacidades de lenguaje, visión, audio ni tool calling.

## Casos de uso

- Investigación en robustez de políticas humanoides: la ventana de 614-D sin estado privilegiado permite evaluar transferencia a hardware con las mismas fuentes sensoriales que tendría el robot real (IMU, encoders articulares y reloj interno).
- Desarrollo de controladores de acrobacias para robots de entretenimiento o demostraciones: la política expone 32 trucos parametrizados por nombre (`fs_720`, `bs_360_indy`, etc.), lo que facilita componer secuencias de exhibición.
- Benchmark para world models diferenciables: el par actor + world model de estilo SuperMimic/MimicNow sirve como referencia para comparar métodos de muestreo dirigido por fallos en tareas de contacto físico complejo.
- Entrenamiento de políticas con dominio de contacto analítico de nieve a 500 Hz: el escenario de contacto anisotrópico en 27 puntos con aleatorización de nieve es un banco de pruebas para técnicas de sim-to-real en superficies deformables.
- Evaluación estandarizada de trucos: el desglose por 32 trucos × 4 variantes de referencia con métricas de salto, aterrizaje, grab y fallos de rotación permite medir regresiones de forma reproducible.
- Base para experimentos de ajuste fino: el checkpoint completo `freestyle_latest.pt` incluye crítico, world model, normalizadores y optimizadores, lo que permite reanudar el entrenamiento o adaptar la política a nuevos trucos o variantes de hardware.

## Benchmarks y rendimiento

Evaluación del iteración 18412 sobre 128 entornos (32 trucos × 4 variantes de referencia, semilla 8642, aproximación completa desde el inicio de una pista Big Air de 35 grados, sin salidas a mitad de vuelo, física de contacto con nieve a 500 Hz):

| Metrica | Resultado |
|---|---:|
| Salto ejecutado | 128 / 128 (100,0 %) |
| Aterrizaje | 124 / 128 (96,9 %) |
| Salida rodando (≥ 0,5 s) | 123 / 128 (96,1 %) |
| Grabs (≥ 0,1 s continuo a menos de 8 cm) | 64 / 68 (94,1 %) |
| Trucos limpios (contacto válido + rotación < 0,15 vueltas + grab + salida rodando) | 109 / 128 (85,2 %) |
| Fallos de penetración (> 10 cm) / holgura de fijación (> 2 cm) | 0 / 0 |
| Fallos de rotación | 5 / 128 |

23 de los 32 trucos se completaron en 4/4 (100 % limpio): `straight`, `indy`, `mute`, `nose_grab`, `tail_grab`, `method`, `fs_360`, `fs_540`, `fs_720`, `bs_180`, `bs_360`, `bs_540`, `bs_720`, `fs_360_indy`, `fs_360_mute`, `fs_360_tail`, `bs_360_indy`, `bs_540_indy`, `wildcat`, `wildcat_indy`, `fs_cork_360`, `bs_cork_360`, `fs_cork_720`. Los 9 trucos restantes: `melon` (3/4), `fs_180` (3/4), `fs_540_mute` (3/4), `bs_cork_360_indy` (3/4), `stalefish` (2/4), `fs_cork_360_mute` (2/4), `tamedog` (1/4), `bs_360_melon` (0/4, con 4/4 de aterrizaje y fallo de grab) y `bs_cork_720` (0/4).

No se han publicado resultados de benchmarks de modelos comparables en la información disponible.

## Requisitos de hardware

- Inferencia: el actor ocupa 4,9 MB en disco y tiene una MLP 1024-512-256 que recibe observaciones de 614-D y produce 29 objetivos articulares; no se ha publicado la VRAM medida, pero por tamaño de red es inferior a 1 GB y cabe en cualquier GPU consumer.
- Entrenamiento: el autor declara haber entrenado en una única GPU NVIDIA L40; no se detallan requisitos adicionales de memoria.
- GPU consumer: cabe en GPUs NVIDIA RTX de gama media y alta (por ejemplo, RTX 3060 o RTX 4090) y, sin datos publicados, no se garantiza comportamiento en GPUs integradas o Apple Silicon.
- Entorno de despliegue: MuJoCo-Warp para simulación a 500 Hz; el repositorio proporciona un script `rollout.py` con `uv` para ejecutar rollouts y exportar vídeos.
- No se han publicado cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de políticas humanoides de snowboard para establecer una tabla de comparación con parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Solo simulación: la política no se ha probado en hardware físico Unitree G1.
- Modelo de nieve y tabla: contacto analítico de muelle-amortiguador sobre nieve dura y tabla rígida, sin flexión de tabla ni desplazamiento de nieve polvo; el rendimiento en condiciones distintas puede degradarse.
- 9 de 32 trucos no alcanzaron 4/4; `bs_360_melon` consiguió 4/4 de aterrizaje pero nunca el grab, y `bs_cork_720` falló las 4 variantes.
- Al no usar estado privilegiado del simulador, la política depende de que el hardware real reproduzca las fuentes sensoriales declaradas (IMU, encoders y reloj abierto); desviaciones de calibración pueden afectar al control.
- Se registraron 5 fallos de rotación y 0 fallos de penetración o holgura de fijación en las 128 evaluaciones; no se han publicado estudios de sesgo adicionales.
- Licencia MIT: permite uso comercial, pero no se ha declarado ninguna garantía ni soporte por parte del autor.
- No dispone de idiomas, capacidades lingüísticas ni de visión, por lo que no debe usarse fuera de su dominio de control robótico.

## Enlaces

- Hugging Face: https://huggingface.co/brownian-m/SnowboardMimic
- Repositorio de código: https://github.com/brian-muen/g1-snowboard
- Script de rollout: `scripts/rollout.py` dentro del repositorio anterior
