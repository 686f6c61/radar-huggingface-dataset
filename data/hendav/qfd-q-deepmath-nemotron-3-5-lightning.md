# HenDav/qfd-q-deepmath-nemotron-3.5-lightning

## Resumen

QFD value head para DeepMath sobre Nemotron 3.5 Lightning es un adaptador de decodificacion, no un modelo de lenguaje completo. Se trata de una unica matriz de 2688 x 2688 parametros (7.225.344 en total) que implementa el estimador de la funcion Q del metodo Q-Filtered Decoding (QFD), descrito en el articulo "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths" de Davidov, Einbinder, Gal, Romano, Teh y Rebeschini (2026). El adaptador lo publica HenDav bajo licencia MIT y se aplica sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revision a9904d24bcc1).

El problema que resuelve es concreto: afinar el comportamiento de un LLM hacia un criterio de exito sin modificar sus pesos. En cada paso de decodificacion, QFD estima la probabilidad de que cada token candidato conduzca a una generacion exitosa y descarta los que quedan por debajo de un umbral calibrado, muestreando del resto en sus proporciones originales. En este caso el criterio de exito es que la respuesta final de un problema de razonamiento matematico (DeepMath) sea matematicamente equivalente a la referencia.

Es relevante porque demuestra una via de "tuning en decodificacion" que preserva las capacidades del modelo base y permite ajustar el compromiso entre tasa de exito y retencion de generaciones correctas originales mediante un unico parametro (el nivel alpha). La matriz se aplica sobre el estado oculto de la ultima capa y pasa por la LM head congelada del modelo base, de modo que el coste adicional es una multiplicacion matricial por paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal (2688 x 2688) aplicada al estado oculto de la ultima capa del modelo base; estimador de Q-function para Q-Filtered Decoding |
| Parametros totales | 7.225.344 (matriz 2688 x 2688) |
| Parametros activos | no aplica (no es MoE; el adaptador es una matriz densa) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (el modelo base tiene su propia licencia y terminos de uso) |
| Formato de pesos | safetensors (un unico tensor `weight`) + config.json |

## Arquitectura y entrenamiento

El adaptador no es un transformer ni un modelo generativo: es una matriz M de 2688 x 2688 que se aplica al estado oculto h de la ultima capa del Nemotron 3.5 Lightning y se pasa por la LM head congelada del modelo base. La estimacion de la probabilidad de fallo es Q(s, ·) = 1 - sigma(W_LM · M · h), lo que permite puntuar todos los tokens candidatos en una sola pasada. La dimension 2688 corresponde al tamano del estado oculto del modelo base.

El entrenamiento usa rollouts del modelo base sobre los prompts de entrenamiento de DeepMath (8 por prompt; 2 por prompt en validacion), etiquetados segun el criterio de exito (equivalencia matematica de la respuesta final). El objetivo es entropia cruzada binaria del logit de cada token muestreado contra la etiqueta de fallo de la generacion (media sobre los tokens de una generacion y luego sobre el lote). Se optimiza un maximo de 30 epocas con learning rate 0.0001, 1000 pasos de warm-up, batch de 8 generaciones, early stopping con paciencia 3 y semilla 0. La calibracion usa la cuantila conformal de la maxima probabilidad de fallo por generacion sobre 280 generaciones de validacion exitosas (de 398). El AUC de validacion de la maxima probabilidad de fallo para predecir fallo es 0.891.

## Capacidades

- Filtrado de decodificacion para razonamiento matematico: descarta tokens candidatos con alta probabilidad estimada de conducir a una respuesta final incorrecta en problemas de DeepMath.
- Control del compromiso exito/retencion mediante el nivel alpha (0.05 a 0.85 en los resultados publicados).
- Compatibilidad con la configuracion de muestreo del modelo base: temperatura 1, sin top-k, top-p 0.95, con razonamiento activado antes de responder.
- Puntuacion de todos los tokens candidatos en una sola pasada mediante la matriz M y la LM head congelada.
- No modifica los pesos del modelo base: la politica original se conserva y el adaptador solo reordena o descarta candidatos.
- Deteccion de "forked": la API devuelve si la generacion QFD difiere de la del modelo base bajo las mismas semillas aleatorias.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues propias; todas ellas dependen exclusivamente del modelo base.

## Casos de uso

- Razonamiento matematico con mayor tasa de acierto: aplicar QFD con alpha 0.45 o 0.65 sobre Nemotron 3.5 Lightning en pipelines de resolucion de problemas matematicos para subir la tasa de exito de 0.605 a 0.639 o 0.675 respectivamente, manteniendo el 64,1 % o el 48,3 % de las generaciones correctas originales.
- Evaluacion de metodos de decodificacion guiada: usar el adaptador como referencia reproducible del paper QFD para comparar contra decodificacion estandar, best-of-n o verificado reranking en el mismo modelo base y mismo conjunto DeepMath.
- Investigacion sobre calibracion conformal: el repositorio incluye niveles alpha y umbrales de fallo calibrados, lo que permite estudiar el efecto de la cuantila conformal en la retencion de generaciones correctas.
- Generacion con preservacion de capacidades: en escenarios donde no se quiere reentrenar el modelo base (por coste o por riesgo de olvido catastrofico), QFD ofrece un ajuste en decodificacion que no toca los pesos y, por tanto, no degrada otras capacidades del modelo.
- Experimentos de control de calidad en produccion: con alpha 0.05 se retiene el 97,8 % de las generaciones correctas originales con una ganancia minima (+0,002), util como configuracion conservadora cuando la prioridad es no perder respuestas validas.
- Docencia y reproduccion de resultados: el formato del repositorio (un tensor `weight` y `config.json`) y la libreria value-steer permiten reproducir la tabla de niveles y umbrales del paper con pocas lineas de codigo.
- Integracion en pipelines de inferencia existentes: al ser una matriz pequena (7,2 M de parametros), puede cargarse junto al modelo base en el mismo proceso y aplicarse por paso de decodificacion sin infraestructura adicional.

## Benchmarks y rendimiento

Resultados publicados en la model card para DeepMath con Nemotron 3.5 Lightning (tasa de exito del modelo base: 0.605):

| alpha | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos base retenidos |
|---|---|---|---|---|---|
| 0.05 | 0.999174 | 0.000826 | 0.607 | +0.002 | 0.978 |
| 0.25 | 0.984713 | 0.015287 | 0.619 | +0.014 | 0.813 |
| 0.45 | 0.941177 | 0.058823 | 0.639 | +0.034 | 0.641 |
| 0.65 | 0.847214 | 0.152786 | 0.675 | +0.070 | 0.483 |
| 0.85 | 0.628650 | 0.371350 | 0.706 | +0.101 | 0.261 |

AUC de validacion de la maxima probabilidad de fallo para predecir fallo: 0.891. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas estandar.

## Requisitos de hardware

- VRAM del adaptador: despreciable; 7.225.344 parametros en safetensors ocupan aproximadamente 14,5 MB en fp16 o 29 MB en fp32.
- VRAM de inferencia: determinada integramente por el modelo base Nemotron 3.5 Lightning 30B-A3B-BF16; no disponible el desglose exacto en la informacion proporcionada.
- GPU recomendadas: las adecuadas para el modelo base (A100, H100, H200 para despliegue en BF16); el adaptador no anade requisitos propios.
- GPU de consumo: depende del modelo base; el adaptador en si cabe en cualquier GPU, pero el modelo de 30B en BF16 no cabe en GPUs de consumo de 24 GB sin cuantizacion del base.
- Opciones de despliegue: la libreria value-steer (QHead, make_engine, generate); el adaptador se aplica durante la decodificacion, por lo que requiere un motor de inferencia compatible con acceso al estado oculto de la ultima capa y a la LM head.
- Latencia y throughput: no disponibles; el coste adicional por paso es una multiplicacion 2688 x 2688 mas la proyeccion por la LM head congelada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores comparables de QFD para otros modelos o tareas, ni alternativas equivalentes de decodificacion guiada con licencia y formato publicos.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revision a9904d24bcc1) y su licencia y terminos de uso.
- Los umbrales estan calibrados para una configuracion de muestreo concreta (temperatura 1, sin top-k, top-p 0.95, razonamiento activado); usarlos con otra configuracion invalida la calibracion conformal.
- El criterio de exito es especifico de DeepMath (equivalencia matematica de la respuesta final); el adaptador no esta entrenado para otras tareas ni dominios.
- Con alpha alto (0.85) la tasa de exito sube a 0.706 pero solo se retiene el 26,1 % de las generaciones correctas originales, lo que puede descartar respuestas validas.
- Riesgo de alucinacion: el adaptador filtra tokens segun una estimacion probabilistica; no verifica la correccion matematica de la respuesta final, solo la probabilidad estimada de exito.
- Sesgos conocidos: no documentados en la informacion proporcionada; los sesgos del sistema dependen del modelo base.
- Idiomas soportados: no disponibles; no se especifica si el adaptador funciona fuera del ingles.
- Licencia MIT para la matriz, pero el uso comercial esta condicionado por la licencia del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/HenDav/qfd-q-deepmath-nemotron-3.5-lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Libreria value-steer: https://github.com/HenDav/value-steering
- Repositorio de experimentos del paper: https://github.com/HenDav/qfd
- Formato del repositorio en el hub: docs/qfd_hub_format.md (dentro de la libreria value-steer)
