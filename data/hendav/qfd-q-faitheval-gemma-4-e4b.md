# HenDav/qfd-q-faitheval-gemma-4-e4b

## Resumen

QFD value head para FaithEval sobre Gemma 4 E4B es un artefacto de decodificacion, no un modelo generativo completo: una unica matriz de 2560 × 2560 que implementa el estimador de la funcion Q de Q-Filtered Decoding (QFD) para el modelo base google/gemma-4-E4B-it. Lo desarrolla Hen Davidov (junto con Bat-Sheva Einbinder, Yarin Gal, Yaniv Romano, Yee Whye Teh y Patrick Rebeschini) en el marco del paper "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths" (2026). El problema que aborda es la fidelidad contextual: reducir las alucinaciones cuando el modelo debe responder a partir de un contexto dado.

QFD no modifica los pesos del modelo base. En cada paso de decodificacion estima, para cada token candidato, la probabilidad de que la generacion acabe siendo correcta segun el criterio de exito de la tarea, elimina los candidatos por debajo de un umbral calibrado y muestrea del resto en sus proporciones originales. La matriz se aplica al hidden state de la ultima capa y pasa por la LM head congelada del modelo base, de modo que puntua todos los candidatos en una sola pasada.

La relevancia es metodologica: demuestra que se puede "afinar" el comportamiento de un LLM en decodificacion sin reentrenar, con garantias calibradas por conformal prediction (niveles alpha) y con un coste de almacenamiento minimo (una matriz). En la tarea FaithEval mejora la tasa de exito del modelo base de 0,818 a 0,851 en el nivel alpha 0,85, reteniendo el 17,2 % de los exitos base; en niveles conservadores (alpha 0,05) la ganancia es de +0,009 reteniendo el 97,2 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal (2560 × 2560) como estimador Q sobre el hidden state de la ultima capa del modelo base; no es un transformer propio |
| Parametros totales | 6.553.600 (un unico tensor `weight`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | la del modelo base google/gemma-4-E4B-it (no especificada en la informacion disponible) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | MIT (la matriz); el uso requiere el modelo base, sujeto a su propia licencia y terminos |
| Formato de pesos | safetensors (`model.safetensors` con un tensor `weight`) mas `config.json` |

## Arquitectura y entrenamiento

El artefacto es una matriz M de 2560 × 2560 que se aplica al hidden state h de la ultima capa del modelo base y se pasa por su LM head congelada: Q(s, ·) = 1 − sigma(W_LM · M · h). Esto produce una puntuacion por token candidato en una sola pasada, que se interpreta como probabilidad estimada de exito de la generacion. En decodificacion, QFD descarta los tokens cuya probabilidad estimada de fallo supera un umbral y muestrea del resto en sus proporciones originales; si ninguno sobrevive, conserva el de mayor Q. Los umbrales estan calibrados para una configuracion de muestreo concreta: temperatura 1, top-k 64, top-p 0,95 y razonamiento activado.

El entrenamiento usa rollouts del modelo base sobre los prompts de entrenamiento de FaithEval (8 por prompt; 2 por prompt en validacion), etiquetados con el criterio de exito. El objetivo es entropia cruzada binaria del logit de cada token muestreado contra la etiqueta de fallo de la generacion (media sobre los tokens de la generacion y luego sobre el batch). Se optimiza un maximo de 30 epocas con learning rate 0,0001, 1000 pasos de warm-up, batch de 16 generaciones, early stopping con paciencia 3 y semilla 0. La calibracion usa el cuantil conformal de la maxima probabilidad de fallo por generacion sobre 766 generaciones de validacion exitosas (de 946). El AUC de validacion de la maxima probabilidad de fallo como predictor de fallo es 0,960.

## Capacidades

- Filtrado de decodificacion para fidelidad contextual en tareas de lectura comprensiva con contexto contrafactual, inconsistente o sin respuesta.
- Seleccion de la opcion que el contexto respalda en contextos contrafactuales.
- Senalizacion de conflictos internos del contexto en escenarios inconsistentes.
- Abtencion (no responder) cuando el contexto no permite responder, en escenarios sin respuesta.
- Puntuacion de todos los tokens candidatos en una sola pasada mediante la matriz y la LM head congelada.
- Control calibrado del compromiso entre ganancia de exito y retencion de los exitos del modelo base mediante el nivel alpha (de 0,05 a 0,85).
- Integracion como cabecera Q en la libreria value-steer (`QHead`, `generate`, `make_engine`).
- No aporta por si mismo generacion de texto, codigo, matematicas, vision, tool calling ni agentes: esas capacidades son las del modelo base.

## Casos de uso

- Respuesta sobre documentacion con contexto controlado: en sistemas de preguntas y respuestas sobre manuales o contratos, QFD filtra candidatos que no se apoyan en el pasaje y reduce respuestas inventadas; encaja por su criterio de exito centrado en la fidelidad al contexto.
- Deteccion de preguntas sin respuesta: en asistentes de atencion al cliente sobre bases de conocimiento, el nivel alpha permite forzar la abtencion cuando el contexto no contiene la respuesta, derivando a un humano en lugar de alucinar.
- Auditoria de conflictos documentales: en revision de politicas o normativa con pasajes contradictorios, el modelo puede senalar el conflicto en lugar de elegir una version arbitraria.
- Evaluacion de robustez de LLM en produccion: como capa de decodificacion alternativa en pruebas A/B frente al modelo base, midiendo ganancia de exito y retencion con los niveles alpha de la tabla.
- Investigacion en decodificacion controlada: reproduccion de los experimentos del paper con la configuracion de muestreo fijada (temperatura 1, top-k 64, top-p 0,95) y semillas controladas.
- Sistemas de bajo coste de almacenamiento: al ser una unica matriz de 6,5 M de parametros, se puede versionar y desplegar junto al modelo base sin duplicar pesos.
- Filtrado en pipelines de resumen extractivo: penalizar tokens que desvian la generacion del contenido del contexto fuente en tareas de sintesis documental.

## Benchmarks y rendimiento

Resultados del paper para FaithEval con Gemma 4 E4B (tasa de exito base: 0,818):

| alpha | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia vs base | Retencion de exitos base |
|---|---|---|---|---|---|
| 0,05 | 0,998420 | 0,001580 | 0,828 | +0,009 | 0,972 |
| 0,25 | 0,973460 | 0,026540 | 0,829 | +0,011 | 0,859 |
| 0,45 | 0,894509 | 0,105491 | 0,837 | +0,018 | 0,702 |
| 0,65 | 0,737276 | 0,262724 | 0,839 | +0,021 | 0,535 |
| 0,85 | 0,000006 | 0,999994 | 0,851 | +0,033 | 0,172 |

AUC de validacion de la maxima probabilidad de fallo como predictor de fallo: 0,960 sobre 766 generaciones exitosas de 946.

## Requisitos de hardware

- VRAM: la matriz ocupa unos 26 MB en fp32 (6.553.600 parametros); el grueso de la VRAM lo determina el modelo base google/gemma-4-E4B-it, cuyo requisito no se especifica en la informacion disponible.
- GPU recomendadas: las adecuadas para el modelo base; para la matriz, cualquier GPU con memoria suficiente para el base. No hay datos especificos de A100, H100 o RTX 4090 en la informacion disponible.
- GPU de consumo: depende del modelo base; la matriz no anade practicamente requisitos.
- Despliegue: mediante la libreria value-steer (`QHead.from_pretrained`, `make_engine`, `generate`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; QFD anade una multiplicacion matricial por paso de decodificacion sobre el hidden state.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HenDav/qfd-q-faitheval-gemma-4-e4b | 6,5 M (matriz) | el del base | Filtrado de decodificacion para fidelidad en FaithEval | MIT | Hugging Face |
| google/gemma-4-E4B-it | no disponible | no disponible | LLM generativo general | licencia de Gemma | Hugging Face |
| Alternativas de filtrado en decodificacion | no disponible | no disponible | control de fidelidad | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras cabeceras QFD o metodos de filtrado en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere google/gemma-4-E4B-it (revision ee0ef6023621) y la libreria value-steer para funcionar.
- Los umbrales estan calibrados para una configuracion de muestreo concreta (temperatura 1, top-k 64, top-p 0,95, razonamiento activado); usarla con otra configuracion invalida la calibracion.
- Especifico de la tarea FaithEval: no se ha validado para otras tareas de fidelidad, generacion abierta, codigo o matematicas.
- El compromiso entre ganancia y retencion es explicito: en alpha 0,85 solo se retiene el 17,2 % de los exitos base, con riesgo de degradar generaciones que el modelo base resolvia bien.
- Riesgo de alucinacion residual: la mejora maxima observada es de +0,033 en tasa de exito, no elimina el fallo.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base.
- Idiomas: no especificados; dependen del modelo base.
- Licencia MIT solo para la matriz; el uso comercial exige cumplir la licencia y terminos del modelo base.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/HenDav/qfd-q-faitheval-gemma-4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Libreria value-steer: https://github.com/HenDav/value-steering
- Repositorio de experimentos del paper: https://github.com/HenDav/qfd
- Formato de hub QFD: docs/qfd_hub_format.md en la libreria value-steer
