# DenRakEiw/microduck-sockrates-v12-4599

## Resumen

microduck-sockrates-v12-4599 es una política de control de locomoción para el robot bípedo microduck de Pollen Robotics, exportada en formato ONNX y etiquetada como pipeline de robótica. El autor, DenRakEiw, la presenta como una entrada de competición ("arena entry") de tipo remix: parte del modelo base alinalabaz/microduck-sock-heist-tape-v14 y combina cinco "cintas de acción" fijas, una por semilla oficial, que se reconocen a partir de la pose inicial.

El modelo está entrenado con refuerzo (reinforcement learning) sobre el repositorio pollen-robotics/microduck_rl (rama denrakeiw-070, commit 6c0b5d452) y opera como política perpetua con observación de 61 dimensiones y 14 acciones a 50 Hz. Su relevancia es acotada: se trata de una aportación de nicho para una competición en simulación, no de un modelo de propósito general.

La model card advierte explícitamente de que es "simulation only, not for a real robot". El repositorio pesa 0.0 GB en el momento de la consulta, no declara licencia ni idiomas, y tiene 0 descargas y 1 like. La información técnica disponible es escasa y proviene casi por completo de la model card y de los metadatos de Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para control robótico (detalles de capas no disponibles); salida ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política perpetua; observación de 61 dimensiones por paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) + manifest.json (schema 2) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, anchura, tipo de normalización). Lo que sí se especifica es la interfaz: 61-D observation, 14 actions, 50 Hz, con normalizador de observaciones integrado en policy.onnx (se alimentan observaciones en bruto). La política es "perpetua", es decir, se carga en una ranura de política y se ejecuta de forma continua hasta que se le indique lo contrario.

El entrenamiento se realizó con reinforcement learning en el repositorio pollen-robotics/microduck_rl, rama denrakeiw-070, commit 6c0b5d452, exportado desde un checkout con cambios sin confirmar. No constan número de tokens, tamaño de dataset ni uso de RLHF/DPO (no aplica a este dominio). Como innovación destacable, el modelo reconoce la pose de inicio y selecciona una de cinco cintas de acción fijas (una por semilla oficial: tiempos de 4.475, 4.915, 4.630, 4.485 y 4.490 s). Las primeras zancadas de las semillas 1, 2 y 5 provienen de un arranque en cuclillas profunda espejado de dafrost22/microduck-rosscomp-shuffle-v1 (entrada de sprint de 2 m tomada de alinalabaz/microduck-sprint-tape-v5) y adaptado por búsqueda propia para detener al pato 7-8 cm más adelante en el semáforo rojo.

## Capacidades

- Ejecución de una política de locomoción perpetua para el robot microduck a 50 Hz.
- Reconocimiento de la pose inicial para seleccionar una de cinco cintas de acción (una por semilla oficial).
- Salida de 14 acciones por paso a partir de observaciones brutas de 61 dimensiones (normalizador integrado).
- Despliegue mediante el comando `sudo robotctl policy load <slot> DenRakEiw/microduck-sockrates-v12-4599`.
- Compatibilidad con el esquema 2 del manifiesto de políticas microduck (docs/policy-manifest.md).
- Desde cualquier otra pose de inicio distinta de las cinco contempladas, la política recurre a una red anterior denominada songkran-duck_6027.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión ni soporte multilingüe.

## Casos de uso

- Evaluación en competición de simulación: se carga en una ranura de política y se ejecuta en la arena de microduck para medir tiempos de carrera (4.475-4.915 s) en las cinco semillas oficiales; es adecuado porque las cintas están optimizadas específicamente para esas semillas.
- Reproducción de resultados de la arena: al reconocer la pose inicial, permite repetir exactamente las trayectorias registradas y comparar tiempos entre versiones (v8, v9, v12).
- Investigación en políticas por cintas: sirve como caso de estudio de una arquitectura híbrida que combina redes de RL con tablas de acciones fijas reconocidas por pose.
- Benchmarking de gaitas locales: permite medir el efecto de las mejoras de búsqueda propia (por ejemplo, el desplazamiento de 7-8 cm del punto de parada en el semáforo rojo).
- Base para remixes: al derivar de alinalabaz/microduck-sock-heist-tape-v14 con relación finetune, puede reutilizarse como punto de partida para nuevos experimentos de RL.
- Depuración del pipeline robotctl/ONNX: con manifest.json en schema 2 y normalizador integrado, resulta útil para validar la carga de políticas y el formateo de observaciones en el daemon.
- Educación y demostración en simulación: su naturaleza "simulation only" lo hace apto para talleres y demos sin riesgo de daño en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son los tiempos de carrera por semilla declarados en la model card:

| Semilla | Tiempo (s) | Origen de la primera zancada | Origen de la segunda zancada |
|---|---|---|---|
| 1 | 4.475 | Rosscomp shuffle v1 (espejada) + sprint-tape-v5 | Sockrates v9 (de sock-heist-tape-v14) |
| 2 | 4.915 | Rosscomp shuffle v1 (espejada) + sprint-tape-v5 | Sockrates v9 (de sock-heist-tape-v11) |
| 3 | 4.485 | rumezhak composite-v20 | Sockrates v8 |
| 4 | 4.490 | rumezhak composite-v20 | Sockrates v8 |
| 5 | 4.630 | Rosscomp shuffle v1 (espejada) + sprint-tape-v5 | Sockrates v9 (de sock-heist-tape-v14) |

No hay comparativa de rendimiento con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0.0 GB, lo que sugiere un modelo muy ligero, pero no se publica el tamaño real de policy.onnx ni de los pesos.
- GPU recomendadas: no disponible; al ser un modelo de robótica con observación de 61 dimensiones y 14 acciones, presumiblemente se ejecuta en CPU o en el propio controlador del microduck.
- ¿Cabe en GPU de consumo?: no disponible, aunque por su naturaleza de política de robot cabe esperar ejecución en hardware embebido; no hay confirmación en la fuente.
- Opciones de despliegue: robotctl (`sudo robotctl policy load <slot> DenRakEiw/microduck-sockrates-v12-4599`), runtime ONNX y el daemon de microduck; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este dominio).
- Latencia y throughput: 50 Hz de frecuencia de control; no se publican medidas de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Origen / base | Tiempos declarados | Licencia |
|---|---|---|---|---|
| DenRakEiw/microduck-sockrates-v12-4599 | Política de RL (ONNX) | Finetune de alinalabaz/microduck-sock-heist-tape-v14 | 4.475-4.915 s (5 semillas) | no disponible |
| alinalabaz/microduck-sock-heist-tape-v14 | Política de RL | Base del anterior | no disponible en esta fuente | no disponible |
| alinalabaz/microduck-sock-heist-tape-v11 | Política de RL | Fuente de la semilla 2 | no disponible en esta fuente | no disponible |
| dafrost22/microduck-rosscomp-shuffle-v1 | Política de RL | Fuente del arranque de sprint | no disponible en esta fuente | no disponible |

La comparación se limita a los modelos citados en la propia model card; no se dispone de datos de licencia ni de rendimiento completo de los alternativas.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica "simulation only, not for a real robot".
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- El comportamiento depende de la pose inicial: fuera de las cinco semillas contempladas, la política recurre a la red songkran-duck_6027, con rendimiento no especificado.
- Las cintas de acción son fijas y provenientes de terceros (dafrost22, rumezhak, alinalabaz, jrubiosainz, bp-tsuji, HlibPlakhtii, lphatnguyen, a1rb4Ck); el autor pide que se abra una discusión si algún autor objeta.
- Repositorio vacío (0.0 GB en el momento de la consulta) y 0 descargas: no se confirma la disponibilidad real de los artefactos.
- Exportado desde un checkout con cambios sin confirmar (rama denrakeiw-070, commit 6c0b5d452), lo que puede dificultar la reproducibilidad exacta del entrenamiento.
- Sin datos de idiomas ni de sesgos: no aplica el análisis habitual de sesgo/alucinación de modelos de lenguaje.
- No se publican métricas de robustez ante perturbaciones, cambios de semilla o terreno distinto del de la arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v12-4599
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: pollen-robotics/microduck_rl (rama denrakeiw-070, commit 6c0b5d452)
- Modelo base: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v14
- Fuente del arranque de sprint: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1
- Cinta de sprint: alinalabaz/microduck-sprint-tape-v5 (referenciada en la model card, sin URL directa)
- Fuente de la semilla 2: alinalabaz/microduck-sock-heist-tape-v11 (referenciada, sin URL directa)
- Referencias adicionales citadas en la card: jrubiosainz/sock-heist-tide-fe6ff63f, jrubiosainz/sock-heist-tide2-815928ba, rumezhak/microduck-sock-heist-composite-v20
- Documentación del manifiesto de políticas: docs/policy-manifest.md del repositorio del daemon (sin URL directa)
