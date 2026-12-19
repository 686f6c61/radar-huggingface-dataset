# BTX24/BTX24-Bilge-Embedding-1B-Decision-MLP-INT4-G32

## Resumen

BTX24-Bilge-Embedding-1B-Decision-MLP-INT4-G32 es un modelo experimental en turco desarrollado por BTX24 (v0.1.0) que resuelve una tarea muy concreta: dada una situacion y una pregunta, puntuar un conjunto de opciones y devolver la mas probable junto con las probabilidades de todas ellas. No genera texto libre ni justificaciones; es un clasificador de opcion multiple.

Tecnicamente es un adaptador sobre el encoder congelado BILGEM-AI/Bilge-embedding-1B (cuantizado a INT4 con grupo de 32) al que se le anade una cabeza MLP entrenable de 1.999.168 parametros almacenada en FP32. El encoder produce vectores de 2.048 dimensiones para la pareja situacion-pregunta y para cada opcion por separado, y el MLP puntua cada opcion con pesos compartidos.

Su relevancia es acotada: se trata de una prueba de concepto de investigacion con 0 descargas, licencia no disponible y resultados que en el benchmark principal apenas superan la regla trivial de elegir siempre la primera opcion (43,31 % frente a 42,08 %). Es util como referencia metodologica de calibracion y evaluacion en turco, no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder congelado (Bilge-embedding-1B) + cabeza MLP (LayerNorm, 192, 64, GELU, dropout, softmax sobre opciones validas) |
| Parametros totales | 1.999.168 parametros entrenables en la cabeza MLP; el encoder base no se especifica en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Encoder en INT4-G32 (cuantizacion de grupo 32); MLP en FP32 |
| Idiomas soportados | Turco (tr) |
| Licencia | No disponible (la model card enlaza a bilge.gov.tr/license) |
| Formato de pesos | No disponible (repo de 0.0 GB; el modelo referencia un repo separado con el encoder INT4-G32) |

## Arquitectura y entrenamiento

El modelo congela el encoder de texto BILGEM-AI/Bilge-embedding-1B en una revision fija (`4d89bc2f7aa7365d8eca444a11158065928c1dfd`) y lo cuantiza a INT4-G32. El encoder transforma conjuntamente la situacion y la pregunta en un vector unitario de 2.048 dimensiones, y cada opcion en otro vector unitario de la misma dimension. La cabeza MLP recibe, por cada opcion, la concatenacion de cinco componentes: el vector situacion-pregunta, el vector de la opcion, su diferencia absoluta, su producto elemento a elemento escalado y la desviacion de la opcion respecto a la media de todas las opciones. Tras LayerNorm pasa por dos capas ocultas de 192 y 64 unidades con GELU y dropout, y aplica softmax unicamente sobre las opciones validas.

El entrenamiento uso 5.969 preguntas (4.769 de Max19K y 1.200 de SNLI-TR), con 862 ejemplos de validacion y 393 de calibracion de temperatura. Optimizador AdamW con learning rate inicial 0,0003, weight decay 0,05, dropout 0,30 y 0,12, recorte de norma de gradiente en 1, batch 64 y semilla 42. La seleccion de checkpoint se hizo por menor NLL de validacion, que recayo en la epoca 2; el entrenamiento registro 9 epocas con paciencia 7 y un limite de 30. A partir de la segunda epoca la perdida de entrenamiento siguio bajando mientras la de validacion aumento, lo que indica sobreajuste temprano.

## Capacidades

- Clasificacion de opcion multiple en turco: puntua cada opcion y devuelve la de mayor probabilidad junto con la distribucion completa.
- Salida calibrada: probabilidades por opcion, con metricas de calibracion publicadas (ECE, Brier, NLL).
- Entrada estructurada de tres campos: situacion, pregunta y lista de opciones (minimo dos, no vacias y distintas).
- No genera texto libre ni justificacion; no es un modelo conversacional.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Monolingue: solo turco.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Enrutamiento de intenciones en turco: clasificar una consulta de usuario entre un conjunto cerrado de intenciones (por ejemplo, las 2.194 preguntas de la tarea Niyet del Turkish Decision Benchmark, donde obtiene 67,05 % de acierto). El modelo devuelve la intencion mas probable y su confianza, lo que permite derivar a un flujo u otro.
- Clasificacion de tickets de soporte por subdominio: usar la situacion y la pregunta del ticket para elegir entre categorias predefinidas (57,38 % en la tarea Alt alan del mismo benchmark), con umbral de confianza para escalar a revision humana.
- Filtrado de spam y contenido no deseado en turco: puntuar opciones binarias o de pocas clases sobre mensajes entrantes; el resultado en la tarea Spam de HakemBench es 30,29 %, por lo que solo es viable como senal auxiliar combinada con otras reglas.
- Evaluacion de modelos de embeddings en turco: servir como referencia metodologica para comparar encoders congelados sobre tareas de decision, dado que el repo incluye codigo de carga, verificacion SHA-256 de pesos y metricas reproducibles.
- Investigacion sobre calibracion: el modelo publica ECE, Brier y NLL por conjunto, lo que permite estudiar el efecto de la temperatura y del desbalance de etiquetas en clasificadores de opcion multiple.
- Prototipado de encuestas y formularios: puntuar respuestas candidatas a preguntas cerradas generadas automaticamente, siempre que el numero de opciones sea pequeno y el dominio este bien representado en los datos de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (solo subconjuntos Choice; no comparables directamente con benchmarks oficiales combinados):

| Conjunto | Aciertos / total | Precision | Azar | Siempre primera opcion | NLL | Brier | ECE |
|---|---:|---:|---:|---:|---:|---:|---:|
| Validacion | 432 / 862 | 50,12 % | 21,47 % | — | 1,3848 | 0,4638 | 0,0534 |
| HakemBench | 884 / 1.605 | 55,08 % | 20,50 % | 21,68 % | 1,3262 | 0,6625 | 0,1448 |
| Turkish Decision Benchmark | 4.801 / 11.085 | 43,31 % | 17,67 % | 42,08 % | 1,4903 | 0,6849 | 0,0345 |

Desglose por tarea:

| Tarea | Aciertos / total | Modelo | Siempre primera opcion |
|---|---:|---:|---:|
| HakemBench · Egitim | 270 / 320 | 84,38 % | 12,50 % |
| HakemBench · Hukuk | 193 / 308 | 62,66 % | 25,00 % |
| HakemBench · Preguntas frecuentes | 328 / 670 | 48,96 % | 24,63 % |
| HakemBench · Spam | 93 / 307 | 30,29 % | 21,50 % |
| Turkish Decision · Intencion | 1.471 / 2.194 | 67,05 % | 28,94 % |
| Turkish Decision · Subdominio | 1.259 / 2.194 | 57,38 % | 24,75 % |
| Turkish Decision · Pregunta especial | 63 / 115 | 54,78 % | 73,91 % |
| Turkish Decision · Seguridad | 1.112 / 2.194 | 50,68 % | 93,62 % |
| Turkish Decision · Emocion | 505 / 2.194 | 23,02 % | 52,37 % |
| Turkish Decision · Dominio | 391 / 2.194 | 17,82 % | 9,07 % |

En el Turkish Decision Benchmark el modelo supera la regla de elegir siempre la primera opcion en solo 136 preguntas (1,23 puntos porcentuales). En la tarea de seguridad, 2.054 de las preguntas tienen la respuesta correcta en la primera opcion, lo que distorsiona la precision agregada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El encoder base tiene 1.000 millones de parametros y se distribuye en INT4-G32, lo que en la practica reduce la huella frente a FP16; la cabeza MLP (1,99 M de parametros en FP32) es despreciable. No se publican cifras de memoria medidas.
- GPU recomendadas: no disponible. No se especifica hardware de entrenamiento ni de inferencia.
- GPU de consumo: no confirmado; el encoder INT4 podria caber en GPUs de consumo con 8-16 GB de VRAM, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: el repo proporciona un modulo Python local (`predict_mlp.load_mlp`), con verificacion SHA-256 de los ficheros del encoder contra `mlp.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos comparativos directos en la informacion disponible. El modelo se evalua sobre subconjuntos Choice propios y la model card advierte explicitamente de que no debe compararse con puntuaciones oficiales de benchmarks combinados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-Decision-MLP-INT4-G32 | 1,99 M entrenables + encoder 1B congelado | No disponible | No disponible | Hugging Face, 0 descargas |
| BILGEM-AI/Bilge-embedding-1B (base) | 1B | No disponible | No disponible (bilge.gov.tr/license) | Hugging Face |
| BTX24/BTX24-Bilge-Embedding-1B-INT4-G32 (encoder) | 1B | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Version experimental (v0.1.0) con 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- Licencia no disponible en la ficha; la model card remite a bilge.gov.tr/license, que debe revisarse antes de cualquier uso comercial.
- En el Turkish Decision Benchmark el modelo apenas supera la regla trivial de elegir siempre la primera opcion (43,31 % frente a 42,08 %), por lo que el rendimiento agregado no es fiable.
- Fuerte desbalance de etiquetas: 2.054 preguntas de seguridad tienen la respuesta correcta en la primera opcion, lo que infla la precision agregada y hace que la tarea de seguridad no sea interpretable de forma aislada.
- En tareas de emocion (23,02 %) y dominio (17,82 %) el modelo queda por debajo de la regla de "siempre primera opcion" (52,37 % y 9,07 % respectivamente en dominio, donde si mejora).
- Solo turco; no hay soporte multilingue.
- No genera texto ni justificaciones; no sirve para tareas generativas ni conversacionales.
- El numero y el orden de las opciones alteran las probabilidades; anadir o quitar opciones cambia la distribucion.
- Sobreajuste temprano: la perdida de validacion aumento desde la epoca 2.
- La model card advierte de que no debe usarse de forma autonoma en decisiones que afecten a personas, bloqueo por seguridad, evaluacion juridica ni sanciones automaticas.
- La carga del encoder puede ejecutar codigo Python personalizado de un repo fijado a una revision; conviene auditar el codigo y revisar las condiciones de acceso del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-Decision-MLP-INT4-G32
- Encoder congelado INT4-G32: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G32
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia referenciada por el autor: https://bilge.gov.tr/license
- Dataset de entrenamiento 1: https://huggingface.co/datasets/cisimcik/turkish-decisions-max-19k
- Dataset de entrenamiento 2: https://huggingface.co/datasets/yilmazzey/sdp2-nli
