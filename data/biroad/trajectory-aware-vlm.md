# BiroAd/trajectory-aware-vlm

## Resumen

Trajectory-aware-vlm es un planificador de trayectorias para conducción autónoma desarrollado por Ádám Márk Biró (Universidad de Tecnología y Economía de Budapest) como parte de su tesis de máster. El modelo adapta Qwen3.5-4B mediante LoRA para seleccionar un plan de movimiento a partir de un vocabulario fijo de 16.384 trayectorias candidatas, utilizando seis imágenes de cámara, el estado del vehículo (ego state) y el comando de navegación como entradas.

La arquitectura combina el backbone de lenguaje y visión congelado de Qwen3.5-4B con adaptadores LoRA entrenados, queries de planificación, un codificador de estado del ego y varias cabeceras de salida. Una cabecera de política asigna una probabilidad a cada trayectoria candidata, mientras que ocho cabeceras de puntuación predicen las subpuntuaciones de NAVSIM. En tiempo de inferencia, reglas de selección combinan ambas señales para elegir el plan final.

El modelo es relevante porque demuestra que un VLM de tamaño medio (4B parámetros) puede alcanzar resultados competitivos en el benchmark NAVSIM de conducción autónoma end-to-end, con 91,8 PDMS en navtest (NAVSIM v1) y 90,6 EPDMS en navtest (NAVSIM v2). Se publica bajo licencia Apache 2.0 junto con los checkpoints de las etapas 3 y 4 del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (Qwen3.5-4B) con LoRA, cabecera de política y ocho cabeceras de puntuación; decoder BEV auxiliar en la etapa 3 |
| Parametros totales | Backbone base de 4B (Qwen3.5-4B) más adaptadores LoRA y cabeceras; el checkpoint de política ocupa 364 MB y el del scorer 395 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en float32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (.ckpt) en float32; backbone cargado desde Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como backbone congelado y le añade adaptadores LoRA tanto en el modelo de lenguaje como en el codificador visual. Sobre esa base se incorporan queries de planificación, un codificador del estado del ego y un conjunto de cabeceras: una cabecera de política que distribuye probabilidad sobre 16.384 trayectorias candidatas y ocho cabeceras de puntuación que predicen las subpuntuaciones de NAVSIM. La etapa 3 incluye además un decoder BEV auxiliar.

El entrenamiento se realizó exclusivamente sobre el split navtrain de NAVSIM (OpenScene, derivado de nuPlan). El proceso consta de cuatro etapas: la etapa 3 entrena la cabecera de política sobre el modelo de la etapa 2 congelado, y la etapa 4 aplica aprendizaje por refuerzo (RL-3, β = 0,005) durante una época. Las cabeceras de puntuación permanecen congeladas durante la etapa de RL, por lo que el checkpoint de la etapa 4 no las incluye y las subpuntuaciones finales se toman del checkpoint de la etapa 3. En test se aplican reglas de selección que combinan la probabilidad de la política con las puntuaciones predichas (por ejemplo, regla mixture con log p + 10 · log score predicho) y, opcionalmente, un paso de consistencia.

## Capacidades

- Planificación de trayectorias end-to-end: selecciona un plan entre 16.384 candidatas a partir de seis imágenes de cámara, estado del ego y comando de navegación.
- Predicción de subpuntuaciones NAVSIM: ocho cabeceras estiman métricas parciales que alimentan las reglas de selección.
- Razonamiento viso-lingüístico heredado del backbone Qwen3.5-4B (capacidades generales del modelo base, no evaluadas específicamente en esta ficha).
- Procesamiento multimodal: integra percepción visual (cámaras) con estado numérico del vehículo y comandos de navegación.
- Selección guiada por reglas: combina probabilidad de política y puntuaciones predichas, con paso opcional de consistencia.
- Evaluación en simulación no reactiva y two-stage sobre los splits navtest y navhard_two_stage.

## Casos de uso

- Investigación en conducción autónoma end-to-end: sirve como referencia reproducible para estudiar planificadores basados en VLM sobre NAVSIM, con código y guía de reproducción en el repositorio de GitHub.
- Benchmarking de planificadores: permite comparar estrategias de selección (mixture, shortlist, consistency) sobre las mismas predicciones, ya que el modelo separa política y scorer.
- Estudio de adaptación LoRA sobre VLMs: el diseño con backbone congelado y adaptadores facilita analizar cuánto rendimiento aporta el ajuste fino ligero frente al modelo base.
- Experimentos de aprendizaje por refuerzo en planificación: la etapa 4 (RL-3) documenta cómo aplicar RL sobre una política de selección discreta con cabeceras congeladas.
- Generación de datos sintéticos de trayectorias para simulación: las 16.384 candidatas y sus puntuaciones pueden usarse para analizar distribuciones de planes en escenarios de NAVSIM.
- Docencia y tesis: el modelo y su guía de reproducción sirven como material didáctico para cursos de percepción y planificación en conducción autónoma.

## Benchmarks y rendimiento

| Benchmark | Regla de selección | Media ± SD de 4 ejecuciones | Este checkpoint |
|---|---|---|---|
| navtest PDMS (NAVSIM v1) | mixture | 91,8 ± 0,1 | 91,8 |
| navtest EPDMS (NAVSIM v2) | mixture + consistency | 90,6 ± 0,2 | 90,6 |
| navhard two-stage EPDMS | shortlist + consistency | 43,5 ± 0,7 | 43,4 |

Los resultados corresponden a la media y desviación estándar de cuatro entrenamientos completos; los pesos publicados son una de esas cuatro ejecuciones (seed 0).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; requiere cargar el backbone Qwen3.5-4B (aproximadamente 8 GB en float32, menos con cuantización) más los checkpoints LoRA y cabeceras (364 MB y 395 MB).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del backbone, una GPU con al menos 16 GB de VRAM es un punto de partida razonable, aunque no confirmado por el autor.
- Cabe en GPU de consumo: probablemente sí en modelos con 16-24 GB de VRAM (por ejemplo, RTX 4090), aunque no está confirmado en la documentación.
- Opciones de despliegue: el flujo oficial usa scripts del repositorio de GitHub (`predict_vision_llm_lora.py`, `run_vision_llm_lora_score_predictions_slurm.sh`) sobre NAVSIM; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El modelo se evalúa únicamente sobre NAVSIM y no se ofrecen resultados frente a planificadores alternativos en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo predice trayectorias para el benchmark NAVSIM a partir de datos de sensores registrados; solo se evaluó en simulación no reactiva y two-stage.
- No está destinado a su uso en un vehículo real, tal como indica explícitamente el autor.
- Entrenado y evaluado exclusivamente en splits de NAVSIM (navtrain, navtest, navhard_two_stage); no se garantiza generalización a otros dominios o datasets.
- Los checkpoints contienen solo parámetros entrenados (LoRA, queries, codificador del ego y cabeceras); es imprescindible descargar el backbone Qwen3.5-4B por separado.
- El checkpoint de la etapa 4 no incluye las cabeceras de puntuación, que deben tomarse del checkpoint de la etapa 3; usar solo el de política produce resultados incompletos.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la documentación; el modelo selecciona entre candidatas fijas, lo que acota el espacio de salida pero no elimina errores de planificación.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones de seguridad del dominio (conducción) deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/BiroAd/trajectory-aware-vlm
- Repositorio GitHub: https://github.com/BiroAd/trajectory-aware-vlm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cita de la tesis: Biró, Ádám Márk. *Trajectory-Aware Vision-Language Models for End-to-End Autonomous Driving*. Tesis de máster, Budapest University of Technology and Economics, 2026.
