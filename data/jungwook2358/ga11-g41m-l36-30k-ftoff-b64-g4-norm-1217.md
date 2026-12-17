# jungwook2358/ga11-g41m-l36-30k-ftoff-b64-g4-norm-1217

## Resumen

`ga11-g41m-l36-30k-ftoff-b64-g4-norm-1217` es un checkpoint de ajuste fino (fine-tuning) para robótica publicado por el usuario `jungwook2358` en Hugging Face, etiquetado con el pipeline `robotics`. Según la model card, se trata de un ajuste sobre las 11 tareas de DexBench GA11 (entorno RB-Y1 con mano Wuji) partiendo de los pesos de mid-training de 30K iteraciones de la base Gen4.1, dentro de la línea de código RLDX-2-VWAM (`1120-aligned`, commit 784626ff).

El modelo está orientado a políticas robóticas de manipulación diestra (dexbench), no a generación de texto ni a conversación. El run se denomina `mt_l36_ft_off`, con PointFlow activo en los bloques 0-35 durante el mid-training y desactivado en el fine-tuning, clase de job normal, con 4 GPU x 16 = 64 clips por paso y 60K pasos planificados.

La relevancia es limitada fuera de su contexto experimental: es un artefacto de investigación con 0 descargas y 0 likes, sin model card descriptiva de arquitectura, parámetros ni resultados. Su interés principal es la reproducibilidad del pipeline de entrenamiento (configuración, logs y checkpoints en formato distribuido del trainer).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política robótica basada en PointFlow, según el nombre del run; detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoints del trainer en formato distribuido (`checkpoints/iter_*/model`, pesos regulares + EMA); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de mencionar que el run `mt_l36_ft_off` combina mid-training con PointFlow en los bloques 0-35 y fine-tuning sin PointFlow. El identificador del modelo sugiere una configuración de 41M de parámetros, 36 capas, 30K iteraciones de base, batch 64, 4 GPU y normalización, aunque estos valores se deducen del nombre y no están confirmados en la documentación.

El entrenamiento parte de los pesos de mid-training de 30K de la base Gen4.1 y se ajusta sobre 11 tareas de DexBench GA11 en el entorno RB-Y1 con mano Wuji. Se planificaron 60K pasos con 4 GPU x 16 = 64 clips por paso, clase de job normal. El run de W&B se identifica como `vwam_dexbench_release_2026_11_ga11_gen41base_ftoff_frommtl3630k_b64_60k`. El código corresponde a la línea RLDX-2-VWAM `1120-aligned`, commit 784626ff, lanzado mediante `vwam/dexbench_ft/train_ga11.sh` con la configuración `vwam/configs/v2611_dexbench_11task_default.yaml`. El estado del optimizador no se ha subido. No se especifican volúmenes de datos, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Política robótica para manipulación diestra en el entorno RB-Y1 con mano Wuji (11 tareas de DexBench GA11).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- Se incluyen pesos regulares y EMA en el checkpoint, lo que permite evaluar ambas variantes.

## Casos de uso

- Evaluación de políticas de manipulación diestra en DexBench GA11: el checkpoint permite reproducir el ajuste sobre las 11 tareas del benchmark y comparar el rendimiento de los pesos regulares frente a los EMA.
- Investigación en transferencia desde mid-training: sirve para estudiar el efecto de partir de los pesos Gen4.1 de 30K y desactivar PointFlow durante el fine-tuning.
- Reproducción de experimentos de robótica: la inclusión de configuración resuelta y log de entrenamiento en `records/` facilita replicar el run con el código RLDX-2-VWAM indicado.
- Análisis de la contribución de PointFlow: al comparar este run (`ft_off`) con variantes con PointFlow activo, se puede aislar su impacto en las tareas de DexBench.
- Punto de partida para fine-tuning adicional: los checkpoints en formato distribuido del trainer permiten continuar el entrenamiento en el mismo framework.
- Estudio de estabilidad de entrenamiento con EMA: los pesos EMA permiten analizar la convergencia y la robustez de la política en tareas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es de 0.0 GB y no se publican detalles de parámetros ni precisión).
- GPU recomendadas: no disponible; el entrenamiento se realizó con 4 GPU, sin especificar modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan; los pesos están en formato de checkpoint distribuido del trainer, no en safetensors ni GGUF, por lo que no son directamente compatibles con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas robóticas de manipulación diestra en DexBench GA11) con datos públicos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La licencia es `other` sin texto de licencia publicado en la información disponible; no se puede confirmar el uso comercial.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no es de lenguaje.
- Es un artefacto experimental con 0 descargas y 0 likes; no hay evidencia de validación externa.
- Los pesos están en formato de checkpoint distribuido del trainer y el estado del optimizador no se ha subido, lo que limita la reanudación exacta del entrenamiento.
- No se publican métricas de rendimiento en las tareas de DexBench GA11, por lo que no se puede evaluar su calidad sin ejecutar la evaluación.
- El identificador sugiere 41M de parámetros, pero no está confirmado en la documentación; cualquier estimación de recursos debe tratarse como no verificada.
- La fecha de creación y actualización indicada (2026-12-17) es posterior a la fecha actual, lo que puede indicar un artefacto de metadatos o una publicación programada; conviene verificarlo antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/ga11-g41m-l36-30k-ftoff-b64-g4-norm-1217
- Código RLDX-2-VWAM (línea `1120-aligned`, commit 784626ff): no se proporciona URL en la información disponible.
- Run de W&B `vwam_dexbench_release_2026_11_ga11_gen41base_ftoff_frommtl3630k_b64_60k`: no se proporciona URL en la información disponible.
- Configuración `vwam/configs/v2611_dexbench_11task_default.yaml` y script `vwam/dexbench_ft/train_ga11.sh`: no se proporciona URL en la información disponible.
