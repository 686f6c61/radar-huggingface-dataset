# HenDav/qfd-q-faitheval-qwen3.5-9b

## Resumen

QFD value head para FaithEval sobre Qwen3.5-9B es un adaptador de decodificacion, no un modelo de lenguaje completo. Lo publica HenDav (Hen Davidov) como parte del trabajo "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths", firmado junto a Bat-Sheva Einbinder, Yarin Gal, Yaniv Romano, Yee Whye Teh y Patrick Rebeschini. El artefacto es una unica matriz M de 4096 × 4096 que se aplica al estado oculto de la ultima capa del modelo base Qwen3.5-9B y se pasa por su LM head congelada para estimar, en una sola pasada, la probabilidad de que cada token candidato conduzca a una generacion fallida.

El problema que resuelve es la fidelidad contextual: en tareas donde el contexto contradice el conocimiento parametrico del modelo, este debe priorizar el contexto, senalar el conflicto o abstenerse. QFD no modifica los pesos del modelo base; en cada paso de decodificacion elimina los tokens candidatos cuya probabilidad estimada de exito queda por debajo de un umbral calibrado y muestrea del resto en sus proporciones originales. El resultado es un ajuste hacia el criterio de exito sin degradar las capacidades generales del modelo.

El repositorio es minimo (0,1 GB, 16.777.216 parametros en safetensors) y esta pensado para usarse con la libreria value-steer. Es relevante ahora porque propone una via de alineacion en tiempo de inferencia, sin reentrenamiento, con garantias de calibracion por quantiles conformales y con una tasa de retencion de generaciones exitosas del modelo base controlable mediante el nivel alpha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal 4096 × 4096 aplicada al estado oculto de la ultima capa del modelo base, seguida de la LM head congelada de Qwen3.5-9B |
| Parametros totales | 16.777.216 (solo la matriz M; el modelo base Qwen3.5-9B no esta incluido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | la del modelo base Qwen3.5-9B (no especificada en la informacion disponible) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en safetensors; la cuantizacion aplicaria al modelo base) |
| Idiomas soportados | no disponible |
| Licencia | MIT (el uso requiere el modelo base, sujeto a su propia licencia) |
| Formato de pesos | safetensors (un unico tensor `weight`) mas `config.json` |

## Arquitectura y entrenamiento

El estimador Q es una matriz M de 4096 × 4096 que transforma el estado oculto h de la ultima capa del modelo base y lo proyecta con la LM head congelada W_LM del propio Qwen3.5-9B: Q(s, ·) = 1 − sigma(W_LM · M · h). Esta formulacion permite puntuar todos los tokens candidatos en una sola pasada, sin cabezas adicionales ni cambios en los pesos del modelo. La decodificacion QFD usa esos scores para filtrar candidatos por debajo de un umbral de fallo y muestrear del resto en sus proporciones originales.

El entrenamiento se basa en rollouts del modelo base sobre los prompts de entrenamiento de la tarea FaithEval (8 generaciones por prompt; 2 por prompt en validacion), etiquetados segun el criterio de exito. El objetivo es entropia cruzada binaria sobre el logit de cada token muestreado contra la etiqueta de fallo de la generacion (media sobre los tokens de una generacion y luego sobre el lote). Se optimiza un maximo de 30 epocas, learning rate 0,0001 con 1000 pasos de warm-up, batch de 16 generaciones, early stopping con paciencia 3 y semilla 0. La calibracion usa el quantil conformal de la maxima probabilidad de fallo por generacion sobre 759 generaciones de validacion exitosas (de 945). El AUC de validacion de la maxima probabilidad de fallo como predictor de fallo es 0,974.

## Capacidades

- Filtrado de decodificacion orientado a fidelidad contextual: prioriza respuestas apoyadas por el contexto frente al conocimiento parametrico.
- Manejo de contextos contrafactuales: selecciona la opcion que el contexto respalda aunque contradiga el conocimiento previo.
- Deteccion de contextos inconsistentes: marca el conflicto cuando la informacion del contexto es contradictoria.
- Abstencion ante contextos sin respuesta: reconoce cuando la pregunta no puede responderse con el contexto.
- Estimacion de exito por token en una sola pasada mediante la matriz M y la LM head congelada.
- Control del compromiso mediante el nivel alpha, que fija la fraccion de generaciones exitosas del modelo base que QFD puede no retener.
- Integracion con la libreria value-steer y con el motor de generacion del modelo base.
- No altera los pesos del modelo base: las capacidades generales de Qwen3.5-9B se conservan por construccion.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Sistemas de pregunta-respuesta sobre documentacion: el adaptador filtra tokens que conducen a respuestas no respaldadas por el contexto, adecuado para corpus donde la precision importa mas que la cobertura.
- Verificacion de afirmaciones contra fuentes: en tareas de fact-checking con contexto contrafactual, el modelo selecciona la opcion que el contexto respalda en lugar de su conocimiento previo.
- Asistentes con abstención controlada: en dominios regulados, el nivel alpha permite calibrar cuantas respuestas correctas del modelo base se sacrifican para reducir respuestas no fundamentadas.
- Deteccion de conflictos en documentacion: ante contextos inconsistentes, el modelo senala la contradiccion, util en pipelines de ingestion de datos.
- Investigacion en alineacion en inferencia: sirve como referencia reproducible para comparar QFD con RLHF, DPO o prompting en tareas de fidelidad.
- Evaluacion de robustez contextual: permite medir la tasa de retencion de generaciones exitosas del modelo base bajo distintos umbrales (de 0,976 con alpha 0,05 a 0,369 con alpha 0,85).
- Despliegue de bajo coste: al ser una matriz de 16,7 M de parametros sobre un modelo base existente, el sobrecoste de memoria es minimo frente a un reentrenamiento completo.

## Benchmarks y rendimiento

Resultados publicados en la model card para FaithEval sobre Qwen3.5-9B (tasa de exito del modelo base: 0,796):

| alpha | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos base retenidos |
|---|---|---|---|---|---|
| 0,05 | 0,998854 | 0,001146 | 0,798 | +0,002 | 0,976 |
| 0,25 | 0,989653 | 0,010347 | 0,800 | +0,004 | 0,888 |
| 0,45 | 0,966544 | 0,033456 | 0,797 | +0,001 | 0,759 |
| 0,65 | 0,918414 | 0,081586 | 0,804 | +0,008 | 0,606 |
| 0,85 | 0,735685 | 0,264315 | 0,817 | +0,021 | 0,369 |

AUC de validacion de la maxima probabilidad de fallo como predictor de fallo: 0,974. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: aproximadamente 67 MB en fp32 para la matriz de 16,7 M de parametros; en fp16, unos 34 MB.
- Requisitos dominantes: los del modelo base Qwen3.5-9B, no incluido en este repositorio.
- GPU recomendadas: las adecuadas para el modelo base; no se especifican en la informacion disponible.
- Cabe en GPU consumer: el adaptador si; el modelo base depende de su cuantizacion (no disponible).
- Opciones de despliegue: libreria value-steer (`QHead`, `make_engine`, `generate`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el filtrado anade una multiplicacion matricial de 4096 × 4096 por paso de decodificacion.
- Configuracion de muestreo obligatoria: temperatura 1, top-k 20, top-p 0,95, presence penalty 1,5, razonamiento activado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| QFD value head (este) | Adaptador de decodificacion | 16,7 M (matriz) | el del base | Filtrado de tokens en inferencia | MIT |
| Qwen3.5-9B (base) | LLM denso | 9 000 M (aprox.) | no disponible | Generacion estandar | la del modelo base |
| Ajuste por RLHF/DPO | Reentrenamiento | todos los del modelo | el del base | Optimizacion de politica | la del modelo base |

No se dispone de comparaciones directas con otros adaptadores de decodificacion en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen3.5-9B (revision c20223623576) y la libreria value-steer para funcionar.
- Los umbrales estan calibrados para una configuracion de muestreo concreta (temperatura 1, top-k 20, top-p 0,95, presence penalty 1,5, razonamiento activado); cambiarla invalida la calibracion.
- La ganancia medida es modesta: entre +0,001 y +0,021 sobre la tasa de exito base de 0,796, con solapamiento entre niveles.
- El nivel alpha alto reduce drasticamente la retencion de generaciones exitosas del modelo base (0,369 con alpha 0,85), lo que puede degradar la calidad general.
- Entrenado y evaluado solo en FaithEval; no hay evidencia de generalizacion a otras tareas de fidelidad.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma en la informacion disponible.
- La licencia MIT cubre la matriz, pero el uso comercial queda sujeto a la licencia y terminos del modelo base Qwen3.5-9B.
- El repositorio tiene 0 descargas y 0 likes; no hay validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/HenDav/qfd-q-faitheval-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria value-steer: https://github.com/HenDav/value-steering
- Experimentos del paper: https://github.com/HenDav/qfd
- Formato del repositorio: docs/qfd_hub_format.md (en el repositorio de la libreria)
