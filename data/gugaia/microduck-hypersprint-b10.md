# GuGaia/microduck-hypersprint-b10

## Resumen

HyperSprint B10 (apodado Blue Phantom) es una política de control robótico en formato ONNX desarrollada por GuGaia como derivado de HyperSprint V1, que a su vez parte del fallback neuronal extraído de Quicksilver v5 (HlibPlakhtii/microduck-sprint-quicksilver-v5). No es un modelo de lenguaje: es una red MLP de 61 entradas y 14 salidas que controla un robot simulado tipo Microduck en el entorno MuJoCo de Microduck Arena, concretamente en la prueba sprint-2m.

La aportación de B10 es un residuo bilateral de solo observación: se evalúa la red con la observación original y con su reflexión, y se aplica una corrección acotada (±0,08 rad por articulación, ganancia 0,10) que solo se activa cuando los componentes de comando no frontales son nulos. El modelo se distribuye en float32, con licencia Apache 2.0, y está pensado para entornos de simulación y experimentación en control bilateral, no para despliegue en robot físico.

Es relevante como ejemplo de optimización post-hoc sobre políticas de refuerzo congeladas: no requiere reentrenamiento y mejora ligeramente la mediana y la cola de tiempos de sprint (0,915 s frente a 0,920 s en la evaluación independiente), aunque el score oficial empeora 8 ms respecto a V1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP normalizada 61 → 512 → 256 → 128 → 14 con capas ocultas ELU |
| Parametros totales | no disponible (red pequeña; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es float32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (float32) |

## Arquitectura y entrenamiento

La red base es un perceptrón multicapa normalizado con dimensiones 61 → 512 → 256 → 128 → 14 y activaciones ELU en las capas ocultas. La entrada `obs` tiene forma [1, 61] y la salida es un único tensor de forma [1, 14], que corresponde a ángulos objetivo por articulación. La política opera a 50 Hz sobre un paso físico de 0,005 s.

B10 no se entrenó de forma independiente: parte de los pesos congelados de V1 (extraídos del fallback neuronal de Quicksilver v5) y añade un residuo bilateral calculado en inferencia. Con `f(x)` = V1, `M` la reflexión de observación y `J` la permutación signada de articulaciones, la salida es `b10(x) = a + e(x) * clip(0.10 * r, -0.08, +0.08)`, donde `a = f(x)`, `r = f(x @ M) @ J - a`, y `e(x) = 1` si `max(abs(x[49:61])) <= 1e-6` y 0 en caso contrario. El gate desactiva la corrección cuando hay componentes de comando no frontales. Ambas ramas comparten los mismos pesos congelados de V1; no hay memoria recurrente, reloj de carrera, distancia a meta ni estado externo. Las matrices de reflexión están en `evidence/bilateral/manifest.json`. No se retuvo ni añadió emparejamiento de trayectorias por tabla de búsqueda.

## Capacidades

- Control de locomoción en simulación MuJoCo para la prueba sprint-2m del Microduck Arena.
- Generación de comandos articulares a 50 Hz a partir de observaciones de 61 dimensiones.
- Control bilateral de solo observación: evaluar la política con observación reflejada y aplicar una corrección acotada.
- Gate de activación del residuo cuando los comandos no frontales son nulos.
- Compatibilidad con el pipeline `arena score policy.onnx --event sprint-2m`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible de políticas en Microduck Arena: ejecutar `uv run --frozen --group workshop arena score policy.onnx --event sprint-2m` para lanzar una simulación fresca y comparar el tiempo de sprint frente a V1 y Quicksilver.
- Investigación en control bilateral: usar la construcción de reflexión de observación y residuo acotado como plantilla para añadir correcciones simétricas a políticas congeladas sin reentrenar.
- Estudio de robustez de comandos de velocidad: el gate `x[49:61]` permite analizar el comportamiento con comandos frontales puros (0,35, 0,65 y 1,20 m/s) frente a comandos con componentes laterales.
- Benchmarking de latencia en CPU local: al ser un MLP pequeño en ONNX float32, sirve para medir coste de inferencia a 50 Hz en entornos sin GPU.
- Análisis de cola de distribución de tiempos: la mejora en p95 (0,955 s frente a 0,985 s) y en el peor tiempo completado (1,045 s frente a 1,075 s) lo hace útil para estudiar consistencia en lugar de solo la media.
- Base para experimentos de destilación o extracción de fallbacks neuronales a partir de políticas de refuerzo más grandes como Quicksilver v5.
- Referencia de trazabilidad y atribución: el paquete conserva `LICENSE`, `NOTICE`, `upstream/` y hashes SHA-256 de B10 y V1 para auditoría de derivados.

## Benchmarks y rendimiento

Evaluación en Arena v0.7.0 sobre CPU local; tiempos menores son mejores. La ejecución en formato oficial usó un generador de perfiles Python solo de contabilidad para contar llamadas a la política; no se modificó el scorer ni el código instalado de Arena. No se reclama envío a leaderboard público.

| Metrica | V1 | B10 |
|---|---:|---:|
| Score en formato oficial | 0.902 s | 0.910 s |
| Finalizaciones en formato oficial | 5/5 | 5/5 |
| Finalizaciones independientes | 175/180 | 176/180 |
| Media independiente (solo finalizaciones) | 0.929086 s | 0.919943 s |
| Mediana independiente | 0.920 s | 0.915 s |
| p95 independiente | 0.985 s | 0.955 s |
| Peor tiempo completado independiente | 1.075 s | 1.045 s |

La comparación independiente usó 60 clústeres de semillas no usados previamente (9900000–9900059), tres comandos de velocidad frontal (0,35, 0,65 y 1,20 m/s) y un horizonte de carrera diagnóstico de dos segundos tras el asentamiento. En 172 pares completados conjuntamente, B10 menos V1 promedió −9,128 ms (intervalo bootstrap por clúster al 95 %: −14,709 a −4,167 ms, 10.000 remuestreos). La diferencia de tasa de finalización fue +0,556 puntos porcentuales (intervalo −2,778 a +4,444), por lo que no se establece mejora en probabilidad de finalización. B10 perdió tres pares y ganó cuatro. El score oficial sigue siendo 8 ms más lento que V1, y ninguno de los dos supera la referencia de Quicksilver de 0,816 s.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto es un MLP pequeño en ONNX float32 y el repo ocupa 0.0 GB, por lo que cabe holgadamente en memoria de CPU.
- GPU recomendadas: no se especifican; la evaluación publicada se ejecutó en CPU local.
- Cabe en GPU de consumo: sí, cualquier GPU moderna o incluso CPU, dado el tamaño del MLP (61 → 512 → 256 → 128 → 14).
- Opciones de despliegue: ONNX Runtime (formato publicado), o el pipeline `arena score` del repositorio de entrenamiento Microduck con el entorno congelado instalado.
- Latencia y throughput: no disponibles de forma explícita; la política debe ejecutarse a 50 Hz sobre pasos físicos de 0,005 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GuGaia/microduck-hypersprint-b10 | Política MLP ONNX | no disponible | no aplica | Score oficial 0.910 s; mediana independiente 0.915 s | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| HyperSprint V1 | Política MLP ONNX (padre) | no disponible | no aplica | Score oficial 0.902 s; mediana independiente 0.920 s | Apache 2.0 (heredada) | Derivado directo del que parte B10 |
| HlibPlakhtii/microduck-sprint-quicksilver-v5 | Política de refuerzo (modelo base) | no disponible | no aplica | Referencia registrada 0.816 s | no disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: no hay afirmación de seguridad ni de transferencia a robot físico.
- Robustez fuera de las distribuciones probadas: desconocida.
- Los pesos neuronales originales pueden conservar sesgos de la distribución de entrenamiento.
- El residuo adicional es una heurística, no una prueba de estabilidad.
- No se reclama prioridad de investigación novedosa.
- El score oficial es 8 ms peor que V1; la mejora se observa en mediana, p95 y peor tiempo completado de la evaluación independiente, no en el score oficial.
- La mejora en tasa de finalización no está establecida estadísticamente (intervalo de confianza cruza cero).
- No supera la referencia de Quicksilver (0,816 s).
- Al distribuir, es obligatorio preservar los avisos de copyright y atribución de `LICENSE`, `NOTICE` y `upstream/`.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión, audio, tool calling ni multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/GuGaia/microduck-hypersprint-b10
- Modelo base: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
