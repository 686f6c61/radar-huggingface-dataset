# cbmusetti/reward-model-english_and_spanish_with_ties

## Resumen

`cbmusetti/reward-model-english_and_spanish_with_ties` es un modelo de recompensa por pares (pairwise reward model) especializado en humor, desarrollado por cbmusetti como parte de una tesis sobre generacion de humor con aprendizaje por refuerzo. Dado un texto de noticia y dos chistes candidatos, el modelo puntua cada chiste de forma que el preferido por humanos recibe una recompensa mayor. Se construye sobre el encoder `microsoft/mdeberta-v3-base` y anade una cabeza de clasificacion por pares con un umbral de empate aprendido (variante `RewardModelWithTies`, basada en Bradley-Terry).

Su relevancia es acotada pero concreta: sirve como funcion de recompensa en pipelines de RLHF o generacion aumentada con busqueda para tareas de humor en ingles y espanol, un dominio donde los reward models genericos suelen fallar. El repositorio incluye dos variantes: el mejor trial individual de una busqueda de hiperparametros con Optuna (`best_trial/`) y un ensamblado final de tres semillas (`ensemble/`), que es el recomendado por el autor. El modelo se distribuye en formato `safetensors` bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mDeBERTa-v3-base) con cabeza de clasificacion por pares |
| Parametros totales | no disponible (heredados de mdeberta-v3-base; no se indica cifra en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`max_length` en la configuracion de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), espanol (es) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de `transformers` con wrapper de configuracion propio) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base`, un encoder transformer multilingue, y le anade una cabeza de recompensa que implementa Bradley-Terry con un umbral de empate aprendido: los pares igualmente graciosos se clasifican como empates en lugar de forzar una preferencia. La variante se denomina `RewardModelWithTies`. El checkpoint es un `sequence-classification` estandar de `transformers` mas un wrapper de configuracion que restaura `max_length`, umbral de empate y demas parametros de entrenamiento.

El entrenamiento se realizo sobre un conjunto de datos de pares de chistes con etiquetas de preferencia humana: 5081 pares de entrenamiento y 3428 de test (semilla de particion 42), conservando los empates. La busqueda de hiperparametros se hizo con Optuna; el mejor trial (trial 16, objetivo cross-validated 0.5022) uso `batch_size` 64, `dropout` 0.1744, `encoder_learning_rate` 1.814e-05, `head_learning_rate` 0.0002694, 6 epocas, `freeze_strategy` "all", `layer_lr_decay` 0.9614, `max_length` 256, `micro_batch_size` 16, scheduler lineal, `warmup_ratio` 0.08578 y `weight_decay` 0. El ensamblado final reentrena la configuracion ganadora sobre todo el split de entrenamiento con tres semillas (42, 43, 44) y promedia las recompensas entre miembros.

## Capacidades

- Puntuacion de pares de chistes: dado un texto de noticia y dos chistes candidatos, devuelve una recompensa por chiste que refleja la preferencia humana.
- Manejo de empates: la variante `RewardModelWithTies` clasifica pares igualmente graciosos como empates mediante un umbral aprendido.
- Multilingue limitado: ingles y espanol.
- Uso como funcion de recompensa en RLHF y en generacion aumentada con busqueda (best-of-N, reranking).
- No es un modelo generativo: no produce texto, solo puntuaciones.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no aplica a un reward model).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- RLHF para generacion de humor: usar el modelo como funcion de recompensa en un bucle de aprendizaje por refuerzo para ajustar un LLM generador de chistes, comparando candidatos generados contra el texto de noticia de contexto.
- Reranking de chistes en produccion: generar N candidatos con un LLM y seleccionar el de mayor recompensa antes de mostrarlo al usuario, reduciendo la probabilidad de chistes fallidos.
- Evaluacion automatica de sistemas de generacion de humor: puntuar pares de salidas de dos modelos para comparar su calidad sin anotacion humana adicional.
- Filtrado de datos de entrenamiento: descartar chistes de baja calidad en un corpus antes de usarlos para entrenar o ajustar un modelo generativo.
- Investigacion academica en humor computacional: reproducir o extender los experimentos de la tesis con los logs y codigo publicados en el repositorio.
- Deteccion de preferencias en espanol e ingles: aplicar el modelo a pares de respuestas en tareas de generacion creativa fuera del dominio estricto de chistes, siempre que el formato de entrada (noticia + dos candidatos) se respete.

## Benchmarks y rendimiento

Metricas del ensamblado final (`ensemble/`, 3 semillas: 42, 43, 44) sobre el conjunto de test:

| Modelo | `non_tied_preference_accuracy` | `three_way_accuracy` | `tie_recall` | `tie_precision` | `eval_loss` | `mean_margin` |
|---|---|---|---|---|---|---|
| `RewardModelWithTies_seed_42` | 0.6016 | 0.4927 | 0 | 0 | 1.044 | 0.1726 |
| `RewardModelWithTies_seed_43` | 0.6105 | 0.4988 | 0.01939 | 0.2353 | 1.042 | 0.2424 |
| `RewardModelWithTies_seed_44` | 0.608 | 0.4977 | 0.01131 | 0.3043 | 1.053 | 0.216 |
| `seeds_mean` | 0.6067 | 0.4964 | 0.01023 | 0.1799 | 1.046 | 0.2103 |
| `seeds_std` | 0.003749 | 0.002656 | 0.007951 | 0.1303 | 0.004745 | 0.02875 |
| `RewardModelWithTies_ensemble` | 0.6173 | 0.5058 | 0.004847 | 0.3 | 1.029 | 0.2103 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores son especificas de la tarea de preferencia de chistes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Al estar basado en `mdeberta-v3-base` (encoder de tamano base) y con `max_length` 256, la inferencia cabe con holgura en GPUs consumer, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible. Por el tamano del encoder base, cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para inferencia en precision completa o mixta.
- Cabe en GPU consumer: previsiblemente si (RTX 3060, RTX 4090, etc.), aunque no se confirma en la documentacion.
- Opciones de despliegue: carga mediante el codigo de la tesis (`load_ensemble_from_hub` / `load_best_trial_from_hub`), que restaura el wrapper de configuracion. Al ser un checkpoint de `transformers`, puede servirse con frameworks estandar de inferencia de `transformers`, aunque no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el tamano del repositorio es de 21.7 GB, lo que sugiere que incluye multiples checkpoints y artefactos ademas de los pesos del ensamblado.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no hay benchmarks de referencia de otros reward models de humor en la model card ni en los resultados de busqueda). No disponible.

## Limitaciones y advertencias

- Rendimiento modesto: la `non_tied_preference_accuracy` del ensamblado es 0.6173 y la `three_way_accuracy` 0.5058, cerca del azar en la clasificacion de tres vias; no es un modelo de alta precision.
- Manejo de empates muy debil: `tie_recall` de 0.004847 y `tie_precision` de 0.3 en el ensamblado; el umbral de empate apenas detecta empates reales.
- Dominio muy acotado: entrenado exclusivamente sobre pares de chistes con noticias como contexto; su uso fuera de ese dominio no esta validado.
- Cobertura linguistica limitada a ingles y espanol.
- Ventana de contexto de 256 tokens: noticias y chistes mas largos se truncan.
- Riesgo de sesgo: el modelo aprende preferencias humanas del dataset de entrenamiento, que puede contener sesgos culturales o de anotacion no documentados.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el autor no ofrece garantias ni soporte.
- Uso en produccion: el modelo requiere cargarse a traves del codigo de la tesis para restaurar el wrapper de configuracion; no es un checkpoint plug-and-play de `transformers` sin ese paso.
- Repositorio con 0 descargas y 0 likes: ecosistema minimo, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cbmusetti/reward-model-english_and_spanish_with_ties
- Repositorio de la tesis (codigo y logs): https://github.com/carlos-musetti/tesis
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
