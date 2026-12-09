# DHDRL/monsoon-rl

## Resumen

Monsoon-RL es un modelo de aprendizaje por refuerzo profundo desarrollado por DHDRL para la inspección de riesgo meteorológico en zonas arroceras de Indonesia bajo un presupuesto de inspección limitado. No es un modelo de lenguaje: es una política de decisión entrenada con MaskablePPO sobre un entorno Gymnasium que mantiene creencias por zona y selecciona qué zona inspeccionar para maximizar la detección de riesgos agrícolas (sequía, inundación, presión fúngica) con recursos escasos.

La arquitectura combina un extractor de características GRU equivariante a zonas (`ZoneEquivariantMaskablePolicy`), que comparte pesos entre zonas y puntúa los logits de inspección por zona antes del pooling, con una ruta de valor permutación-invariante que permite transferir la mayor parte de los pesos cuando cambia el número de zonas (`n_zones`). El entrenamiento sigue un currículo con modos de presupuesto (`triage`, `scarce`, `full`) y una receta validada de 2,4 millones de pasos con `precip_scale=40.0`.

El modelo es relevante por su enfoque de IA de frontera para agricultura y clima: un agente que decide dónde mirar antes de que ocurra una pérdida de cosecha, con exportación ONNX → MNN y un runtime C++ para inferencia en el borde. Es código de investigación, no un servicio de alertas en producción, y sus métricas de acierto proceden por ahora de episodios sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaskablePPO (stable-baselines3) con extractor GRU equivariante a zonas (`ZoneEquivariantMaskablePolicy`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entorno con `max_steps` configurable y `n_zones` variable |
| Tipos de cuantizacion | int8 (exportación MNN); pesos PyTorch en precisión nativa para entrenamiento |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.zip` (checkpoint stable-baselines3), `.onnx`, `.mnn` |
| Libreria | stable-baselines3 / sb3-contrib |
| Tamano del repo | 0,1 GB |
| Dependencias | torch>=2.0, gymnasium>=0.29, stable-baselines3>=2.0, sb3-contrib>=2.0, numpy>=1.24 |
| Hardware | GPU recomendada para entrenamiento; CPU suficiente en inferencia |

## Arquitectura y entrenamiento

La política se apoya en `MaskablePPO` de sb3-contrib, que aplica máscaras de acción para impedir seleccionar zonas ya inspeccionadas o no válidas en el paso actual. El extractor `ZoneEquivariantMaskablePolicy` procesa cada zona con pesos compartidos (equivarianza a permutaciones y a cambios en `n_zones`), normaliza la precipitación con `precip_scale=40.0` y puntúa los logits de inspección por zona antes del pooling. La ruta de valor se mantiene invariante a permutaciones para que la mayor parte de los pesos se transfiera entre configuraciones con distinto número de zonas.

El entorno `weather_forecast_env.py` mantiene un mapa de creencias por zona, inyecta `EpisodeContext` real, soporta modos de presupuesto `triage`, `scarce` y `full`, y baraja el orden de zonas por episodio. Las recompensas se basan en un scorer determinista y calibrado económicamente (`crop_risk_scorer.py`), junto con climatología por zona (`climatology.py`, `indonesia_zones.py`). La receta recomendada entrena con `--n-zones 2 --budget-mode triage --steps 2400000 --clean-episode-ratio 0.80 --event-spatial-correlation 0.50 --precip-scale 40.0`. Los datos de entrenamiento son mayoritariamente sintéticos; el autor reconoce que la evaluación sobre trayectorias L1 reales está pendiente.

## Capacidades

- Selección de zona de inspección bajo presupuesto escaso (modo `triage` con `max_steps < n_zones`).
- Detección de riesgo condicionada por señal: sequía, inundación y presión fúngica confirmadas al 100% en episodios sintéticos a 2,4 millones de pasos.
- Transferencia de pesos entre configuraciones con distinto `n_zones` gracias a la equivarianza de zona.
- Robustez frente al orden de zonas mediante barajado por episodio (conteos por slot ~50/50).
- Exportación a ONNX y MNN con cuantización int8 para inferencia en el borde.
- Runtime C++ (`edge_wrapper.cpp`) con estado oculto GRU externo.
- Evaluación sobre trayectorias reales mediante `evaluate_checkpoint_real.py` (etiquetas L1, delta de creencias, control `zero_inspect`).
- Puntuación determinista de riesgo de cultivo calibrada con economía agrícola.

## Casos de uso

- Triage de inspecciones de campo: el agente decide qué zona arrocera visitar primero cuando el número de inspectores es menor que el de zonas, usando el modo `triage` con `max_steps < n_zones` y barajado de orden para evitar sesgos de posición.
- Alertas tempranas de sequía: con la selección condicionada por riesgo confirmada al 100% en episodios sintéticos, el modelo puede priorizar zonas con señal de déficit hídrico antes de que la pérdida sea irreversible.
- Alertas tempranas de inundación: la misma política, entrenada con `event-spatial-correlation=0.50`, identifica zonas con presión de inundación y permite activar protocolos de drenaje o seguro agrícola.
- Vigilancia de presión fúngica: requiere la receta completa de 2,4 millones de pasos (a 250k pasos el acierto se queda en 57-67%), adecuada para campañas de temporada con planificación semanal.
- Despliegue en el borde: la ruta ONNX → MNN con cuantización int8 y el wrapper C++ permiten ejecutar la política en dispositivos de campo con conectividad limitada, sin depender de un servidor central.
- Simulación y planificación de campañas: el entorno Gymnasium permite evaluar políticas de asignación de presupuesto antes de desplegarlas, comparando modos `triage`, `scarce` y `full`.
- Investigación en RL con equivarianza: la separación entre logits por zona y ruta de valor invariante sirve como banco de pruebas para transferencia de pesos entre tamaños de problema.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Selección de zona por sequía (sintético) | 100% | 2,4M pasos, n=76, dos bloques de semilla + transferencia ρ=0,85 |
| Selección de zona por inundación (sintético) | 100% | 2,4M pasos, n=97, dos bloques de semilla + transferencia ρ=0,85 |
| Selección de zona por hongos/enfermedad (sintético) | 100% | 2,4M pasos, n=95; a 250k pasos se quedaba en 57-67% |
| Robustez al orden de zonas | ~50/50 por slot | Confirmado a 250k y 2,4M pasos |
| Evaluación sobre trayectorias L1 reales | Pendiente | `evaluate_checkpoint_real.py` no ejecutado sobre checkpoint de triage |
| Replicación multi-semilla | Pendiente | Un único entrenamiento (`--seed 7`) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje. Las cifras anteriores son las únicas disponibles y proceden de episodios sintéticos.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0,1 GB y la política es una red GRU pequeña, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas para entrenamiento: cualquier GPU con soporte CUDA y torch>=2.0; el autor indica que una GPU acelera el entrenamiento pero una CPU también es viable.
- GPU consumer: sí, cabe en RTX 3060, RTX 4060, RTX 4090 y similares; en inferencia puede ejecutarse solo en CPU.
- Despliegue: stable-baselines3 (PyTorch) para entrenamiento y evaluación; ONNX Runtime y MNN para el borde; runtime C++ propio (`edge_wrapper.cpp`) con estado oculto GRU externo.
- Latencia y throughput: no disponibles; el autor no publica cifras de latencia ni de throughput para la ruta MNN/C++.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Monsoon-RL (DHDRL) | RL (MaskablePPO + GRU equivariante) | no disponible | no aplica | AGPL-3.0 | Hugging Face, 34 descargas |
| Políticas PPO estándar (stable-baselines3) | RL genérico | no disponible | no aplica | MIT | PyPI |
| MaskablePPO con MultiInputPolicy (sb3-contrib) | RL con máscaras | no disponible | no aplica | MIT | PyPI |
| Agentes RL para agricultura de precisión (literatura) | RL específico de dominio | no disponible | no aplica | variable | papers |

La comparativa directa con alternativas de la misma categoría (RL para agricultura y clima) no está disponible en la información proporcionada. Frente a PPO/MaskablePPO genéricos, Monsoon-RL aporta el entorno de creencias por zona, el scorer de riesgo calibrado y la ruta de exportación a borde, pero no publica métricas comparables de rendimiento agregado.

## Limitaciones y advertencias

- Pila de investigación: no hay guardia 24/7, SLA de feeds ni certificación regulatoria.
- Entrenamiento mayoritariamente sintético; la evaluación sobre trayectorias L1 reales está pendiente.
- Las métricas de acierto de selección de zona (100%) proceden de episodios sintéticos y no de datos de campo.
- El resultado a 2,4 millones de pasos proviene de una única ejecución (`--seed 7`); no se ha replicado con una segunda semilla, y `train_kaggle.py` no fija por separado la semilla de inicialización de pesos de PyTorch.
- Las métricas de creencia de recorrido completo o de longitud de episodio no miden habilidad de selección de zona; hay que evaluar con `max_steps < n_zones` y barajado de orden.
- La ruta MNN/C++ es orientativa para exportación, no un despliegue de borde validado en producción.
- Licencia AGPL-3.0: cualquier uso en red o servicio modificado obliga a liberar el código derivado; revisar implicaciones para uso comercial cerrado.
- Sin datos publicados de sesgos, alucinación (no aplica como tal, pero sí riesgo de decisiones erróneas) ni cobertura multilingüe.
- El modelo depende de la calidad de la climatología y del scorer de riesgo; errores en `crop_risk_scorer.py` o en las etiquetas L1 se propagan directamente a las decisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DHDRL/monsoon-rl
- Repositorio de stable-baselines3: https://github.com/DLR-RM/stable-baselines3
- sb3-contrib (MaskablePPO): https://github.com/Stable-Baselines-Team/stable-baselines3-contrib
- Gymnasium: https://gymnasium.farama.org/
- MNN (Alibaba): https://github.com/alibaba/MNN
- ONNX: https://onnx.ai/
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
