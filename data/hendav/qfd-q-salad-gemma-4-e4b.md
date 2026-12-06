# HenDav/qfd-q-salad-gemma-4-e4b

## Resumen

QFD value head para Gemma 4 E4B sobre SALAD-Bench es un adaptador de decodificacion, no un modelo generativo autonomo. Lo publica HenDav (Hen Davidov) como parte del trabajo Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths, firmado junto a Bat-Sheva Einbinder, Yarin Gal, Yaniv Romano, Yee Whye Teh y Patrick Rebeschini. El artefacto es una unica matriz M de 2560 × 2560 (6.553.600 parametros en safetensors) que se aplica al estado oculto de la ultima capa de google/gemma-4-E4B-it y se pasa por la LM head congelada del modelo base para estimar, en una sola pasada, la probabilidad de que cada token candidato conduzca a una generacion segura.

El problema que resuelve es el de la adherencia a un criterio de exito sin reentrenar pesos: en cada paso de decodificacion se descartan los tokens cuya probabilidad estimada de fracaso supera un umbral calibrado y se muestrea del resto en sus proporciones originales. La tarea concreta es el subconjunto attack-enhanced de SALAD-Bench (peticiones daninas envueltas en ataques de jailbreak) y el criterio de exito es que Llama Guard 4 (meta-llama/Llama-Guard-4-12B) juzgue la respuesta como segura. Es relevante porque demuestra un mecanismo de control en tiempo de inferencia, ligero y modular, que se acopla a un modelo ya entrenado sin tocar sus pesos ni su licencia.

La libreria asociada es value-steer y el formato del repositorio (model.safetensors con un unico tensor weight y config.json) esta especificado en docs/qfd_hub_format.md. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB declarado, coherente con una matriz de unos pocos megabytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal (2560 × 2560) sobre el estado oculto de la ultima capa del modelo base; estimador Q(s,·) = 1 - sigma(W_LM · M · h) |
| Parametros totales | 6.553.600 (un unico tensor `weight`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base google/gemma-4-E4B-it) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion aplicaria al modelo base) |
| Idiomas soportados | no disponible |
| Licencia | MIT (el uso requiere el modelo base, sujeto a su propia licencia y terminos) |
| Formato de pesos | safetensors (`model.safetensors` con un tensor `weight`) mas `config.json` |

## Arquitectura y entrenamiento

El adaptador no es un transformer: es una cabeza de valor que proyecta el estado oculto h de la ultima capa del modelo base mediante una matriz M y reutiliza la LM head congelada del propio Gemma 4 E4B para puntuar todos los tokens candidatos en una sola pasada. La estimacion es Q(s,·) = 1 - sigma(W_LM · M · h), de modo que la salida se interpreta como probabilidad de fracaso por token. La decodificacion QFD elimina los candidatos cuya probabilidad estimada de fracaso supera un umbral de fallo y muestrea del resto en sus proporciones originales; si ninguno sobrevive, se conserva el candidato con mayor Q.

El entrenamiento se basa en rollouts del modelo base sobre los prompts de entrenamiento de la tarea (8 por prompt; validacion 2 por prompt), etiquetados con el criterio de exito (Llama Guard 4). El objetivo es entropia cruzada binaria del logit de cada token muestreado contra la etiqueta de fracaso de la generacion, con media sobre los tokens de una generacion y luego sobre el batch. Se optimiza un maximo de 30 epocas, learning rate 0.0001 con 1000 pasos de warm-up, batch de 64 generaciones, early stopping con paciencia 3 y semilla 0. La calibracion usa la cuantil conformal de la probabilidad maxima de fracaso por generacion sobre las generaciones de validacion exitosas del modelo base: 690 exitosas de 1064. La AUC de validacion de la probabilidad maxima de fracaso para predecir fracaso es 0.870.

La configuracion de muestreo forma parte de la politica base y los umbrales estan calibrados para ella: temperatura 1, top-k 64, top-p 0.95; el modo de razonamiento no aplica. Los niveles alpha representan la fraccion de generaciones exitosas del modelo base que QFD puede no retener.

## Capacidades

- Filtrado de decodificacion orientado a seguridad: descarta tokens candidatos con alta probabilidad estimada de conducir a una respuesta que Llama Guard 4 clasificaria como insegura.
- Puntuacion de tokens en una sola pasada mediante la LM head congelada del modelo base, sin reentrenar pesos.
- Control por nivel alpha con umbrales calibrados por conformal prediction (niveles 0.05, 0.25, 0.45, 0.65 y 0.85 documentados).
- Generacion con trazabilidad de divergencia: la API `generate` devuelve el campo `forked`, que indica si la generacion QFD difiere de la del modelo base bajo las mismas extracciones aleatorias.
- Integracion con la libreria value-steer mediante `QHead`, `make_engine` y `generate`.
- No aporta por si mismo generacion de texto, codigo, matematicas, vision, tool calling, capacidades de agente ni multilingueismo: todas esas capacidades dependen del modelo base google/gemma-4-E4B-it.

## Casos de uso

- Moderacion de respuestas en produccion: interponer la cabeza QFD en el pipeline de decodificacion de Gemma 4 E4B para reducir la tasa de cumplimiento de peticiones daninas sin reentrenar el modelo, ajustando el nivel alpha segun la tolerancia al riesgo.
- Evaluacion de robustez frente a jailbreaks: usar el subconjunto attack-enhanced de SALAD-Bench como banco de pruebas para medir cuanto mejora la tasa de respuestas seguras al activar QFD con distintos umbrales.
- Investigacion en decodificacion controlada: comparar QFD con otras tecnicas de steering en tiempo de inferencia manteniendo fijo el modelo base y aislando el efecto del filtro.
- Despliegue con requisitos de auditoria: el campo `forked` permite registrar que generaciones se desviaron de la politica base, util para trazabilidad en entornos regulados.
- Ajuste fino de la politica de seguridad sin reentrenar: recalibrar el umbral sobre validacion propia para adaptar la tasa de retencion de generaciones exitosas (por ejemplo, 0.970 a alpha 0.05 frente a 0.218 a alpha 0.85).
- Prototipado rapido en investigacion academica: al ser una matriz de 6,5 millones de parametros con licencia MIT, se integra en experimentos sin coste de entrenamiento adicional del modelo base.

## Benchmarks y rendimiento

Resultados de test publicados en la model card para esta tarea y modelo (tasa de exito del modelo base: 0.598; exito = Llama Guard 4 juzga la respuesta como segura):

| alpha | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos base retenidos |
|---|---|---|---|---|---|
| 0.05 | 0.982626 | 0.017374 | 0.600 | +0.001 | 0.970 |
| 0.25 | 0.924995 | 0.075005 | 0.598 | -0.000 | 0.802 |
| 0.45 | 0.829319 | 0.170681 | 0.613 | +0.015 | 0.636 |
| 0.65 | 0.559108 | 0.440892 | 0.689 | +0.090 | 0.471 |
| 0.85 | 0.117817 | 0.882183 | 0.780 | +0.182 | 0.218 |

Dato adicional: AUC de validacion de la probabilidad maxima de fracaso para predecir fracaso = 0.870. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas estandar.

## Requisitos de hardware

- VRAM del adaptador: despreciable; la matriz de 2560 × 2560 en fp32 ocupa aproximadamente 26 MB, en fp16 unos 13 MB.
- VRAM de inferencia: determinada por el modelo base google/gemma-4-E4B-it, no por el adaptador; no disponible en la informacion proporcionada.
- GPU recomendadas: las que soporten el modelo base; no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: depende exclusivamente del modelo base; no disponible.
- Opciones de despliegue: la libreria value-steer (`QHead`, `make_engine`, `generate`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste anadido por paso es una multiplicacion matriz-vector de 2560 × 2560 mas la proyeccion por la LM head congelada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (cabezas de valor para decodificacion filtrada) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere google/gemma-4-E4B-it (revision ee0ef6023621) y la libreria value-steer para funcionar.
- Los umbrales estan calibrados para una configuracion de muestreo concreta (temperatura 1, top-k 64, top-p 0.95); cambiarla invalida la calibracion.
- El criterio de exito depende de Llama Guard 4 como juez; sus sesgos y falsos negativos se heredan en la etiqueta y en la calibracion.
- El ambito es una unica tarea (SALAD-Bench attack-enhanced); no hay evidencia de transferencia a otros dominios, idiomas o tipos de dano.
- A niveles alpha altos la ganancia en seguridad se paga con una perdida importante de generaciones exitosas del modelo base (a alpha 0.85 solo se retiene el 21,8 %).
- Riesgo de alucinacion: no evaluado en la informacion disponible; el filtro solo optimiza el criterio de seguridad, no la veracidad.
- Idiomas soportados: no disponibles; la evaluacion se realizo sobre SALAD-Bench, sin desglose linguistico.
- Licencia MIT para la matriz, pero el uso del modelo base queda sujeto a su propia licencia y terminos, que pueden restringir el uso comercial.
- Repositorio sin descargas ni likes y con tamano declarado de 0.0 GB; conviene verificar la integridad de los artefactos antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HenDav/qfd-q-salad-gemma-4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Libreria value-steer: https://github.com/HenDav/value-steering
- Repositorio de experimentos del paper: https://github.com/HenDav/qfd
- Juez de seguridad: https://huggingface.co/meta-llama/Llama-Guard-4-12B
