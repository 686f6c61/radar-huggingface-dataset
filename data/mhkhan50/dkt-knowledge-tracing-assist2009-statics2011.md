# MHkhan50/dkt-knowledge-tracing-assist2009-statics2011

## Resumen
El repositorio `MHkhan50/dkt-knowledge-tracing-assist2009-statics2011` contiene dos modelos LSTM pequenos de Deep Knowledge Tracing (DKT), la formulacion clasica de Piech et al. (2015) para predecir si una siguiente respuesta de un estudiante ante un conjunto de ejercicios sera correcta. El autor es Muzammal Hussain, ingeniero de software, cientifico de datos e investigador en IA (Glasgow, Reino Unido), y lo publica dentro de un proyecto mas amplio de aprendizaje personalizado comparado con modelos basados en conteo.

Los modelos se entrenan en dos conjuntos estandarizados de la literatura de knowledge tracing: ASSISTments 2009 (updated) y STATICS 2011, usando los splits train/test habituales de la linea DKVMN y manteniendo estudiantes de test completamente fuera del entrenamiento. Cada carpeta (`assist2009/` y `statics2011/`) incluye `model.safetensors` y `config.json`, y reproduce la arquitectura DKT original: embedding de la entrada (habilidad mas multiplicador de correccion) de dimension 100, una capa LSTM de 100 unidades, dropout 0.2 y una capa lineal con una salida por habilidad.

Es relevante ahora por su enfoque reproducible y comparativo: el autor publica junto a los pesos el codigo de preparacion de datos, el entrenamiento y una comparacion frente a modelos count-based (PFA con efecto de estudiante), reportando en la model card medias de AUC en test de 0.820 y 0.830 frente a 0.734 y 0.818 respectivamente. Con 76 descargas y 2 likes en el momento de la consulta, su utilidad principal es de investigacion y replicacion, no de despliegue en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de una capa (deep knowledge tracing): embedding de tamano 100 + LSTM 100 unidades + dropout 0.2 + capa lineal de salida por habilidad |
| Parametros totales | no disponible (dos modelos pequenos, uno por dataset; no se indica el recuento exacto) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | secuencias de hasta 200 respuestas por ventana (ventana fija de 200) |
| Tipos de cuantizacion | no disponible (safetensors en precision nativa de PyTorch; no se indican variantes) |
| Idiomas soportados | no disponible (los datos son eventos (habilidad, acierto/error) estructurados) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), con `config.json` por carpeta; un repositorio que agrupa `assist2009/` y `statics2011/` |

## Arquitectura y entrenamiento
Cada modelo implementa la formulacion original de Deep Knowledge Tracing: la entrada de cada paso es un embedding que combina la habilidad ejercitada con un multiplicador `n_skills` de la correccion (`skill + n_skills × correct`), de dimension 100. Ese embedding pasa por una unica capa LSTM de 100 unidades con dropout 0.2 y una capa lineal final con una salida por habilidad, de la que se lee la prediccion de la siguiente habilidad. Las secuencias de respuesta de cada estudiante se trocean en ventanas de 200 respuestas. El entrenamiento usa Adam con tasa de aprendizaje 0.001, 20 epocas y tamano de lote 64; no se menciona uso de RLHF, DPO ni ajuste fino adicional.

Los datos provienen de ASSISTments 2009 (updated) y STATICS 2011, gestionados segun los splits estandarizados del repositorio DKVMN, de modo que los estudiantes de test no aparecen en entrenamiento. La model card reporta como referencia tres medias semilla de AUC en test de 0.820 (ASSIST 2009) y 0.830 (STATICS 2011), junto al mejor modelo count-based de comparacion (PFA con estudiante): 0.734 y 0.818 respectivamente. La reconstruccion del modelo a partir de los pesos se hace con `learnpath.dkt` conservando los nombres de capa (`emb`, `lstm`, `out`); no se documenta ninguna tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades
- Prediccion de probabilidad de acierto de una siguiente respuesta (una salida por habilidad) a partir de la secuencia historica de eventos `(habilidad, correcto/incorrecto)`.
- Modelado envelope de trazas de estudiante en formato tabular clasificacion secuencial, con utilidad directa para research de tutoring policies.
- Ejecucion sobre secuencias largas (ventanas de 200 respuestas) sin reentrenamiento.
- Generacion de texto, razonamiento, codigo, matematicas, vision: no disponible (modelo de prediccion tabular/secuencial, no generativo).
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible (no aplica; los datos son estructurados y sin texto).
- Capacidades especiales: no dispone de thinking mode, vision ni audio.

## Casos de uso
- Investigacion de knowledge tracing reproducible: reproducible y comparar con el baseline clásico DKT sobre ASSISTments 2009 y STATICS 2011, con pesos y codigo de entrenamiento publicados, para validar hipotesis de prediccion de aprendizaje.
- Diseno de politicas de tutoria personalizada: usar las probabilidades de acierto por habilidad como senal para decidir que ejercicio recomendar o repetir en un tutor inteligente, sin usar el modelo para calificar.
- Evaluacion de estudiantes-unaware frente a baselines count-based: medir la ganancia de modelos secuenciales frente a PFA con efecto de estudiante (0.820 frente a 0.734 en ASSIST 2009), util para justificar decisiones de arquitectura en un sistema de recomendacion educativa.
- Benchmark interno de nuevos modelos de KT: usar estos modelos como punto de partida y comparar AUC en los mismos splits estandarizados de DKVMN antes de adoptar arquitecturas mas grandes como transformers de knowledge tracing.
- Analisis de la curva de aprendizaje por habilidad: interpretar las salidas de la capa lineal para un alumno concreto y visualizar, en un dashboard de analitica docente, la probabilidad de dominio a lo largo de una secuencia de hasta 200 respuestas.
- Prototipado rapido en notebook: desarrollar y validar una caja de arena de simulaciones de tutor con los pesos ya entrenados (`load_file` sobre `model.safetensors`) y variar la politica de seleccion de ejercicios con bajo coste computacional.

## Benchmarks y rendimiento
| Modelo | Dataset | Metrica (AUC en test) |
|---|---|---|
| DKT (este repo, media de 3 semillas) | ASSISTments 2009 (updated) | 0.820 |
| PFA + student (baseline count-based) | ASSISTments 2009 (updated) | 0.734 |
| DKT (este repo, media de 3 semillas) | STATICS 2011 | 0.830 |
| PFA + student (baseline count-based) | STATICS 2011 | 0.818 |

El valor de AUC por semilla concreta se remite a `results.json` en el repositorio de codigo del autor. No se publican resultados de benchmarks habituales de LLM (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es generativo.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; el modelo es un LSTM de 100 unidades con embedding de 100 dimensiones, del orden de decenas o cientos de miles de parametros. No se ofrece cifra exacta en la informacion disponible.
- GPU recomendadas: no disponible; cualquiera con CUDA es suficiente, y la inferencia en CPU es practica.
- Cabe en GPU de consumo: sí; en cualquier RTX o incluso en CPU, dado el tamano del modelo (por ejemplo, RTX 4090, RTX 3060, Apple Silicon). No se documenta requisito especifico.
- Opciones de despliegue: PyTorch (`torch` + `safetensors` + `learnpath.dkt`); llama.cpp, Ollama, vLLM y TGI no aplican por no ser un transformer generativo.
- Latencia y throughput estimados: no disponibles; el coste real depende del sistema anfitrion y de la gestion de secuencias.

## Comparativa con modelos similares
| Modelo | Tipo | Entrada | Metrica publicada | Licencia |
|---|---|---|---|---|
| DKT (este repo, ASSIST 2009) | LSTM | eventos (habilidad, correcto), ventana 200 | AUC 0.820 (3 semillas) | MIT |
| DKT (este repo, STATICS 2011) | LSTM | eventos (habilidad, correcto), ventana 200 | AUC 0.830 (3 semillas) | MIT |
| PFA + student (baseline) | count-based | conteo de aciertos/errores por habilidad | AUC 0.734 / 0.818 | no disponible |
| DKVMN (referencia citada para splits) | memoria dinamica | eventos (habilidad, correcto) | no disponible en esta ficha | no disponible |

La comparativa se limita a los experimentos del propio autor, porque no se dispone de cifras de terceros en la informacion consultada.

## Limitaciones y advertencias
- No esta ajustado: el autor indica que se usa un unico ajuste de hiperparametros, por lo que el rendimiento no esta optimizado frente a alternativas mas modernas de knowledge tracing.
- Uso previsto: investigacion sobre politicas de tutoria; explicitamente no debe usarse para calificar a estudiantes.
- Posibles sesgos: no se documentan evaluaciones de equidad ni analisis por subgrupos de estudiantes; el entrenamiento depende de los datos de ASSISTments y STATICS y hereda sus sesgos y reglas de recogida.
- Riesgo de alucinacion: no aplica en el sentido de texto generado, pero las probabilidades predictivas pueden ser mal calibradas fuera de la distribucion de los datasets.
- Idiomas: no disponible; el modelo no procesa texto libre y depende de la definicion de habilidades del dataset original.
- Licencia MIT para los pesos; los datos de entrenamiento conservan sus terminos propios (ASSISTments y STATICS, via repositorio DKVMN), por lo que su uso comercial debe revisarse a nivel de datos.
- Disponibilidad y mantenimiento: el repositorio tiene un uso muy bajo (76 descargas, 2 likes en el momento de la consulta) y un autor uni-personal; no hay garantias de versiones futuras.
- Requiere codigo externo (`learnpath.dkt`) para reconstruir y ejecutar el modelo, ya que no se distribuye un `pipeline` de transformers estandar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MHkhan50/dkt-knowledge-tracing-assist2009-statics2011
- Codigo, preparacion de datos y comparativa: https://github.com/MHKhan50/education-personalised-learning-agents
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Pagina personal del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
- Paper original de DKT (Piech et al., 2015): no disponible en la informacion consultada
- Repositorio DKVMN para los splits de datos: no disponible en la informacion consultada
