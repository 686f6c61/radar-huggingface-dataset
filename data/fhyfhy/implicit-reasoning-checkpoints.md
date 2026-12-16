# fhyfhy/Implicit-Reasoning-checkpoints

## Resumen

Implicit-Reasoning-checkpoints es un archivo de checkpoints y codigo del proyecto DiscoLoop, desarrollado por el usuario fhyfhy, que implementa un transformer con bucles (looped transformer) orientado a razonamiento multi-salto (multi-hop) y composicional. El modelo base es una pila pequena de bloques GPT-2 (2 u 8 bloques) que se aplica K veces, introduciendo entre bucles un canal de embedding discreto: la salida del bucle se decodifica mediante la cabeza LM con pesos atados, se re-codifica como suma ponderada de embeddings de tokens y se mezcla con los embeddings de entrada antes de sumarse al estado oculto continuo.

El repositorio no contiene un unico modelo entrenado, sino 107 directorios de entrenamiento (73 completados, 25 detenidos con checkpoints intermedios y 7 solo con logs/metricas) sobre tareas de razonamiento simbolico de 2, 3, 4 y 5 saltos y razonamiento en lenguaje natural de 2 saltos. El tamano del repositorio es de 202,7 GB, incluyendo estados del optimizador para continuar el entrenamiento. Es relevante como material de investigacion reproducible sobre mecanismos de razonamiento implicito mediante iteracion de bloques, aunque el propio autor advierte que la correspondencia entre estos checkpoints y los numeros del paper no esta confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer basado en GPT-2 (2 u 8 bloques) con canal de embedding discreto entre bucles (DiscoLoop) |
| Parametros totales | No disponible (depende del tamano del modelo base y de K; no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tareas simbolicas y razonamiento en lenguaje natural de 2 saltos) |
| Licencia | Other / unspecified (sin terminos concretos especificados) |
| Formato de pesos | Checkpoints de PyTorch (`hyper_model.pt`, `optimizer.pt`) con `training_args.bin` de Hugging Face Trainer |

## Arquitectura y entrenamiento

DiscoLoop aplica una pila de bloques GPT-2 `f` un numero K de veces. Entre bucles, la salida `f_i` se decodifica con la cabeza LM de embeddings atados (`lm_head = wte`), se re-codifica como `phi_i = softmax(f_i W_E^T) W_E` y se combina con los embeddings de entrada mediante `H_{i+1} = f_i + RMSNorm(alpha * phi_i + beta * H_0)` para los bucles 1 a K-1; el ultimo bucle es siempre un bucle vanilla. Los coeficientes `alpha` y `beta` pueden ser constantes fijas o puertas sigmoideas aprendidas por token (inicializadas a cero, es decir, alpha = beta = 0,5 al inicio). El mismo entrenador implementa variantes baseline: `discoloop_nonorm`, `discoloop_notight`, `vanillaloop`, `ponderlm`, `ponderlm_input` y `argmax` (retroalimentacion dura de tokens).

Todos los checkpoints fueron producidos por `train_twin_hyper.py` entre el 24 de julio y el 2 de agosto de 2026, durante el periodo de rebuttal del paper. Las ejecuciones en lenguaje natural (`two_graph_direct`) usaron el tokenizador `multi-hop/tokenizers/gpt2_names_relations`. El entrenador se edito en el arbol de trabajo sin commits durante ese periodo, por lo que la revision exacta que genero cada ejecucion no esta registrada; el autor verifico que los pesos de los 107 directorios cargan en la clase del modelo de `code/` con `strict=True`. Las metricas por bucle (`stage{k}_acc`) se reportan tras cada iteracion.

## Capacidades

- Razonamiento multi-salto simbolico en tareas de 2, 3, 4 y 5 saltos.
- Razonamiento en lenguaje natural de 2 saltos (ejecuciones `two_graph_direct`).
- Iteracion adaptativa de computo mediante bucles K configurables, con precision reportada tras cada bucle.
- Variantes de mecanismo de retroalimentacion entre bucles (embedding discreto, retroalimentacion dura argmax, PonderLM).
- Capacidad de continuar entrenamiento gracias a la inclusion de estados del optimizador (`optimizer.pt`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Investigacion en razonamiento implicito: el modelo permite estudiar como la precision en tareas multi-salto evoluciona con el numero de bucles K, comparando `stage{k}_acc` entre iteraciones para analizar la dinamica de computo iterativo.
- Reproduccion de experimentos de looped transformers: los scripts de lanzamiento (`train_twin_hyper_sweep_*.sh`) y el indice `checkpoints_index.json` permiten reproducir barridos de hiperparametros sobre tareas simbolicas de 2 a 5 saltos.
- Estudio de mecanismos de retroalimentacion discreta: las variantes `discoloop`, `vanillaloop`, `ponderlm` y `argmax` permiten comparar el efecto de distintas formas de realimentar la salida del bucle en el estado oculto.
- Analisis de dinamica de bucles: el repositorio incluye `loop_dynamics.py`, `loop_cycle_check.py` y `loop_flip_analysis.py` para estudiar ciclos y cambios de prediccion entre iteraciones.
- Reanudacion de entrenamiento: los checkpoints intermedios con `optimizer.pt` permiten continuar ejecuciones detenidas (25 de los 107 directorios) sin reiniciar desde cero.
- Evaluacion comparativa de baselines: el mismo entrenador implementa siete esquemas de bucle, lo que facilita comparaciones controladas de arquitectura en un entorno academico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio reporta metricas internas de precision por bucle (`stage{k}_acc`) para cada ejecucion, pero el autor advierte explicitamente que la correspondencia entre estos checkpoints y los numeros del paper de DiscoLoop no esta establecida y que no deben citarse como fuente de resultados del paper.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el modelo base es una pila GPT-2 de 2 u 8 bloques, por lo que la inferencia deberia caber en GPU consumer, pero el repositorio ocupa 202,7 GB por la acumulacion de 107 ejecuciones y estados del optimizador.
- GPU recomendadas: no especificadas; las ejecuciones se lanzaron con wrappers como `train_twin_hyper_4gpu.sh`, lo que sugiere entrenamiento multi-GPU.
- Compatibilidad con GPU consumer: probable para inferencia de un checkpoint individual (modelo base GPT-2 pequeno), no confirmada en la documentacion.
- Opciones de despliegue: carga mediante `examples/load_checkpoint.py` en CPU o GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Implicit-Reasoning-checkpoints (DiscoLoop) | No disponible (GPT-2 de 2 u 8 bloques) | No disponible | Looped transformer con embedding discreto entre bucles | Other / unspecified | Hugging Face (repo de checkpoints) |
| PonderLM | No disponible | No disponible | Looped transformer con retroalimentacion de embedding suave | No disponible | Implementado como baseline en el mismo entrenador |
| Vanilla looped transformer | No disponible | No disponible | Bucle simple `H = f(H)` | No disponible | Implementado como baseline en el mismo entrenador |

No se dispone de datos de comparativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- La correspondencia entre los checkpoints y los resultados del paper de DiscoLoop no esta confirmada; no deben citarse como fuente de cifras del paper.
- El entrenador se edito sin commits durante el periodo de generacion, por lo que la revision exacta por ejecucion es desconocida; hay diferencias visibles en nombres de metricas y opciones entre ejecuciones antiguas y recientes.
- Para algunas ejecuciones los hiperparametros se reconstruyeron solo a partir del nombre del directorio y `training_args.bin`, por lo que max length, subconjunto de entrenamiento y semilla de datos son desconocidos.
- La semilla de Hugging Face Trainer quedo fijada en 42 en todas las ejecuciones, lo que limita la diversidad de orden de datos.
- La licencia es "other / unspecified" sin terminos concretos, lo que impide determinar restricciones de uso comercial.
- El repositorio es material de investigacion en fase de rebuttal, no un modelo listo para produccion; no hay pipeline definido ni idiomas soportados documentados.
- El modelo esta orientado a tareas de razonamiento simbolico y de 2 saltos en lenguaje natural, no a generacion de texto general ni a conversacion.

## Enlaces

- Hugging Face: https://huggingface.co/fhyfhy/Implicit-Reasoning-checkpoints
- Repositorio GitHub citado en la model card: `hengyuf/Implicit-Reasoning` (indicado como privado en la documentacion)
- Rama de codigo de publicacion: `discoloop-release` (commit 794447c), incluida en `code-release/` del repositorio
- Script de carga y evaluacion: `examples/load_checkpoint.py`
- Indice de ejecuciones: `checkpoints_index.json`
