# eyupcanakman/char-ladder-tinystories

## Resumen

`char-ladder-tinystories` es un repositorio de 13 modelos de lenguaje a nivel de caracter entrenados sobre el conjunto de datos TinyStories (Ronen Eldan y Yuanzhi Li) por el autor eyupcanakman. No es un modelo generativo de gran escala: son tablas de conteo y modelos muy pequenos (de 4.624 a 21.381.376 parametros) disenados como escalones ("rungs") de una serie experimental para medir como cada incremento de contexto o de arquitectura mejora la puntuacion en nats por caracter.

El interes es metodologico y educativo: la serie va desde una tabla de conteo de contexto 1 (19 KB, 2,2904 nats/caracter) hasta un modelo de caracteristicas compartidas con contexto 8 y posicion (306 KB, 1,0266 nats/caracter), pasando por tablas de conteo de contexto 3 (86 MB). El autor advierte explicitamente de que estos modelos no escriben buenas historias y de que su proposito es estudiar la progresion de la puntuacion.

Todos los pesos estan en formato safetensors y el codigo de referencia usa unicamente `numpy` y `safetensors`, lo que permite inspeccionar y ejecutar cada variante sin frameworks de deep learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta: tablas de conteo, tablas aprendidas, modelos de filas sumadas, una capa oculta y caracteristicas compartidas (no transformer) |
| Parametros totales | Entre 4.624 y 21.381.376 segun la variante (ver tabla de variantes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | De 1 a 8 caracteres previos segun la variante; el modelo mas grande usa 8 caracteres mas posicion |
| Tipos de cuantizacion | No disponible (los pesos se almacenan directamente en safetensors, sin cuantizacion documentada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (pesos); datos de entrenamiento bajo CDLA-Sharing-1.0 |
| Formato de pesos | Safetensors (con `numpy`) |

Tabla de variantes incluida en la model card:

| Archivo (sin `.safetensors`) | Contexto | Parametros | Pasos | Nats por caracter | Tamano |
|---|---|---|---|---|---|
| `count_table_context1` | 1 caracter, contado | 4.624 | contado | 2,2904 | 19 KB |
| `learned_table_context1` | 1 caracter, aprendido | 4.624 | 8.000 | 2,2908 | 37 KB |
| `added_rows_last1_position` | ultimo caracter y posicion | 9.248 | 8.000 | 2,2646 | 74 KB |
| `added_rows_last2_position` | ultimos 2 caracteres y posicion | 13.872 | 8.000 | 1,9652 | 111 KB |
| `added_rows_last3_position` | ultimos 3 caracteres y posicion | 18.496 | 8.000 | 1,8658 | 148 KB |
| `added_rows_last4_position` | ultimos 4 caracteres y posicion | 23.120 | 8.000 | 1,8276 | 185 KB |
| `count_table_context2` | 2 caracteres, contado | 314.432 | contado | 1,6938 | 1,3 MB |
| `hidden_layer_context2` | 2 caracteres, una capa oculta | 52.548 | 8.000 | 1,6945 | 421 KB |
| `count_table_context3` | 3 caracteres, contado | 21.381.376 | contado | 1,3025 | 86 MB |
| `learned_table_context3` | 3 caracteres, aprendido | 21.381.376 | 8.000 | 1,3047 | 86 MB |
| `hidden_layer_context4_position` | 4 caracteres y posicion, una capa oculta | 104.772 | 8.000 | 1,1342 | 838 KB |
| `shared_features_context4_position` | 4 caracteres y posicion, caracteristicas compartidas | 51.716 | 8.000 | 1,1513 | 207 KB |
| `shared_features_context8_position` | 8 caracteres y posicion, caracteristicas compartidas | 76.292 | 30.000 | 1,0266 | 306 KB |

## Arquitectura y entrenamiento

No hay transformer ni atencion. Cada variante implementa un predictor de caracter siguiente distinto: tablas de conteo de n-gramas (con suavizado aditivo de 0,01 sobre cada conteo), tablas aprendidas indexadas por contexto, modelos que suman representaciones de filas para cada caracter del contexto y, opcionalmente, para la posicion, y dos variantes con capas ocultas: una con una capa densa simple (`fc1`, `fc2`, activacion ReLU) sobre la concatenacion de embeddings de caracter y posicion, y otra con caracteristicas compartidas donde cada caracter dispone de una lista corta de numeros aprendidos reutilizada en cualquier posicion.

La posicion se define como el numero de caracteres transcurridos en la historia y se trunca a partir de 67 (es decir, las posiciones 67 y superiores se tratan igual). El vocabulario tiene 68 simbolos (listados en `chars.json`), con el indice 0 reservado para el fin de historia. Los modelos aprendidos se entrenaron durante 8.000 pasos, salvo `shared_features_context8_position`, que requirio 30.000 pasos.

Los datos de entrenamiento son exclusivamente los primeros 90% de las historias del archivo oficial `TinyStories-valid.txt`, un total de 17.048.662 caracteres, con el 10% restante reservado para evaluacion. No se documenta RLHF, DPO ni ajuste por instrucciones; el objetivo es unicamente la probabilidad del caracter siguiente. La metrica es la entropia cruzada media en nats por caracter, medida sobre los primeros 500.000 caracteres reservados, y de menor valor es mejor.

## Capacidades

- Prediccion de la probabilidad de cada uno de los 68 simbolos del vocabulario de caracteres para el siguiente caracter.
- Generacion de texto caracter a caracter mediante muestreo de esas probabilidades (muestras del autor con `count_table_context3` y `hidden_layer_context4_position` son fragmentos incoherentes, como se documenta en la model card).
- Modelado de dependencias de hasta 1, 2, 3, 4 u 8 caracteres de contexto, mas informacion de posicion en algunas variantes.
- Ejecucion con `numpy` puro y carga de pesos con `safetensors`; no requiere GPU ni frameworks de aprendizaje profundo.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: solo ingles, y limitada al vocabulario de TinyStories.

## Casos de uso

- Docencia de modelado de lenguaje: usar la serie completa para mostrar, con numeros, la reduccion de entropia cruzada al pasar de contexto 1 a contexto 8 y de tablas de conteo a capas ocultas.
- Estudio de n-gramas y suavizado: `count_table_context1` y `count_table_context2` permiten calcular frecuencias de bigramas y trigramas de caracteres sobre TinyStories con una tabla de 19 KB o 1,3 MB y comparar con variantes aprendidas equivalentes.
- Investigacion de tokenizacion: el vocabulario de 68 caracteres de `chars.json` sirve como linea base para comparar un modelo a nivel de caracter frente a tokenizadores BPE en corpus infantiles.
- Validacion de implementaciones propias: el fragmento de inferencia de la model card (concatenacion, ReLU, proyecciones `fc1`/`fc2`, indexacion de tablas) es una referencia minima para comprobar que una implementacion matricial reproduce los logits esperados.
- Experimentos de representaciones posicionales: comparar `added_rows_last4_position` con `count_table_context3` aislar el efecto de sumar embeddings de posicion frente a ampliar la ventana de contexto.
- Analisis de eficiencia memoria/calidad: `count_table_context3` ocupa 86 MB y obtiene 1,3025 nats/caracter, mientras que `shared_features_context4_position` ocupa 207 KB y obtiene 1,1513; la comparativa es util para discutir compromisos entre parametrizacion y rendimiento.
- Prototipado de demos ligeras: los modelos de menos de 1 MB se pueden cargar en entornos sin GPU y sin dependencias de PyTorch para ilustrar probabilidades condicionales de caracteres.

## Benchmarks y rendimiento

Si hay datos de benchmarks en la informacion proporcionada, presenta una tabla con los resultados. Los datos disponibles son la puntuacion en nats por caracter sobre los primeros 500.000 caracteres reservados, junto con parametros y pasos, y se presentan en la tabla de variantes de la seccion de especificaciones tecnicas. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar, por lo que esos datos no estan disponibles.

Nota: `models.json` incluye ademas la puntuacion de cada modelo sobre el conjunto reservado completo, pero dichos valores no se reproducen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos de la mayoria de variantes; unos 37 MB en el peor caso de los modelos de mas de un MB (`learned_table_context3` y `count_table_context3` con 86 MB cada uno) si se cargan en memoria.
- GPU: no necesaria; todo el codigo de la model card se ejecuta con `numpy` en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; con 1 GB de RAM es suficiente para cualquier variante individual.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI. La unica via documentada es cargar el safetensors con `safetensors.numpy` y ejecutar el codigo Python de la model card.
- Latencia y throughput: no disponibles. Dado el tamano, la carga y la inferencia son immediatas en CPU, pero no se proporcionan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `char-ladder-tinystories` (serie) | 4.624 - 21.381.376 | 1 a 8 caracteres | Ingles | MIT | Hugging Face (0 descargas) |
| `TinyStories` (Ronen Eldan y Yuanzhi Li) | No disponible | No disponible | Ingles | CDLA-Sharing-1.0 (dataset) | Hugging Face (dataset) |
| Modelos neuronales sobre TinyStories de gran escala | No disponible | No disponible | Ingles | No disponible | No disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria y tamano. La alternativa mas cercana en objetivos es el conjunto de datos TinyStories, pero no es un modelo. La model card menciona variantes posteriores de la serie (modelos de promediado y atencion entrenados con otros textos) cuyos pesos no estan publicados en este repositorio, y no se dispone de sus cifras.

## Limitaciones y advertencias

- No generan historias coherentes; el propio autor afirma que "no escriben buenas historias". Las muestras documentadas son fragmentos sin sentido, como "Once upon a time, it always, ever find the rubble the whis in the time".
- Contexto maximo de 8 caracteres en la mejor variante (`shared_features_context8_position`); la modelizacion de la estructura de una frase queda fuera de alcance.
- La posicion se trunca a partir de 67, por lo que la informacion posicional deja de discriminar en textos largos.
- Vocabulario limitado a 68 simbolos de TinyStories; cualquier entrada con caracteres fuera de ese conjunto no esta representada.
- Solo ingles.
- Las tablas de conteo requieren suavizado aditivo de 0,01 para evitar probabilidades nulas; usarlas sin suavizado puede producir logaritmos de cero.
- El estudio se limita a los primeros 90% de `TinyStories-valid.txt` (17.048.662 caracteres), no al conjunto completo; las conclusiones no extrapolan necesariamente a otros corpus.
- El fragmento publicado de inferencia esta incompleto (el codigo de la model card se corta en `log_probs`), por lo que el muestreo debe completarse por cuenta propia.
- Licencia de los pesos MIT, pero el conjunto de datos fuente se distribuye bajo CDLA-Sharing-1.0; conviene revisar los terminos de uso derivado de los datos.
- Sin descargas ni likes, sin pipeline declarado y con fecha de creacion reciente: no hay validacion externa de la comunidad.
- No advertidos sesgos especificos; el corpus de cuentos infantiles puede contener sesgos propios de ese tipo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/eyupcanakman/char-ladder-tinystories
- Web de la serie: https://lab.eyupcanakman.com/char-ladder/
- Codigo fuente: https://github.com/eyupcanakman/ai-ml-lab/tree/main/char-ladder
- Licencia MIT del repositorio: https://github.com/eyupcanakman/ai-ml-lab/blob/main/LICENSE
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Licencia del dataset (CDLA-Sharing-1.0): https://cdla.dev/sharing-1-0/
