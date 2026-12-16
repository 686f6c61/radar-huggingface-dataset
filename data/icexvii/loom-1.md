# IceXVII/Loom-1

## Resumen

Loom-1 es un modelo de lenguaje experimental desarrollado por IceXVII que implementa la arquitectura Vortex, un diseno recurrente con pesos rapidos (fast weights) orientado al aprendizaje continuo y al entrenamiento en tiempo de inferencia (test-time training). Con 154.332.722 parametros entrenados (158.527.021 segun los metadatos del Hub), el modelo esta especializado exclusivamente en chino y se distribuye bajo licencia de solo uso en investigacion.

A diferencia de un transformer estandar, Vortex separa el estado del modelo en tres escalas temporales: un foco activo de 16 ranuras de 1.024 dimensiones que se actualiza en cada tick, una memoria online formada por cuatro matrices de 1.024 x 1.024 por flujo que se escribe de forma dirigida por error, y unos parametros lentos que solo cambian mediante consolidacion explicita. Cada flujo de conversacion mantiene sus propios pesos rapidos, de modo que la informacion se almacena y recupera entre turnos sin modificar los pesos base.

El modelo es relevante como pieza de investigacion sobre memorias asociativas online y aprendizaje continuo: propone un mecanismo concreto de direccionamiento por novedad (matriz inversa de Gram) y de escritura de correcciones con ganancia efectiva acotada, con una demostracion analitica de que una escritura con ganancia 0,5 reduce a la mitad el residuo de prediccion. No obstante, su alcance es limitado: es un modelo de 154 millones de parametros, solo en chino, sin benchmarks publicados y con licencia restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vortex (recurrente con pesos rapidos y memoria asociativa online) |
| Parametros totales | 154.332.722 (model card) / 158.527.021 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en FP32) |
| Idiomas soportados | chino (zh) |
| Licencia | research-use-only (other) |
| Formato de pesos | safetensors, PyTorch |

Dimensiones adicionales del modelo:

| Componente | Configuracion |
|---|---|
| Foco | 16 ranuras x 1.024 dimensiones |
| Nucleo recurrente | 8 bloques reutilizados por tick, 16 cabezas de atencion, anchura feed-forward de 4.096 |
| Memoria rapida | 4 matrices de 1.024 x 1.024 por flujo, con estadisticas de Gram inversa separadas |
| Codificador y decodificador | 4 capas cada uno, anchura 512 |
| Vocabulario | 16.384 entradas, embeddings atados y fallback de bytes UTF-8 |
| Checkpoint | FP32 |

## Arquitectura y entrenamiento

Vortex organiza el cambio en tres escalas temporales. El foco activo H (16 ranuras de 1.024 dimensiones) se actualiza en cada tick y un reinicio de foco lo devuelve al estado de reposo aprendido. La memoria online M (cuatro matrices de 1.024 x 1.024 por flujo) recibe escrituras dirigidas por error y sobrevive a los reinicios de foco, conservando tambien sus estadisticas de direccionamiento. Los parametros lentos theta, que incluyen la memoria lenta W, se actualizan durante el entrenamiento; en inferencia solo una consolidacion explicita puede modificar la copia de sesion de W.

El mecanismo de aprendizaje online se basa en el error de prediccion: un codificador de cuatro capas produce 16 elementos contextuales por bloque de observacion, y cada elemento proyectado genera una clave k, un valor v y una ganancia aprendida beta. El residuo delta = v - k(W + M) compara el valor entrante con la prediccion completa de memoria lenta y rapida. El direccionamiento usa una matriz inversa de Gram regularizada (C0 = 0,35 I + 0,65 C) para medir novedad omega(k) y familiaridad f(k), con umbral de admision 0,08 y epsilon = 0,001 x 1.024. La escritura aplica d_i = k_i A+ / (k_i A+ k_i^T) y M+ = (1 - lambda_M) M + sum beta_hat_i d_i^T delta_i, con actualizaciones de memoria en FP32 y suelo en denominadores pequenos. La propiedad clave demostrada es que, con decaimiento nulo y suelo inactivo, v - k(W + M+) = (1 - beta_hat) delta, de modo que una ganancia efectiva de 0,5 reduce el residuo a la mitad en una sola escritura.

El nucleo recurrente reutiliza los mismos 8 bloques en cada tick, con 16 cabezas de atencion, inhibicion global y una capa feed-forward de anchura 4.096. La recuperacion pondera la familiaridad: r_h = q_h W_h + f_h(q_h) * (q_h M_h), atenuando la contribucion rapida cuando la clave es poco familiar, mientras que el residuo de escritura usa la prediccion completa. El entrenamiento se realizo en 3 x NVIDIA GeForce RTX 5090 sobre los datasets jingyaogong/minimind_dataset, BelleGroup/train_0.5M_CN y RobinChen2001/TinyStories-Zh-2M. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en chino con memoria persistente entre turnos de conversacion.
- Almacenamiento y recuperacion de informacion a traves de pesos rapidos por flujo, sin reentrenar los pesos base.
- Aprendizaje online en inferencia: las escrituras dirigidas por error corrigen asociaciones durante la propia generacion.
- Consolidacion opcional de actualizaciones seleccionadas desde la memoria rapida hacia la memoria lenta.
- Direccionamiento por novedad y familiaridad, con umbral de admision configurable (0,08 por defecto).
- Soporte de fallback de bytes UTF-8 en el vocabulario de 16.384 entradas.
- Capacidad multilingue: limitada al chino; no disponible para otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada.
- Vision, audio, modo thinking: no disponibles.

## Casos de uso

- Investigacion en aprendizaje continuo: el modelo sirve como banco de pruebas para medir como evolucionan las estadisticas de Gram y la novedad omega(k) a lo largo de una conversacion, permitiendo validar empiricamente la propiedad de reduccion de residuo con ganancia beta_hat.
- Experimentos de memoria asociativa online: cada flujo mantiene sus propias cuatro matrices de 1.024 x 1.024, lo que permite comparar flujos independientes y estudiar interferencia entre asociaciones con y sin reinicio de foco.
- Evaluacion de consolidacion selectiva: al existir un paso explicito que transfiere actualizaciones de M a la copia de sesion de W, se puede medir que actualizaciones conviene consolidar y cuales degradan la memoria lenta.
- Chat de dominio acotado en chino: con 154 millones de parametros y vocabulario de 16.384 entradas, el modelo puede emplearse en prototipos de conversacion multi-turno donde la retencion de contexto entre turnos sea el objeto de estudio, no la calidad final.
- Estudio de mecanismos de atencion recurrente: los 8 bloques reutilizados por tick con 16 cabezas permiten analizar el efecto de la inhibicion global y de la recuperacion ponderada por familiaridad en tareas de copia y recuperacion.
- Base para ablaciones de arquitectura: el codificador y decodificador de 4 capas con anchura 512 y el nucleo de 8 bloques facilitan experimentos controlados sobre escalas temporales, decaimiento lambda_M y umbral de admision.
- Generacion de texto en chino para conjuntos de datos sinteticos de investigacion: entrenado con TinyStories-Zh-2M y minimind_dataset, puede generar texto simple en chino para pruebas de pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,63 GB solo para pesos (158,5 millones de parametros x 4 bytes), mas el estado por flujo (foco de 16 x 1.024 y cuatro matrices de 1.024 x 1.024, es decir, unos 16 MB adicionales por flujo en FP32) y las activaciones del nucleo recurrente.
- GPU recomendadas: el entrenamiento se realizo en 3 x NVIDIA GeForce RTX 5090; para inferencia, cualquier GPU con al menos 2-4 GB de VRAM es suficiente dado el tamano del checkpoint.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, RTX 5090) e incluso en hardware integrado con suficiente memoria.
- Opciones de despliegue: el modelo se distribuye en safetensors/PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la arquitectura recurrente con pesos rapidos probablemente requiera el codigo de inferencia propio del autor (INFERENCE.md).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom-1 (IceXVII) | 154,3 M | no disponible | Vortex recurrente con fast weights | research-use-only | Hugging Face |
| MiniMind (jingyaogong) | no disponible | no disponible | transformer | no disponible | Hugging Face (dataset usado) |
| Modelos transformer chinos de ~150 M | no disponible | no disponible | transformer | variable | Hugging Face |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; los unicos modelos mencionados son los datasets de entrenamiento (minimind_dataset, BelleGroup/train_0.5M_CN, TinyStories-Zh-2M), no modelos comparables con especificaciones publicadas en esta ficha.

## Limitaciones y advertencias

- Licencia research-use-only: no permite uso comercial sin autorizacion expresa; revisar LICENSE.md antes de cualquier despliegue.
- Solo chino: no hay soporte documentado para castellano ni otros idiomas, lo que descarta su uso en productos multilingues.
- Sesgos conocidos: no disponibles; el entrenamiento con TinyStories-Zh-2M y BelleGroup/train_0.5M_CN puede introducir sesgos propios de esos corpus, no evaluados.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 154 millones de parametros con vocabulario de 16.384 entradas, la cobertura lexica es limitada y el fallback de bytes UTF-8 puede producir secuencias degeneradas.
- Longitud de contexto: no documentada; el mecanismo recurrente por ticks no equivale a una ventana de atencion estandar y su comportamiento a largo plazo no esta medido.
- Caveat de produccion: el estado por flujo (foco y matrices de memoria) debe gestionarse y aislarse por conversacion; no se documentan garantias de determinismo ni de estabilidad numerica mas alla del uso de FP32 en las actualizaciones de memoria.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a modelos transformer del mismo tamano.
- Modelo de investigacion con 77 descargas y 6 likes en el Hub: ecosistema y soporte comunitario minimos.

## Enlaces

- Hugging Face: https://huggingface.co/IceXVII/Loom-1
- Guia de inferencia: https://huggingface.co/IceXVII/Loom-1/blob/main/INFERENCE.md
- Edicion en chino del README: https://huggingface.co/IceXVII/Loom-1/blob/main/README_zh.md
- Licencia: https://huggingface.co/IceXVII/Loom-1/blob/main/LICENSE.md
- DOI: https://doi.org/10.57967/hf/12447
- Dataset jingyaogong/minimind_dataset: https://huggingface.co/datasets/jingyaogong/minimind_dataset
- Dataset BelleGroup/train_0.5M_CN: https://huggingface.co/datasets/BelleGroup/train_0.5M_CN
- Dataset RobinChen2001/TinyStories-Zh-2M: https://huggingface.co/datasets/RobinChen2001/TinyStories-Zh-2M
