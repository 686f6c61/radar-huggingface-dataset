# Convergent-ch/Convergent-Universe-0.1

## Resumen

Convergent-Universe 0.1 es un entorno de simulación física y un conjunto de políticas de aprendizaje por refuerzo (RL) para robótica de locomoción y combate, publicado por Convergent-ch bajo licencia Apache 2.0. No es un modelo de lenguaje: el repositorio contiene una aplicación de escritorio (Electron + three.js) y varios "cerebros" entrenados con PPO que controlan dos criaturas simuladas en MuJoCo: un pato robot bípedo llamado Ducky y un humanoide de 17 motores. El pipeline declarado en Hugging Face es `reinforcement-learning`.

El modelo resuelve el problema de disponer de políticas de control entrenadas y reproducibles para tareas de locomoción (caminar, correr, dar una voltereta) y de combate cuerpo a cuerpo simulado, empaquetadas como ficheros `.npz` de NumPy que pueden cargarse sin GPU. La relevancia radica en su enfoque de "sandbox" abierto: las políticas son ficheros ordinarios compartibles, la física corre en local y el entrenamiento es reproducible con stable-baselines3 y PyTorch.

Las políticas son redes MLP pequeñas (256-256-128 para Ducky) entrenadas con PPO en el propio motor de simulación. El repositorio tiene un tamaño declarado de 0.0 GB, sin descargas ni likes en el momento de la consulta, y no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes MLP (256-256-128 en Ducky) entrenadas con PPO; simulación física MuJoCo |
| Parametros totales | no disponible (políticas pequeñas en `.npz`; tamaño exacto no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en NumPy `.npz`, sin cuantización declarada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (NumPy); políticas en `policies/` y `policies/generations/` |

## Arquitectura y entrenamiento

El sistema combina un simulador físico MuJoCo (Apache 2.0) con políticas de control entrenadas mediante PPO usando stable-baselines3 y PyTorch. Ducky es un robot bípedo de 0.42 m de altura y 2.15 kg, con 10 articulaciones controladas por posición (roll y pitch de cadera, rodilla y tobillo por pierna, más cuello y cabeza), control a 50 Hz y física a 250 Hz. Sus cerebros son MLP 256-256-128 entrenados con PPO; el cerebro de caminar usa un reloj de marcha y dominios aleatorizados (empujones, cambios de fricción y masa), y el de voltereta se entrenó con inicialización de estados de referencia (episodios que arrancan en mitad de un giro o tumbado), con 50M pasos repartidos en tres versiones.

El humanoide sigue las proporciones y el esquema articular del humanoid clásico de MuJoCo, con 17 motores de par y puños. El cerebro de correr se entrenó 60M pasos; el de pelea añade un residual aprendido sobre los 17 motores y también fija el comando de carrera (velocidad y rumbo). Las versiones de pelea se entrenaron 20M pasos cada una: v1 contra oponentes scriptados, v2 con self-play contra una copia congelada de v1 y v3 con recompensa de "boxeo" (prioriza golpes de puño, bonifica mantenerse en pie y penaliza duramente caer) y self-play contra v2. El daño se calcula a partir de fuerzas de contacto reales.

## Capacidades

- Locomoción bípeda controlada por velocidad: Ducky sigue comandos de avance/retroceso hasta 0.35 m/s, desplazamiento lateral y giro.
- Robustez ante perturbaciones: el cerebro de caminar se entrenó con empujones y cambios de fricción y masa, por lo que recupera el equilibrio.
- Voltereta: Ducky ejecuta un giro completo de forma fiable, aunque termina boca arriba y no puede levantarse sola.
- Carrera humanoide: el cerebro de correr alcanza 0.97 / 1.75 / 2.24 m/s en carreras rectas de 10 s con comandos de 1 / 2 / 3 m/s, sin caídas y con deriva lateral inferior a 0.3 m.
- Combate simulado: el cerebro de pelea genera puñetazos y empujones mediante un residual sobre la política de carrera, con daño basado en fuerza de contacto (puños más dañinos, golpes en cabeza cuentan doble).
- Modos de juego: playground con control manual (W/A/S/D, Q/E, espacio, F, R), carreras de hasta 6 carriles (6 m para Ducky, 30 m para humanoide) y arena de combate humanoide contra humanoide.
- Selección de cerebro por carril o criatura, incluyendo generaciones antiguas de entrenamiento.
- Entrenamiento propio reproducible en local con stable-baselines3 y PyTorch.
- No soporta tool calling, agentes multi-paso, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Investigación en locomoción bípeda: usar `ducky_walk.npz` como línea base reproducible de control por velocidad con dominios aleatorizados y comparar variantes de PPO sobre el mismo motor.
- Docencia de aprendizaje por refuerzo: el flujo de instalación local (venv, MuJoCo, stable-baselines3) y las curvas de recompensa en vivo permiten mostrar el ciclo completo de entrenamiento sin infraestructura de GPU.
- Estudio de self-play en combate: las versiones v1, v2 y v3 del cerebro de pelea documentan la progresión de un oponente scriptado a self-play, útil para analizar dinámicas de coevolución y colapso de estrategias.
- Evaluación de robustez: los cerebros entrenados con perturbaciones de masa y fricción sirven para probar métricas de recuperación ante empujones en un simulador determinista y de código abierto.
- Benchmarking de políticas de control: los protocolos de `tools_h2h.py` y `tools_hfight.py` (20 y 12 combates por lado) ofrecen una metodología replicable para comparar políticas de control.
- Prototipado de interfaces de simulación: la arquitectura Electron + three.js con backend Python por stdin/stdout (sin puertos de red) sirve de plantilla para aplicaciones de visualización de simulaciones físicas en local.
- Demostración interactiva: el playground y la arena permiten exhibir políticas de RL en ferias, clases o presentaciones sin conexión a internet ni GPU.

## Benchmarks y rendimiento

Resultados declarados en la model card (no verificados de forma independiente):

| Tarea | Metrica | Resultado |
|---|---|---|
| Ducky walk | Velocidad máxima comandada | 0.35 m/s |
| Humanoid run | Velocidad real a comando 1 / 2 / 3 m/s | 0.97 / 1.75 / 2.24 m/s |
| Humanoid run | Deriva lateral en 10 s | < 0.3 m, sin caídas |
| Humanoid race | Tiempo en 30 m | ~13 s |
| Fight v2 vs v1 | Combates (20 por lado) | 15-5 y 19-1 a favor de v2 |
| Fight v3 vs v2 | Combates (20 por lado) | 14-6 a favor de v3 desde ambos lados |
| Fight vs scripted "charging" | Victorias v1 / v2 / v3 / solo run | 12-0 / 11-1 / 8-4 / 7-5 |
| Fight vs scripted "circling" | Victorias v1 / v2 / v3 / solo run | 9-3 / 6-6 / 5-7 / 1 victoria, 11 tiempos agotados |
| Fight vs scripted "standing" | Victorias v1 / v2 / v3 / solo run | 9-3 / 7-5 / 9-3 / 8-4 |
| Arena (v3 vs v3) | Duración media de combate | 8.3 s (rango 5.1-11.4 s), ~4 caídas |

## Requisitos de hardware

- Inferencia y juego: solo requieren `mujoco` y `numpy`; no necesitan GPU. El README indica que todo corre en local en Windows sin GPU ni puerto de red.
- Entrenamiento: requiere `stable-baselines3` y `torch`; el README no especifica GPU ni VRAM concreta, por lo que no se dispone de cifras de VRAM estimada.
- GPU recomendadas: no disponible. Por el tamaño de las redes (MLP de pocas capas) el entrenamiento es viable en CPU, aunque no se documenta el tiempo de entrenamiento por paso.
- Despliegue: aplicación Electron + three.js que lanza `universe/backend.py` como proceso hijo y se comunica por stdin/stdout. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. Se conocen las frecuencias internas de simulación: control a 50 Hz y física a 250 Hz para Ducky.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencias externas del mismo dominio podrían citarse entornos de locomoción de MuJoCo (por ejemplo, los benchmarks de control continuo de Gymnasium/MuJoCo), pero no se han aportado datos de rendimiento comparables en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Convergent-Universe 0.1 | MLP 256-256-128 (Ducky); no disponible el resto | no aplica | Ver tabla de benchmarks | Apache 2.0 | Hugging Face, 0 descargas |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes.
- La voltereta de Ducky termina con la criatura boca arriba y sin capacidad de levantarse; en la aplicación se le ayuda a incorporarse tras 1.5 s.
- El cerebro de pelea v3 es el mejor contra otros luchadores entrenados, pero v1 supera a v3 contra los oponentes scriptados; la elección depende del escenario.
- El combate depende de umbrales concretos (40 N de fuerza de contacto, caída con coste de 34 HP, reincorporación a 2 m); cambios en estas reglas alteran la duración y el resultado (con la regla anterior los combates duraban ~2 s).
- La aplicación está pensada para Windows; el README no documenta soporte para Linux o macOS.
- No se declaran idiomas soportados ni sesgos conocidos; al tratarse de un sistema de simulación, los riesgos de sesgo y alucinación propios de los modelos de lenguaje no aplican, pero sí los derivados de la aleatorización de dominios y de las condiciones de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero MuJoCo y el humanoid clásico tienen sus propias licencias (Apache 2.0 según el README) que deben respetarse por separado.
- El repositorio figura con 0.0 GB de tamaño y 0 descargas; conviene verificar la integridad de los ficheros antes de usarlo en producción.
- No hay resultados de benchmarks independientes ni verificación externa de las cifras declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Convergent-Universe-0.1
- MuJoCo: https://mujoco.org
- No se han encontrado en la búsqueda web otros enlaces relevantes (los resultados obtenidos corresponden a definiciones del término "convergent" y a una consultora homónima, sin relación con el modelo).
