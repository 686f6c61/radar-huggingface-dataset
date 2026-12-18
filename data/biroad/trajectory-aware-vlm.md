# BiroAd/trajectory-aware-vlm

## Resumen

Trajectory-Aware VLM es un planificador de trayectorias para conduccion autonoma desarrollado por Adam Mark Biro (Universidad de Tecnologia y Economia de Budapest, 2026) como parte de su tesis de master. El modelo adapta el VLM Qwen3.5-4B mediante LoRA para seleccionar una trayectoria entre un vocabulario fijo de 16.384 candidatas, a partir de seis imagenes de camara, el estado del ego y la orden de navegacion.

La relevancia del modelo reside en su enfoque de planificacion como clasificacion sobre un vocabulario discreto de trayectorias, combinando una cabeza de politica (probabilidad por candidata) con ocho cabezas de puntuacion que predicen los sub-scores de NAVSIM. En tiempo de inferencia, reglas de seleccion combinan ambas senales. Alcanza 91.8 PDMS en navtest (NAVSIM v1) y 90.6 EPDMS en navtest (NAVSIM v2), resultados competitivos en el benchmark.

El modelo se distribuye como checkpoints de solo parametros entrenados (adaptadores LoRA, queries del planificador, codificador de estado del ego y cabezas), cargando el backbone congelado desde Qwen/Qwen3.5-4B. No es un modelo de proposito general: esta disenado y evaluado exclusivamente sobre splits de NAVSIM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen3.5-4B adaptado con LoRA + cabezas de politica y puntuacion |
| Parametros totales | no disponible (backbone Qwen3.5-4B congelado + adaptadores LoRA; tamano del repo 0.8 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en float32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoints PyTorch (.ckpt), float32 |

## Arquitectura y entrenamiento

El planificador parte de Qwen3.5-4B congelado y anade adaptadores LoRA en el modelo de lenguaje y en el codificador visual. Sobre esa base incorpora queries del planificador, un codificador de estado del ego y dos conjuntos de cabezas: una cabeza de politica que asigna probabilidad a cada una de las 16.384 trayectorias candidatas, y ocho cabezas de puntuacion que predicen los sub-scores de NAVSIM. La entrada combina seis imagenes de camara, el estado del ego y la orden de navegacion.

El entrenamiento se realizo en cuatro etapas segun los checkpoints publicados: una etapa 2 congelada, una etapa 3 donde se entrena la cabeza de politica sobre el modelo de la etapa 2 congelado (incluye un decodificador BEV auxiliar), y una etapa 4 de aprendizaje por refuerzo con beta = 0.005 en la que las cabezas de puntuacion permanecen congeladas. Los datos de entrenamiento provienen exclusivamente de NAVSIM navtrain (OpenScene, derivado de nuPlan). En inferencia, las reglas finales combinan la probabilidad de la politica con los sub-scores predichos por el scorer (por ejemplo, regla de mezcla con lambda = 10) y una etapa de consistencia temporal que compara con el plan de 0.5 s antes.

## Capacidades

- Planificacion de trayectorias en conduccion autonoma: selecciona una trayectoria entre 16.384 candidatas a partir de seis camaras, estado del ego y orden de navegacion.
- Prediccion de sub-scores de NAVSIM mediante ocho cabezas de puntuacion.
- Razonamiento multimodal sobre imagenes de camara combinadas con estado numerico del ego.
- Seleccion con reglas de mezcla (log p + lambda * log score predicho) y consistencia temporal entre pasos.
- Decodificacion BEV auxiliar (presente en el checkpoint de la etapa 3).
- No dispone de tool calling, soporte de agentes generico ni capacidades multilingues de proposito general.

## Casos de uso

- Evaluacion en el benchmark NAVSIM: el modelo esta pensado para reproducir los resultados oficiales en navtest y navhard_two_stage, usando los scripts del repositorio y los checkpoints de politica y scorer.
- Investigacion en planificacion end-to-end: sirve como linea base para estudiar la seleccion sobre vocabulario discreto de trayectorias frente a metodos de regresion directa.
- Analisis de reglas de seleccion: permite comparar reglas de mezcla, shortlist y consistencia temporal sobre las mismas predicciones, aislando el efecto de cada componente.
- Estudio de adaptacion LoRA sobre VLMs: el diseno (backbone congelado + adaptadores + cabezas) es replicable para otros dominios de planificacion con vocabulario discreto.
- Comparacion de estrategias de RL: la etapa 4 con beta = 0.005 y cabezas de puntuacion congeladas permite analizar el efecto del refuerzo sobre la politica.
- Reproduccion academica: el repositorio incluye guia completa de reproduccion, configuraciones Hydra y scripts de evaluacion para validar los numeros publicados.

## Benchmarks y rendimiento

| Benchmark | Regla de seleccion | Media ± SD (4 ejecuciones) | Este checkpoint |
|---|---|---|---|
| navtest PDMS (NAVSIM v1) | mixture | 91.8 ± 0.1 | 91.8 |
| navtest EPDMS (NAVSIM v2) | mixture + consistency | 90.6 ± 0.2 | 90.6 |
| navhard two-stage EPDMS | shortlist + consistency | 43.5 ± 0.7 | 43.4 |

La regla de mezcla sola (lambda = 10) obtiene 89.5 EPDMS en navtest. Los pesos publicados corresponden a la ejecucion con semilla 0 de las cuatro.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 0.8 GB y los checkpoints son de 364 MB y 395 MB en float32, pero la inferencia requiere cargar el backbone Qwen3.5-4B congelado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; depende del backbone Qwen3.5-4B y de la carga de seis imagenes de camara.
- Opciones de despliegue: scripts propios del repositorio (`predict_vision_llm_lora.py`) y scripts Slurm de evaluacion; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El modelo pertenece a la categoria de planificadores VLM para NAVSIM, pero no se proporcionan datos de alternativas comparables (parametros, contexto, rendimiento o licencia de otros modelos).

## Limitaciones y advertencias

- El planificador predice trayectorias para el benchmark NAVSIM a partir de datos de sensores registrados; fue evaluado solo en simulacion no reactiva y de dos etapas.
- No esta destinado a uso en un vehiculo real.
- Entrenado y evaluado exclusivamente en splits de NAVSIM (navtrain); no hay evidencia de generalizacion fuera de ese dominio.
- Los checkpoints contienen solo parametros entrenados; es obligatorio descargar Qwen/Qwen3.5-4B para reconstruir el modelo.
- La etapa 4 de RL no incluye las cabezas de puntuacion (congeladas), por lo que la evaluacion final requiere ambos checkpoints (`stage3_scorer.ckpt` y `stage4_rl_policy.ckpt`).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en el sentido de VLM generico, ni sobre idiomas soportados.
- Licencia apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/BiroAd/trajectory-aware-vlm
- Repositorio GitHub: https://github.com/BiroAd/trajectory-aware-vlm
- Guia de reproduccion (seccion 7.2, scores oficiales): https://github.com/BiroAd/trajectory-aware-vlm/blob/main/docs/vision_llm_lora_reproduce.md#72-official-navtest--navhard-scores
- Guia de reproduccion (seccion 7.3, regla de consistencia): https://github.com/BiroAd/trajectory-aware-vlm/blob/main/docs/vision_llm_lora_reproduce.md#73-final-rule-consistency-ec-rule-on-top-of-a-base-rule
- Guia de reproduccion (seccion 7.4, PDMS v1): https://github.com/BiroAd/trajectory-aware-vlm/blob/main/docs/vision_llm_lora_reproduce.md#74-navsim-v1-pdms-with-the-v1-comfort-term
- Guia de reproduccion (seccion 7.7, envio al leaderboard navhard): https://github.com/BiroAd/trajectory-aware-vlm/blob/main/docs/vision_llm_lora_reproduce.md#77-navhard-leaderboard-submission
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
