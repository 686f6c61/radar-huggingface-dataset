# anatolicvs/x2-gates-epiflow

## Resumen

EpiFlow aplicado a un cuadricóptero Skydio X2 simulado en MuJoCo: el repositorio contiene cinco políticas (una por semilla de entrenamiento) que intentan recorrer un circuito de tres puertas y un plano de meta. Cada política se entrenó de forma completamente offline con el método EpiFlow (Tayal, Tayal y Prakash, arXiv 2602.08054), es decir, la política aprendió a partir de un conjunto de datos fijo y nunca voló en el simulador durante el entrenamiento. La implementación en PyTorch se escribió a partir de las ecuaciones del artículo.

El interés del modelo es metodológico, no operativo. El propio autor advierte de que las políticas no vuelan bien: en pistas no vistas completan el circuito en el 2,3 % de los episodios, frente al 4,1 % de behavior cloning y el 4,4 % de IQL sobre los mismos datos. Se publican porque los motivos del fallo son instructivos y porque las cifras son verificables. El repositorio pesa 0,1 GB y se distribuye con licencia Apache 2.0.

La pieza central es un actor de un solo paso destilado de un profesor de flow matching, acompañado de redes de valor de seguridad (`V_s`) y de epígrafo (`V_hat`). El modelo no es un modelo de lenguaje: no hay parámetros en miles de millones, ni contexto, ni idiomas, ni generación de texto. Las filas de la tabla de especificaciones que no aplican a un modelo de control se marcan como "no disponible" o "no aplica".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control destilada de un profesor de flow matching (EpiFlow); actor MLP [512, 512, 512, 512] y críticos MLP [256, 256, 256] |
| Parametros totales | No disponible (peso del repositorio: 0,1 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; observación de 46 valores por paso, acción de 4 valores a 50 Hz |
| Tipos de cuantizacion | No disponible (exportación en PyTorch y ONNX en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`seed_K/agent.pt`) y ONNX (`policy_b1.onnx`, `policy_dyn.onnx`, `safety_value_*.onnx`, `epigraph_value_*.onnx`) |

Datos adicionales relevantes: 5 semillas (`seed_0` a `seed_4`), dos grafos ONNX para el actor (batch 1 y batch dinámico) con entradas `obs` (46) y `eta` (4) y salida `action` (4), más JSON con nombres, formas, normalización interna y comprobación de paridad ONNX.

## Arquitectura y entrenamiento

El método EpiFlow entrena primero un profesor de flow matching y después lo destila en un actor de un solo paso (ecuación 17 del artículo). En este repositorio, el actor y los críticos son perceptrones multicapa: críticos con capas [256, 256, 256] y actor con capas [512, 512, 512, 512]. El grafo ONNX normaliza la observación internamente, de modo que la entrada es la observación bruta de 46 valores; la salida son empuje y tres velocidades angulares del cuerpo a 50 Hz. El parámetro `eta` (4 valores) alimenta el ruido del flow: con `eta = 0` se obtiene la acción determinista. Junto al actor se entrenan dos cabezas de valor: `V_s(obs)`, valor de seguridad cuyo signo negativo indica que los datos predicen un choque, y `V_hat(obs, z)`, valor de epígrafo.

El entrenamiento es offline y se hizo con el conjunto `x2_gates_mixed.hdf5`: 1 000 000 de transiciones, 19 843 episodios y 16 621 pasos de choque. La composición del dato es un 60 % de una política PPO con ruido de acción entre 0 y 0,4, un 20 % de un piloto PID en cascada y un 20 % de acciones aleatorias; solo el 13 % de los episodios del conjunto alcanzan la meta. La restricción `l(x)` es la distancia con signo en metros entre las formas de colisión del X2 y la geometría de suelo o puerta más cercana, recortada a [-0,5, 1,0], y vale -0,5 tras un choque. Hiperparámetros: tau 0,9, lambda 0,25, alpha 0,1, gamma 0,99, 100 000 pasos de entrenamiento. El respaldo de seguridad (`safety backup`) usa la variante `discounted_hj`, `(1 - gamma) l + gamma min(l, V')`, en lugar de la formulación del artículo `min(l, gamma V')` (ecuación 8). El entrenamiento de la semilla 0 se completó en 9704 s en una NVIDIA H200 NVL.

## Capacidades

- Control de vuelo de un cuadricóptero simulado (Skydio X2) en MuJoCo: seguimiento de un circuito de tres puertas y un plano de meta.
- Aprendizaje offline a partir de datos fijos, sin interacción con el simulador durante el entrenamiento.
- Generación de acciones deterministas (`eta = 0`) o estocásticas a partir del ruido `eta` de flow matching.
- Evaluación de seguridad mediante el valor aprendido `V_s(obs)`: valores negativos indican riesgo de choque según los datos.
- Filtro de seguridad en tiempo de ejecución (`epiflow+qs_filter`) que veta acciones cuando el valor de seguridad lo aconseja.
- Destilación en un solo paso: inferencia con una única llamada al grafo ONNX por paso de control.
- Exportación ONNX con batch 1 y batch dinámico para integración en bucles de control externos.
- No dispone de capacidad de lenguaje, visión, diálogo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Estudio y reproducción de métodos de RL offline seguro: el repositorio incluye el código PyTorch, las configuraciones y los resultados por episodio, lo que permite verificar paso a paso el algoritmo EpiFlow (profesor de flow matching más destilación de un solo paso) sobre un entorno de control con restricciones de seguridad.
- Experimentación académica con RL offline en entornos MuJoCo: el circuito aleatorizado de puertas, con dinámica, viento y ruido de sensores aleatorios, sirve como banco de pruebas reproducible para comparar IQL, behavior cloning y métodos basados en flow matching bajo un protocolo fijado de antemano (`heldout_v1`).
- Análisis de la brecha de destilación: comparar el profesor (`epiflow+teacher`, 4,3 % de éxito) con el actor destilado (2,3 %) y con datos limpios generados por script permite cuantificar cuánto rendimiento pierde la destilación a un solo paso.
- Integración de filtros de seguridad en bucles de control: las cabezas `V_s` y `V_hat` exportadas a ONNX pueden conectarse a un controlador existente a 50 Hz para vetar acciones cuando el valor de seguridad sea negativo, sin reentrenar el actor.
- Evaluación de políticas en pipelines de CI: los JSON de paridad ONNX, `eval_heldout.json` y `summary.json` con intervalos de Wilson al 95 % permiten comprobar regresiones numéricas de forma automática tras cambios en el código.
- Docencia de RL offline y RL seguro: los datos (60 % PPO con ruido, 20 % PID, 20 % aleatorio, solo 13 % de episodios con éxito) ilustran de forma directa por qué un método offline rara vez supera el comportamiento contenido en sus datos.
- Referencia para robótica aérea simulada: el mapeo observación-acción (46 entradas, 4 salidas de empuje y velocidades angulares) y la restricción basada en distancia con signo son reutilizables como plantilla para otros entornos con restricciones geométricas.
- No es adecuado como controlador en producción ni como base para vuelo real: ninguna política voló un dron físico y los resultados proceden únicamente de simulación.

## Benchmarks y rendimiento

Evaluación con el protocolo `heldout_v1`, fijado antes del entrenamiento: cada episodio usa una pista rotada aleatoriamente, dinámica, viento y ruido de sensores aleatorios, sin pistas del entrenamiento. Las tasas agregan las 5 semillas (1280 episodios por método) y los intervalos son de Wilson al 95 %.

| Metodo | Exito en el circuito | Choque (cualquiera) | Contacto | Puertas pasadas (media de 3) | Pista nominal volada |
|---|---|---|---|---|---|
| epiflow | 2,3 % [1,6; 3,3] | 97,7 % [96,7; 98,4] | 95,0 % [93,7; 96,1] | 0,58 | 0 de 5 |
| epiflow+qs_filter | 2,7 % [2,0; 3,8] | 97,2 % [96,1; 98,0] | 94,5 % [93,1; 95,6] | 0,58 | 0 de 5 |
| epiflow+teacher | 4,3 % [3,3; 5,6] | 95,7 % [94,4; 96,7] | 94,1 % [92,6; 95,2] | 0,75 | 5 de 5 |
| epiflow_paper | 6,6 % [5,3; 8,1] | 93,3 % [91,8; 94,5] | 91,6 % [90,0; 93,0] | 0,78 | 0 de 5 |
| bc | 4,1 % [3,1; 5,3] | 95,9 % [94,7; 96,9] | 94,1 % [92,7; 95,3] | 0,76 | 5 de 5 |
| iql | 4,4 % [3,4; 5,6] | 95,6 % [94,4; 96,6] | 94,0 % [92,5; 95,2] | 0,78 | 5 de 5 |

`epiflow` es la política publicada; `epiflow_paper` corresponde a la variante con la formulación del artículo para el respaldo de seguridad. Con datos generados por script, el profesor de flow matching completa el 23,4 % de los circuitos, behavior cloning el 23,2 % y el actor de un solo paso el 0,0 % (`results/scripted_summary.json`). No se publican resultados de MMLU, HumanEval, GSM8K ni de ningún benchmark de lenguaje, porque el modelo no es de ese tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los grafos ONNX de actor y cabezas de valor son pequeñas redes MLP (capas de 256 a 512 unidades), por lo que la huella en memoria es del orden de megabytes y el cuello de botella no es la memoria sino la latencia del bucle de control a 50 Hz.
- GPU recomendadas: no se indican para inferencia. El entrenamiento de la semilla 0 se realizó en una NVIDIA H200 NVL (9704 s); no se documenta el coste de entrenamiento en GPU de gama inferior.
- Cabida en GPU de consumo: no disponible como dato medido; por tamaño de los grafos es plausible, pero no se ha publicado ninguna medición.
- Opciones de despliegue: ONNX Runtime (mostrado en el ejemplo de inicio rápido), checkpoint PyTorch `agent.pt` para evaluación y reentrenamiento; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La acción se emite a 50 Hz según el ejemplo de la tarjeta del modelo; no hay mediciones de tiempo por inferencia.
- Hardware de adquisición de datos y simulación: MuJoCo, con el entorno y el conjunto HDF5 de 1 000 000 de transiciones incluidos en el repositorio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Exito en circuito (misma evaluacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| epiflow (este) | RL offline seguro con flow matching | No disponible | No aplica | 2,3 % (5 semillas) | Apache 2.0 | Hugging Face y GitHub |
| bc (behavior cloning) | Imitacion supervisada | No disponible | No aplica | 4,1 % (5 semillas) | Apache 2.0 (mismo repositorio) | Mismo repositorio |
| iql | RL offline por Q-learning implícito | No disponible | No aplica | 4,4 % (5 semillas) | Apache 2.0 (mismo repositorio) | Mismo repositorio |
| epiflow_paper | EpiFlow con respaldo de seguridad del artículo | No disponible | No aplica | 6,6 % (5 semillas) | Apache 2.0 (mismo repositorio) | Mismo repositorio |

No disponibles otros modelos comparables de RL offline para el mismo entorno X2 con puertas; las únicas comparaciones publicadas son las del propio autor sobre los mismos datos y el mismo protocolo `heldout_v1`.

## Limitaciones y advertencias

- Rendimiento muy bajo: el actor destilado completa el circuito en el 2,3 % de los episodios en pistas no vistas y choca en el 97,7 %; el autor recomienda no usarlo como controlador.
- Los datos limitan el resultado: el 60 % proviene de PPO con ruido, el 20 % de PID y el 20 % de acciones aleatorias, y solo el 13 % de los episodios alcanza la meta. Un método offline rara vez supera el comportamiento contenido en su conjunto de datos.
- Brecha de destilación: el profesor dentro de los mismos checkpoints logra el 4,3 % frente al 2,3 % del actor de un solo paso; con datos scripted la caída es más drástica (23,4 % del profesor, 23,2 % de behavior cloning y 0,0 % del actor).
- El filtro de seguridad apenas ayuda: `epiflow+qs_filter` mueve el éxito del 2,3 % al 2,7 %, dentro del ruido de la evaluación. Un filtro puede vetar acciones, pero no añade habilidad que el actor no tiene.
- Cero episodios del método publicado vuelan la pista nominal (0 de 5 semillas), aunque el profesor, behavior cloning e IQL sí la vuelan en 5 de 5.
- Validación exclusivamente en simulación: ninguna política voló un dron real. La transferencia a hardware no está caracterizada.
- No es un modelo de lenguaje ni multimodal: no admite prompts, diálogo, tool calling ni generación de texto. Las especificaciones de contexto, idiomas y cuantización no aplican.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso, pero la licencia no mitiga las limitaciones técnicas anteriores.
- Sesgos y robustez: los resultados dependen de la aleatorización del evaluador (viento, ruido de sensores, rotación de pista y dinámica); no se documentan pruebas fuera de esas condiciones ni sobre distribución de datos distinta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/x2-gates-epiflow
- Articulo EpiFlow (arXiv 2602.08054): https://arxiv.org/abs/2602.08054
- Repositorio de codigo y experimentos: https://github.com/anatolicvs/intelligentmachinevision
- Carpeta de EpiFlow en el repositorio: https://github.com/anatolicvs/intelligentmachinevision/tree/main/reinforcement_learning/epiflow
- Integracion con dron en MuJoCo: https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/drone_mujoco/safe_offline
- Resultados con datos scripted: https://github.com/anatolicvs/intelligentmachinevision/blob/main/integrations/drone_mujoco/safe_offline/results/scripted_summary.json
