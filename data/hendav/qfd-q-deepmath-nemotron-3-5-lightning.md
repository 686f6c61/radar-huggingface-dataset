# HenDav/qfd-q-deepmath-nemotron-3.5-lightning

## Resumen

QFD Q-head para DeepMath sobre Nemotron 3.5 Lightning es un adaptador de decodificacion, no un modelo de lenguaje completo. Lo publica Hen Davidov (usuario HenDav) como parte del trabajo Q-Filtered Decoding (QFD), un metodo que orienta la generacion de un LLM ya entrenado hacia un criterio de exito sin modificar sus pesos. El repositorio contiene una unica matriz M de 2688 x 2688 (7.225.344 parametros en safetensors) que se aplica al estado oculto de la ultima capa del modelo base y se pasa por su LM head congelada para estimar la probabilidad de fallo de cada token candidato.

El modelo base es nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer de tipo MoE de 30.000 millones de parametros totales y 3.000 millones activos (segun la nomenclatura A3B), en BF16. El adaptador esta calibrado especificamente para tareas de razonamiento matematico del conjunto DeepMath, donde el criterio de exito es que la respuesta final sea matematicamente equivalente a la de referencia.

Su relevancia es metodologica: demuestra que es posible mejorar la tasa de exito en matematicas (de 0.605 a 0.706 en el nivel alpha 0.85) sin reentrenar el modelo base, a costa de descartar parte de las generaciones correctas originales. Es una pieza de investigacion reproducible, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz de estimacion Q (Q-head) aplicada sobre el estado oculto de la ultima capa de un transformer MoE (modelo base Nemotron 3.5 Lightning 30B-A3B) |
| Parametros totales | 7.225.344 (solo el adaptador); el modelo base tiene 30B totales |
| Parametros activos | 3B en el modelo base (MoE, nomenclatura A3B); el adaptador es denso |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base se distribuye en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (adaptador); el modelo base tiene su propia licencia y terminos de uso |
| Formato de pesos | safetensors (un unico tensor `weight`) mas `config.json` |

## Arquitectura y entrenamiento

El adaptador implementa el estimador de la funcion Q de Q-Filtered Decoding: Q_hat(s, ·) = 1 - sigma(W_LM · M · h), donde h es el estado oculto de la ultima capa del modelo base, M es la matriz entrenada de 2688 x 2688 y W_LM es la LM head congelada del propio Nemotron. En cada paso de decodificacion se puntuan todos los tokens candidatos en una sola pasada; se eliminan aquellos cuya probabilidad estimada de exito queda por debajo de un umbral calibrado y se muestrea del resto en sus proporciones originales. Si ningun candidato supera el umbral, se conserva el de mayor Q_hat.

El entrenamiento usa rollouts del modelo base sobre los prompts de entrenamiento de DeepMath (8 generaciones por prompt; 2 por prompt en validacion), etiquetados segun el criterio de exito (equivalencia matematica de la respuesta final). El objetivo es entropia cruzada binaria sobre el logit de cada token muestreado frente a la etiqueta de fallo de la generacion (media sobre tokens y luego sobre el lote). Se entrenan como maximo 30 epocas con tasa de aprendizaje 0.0001, 1000 pasos de warm-up, lote de 8 generaciones, early stopping con paciencia 3 y semilla 0. La calibracion usa el cuantil conformal de la probabilidad maxima de fallo por generacion sobre 280 generaciones correctas de validacion (de 398). El AUC de validacion de la probabilidad maxima de fallo como predictor de fallo es 0.891.

## Capacidades

- Filtrado de decodificacion para razonamiento matematico: descarta tokens candidatos con alta probabilidad estimada de llevar a una respuesta incorrecta en problemas de DeepMath.
- Mejora de la tasa de exito del modelo base sin reentrenarlo: de 0.605 a 0.706 en el nivel alpha 0.85.
- Control explicito del compromiso entre ganancia y retencion mediante el nivel alpha (fraccion de generaciones correctas del modelo base que QFD puede perder).
- Compatibilidad con el modo de razonamiento del modelo base (el modelo razona antes de responder) y con la configuracion de muestreo temperatura 1, top-p 0.95, sin top-k.
- Integracion via la libreria value-steer (`QHead.from_pretrained`, `make_engine`, `generate`), que expone si la generacion difiere de la del modelo base bajo las mismas semillas (`forked`).
- No soporta tool calling, vision, audio ni agentes por si mismo; esas capacidades dependerian exclusivamente del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en decodificacion controlada: reproducir los experimentos del paper QFD sobre DeepMath con Nemotron 3.5 Lightning y comparar tasas de exito por nivel alpha.
- Evaluacion de metodos de alineacion sin reentrenamiento: usar el adaptador como linea base para contrastar con RLHF, DPO o decodificacion especulativa en tareas de matematicas.
- Generacion de soluciones matematicas con umbral de calidad ajustable: en un pipeline interno de resolucion de problemas, fijar alpha segun la tolerancia a perder respuestas correctas (por ejemplo, alpha 0.45 con retencion de 0.641 y ganancia de +0.034).
- Estudio del compromiso precision-cobertura: analizar como varia la retencion de generaciones correctas (de 0.978 a 0.261) al subir alpha de 0.05 a 0.85.
- Docencia e investigacion sobre calibracion conformal: el repositorio incluye umbrales calibrados y el AUC de validacion (0.891), utiles para explicar calibracion de estimadores de exito.
- Desarrollo de adaptadores Q-head para otras tareas: el formato de repositorio (un tensor `weight` y `config.json`, documentado en `docs/qfd_hub_format.md`) sirve como plantilla para entrenar Q-heads en otros dominios.
- Analisis de robustez del modelo base: medir cuantas generaciones cambian respecto al modelo base (`forked`) bajo las mismas semillas para estudiar sensibilidad de la decodificacion.

## Benchmarks y rendimiento

Resultados del paper para DeepMath con Nemotron 3.5 Lightning (tasa de exito del modelo base: 0.605):

| alpha | Umbral de fallo | c sobre Q_hat | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos base retenidos |
|---|---|---|---|---|---|
| 0.05 | 0.999174 | 0.000826 | 0.607 | +0.002 | 0.978 |
| 0.25 | 0.984713 | 0.015287 | 0.619 | +0.014 | 0.813 |
| 0.45 | 0.941177 | 0.058823 | 0.639 | +0.034 | 0.641 |
| 0.65 | 0.847214 | 0.152786 | 0.675 | +0.070 | 0.483 |
| 0.85 | 0.628650 | 0.371350 | 0.706 | +0.101 | 0.261 |

AUC de validacion de la probabilidad maxima de fallo como predictor de fallo: 0.891. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa unos 29 MB en BF16 (7.225.344 parametros), por lo que no determina los requisitos de memoria.
- El coste real lo marca el modelo base: Nemotron 3.5 Lightning 30B-A3B en BF16 requiere aproximadamente 60 GB de VRAM solo para pesos, mas cache KV y activaciones; en cuantizacion de 8 bits rondaria 30 GB y en 4 bits unos 15-16 GB, aunque no se han publicado cifras oficiales para este adaptador.
- GPU recomendadas para el modelo base en BF16: A100 80 GB, H100 80 GB o multiples GPU con tensor parallelism. En consumer, una RTX 4090 (24 GB) no permite BF16 completo; seria necesario cuantizar el modelo base.
- Opciones de despliegue: la libreria value-steer (requerida para cargar el Q-head), con el motor del modelo base que esta envuelva. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput: no disponibles. El filtrado anade una multiplicacion de matriz de 2688 x 2688 por paso de decodificacion, coste despreciable frente a la pasada del modelo base de 30B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QFD Q-head DeepMath (este) | 7,2 M (adaptador) + 30B base | no disponible | Filtrado de decodificacion para matematicas | MIT (adaptador) | Hugging Face, 74 descargas |
| Nemotron 3.5 Lightning 30B-A3B (base) | 30B totales / 3B activos | no disponible | LLM MoE generalista | propia de NVIDIA | Hugging Face |
| Adaptadores Q-head para otras tareas de QFD | no disponible | no disponible | Filtrado de decodificacion | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros metodos de alineacion (RLHF, DPO, best-of-n) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revision a9904d24bcc1) y la libreria value-steer.
- Los umbrales estan calibrados para una configuracion de muestreo concreta (temperatura 1, top-p 0.95, sin top-k, razonamiento activado); usarla distinta invalida la calibracion.
- Dominio muy restringido: solo problemas de razonamiento matematico de DeepMath; no hay evidencia de transferencia a otras tareas.
- A alpha alto se descarta una fraccion importante de generaciones correctas del modelo base (retencion de 0.261 a alpha 0.85), lo que puede degradar la diversidad y la utilidad en escenarios abiertos.
- Riesgo de alucinacion y sesgos: no documentados especificamente para el adaptador; hereda los del modelo base.
- Idiomas soportados: no disponibles.
- Licencia MIT para la matriz, pero el uso del modelo base esta sujeto a su propia licencia y terminos de NVIDIA; verificar antes de uso comercial.
- Modelo de investigacion con 74 descargas y 0 likes; sin mantenimiento ni soporte documentado mas alla del paper y los repositorios de codigo.
- No hay datos publicados de latencia, throughput ni consumo de memoria para el conjunto adaptador mas modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/HenDav/qfd-q-deepmath-nemotron-3.5-lightning
- Paper arXiv: https://arxiv.org/abs/2612.11172
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog post: https://hendavidov.com/qfd/
- Libreria value-steer: https://github.com/HenDav/value-steer
- Repositorio de experimentos del paper: https://github.com/HenDav/qfd
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
