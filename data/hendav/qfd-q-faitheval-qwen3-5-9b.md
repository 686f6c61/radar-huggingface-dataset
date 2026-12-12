# HenDav/qfd-q-faitheval-qwen3.5-9b

## Resumen

QFD Q-head para FaithEval sobre Qwen3.5-9B es un adaptador de decodificacion desarrollado por Hen Davidov (HenDav) dentro del marco de Q-Filtered Decoding (QFD), presentado en el articulo "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths" (arXiv:2612.11172). No es un modelo de lenguaje completo, sino un estimador de funcion Q que se aplica durante la generacion para filtrar candidatos de token segun su probabilidad estimada de conducir a una generacion exitosa.

El artefacto concreto es una unica matriz M de 4096 x 4096 (16.777.216 parametros) que se multiplica por el estado oculto de la ultima capa del modelo base Qwen3.5-9B y se pasa por su LM head congelado. El resultado puntua cada token candidato en una sola pasada, permitiendo descartar aquellos cuya probabilidad de fallo supera un umbral calibrado por conformal prediction.

La relevancia actual reside en que QFD ajusta el comportamiento del modelo hacia un criterio de exito (en este caso, fidelidad contextual en FaithEval) sin modificar los pesos del modelo base, preservando sus capacidades originales. El adaptador esta pensado para tareas de deteccion de alucinaciones y consistencia con el contexto en escenarios contrafactuales, inconsistentes e irrespondibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal (4096 x 4096) aplicada al estado oculto de la ultima capa del modelo base, seguida del LM head congelado de Qwen3.5-9B |
| Parametros totales | 16.777.216 (solo el adaptador; el modelo base Qwen3.5-9B tiene sus propios parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | la del modelo base Qwen3.5-9B (no especificada en la informacion disponible) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | MIT (el uso requiere el modelo base, sujeto a su propia licencia) |
| Formato de pesos | safetensors (`model.safetensors` con un unico tensor `weight`, mas `config.json`) |

## Arquitectura y entrenamiento

El adaptador implementa un estimador de funcion Q de la forma Q(s, ·) = 1 - sigma(W_LM · M · h), donde h es el estado oculto de la ultima capa del modelo base, M es la matriz entrenada de 4096 x 4096 y W_LM es el LM head congelado de Qwen3.5-9B. Esta formulacion permite puntuar todos los tokens candidatos en una sola pasada y elimina la necesidad de un cabezal adicional complejo. Durante la decodificacion, QFD descarta los tokens cuya probabilidad estimada de fallo supera un umbral y muestrea del resto en sus proporciones originales.

El entrenamiento se realizo sobre rollouts del modelo base en los prompts de entrenamiento de FaithEval (8 por prompt, 2 de validacion por prompt), etiquetados segun el criterio de exito de la tarea. El objetivo fue entropia cruzada binaria sobre el logit de cada token muestreado frente a la etiqueta de fallo de la generacion (media sobre los tokens de una generacion y luego sobre el batch). Se optimizo durante un maximo de 30 epocas con learning rate 0.0001, 1000 pasos de warm-up, batch de 16 generaciones, early stopping con paciencia 3 y semilla 0. La calibracion de umbrales se hizo mediante cuantil conformal de la maxima probabilidad de fallo por generacion sobre 759 generaciones de validacion exitosas (de 945), alcanzando un AUC de validacion de 0.974.

## Capacidades

- Filtrado de decodificacion orientado a fidelidad contextual: descarta tokens que probablemente conduzcan a respuestas no soportadas por el contexto.
- Manejo de contextos contrafactuales: favorece que la respuesta final seleccione la opcion que el contexto respalda.
- Deteccion de contextos inconsistentes: promueve que el modelo senale el conflicto en lugar de resolverlo silenciosamente.
- Abstencion ante contextos irrespondibles: incentiva que el modelo se abstenga cuando la informacion no permite responder.
- Estimacion de probabilidad de fallo por token en una sola pasada mediante la matriz M y el LM head congelado.
- Integracion con el modelo base Qwen3.5-9B sin modificar sus pesos.
- Compatibilidad con configuracion de muestreo especifica: temperatura 1, top-k 20, top-p 0.95, presence penalty 1.5 y razonamiento activado.
- Soporte de niveles de calibracion (alpha) con umbrales precalculados y trazabilidad de la generacion (campo `forked`).

## Casos de uso

- Deteccion de alucinaciones en sistemas de preguntas y respuestas sobre documentos: el adaptador filtra tokens que probablemente produzcan afirmaciones no soportadas por el contexto, reduciendo respuestas inventadas en entornos de recuperacion aumentada.
- Verificacion de consistencia en resumenes de documentos legales o financieros: ante contextos contradictorios, el modelo tiende a senalar el conflicto en lugar de elegir una version arbitraria, lo que ayuda en revisiones auditables.
- Moderacion de respuestas en asistentes conversacionales: cuando el contexto del usuario es insuficiente, el filtrado favorece la abstencion explicita, evitando respuestas especulativas en atencion al cliente.
- Evaluacion de fidelidad en pipelines de investigacion: el adaptador sirve como componente de control para medir la tasa de respuestas fieles al contexto en experimentos de NLP, comparando contra el modelo base.
- Generacion controlada en entornos medicos o cientificos: en escenarios donde el corpus de referencia puede ser incompleto, el filtrado reduce la probabilidad de que el modelo complete huecos con informacion no respaldada.
- Analisis de sesgos contrafactuales: el adaptador permite estudiar como responde el modelo cuando el contexto contradice su conocimiento previo, util para investigacion sobre fidelidad y robustez.
- Integracion en frameworks de decodificacion controlada: mediante la libreria value-steer, se puede incorporar el filtrado en pipelines de generacion existentes sobre Qwen3.5-9B sin reentrenar el modelo.

## Benchmarks y rendimiento

Resultados del articulo para FaithEval con Qwen3.5-9B (tasa de exito del modelo base: 0.796):

| alpha | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos base retenidos |
|---|---|---|---|---|---|
| 0.05 | 0.998854 | 0.001146 | 0.798 | +0.002 | 0.976 |
| 0.25 | 0.989653 | 0.010347 | 0.800 | +0.004 | 0.888 |
| 0.45 | 0.966544 | 0.033456 | 0.797 | +0.001 | 0.759 |
| 0.65 | 0.918414 | 0.081586 | 0.804 | +0.008 | 0.606 |
| 0.85 | 0.735685 | 0.264315 | 0.817 | +0.021 | 0.369 |

AUC de validacion de la maxima probabilidad de fallo para predecir fallo: 0.974.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0,1 GB (matriz de 4096 x 4096 en safetensors), por lo que su huella de memoria es despreciable frente al modelo base.
- Los requisitos reales vienen determinados por Qwen3.5-9B: la VRAM necesaria para inferencia depende de la cuantizacion del modelo base y de la longitud de contexto.
- GPU recomendadas: no especificadas en la informacion disponible; dependen del modelo base Qwen3.5-9B.
- Cabe en GPU de consumo: depende del modelo base y su cuantizacion; el adaptador no anade requisitos significativos.
- Opciones de despliegue: la libreria value-steer (`QHead.from_pretrained`, `make_engine`, `generate`) es la via documentada. No se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El filtrado anade una multiplicacion matricial de 4096 x 4096 por paso de decodificacion, lo que supone un coste adicional moderado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros adaptadores de decodificacion controlada en la informacion proporcionada. La comparacion natural es contra el propio modelo base sin filtrado:

| Modelo | Parametros | Contexto | Tasa de exito en FaithEval | Licencia |
|---|---|---|---|---|
| Qwen3.5-9B (base) | los del modelo base | los del modelo base | 0.796 | la del modelo base |
| QFD Q-head (este adaptador) | 16.777.216 (adaptador) | los del modelo base | 0.797-0.817 segun alpha | MIT (adaptador) |

Alternativas como otros metodos de decodificacion controlada (por ejemplo, filtrado por verifier o decodificacion especulativa) no estan documentadas en la informacion disponible para esta tarea concreta.

## Limitaciones y advertencias

- El adaptador esta calibrado exclusivamente para la configuracion de muestreo indicada (temperatura 1, top-k 20, top-p 0.95, presence penalty 1.5, razonamiento activado); usarlo con otra configuracion invalida los umbrales.
- Solo cubre la tarea FaithEval sobre Qwen3.5-9B; no es un filtro general de alucinaciones ni transferible a otras tareas sin reentrenamiento.
- Requiere el modelo base Qwen3.5-9B, sujeto a su propia licencia y terminos de uso; la licencia MIT cubre unicamente la matriz.
- La ganancia sobre el modelo base es modesta (entre +0.001 y +0.021 segun alpha), por lo que no sustituye a otras tecnicas de mitigacion de alucinaciones.
- El filtrado puede descartar generaciones correctas del modelo base (hasta un 63% de los exitos base no se retienen con alpha 0.85), lo que implica un compromiso entre fidelidad y diversidad.
- Riesgo de sesgo y alucinacion residual: el adaptador no elimina los sesgos del modelo base ni garantiza fidelidad absoluta; solo modifica la distribucion de muestreo.
- Idiomas soportados no disponibles; la evaluacion se realizo sobre FaithEval, cuya composicion linguistica no se detalla.
- No se han publicado resultados de benchmarks en la informacion disponible mas alla de los de FaithEval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenDav/qfd-q-faitheval-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Articulo: https://arxiv.org/abs/2612.11172
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog post: https://hendavidov.com/qfd/
- Libreria value-steer: https://github.com/HenDav/value-steer
- Repositorio de experimentos del paper: https://github.com/HenDav/qfd
