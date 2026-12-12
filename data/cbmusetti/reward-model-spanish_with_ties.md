# cbmusetti/reward-model-spanish_with_ties

## Resumen

El modelo `reward-model-spanish_with_ties` es un modelo de recompensa (reward model) de tipo pairwise para chistes en espanol, desarrollado por cbmusetti en el contexto de una tesis sobre generacion de humor con aprendizaje por refuerzo. Dado un texto de noticia y dos chistes candidatos, el modelo puntua cada chiste de forma que el que los humanos prefirieron recibe una recompensa mayor. Se trata, por tanto, de un componente de evaluacion para pipelines de RLHF, no de un modelo generativo.

Tecnicamente se construye sobre `dccuchile/bert-base-spanish-wwm-cased`, un encoder BERT en espanol, al que se anade una cabeza de clasificacion para producir la recompensa. La variante `RewardModelWithTies` implementa un modelo Bradley-Terry con un umbral de empate aprendido, de modo que las parejas consideradas igual de graciosas por los anotadores se tratan como empates en lugar de forzar una preferencia estricta.

El modelo es relevante por su caracter especializado y su dominio acotado: demuestra como adaptar un encoder BERT pequeno a una tarea de preferencia con empates explicitos, un problema poco frecuente en la literatura de reward models, y publica metricas desagregadas de acierto en preferencias no empatadas, acierto en tres vias, recall y precision de empates. El repositorio incluye tanto el mejor trial de Optuna como un ensemble final de tres semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base_model: dccuchile/bert-base-spanish-wwm-cased) con cabeza de clasificacion para reward model pairwise |
| Parametros totales | no disponible (el modelo base BERT-base en espanol ronda los 110M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length configurado en el mejor trial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (es) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de transformers sequence-classification mas wrapper config) |

## Arquitectura y entrenamiento

El modelo parte de `dccuchile/bert-base-spanish-wwm-cased`, un encoder BERT con whole word masking entrenado en espanol, y le anade una cabeza de clasificacion que produce una puntuacion de recompensa. La variante `RewardModelWithTies` implementa el modelo Bradley-Terry con un umbral de empate aprendido: en lugar de asumir que toda pareja tiene una preferencia estricta, permite que parejas igual de graciosas se clasifiquen como empate. El wrapper restaura la longitud maxima y el umbral de empate exactamente como se entrenaron.

El mejor trial de Optuna (trial 98, objetivo cross-validado 0.5827) uso batch_size 128, dropout 0.144, learning rate del encoder 4.465e-05, 4 epocas, estrategia de congelacion `last_6`, learning rate de la cabeza 3.326e-05, layer_lr_decay 0.9922, max_length 256, scheduler cosine, warmup_ratio 0.02766 y weight_decay 0.007764. Los datos de entrenamiento son 1670 parejas y 1136 parejas de test, con semilla de split 42 y empates conservados. El ensemble final consta de 3 miembros (semillas 42, 43 y 44) con recompensas promediadas.

## Capacidades

- Puntuacion de recompensa pairwise: dado un texto de noticia y dos chistes candidatos, asigna una puntuacion a cada uno para determinar cual prefiere el ser humano.
- Manejo explicito de empates: la variante `RewardModelWithTies` clasifica parejas igual de graciosas como empate mediante un umbral aprendido.
- Evaluacion de preferencias en espanol: entrenado y evaluado exclusivamente sobre datos en espanol del dominio del humor.
- Integracion en pipelines de RLHF: disenado como funcion de recompensa para generacion de humor con aprendizaje por refuerzo.
- Carga mediante el codigo de la tesis: el wrapper restaura la longitud maxima y el umbral de empate originales.
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking: es un modelo de evaluacion, no generativo.
- Capacidad multilingue limitada al espanol.

## Casos de uso

- Entrenamiento RLHF de generadores de chistes: el modelo actua como funcion de recompensa para puntuar pares de chistes generados y guiar el ajuste por refuerzo de un modelo generativo en espanol.
- Filtrado de datasets de humor: permite ordenar o descartar chistes candidatos segun la preferencia humana estimada, usando la puntuacion pairwise para seleccionar los mejores ejemplos.
- Evaluacion automatica de sistemas de generacion de humor: sirve como metrica proxy de calidad percibida cuando no es viable una evaluacion humana a gran escala.
- Investigacion sobre preferencias con empates: su implementacion Bradley-Terry con umbral aprendido es un caso de estudio replicable para tareas donde los anotadores no siempre prefieren estrictamente una opcion.
- Benchmark de reward models en espanol: sus metricas desagregadas (non_tied_preference_accuracy, three_way_accuracy, tie_recall, tie_precision) permiten comparar con otras aproximaciones de recompensa en el mismo dominio.
- Base para experimentos academicos de tesis: el repositorio incluye codigo, logs y configuracion de Optuna, lo que facilita reproducir y extender los experimentos en un entorno de investigacion.

## Benchmarks y rendimiento

Metricas de test publicadas en la model card para el ensemble y sus miembros:

| Modelo | non_tied_preference_accuracy | three_way_accuracy | tie_recall | tie_precision | eval_loss | mean_margin |
|---|---|---|---|---|---|---|
| RewardModelWithTies_seed_42 | 0.6959 | 0.5827 | 0.1006 | 0.3462 | 0.967 | 0.6212 |
| RewardModelWithTies_seed_43 | 0.6991 | 0.5475 | 0.2235 | 0.2395 | 1.003 | 0.5804 |
| RewardModelWithTies_seed_44 | 0.6855 | 0.5739 | 0.1229 | 0.3284 | 0.9672 | 0.5686 |
| seeds_mean | 0.6935 | 0.5681 | 0.149 | 0.3047 | 0.979 | 0.5901 |
| seeds_std | 0.005807 | 0.01496 | 0.05346 | 0.04664 | 0.01686 | 0.02254 |
| RewardModelWithTies_ensemble | 0.7064 | 0.5854 | 0.1397 | 0.3125 | 0.9623 | 0.5901 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un BERT-base en espanol con max_length 256 y pesos en safetensors, la huella es moderada y cabe con holgura en GPUs consumer, aunque el tamano exacto del checkpoint no se detalla (el repo ocupa 6.0 GB, lo que incluye best_trial y ensemble).
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM es suficiente para inferencia en precision completa de un encoder BERT-base; A100, H100 o RTX 4090 no son necesarias pero funcionaran.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamano del encoder base.
- Opciones de despliegue: el modelo se carga a traves del codigo de la tesis (`load_ensemble_from_hub` / `load_best_trial_from_hub`); al ser un checkpoint de transformers sequence-classification, es compatible con el ecosistema transformers, aunque no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia de categoria, se trata de un reward model pairwise especializado en espanol y en el dominio del humor, construido sobre un encoder BERT-base; no se dispone de datos de otros reward models con los que contrastar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| reward-model-spanish_with_ties | no disponible (BERT-base espanol) | 256 tokens | MIT | Hugging Face (cbmusetti) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy acotado: entrenado exclusivamente para puntuar chistes a partir de una noticia; su uso fuera de ese dominio no esta validado.
- Solo espanol: no soporta otros idiomas.
- Contexto limitado a 256 tokens, lo que restringe la longitud de las noticias y chistes que puede procesar.
- Rendimiento moderado: el acierto en preferencias no empatadas ronda 0.69-0.71 y el acierto en tres vias ronda 0.57-0.59, por lo que no es un evaluador de alta fidelidad.
- Recall de empates bajo (0.10-0.22) y precision de empates moderada (0.24-0.35): el modelo tiende a infrarreconocer empates.
- Riesgo de sesgo: al entrenarse sobre preferencias humanas de un dataset concreto, puede heredar sesgos de los anotadores y del corpus de noticias y chistes utilizado.
- Riesgo de alucinacion no aplica en sentido generativo, pero la puntuacion puede ser poco fiable fuera de la distribucion de entrenamiento.
- Licencia MIT: permite uso comercial, pero el modelo base `dccuchile/bert-base-spanish-wwm-cased` debe verificarse por separado.
- Dependencia del codigo de la tesis para cargar el wrapper correctamente (umbral de empate y longitud maxima); no es un checkpoint autonomo de transformers sin ese wrapper.
- Proyecto de tesis con 0 descargas y 1 like en el momento de la consulta: ecosistema y mantenimiento limitados.

## Enlaces

- Hugging Face: https://huggingface.co/cbmusetti/reward-model-spanish_with_ties
- Repositorio de la tesis: https://github.com/carlos-musetti/tesis
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
