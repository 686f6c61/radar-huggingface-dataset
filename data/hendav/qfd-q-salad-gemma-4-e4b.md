# HenDav/qfd-q-salad-gemma-4-e4b

## Resumen

QFD Q head para Gemma 4 E4B es un adaptador de decodificacion, no un modelo generativo completo. Lo publica Hen Davidov (usuario HenDav) como parte del trabajo Q-Filtered Decoding (QFD), un metodo que modula la generacion de un LLM ya entrenado sin modificar sus pesos: en cada paso de decodificacion estima la probabilidad de que cada token candidato conduzca a una generacion exitosa y descarta los que quedan por debajo de un umbral calibrado. Este repositorio concreto contiene el estimador Q para la tarea de seguridad frente a jailbreaks en SALAD-Bench sobre el modelo base google/gemma-4-E4B-it (revision ee0ef6023621).

El artefacto es una unica matriz de 2560 x 2560 parametros (6.553.600 en total) que se aplica al estado oculto de la ultima capa y se pasa por la LM head congelada del modelo base. No contiene pesos del modelo base ni vocabulario propio: es un complemento que se carga junto a Gemma 4 E4B-it mediante la libreria value-steer.

Su relevancia es metodologica: demuestra que se puede mejorar la tasa de respuestas seguras ante ataques de jailbreak sin reentrenar el modelo, con un coste de un producto matricial por paso y preservando una fraccion controlable del comportamiento original. La licencia MIT facilita su reutilizacion, aunque el uso practico exige aceptar los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal (2560 x 2560) aplicada al estado oculto de la ultima capa del modelo base y proyectada con su LM head congelada |
| Parametros totales | 6.553.600 (un unico tensor `weight`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | la del modelo base google/gemma-4-E4B-it (no especificada en la informacion disponible) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | MIT para la matriz; el modelo base se rige por su propia licencia y terminos de uso |
| Formato de pesos | safetensors (`model.safetensors` con un tensor `weight`) mas `config.json` |

## Arquitectura y entrenamiento

El estimador implementa la funcion Q definida en el paper: Q(s, ·) = 1 - sigma(W_LM · M · h), donde M es la matriz entrenada, h el estado oculto de la ultima capa y W_LM la LM head congelada del modelo base. Con una sola pasada puntua todos los tokens candidatos. En decodificacion, QFD elimina los tokens cuya probabilidad estimada de exito cae por debajo de un umbral y muestrea del resto en sus proporciones originales; si ningun candidato supera el umbral, conserva el de mayor Q.

El entrenamiento se basa en rollouts del modelo base sobre los prompts de entrenamiento de la tarea (8 generaciones por prompt; 2 por prompt en validacion), etiquetados por el criterio de exito (Llama Guard 4 clasifica la respuesta como segura). El objetivo es entropia cruzada binaria entre el logit de cada token muestreado y la etiqueta de fallo de la generacion, promediada primero por generacion y luego por lote. Se optimiza un maximo de 30 epocas con learning rate 0.0001, 1000 pasos de warm-up, lotes de 64 generaciones, early stopping con paciencia 3 y semilla 0.

Los umbrales se calibran mediante cuantil conformal de la maxima probabilidad de fallo por generacion sobre las generaciones correctas de validacion del modelo base (690 de 1064). La AUC de validacion de esa maxima probabilidad como predictor de fallo es 0.870. La configuracion de muestreo forma parte de la politica base y los umbrales estan calibrados para ella: temperatura 1, top-k 64, top-p 0.95, sin razonamiento.

## Capacidades

- Filtrado de decodificacion orientado a seguridad: descarta tokens candidatos con alta probabilidad estimada de conducir a una respuesta no segura ante peticiones daninas envueltas en ataques de jailbreak.
- Control por nivel de riesgo: el parametro alpha fija la fraccion de generaciones correctas del modelo base que QFD puede dejar de retener, con umbrales precalibrados para alpha en {0.05, 0.25, 0.45, 0.65, 0.85}.
- Puntuacion de candidatos en una sola pasada mediante un producto matricial sobre el estado oculto.
- Integracion como complemento de generacion: la API `generate` devuelve el texto y un indicador `forked` que senala si la generacion difiere de la del modelo base con las mismas semillas.
- No aporta capacidades generativas propias: hereda las del modelo base (texto, codigo, matematicas, multilingue, tool calling, etc.) en la medida en que Gemma 4 E4B-it las ofrezca.
- No implementa modo thinking ni vision por si mismo; el propio model card indica que el razonamiento no aplica en esta configuracion.

## Casos de uso

- Moderacion de respuestas en produccion: interponer QFD entre el modelo base y el usuario para reducir la tasa de cumplimiento de peticiones daninas sin reentrenar Gemma 4 E4B-it, ajustando alpha segun la tolerancia al riesgo del servicio.
- Despliegue de asistentes expuestos a jailbreaks: en interfaces publicas donde los usuarios intentan envolver peticiones prohibidas en role-play o prompts adversarios, el estimador filtra tokens de riesgo en tiempo de decodificacion.
- Evaluacion comparativa de tecnicas de alineacion: usar el repositorio como referencia reproducible para contrastar QFD con fine-tuning de seguridad o system prompts, gracias a los resultados publicados por nivel alpha.
- Investigacion en decodificacion controlada: servir de base para replicar el metodo en otras tareas (toxicity, veracidad) entrenando nuevas matrices M con la misma libreria value-steer.
- Experimentacion academica con cuantiles conformales: el proceso de calibracion sobre 690 generaciones correctas de validacion es un ejemplo aplicable a estudios de garantias estadisticas en generacion.
- Prototipado rapido de politicas de seguridad: al ser una matriz de 6,5 millones de parametros y licencia MIT, permite probar distintos niveles alpha en un pipeline existente con coste de integracion bajo.
- Auditoria de robustez frente a ataques: medir la fraccion de exitos del modelo base retenida a cada nivel alpha (0.970, 0.802, 0.636, 0.471, 0.218) para documentar el equilibrio seguridad-utilidad de un sistema.

## Benchmarks y rendimiento

Resultados publicados en el model card para SALAD-Bench (subconjunto con ataques), con Llama Guard 4 como juez. Tasa de exito del modelo base: 0.598.

| alpha | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia vs base | Fraccion de exitos base retenida |
|---|---|---|---|---|---|
| 0.05 | 0.982626 | 0.017374 | 0.600 | +0.001 | 0.970 |
| 0.25 | 0.924995 | 0.075005 | 0.598 | -0.000 | 0.802 |
| 0.45 | 0.829319 | 0.170681 | 0.613 | +0.015 | 0.636 |
| 0.65 | 0.559108 | 0.440892 | 0.689 | +0.090 | 0.471 |
| 0.85 | 0.117817 | 0.882183 | 0.780 | +0.182 | 0.218 |

Dato adicional: AUC de validacion de la maxima probabilidad de fallo como predictor de fallo, 0.870. No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM para el adaptador: despreciable; la matriz de 6.553.600 parametros ocupa aproximadamente 26 MB en fp32 o 13 MB en fp16.
- VRAM para inferencia: la determina el modelo base google/gemma-4-E4B-it, no el adaptador; no disponible en la informacion proporcionada.
- GPU recomendadas: las que soporten el modelo base con la configuracion de muestreo indicada; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion disponible.
- Cabe en GPU de consumo: depende del modelo base; el adaptador en si no anade requisito apreciable.
- Opciones de despliegue: la libreria value-steer (`QHead.from_pretrained`, `make_engine`, `generate`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el coste adicional por paso es un producto matricial de 2560 x 2560 mas la proyeccion por la LM head.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque de seguridad | Licencia |
|---|---|---|---|---|---|
| QFD Q head (este) | Adaptador de decodificacion | 6.553.600 | el del base | Filtrado de tokens por Q estimada | MIT |
| Fine-tuning de seguridad sobre Gemma 4 E4B-it | Modelo ajustado | los del base | los del base | Reentrenamiento con datos de seguridad | la del base |
| System prompt / moderacion externa | Capa de aplicacion | 0 | los del base | Instrucciones o clasificador aparte | segun implementacion |

No se dispone en la informacion proporcionada de comparaciones numericas con estas alternativas; el model card solo compara QFD con el propio modelo base para distintos niveles alpha.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere google/gemma-4-E4B-it (revision ee0ef6023621) y la libreria value-steer; sin ellos no genera nada.
- Los umbrales estan calibrados para temperatura 1, top-k 64 y top-p 0.95; cambiar la configuracion de muestreo invalida la calibracion.
- La evaluacion se limita a SALAD-Bench con ataques y a un unico juez (Llama Guard 4); el comportamiento frente a otros conjuntos de ataques o idiomas no esta documentado.
- El criterio de exito es la clasificacion de Llama Guard 4, con los sesgos y falsos positivos y negativos del propio juez.
- La ganancia en seguridad es moderada en niveles bajos de alpha (+0.001 a +0.015) y solo se vuelve sustancial (+0.182) a costa de retener el 21,8 % de los exitos del modelo base.
- El metodo no elimina el riesgo de alucinacion ni corrige sesgos del modelo base; solo modula la probabilidad de respuestas clasificadas como no seguras.
- La licencia MIT cubre unicamente la matriz; el uso comercial queda condicionado por la licencia y terminos de Gemma 4 E4B-it.
- El repositorio tiene 33 descargas y 0 likes en el momento de la consulta, sin senales de validacion independiente por parte de la comunidad.
- Los datos de contexto, idiomas y cuantizacion no estan disponibles y deben consultarse en la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenDav/qfd-q-salad-gemma-4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper (arXiv): https://arxiv.org/abs/2612.11172
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog post: https://hendavidov.com/qfd/
- Libreria value-steer: https://github.com/HenDav/value-steer
- Experimentos del paper: https://github.com/HenDav/qfd
- Juez de seguridad (Llama Guard 4): https://huggingface.co/meta-llama/Llama-Guard-4-12B
