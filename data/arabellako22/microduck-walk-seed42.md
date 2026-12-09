# arabellako22/microduck-walk-seed42

## Resumen

Microduck-walk-seed42 es una política de locomoción para el robot cuadrúpedo Microduck de Pollen Robotics, entrenada con aprendizaje por refuerzo (PPO) en simulación y exportada a ONNX para su despliegue. No es un modelo de lenguaje: se trata de un artefacto de control motor que mapea un vector de observaciones de 61 dimensiones a 14 acciones articulares, con la normalización de observaciones integrada en el propio grafo ONNX. Lo publica el usuario arabellako22 como "estudio personal" (Colab study run), no como producto oficial de Pollen Robotics.

El interés de esta ficha es doble. Por un lado, documenta un flujo completo y reproducible de entrenamiento de locomoción masivamente paralelo (4096 entornos, 4000 iteraciones, simulador mjlab/MuJoCo Warp, rsl_rl) con validación multi-semilla y hashes de integridad. Por otro, sirve como ejemplo de buenas prácticas de publicación de políticas RL: contrato ONNX explícito, vídeo de validación cualitativa y resultados por semilla en CSV.

La relevancia es acotada: es un run único (semilla 42) de una tarea concreta (marcha en terreno plano a velocidad comandada de 0,50 m/s), sin prueba en hardware físico. Debe tratarse como material de referencia y estudio, no como política lista para producción en un Microduck real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal (MLP) entrenada con PPO; exportada como grafo ONNX |
| Parametros totales | no disponible (el repositorio ocupa 0.0 GB; no se declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye ONNX en precisión de exportación, sin variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`), con normalizador de observaciones embebido |

Otros datos técnicos declarados: contrato de entrada/salida `[1, 61] -> [1, 14]`; SHA-256 de la política `82a2369fe642eda505ee6d60c7ed26aafd177eb7484030834cd04e5a53035213`; SHA-256 del vídeo `c73cb27596c2a7c87282e7bcb0583647cc44539928d18e74f8ce8bfbc04704ee`; revisión de código fuente `29e887ecfbf5` del repositorio `pollen-robotics/microduck_rl`.

## Arquitectura y entrenamiento

La política se entrena con PPO implementado en `rsl_rl` sobre la tarea `Mjlab-Velocity-Flat-MicroDuck`, en el simulador `mjlab` sobre MuJoCo Warp. El entrenamiento usa 4096 entornos en paralelo durante 4000 iteraciones con semilla 42. La exportación se realiza con el script oficial `scripts/export.py`, que incorpora el normalizador de observaciones dentro del grafo ONNX, de modo que el consumidor recibe directamente las 61 observaciones crudas y obtiene las 14 acciones sin preprocesado adicional. Esta decisión de diseño elimina una fuente habitual de discrepancias entre simulación y despliegue.

El pipeline sigue las referencias clásicas del campo: PPO (Schulman et al., 2017), aleatorización de dinámica (Peng et al., 2017) y aprendizaje de locomoción masivamente paralelo (Rudin et al., 2021). La model card cita además los modelos de fricción del servo BAM (arXiv:2410.08650). No se detalla la composición del dataset de entrenamiento porque no hay dataset: el aprendizaje es puramente por interacción con el simulador, con recompensa definida por la tarea de velocidad. No se declara uso de RLHF ni DPO, algo esperable en un modelo de control.

## Capacidades

- Locomoción cuadrúpeda en terreno plano a velocidad comandada, con seguimiento de consigna de 0,50 m/s (velocidad media medida de 0,247 m/s en el rollout de vídeo y 0,258 m/s en la evaluación multi-semilla).
- Control reactivo a partir de 61 observaciones (estado articular, velocidad, consigna, etc.) produciendo 14 acciones articulares por paso.
- Inferencia determinista y sin estado oculto explícito, apta para bucles de control a alta frecuencia.
- Integración directa en pipelines ONNX Runtime sin capa de normalización externa.
- Evaluación headless reproducible: 10 semillas deterministas (100-109), 400 pasos por semilla, con resultados exportados a JSON y CSV.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión ni audio.

## Casos de uso

- Estudio y reproducción de pipelines RL: sirve como referencia completa de entrenamiento PPO con 4096 entornos paralelos, exportación ONNX y validación con hashes, útil para quien quiera replicar el flujo con otras semillas o tareas.
- Simulación de marcha en MuJoCo: la política puede cargarse en el simulador Microduck para experimentar con consignas de velocidad y observar el comportamiento sin riesgo de dañar hardware.
- Docencia en robótica y aprendizaje por refuerzo: el contrato `[1, 61] -> [1, 14]` y el vídeo de 8 segundos hacen tangible el concepto de política de control entrenada por RL.
- Benchmark de infraestructura de inferencia: al ser un grafo ONNX pequeño y determinista, es útil para medir latencia de ONNX Runtime en distintas plataformas (CPU, GPU embebida) antes de portar políticas mayores.
- Base para fine-tuning o destilación: puede servir como política inicial o como profesor en destilación hacia controladores más ligeros para el Microduck físico.
- Validación de herramientas de exportación: permite comprobar que una versión concreta de `scripts/export.py` y del normalizador embebido produce resultados coherentes entre simulación y ONNX.
- No debe usarse como controlador de un Microduck real sin una validación previa en hardware, dado que el autor declara explícitamente que no se ha probado en un robot físico.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el simulador Microduck, semillas 100-109:

| Métrica | Resultado |
|---|---|
| Semillas de evaluación | 10 (100-109) |
| Pasos por semilla | 400 |
| Recompensa media por paso | 0,1478 ± 0,0036 |
| Velocidad media de avance | 0,258 ± 0,028 m/s |
| Error absoluto medio de velocidad | 0,244 ± 0,027 m/s |
| Terminaciones totales | 0 |
| Tasa de éxito sin terminación | 100,0 % |

Resultados por semilla:

| Semilla | Recompensa/paso | Velocidad (m/s) | Error abs. velocidad (m/s) | Terminaciones | Éxito |
|---:|---:|---:|---:|---:|:---:|
| 100 | 0,1413 | 0,236 | 0,264 | 0 | sí |
| 101 | 0,1487 | 0,271 | 0,232 | 0 | sí |
| 102 | 0,1460 | 0,225 | 0,276 | 0 | sí |
| 103 | 0,1482 | 0,291 | 0,212 | 0 | sí |
| 104 | 0,1444 | 0,227 | 0,274 | 0 | sí |
| 105 | 0,1447 | 0,221 | 0,279 | 0 | sí |
| 106 | 0,1480 | 0,276 | 0,228 | 0 | sí |
| 107 | 0,1524 | 0,250 | 0,250 | 0 | sí |
| 108 | 0,1500 | 0,290 | 0,215 | 0 | sí |
| 109 | 0,1540 | 0,295 | 0,207 | 0 | sí |

En el rollout cualitativo con vídeo (8,00 s, renderizado con `egl`) se midió una velocidad media de 0,247 m/s frente a una consigna de 0,50 m/s, sin terminaciones. El error absoluto medio de velocidad (0,244 m/s) indica que la política no alcanza la consigna comandada: se queda en torno al 50 % de la velocidad pedida. No se han publicado comparaciones con otras políticas en la información disponible.

## Requisitos de hardware

- El artefacto es un grafo ONNX de entrada `[1, 61]` y salida `[1, 14]`; el repositorio ocupa 0.0 GB, por lo que la huella de memoria es mínima (del orden de kilobytes a pocos megabytes, no declarado).
- Inferencia viable en CPU sin GPU: ONNX Runtime en cualquier portátil o placa embebida es suficiente para el bucle de control.
- GPU no necesaria para despliegue; sí recomendable para reentrenar (el entrenamiento usó 4096 entornos paralelos en MuJoCo Warp, que requiere GPU).
- No se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI, que son herramientas para modelos de lenguaje y no aplican aquí; el runtime esperado es ONNX Runtime y el ecosistema `microduck`.
- Latencia y throughput no disponibles en la información proporcionada. Al ser un MLP de dimensión de entrada 61 y salida 14, la latencia por paso debería ser muy inferior al milisegundo en CPU moderna, pero no hay medición publicada.
- Para ejecutar la inferencia local de referencia: `uv run scripts/infer_policy.py --walking policy.onnx --new-cmd-obs`.

## Comparativa con modelos similares

No se dispone de información sobre políticas comparables (otros runs de Microduck, políticas de locomotion para cuadrúpedos pequeños como los de Unitree o cualquier baseline publicado) dentro de la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-walk-seed42 | no disponible | no aplica | 100 % éxito sin terminación; 0,258 m/s medios | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Run único: solo se entrena con semilla 42; la evaluación multi-semilla valida una sola política, no la robustez entre entrenamientos. El propio autor lo advierte.
- No probado en hardware físico: no hay evidencia de que la política funcione en un Microduck real; la brecha simulación-realidad (fricción, latencia, ruido de sensores) no se ha caracterizado.
- Error de seguimiento de velocidad elevado: con consigna de 0,50 m/s la velocidad media es de 0,247-0,258 m/s, es decir, aproximadamente la mitad de lo pedido.
- Alcance limitado a terreno plano: no se declara capacidad para escaleras, pendientes, irregularidades ni empujes externos.
- Sin datos de sesgo en el sentido lingüístico (no aplica), pero sí riesgo de sobreajuste al simulador concreto y a la revisión de código `29e887ecfbf5`; cambios en el simulador o en el modelo del servo pueden invalidar el comportamiento.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni soporte; el material es un estudio personal.
- Los resultados de benchmark están marcados como no verificados (`verified: false`) en el model-index.
- No usar como controlador de seguridad crítica sin validación independiente y sin mecanismos de parada de emergencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arabellako22/microduck-walk-seed42
- Repositorio Pollen Robotics microduck_rl: https://github.com/pollen-robotics/microduck_rl
- Revisión de código fuente usada: https://github.com/pollen-robotics/microduck_rl/commit/29e887ecfbf5d37144759e5a9f8a176dfb83d547
- PPO (Schulman et al., 2017): https://arxiv.org/abs/1707.06347
- Modelos de fricción del servo BAM: https://arxiv.org/abs/2410.08650
- Aleatorización de dinámica (Peng et al., 2017): https://arxiv.org/abs/1710.06537
- Aprendizaje de locomoción masivamente paralelo (Rudin et al., 2021): https://arxiv.org/abs/2109.11978
- Resultados crudos: `evaluation.json` y `evaluation_by_seed.csv` en el repositorio del modelo
