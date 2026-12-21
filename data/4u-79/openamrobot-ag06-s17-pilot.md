# 4u-79/openamrobot-ag06-s17-pilot

## Resumen

OpenAMRobot AG06 S17-3 Pilot es un conjunto de checkpoints de una política de imitación basada en ACT (Action Chunking with Transformers) entrenada para una tarea de robótica simulada de tipo "grocery pick-lift" (recoger y levantar productos de supermercado) en MuJoCo. Lo publica el usuario 4u-79 dentro del proyecto `openamrobot-embodied-ai`, y no es un modelo de lenguaje: es un policy checkpoint de robótica encarnada, con pesos en formato PyTorch (`.pt`) y un tamaño de repositorio de 0,5 GB.

El entrenamiento se realizó sobre el dataset `manasreddyarumalla/openamrobot-ag04-s17-pilot` con 200 episodios aceptados (160 de entrenamiento y 40 de validación), durante 5 épocas y 14.990 pasos totales (2.998 pasos por época). La model card declara explícitamente un estado de gobernanza `NOT_VERIFIED_PHYSICAL` y `production_acceptance: NOT_VERIFIED`, y lo etiqueta como "val-only pilot — never a test candidate", por lo que no debe considerarse un modelo listo para producción ni para evaluación en test.

Su relevancia es acotada: sirve como referencia reproducible de un pipeline de entrenamiento de políticas robóticas con trazabilidad de hashes, checkpoints intermedios y métricas de validación por época. No es un modelo de propósito general ni compite con LLM o modelos de visión-lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación para robótica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana temporal de observaciones no especificada) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), con checkpoints por paso y EMA |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking with Transformers), un enfoque de imitación que predice bloques de acciones futuras a partir de observaciones, con agregación temporal (`temporal_agg=true`, `temporal_agg_k=0.01`, `query_stride=1`). El entrenamiento se ejecutó durante 5 épocas con 2.998 pasos por época (14.990 pasos totales), con una tasa de aprendizaje decreciente desde 9,19e-5 hasta 5,00e-6 y un peso `kl_w` creciente de 2,0 a 10,0.

Las métricas de validación muestran una reducción sostenida del error: la L1 física de validación pasa de 0,8929° en la época 1 a 0,2694° en la época 5, y la norma L1 del prior de validación baja de 0,0784 a 0,0223. Se publican checkpoints intermedios cada 2.500 pasos (hasta 12.500) además del `best` (EMA de época 5) y el `last` (raw no EMA). La model card indica que `act_policy_ema.pt` es bit-idéntico a `act_policy_best.pt` (`max_abs_diff=0.0`) y se omite para no duplicar 64 MiB.

## Capacidades

- Predicción de acciones robóticas para la tarea simulada "grocery pick-lift" en MuJoCo.
- Agregación temporal de predicciones (`temporal_agg`) para suavizar la salida de la política.
- Checkpoints intermedios por paso para análisis de convergencia y reanudación.
- Versionado con hashes SHA-256 completos por checkpoint.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión-lenguaje.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM.
- No tiene capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Reproducción de experimentos de imitación robótica: los checkpoints por paso y los hashes permiten replicar exactamente la curva de entrenamiento y comparar configuraciones de `kl_w` y tasa de aprendizaje.
- Análisis de convergencia de políticas ACT: la tabla de métricas por época (L1 física y norma L1 del prior) sirve para estudiar cómo evoluciona el error de validación con 200 episodios.
- Línea base para comparar variantes de agregación temporal: el ajuste `temporal_agg_k=0.01` y `query_stride=1` documentado permite medir el impacto de estos hiperparámetros frente a otras configuraciones.
- Integración en pipelines de simulación MuJoCo: el checkpoint `best` (EMA) puede cargarse en el entorno `gym-dummy-run/mujoco-sim/grocery-pick-lift` para evaluar la política en simulación, siempre con la advertencia de que es un piloto val-only.
- Auditoría de gobernanza de modelos: el estado `NOT_VERIFIED_PHYSICAL` y los checks excusados (`C10_CALIBRATION`, `C10_REAL_EPISODE`) sirven como ejemplo de trazabilidad y de control de calidad en proyectos de IA encarnada.
- Estudio de retención de checkpoints: la publicación de checkpoints cada 2.500 pasos y la decisión de omitir `act_policy_ema.pt` por duplicidad bit-idéntica documentan una práctica concreta de gestión de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento y validación por época:

| Epoca | Paso | Train L1 Phys (°) | Val Prior L1 Norm | Val Prior L1 Phys (°) | LR | kl_w |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2.998 | 1,1211 | 0,0784 | 0,8929 | 9,19e-5 | 2,0 |
| 2 | 5.996 | 0,4054 | 0,0419 | 0,5167 | 6,83e-5 | 4,0 |
| 3 | 8.994 | 0,3125 | 0,0301 | 0,3763 | 3,86e-5 | 6,0 |
| 4 | 11.992 | 0,2531 | 0,0261 | 0,3146 | 1,43e-5 | 8,0 |
| 5 | 14.990 | 0,2366 | 0,0223 | 0,2694 | 5,00e-6 | 10,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,5 GB y la model card menciona que `act_policy_ema.pt` pesa 64 MiB, lo que sugiere que cada checkpoint individual es pequeño y cabe en GPU consumer.
- GPU recomendadas: no disponible. La model card reporta evaluación en CPU de Mac con un límite de tiempo por paso de 56 ms de mediana y 60 ms en p95, frente a los 33 ms a 30 Hz.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 64 MiB por checkpoint, aunque no se especifica VRAM mínima.
- Opciones de despliegue: carga directa en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: 56 ms de mediana y 60 ms p95 en CPU de Mac para el paso de inferencia; no se reportan cifras en GPU.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa. El modelo pertenece a la categoría de políticas ACT para robótica simulada, y en la información proporcionada solo se menciona el archivo congelado `4u-79/openamrobot-ag06-act-s11` (S15) como referencia separada e intacta, sin métricas comparables publicadas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openamrobot-ag06-s17-pilot | no disponible | no disponible | Val L1 Phys 0,2694° (época 5) | no disponible | Hugging Face |
| openamrobot-ag06-act-s11 (S15) | no disponible | no disponible | no disponible | no disponible | Hugging Face (archivo congelado) |

## Limitaciones y advertencias

- Estado de gobernanza `NOT_VERIFIED_PHYSICAL`: no se ha verificado en hardware físico.
- `production_acceptance: NOT_VERIFIED`: no apto para aceptación en producción.
- Etiquetado "val-only pilot — never a test candidate": no debe usarse como candidato de evaluación en test.
- Checks excusados: `C10_CALIBRATION (not_measured)` y `C10_REAL_EPISODE (synthetic)`.
- Entrenado con solo 200 episodios (160 train / 40 val), lo que limita la generalización.
- La política C10 deriva de un placeholder no revisado de AG04 sin cambios de umbral.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Sin información sobre sesgos, alucinación o idiomas (no aplica, al no ser un modelo de lenguaje).
- El límite de tiempo por paso en CPU de Mac (56 ms mediana / 60 ms p95) supera el objetivo de 33 ms a 30 Hz, lo que puede afectar el control en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/4u-79/openamrobot-ag06-s17-pilot
- Repositorio de código de entrenamiento: `4u-79/openamrobot-embodied-ai` (rama `feat/ag06-s17-ckpt-retention-and-ema-label`, commit `3c982899ea1ea6c0d4dd897d833e5d4d3c961d89`)
- Dataset: `manasreddyarumalla/openamrobot-ag04-s17-pilot` (commit `672fedb572571187e79894fcad9578809b29276f`)
- Archivo congelado S15: `4u-79/openamrobot-ag06-act-s11`
- Política C10: `gym-dummy-run/mujoco-sim/grocery-pick-lift/s17-pilot-da577de4c05d` (SHA-256 `1e4add2d4866f1ba85af16f8115fa53465faf24ef6ffca60c9966aff0df66cad`)
- Informe de gate C10 (SHA-256): `6953012da9e415dbcf161fef6130b981619e18f2f9c9299d0b8d671f797d4927`
