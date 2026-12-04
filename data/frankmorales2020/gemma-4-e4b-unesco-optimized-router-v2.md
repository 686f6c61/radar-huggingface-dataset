# frankmorales2020/gemma-4-e4b-unesco-optimized-router-v2

## Resumen

Router v2 es un clasificador de nivel de clase construido sobre las representaciones internas de un modelo Gemma-4-E4B congelado, cuantizado en formato GGUF Q4_K_M. Lo publica el usuario frankmorales2020 como complemento del checkpoint `gemma-4-e4b-unesco-optimized-GGUF` y no constituye un modelo de lenguaje nuevo: es una cabeza de enrutamiento que decide a que clase pertenece un texto de entrada sin recibir identificador de tarea. El problema que aborda es el aprendizaje continuo sin identificador de tarea (task-free continual learning), es decir, mantener el rendimiento en tareas anteriores mientras se acumulan clases nuevas.

El router calcula la distancia de Mahalanobis agrupada por etapas (`pool_maha`) entre el estado del texto y las medias de clase, usando una precision de Ledoit-Wolf estimada por etapas. Emplea como caracteristicas la media y el ultimo token de la ultima capa del transformer (5120 dimensiones). Se evalua sobre un flujo de 13 tareas de texto y 126 clases, alcanzando un ACC del 78,55 % y un FGT (olvido) del 5,33 % sin identificador de tarea.

La relevancia actual reside en que certifica el criterio TOPO-2026 (ultima tarea >= 85 y FGT <= 10) sobre un modelo de lenguaje congelado de 4 bits, sin entrenamiento adicional del modelo base y sin cabezas por tarea. El repositorio ocupa 0,2 GB y solo contiene los artefactos del router, no los pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Router de clase sobre embeddings de un transformer Gemma-4-E4B congelado (distancia de Mahalanobis agrupada, `pool_maha`) |
| Parametros totales | No disponible (el modelo base es Gemma-4-E4B; el router no declara recuento) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M en el modelo base (GGUF); el router se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (`router_v2_gguf.safetensors`) y GGUF en el modelo base |

## Arquitectura y entrenamiento

El router no entrena el modelo de lenguaje: opera sobre un Gemma-4-E4B congelado en cuantizacion Q4_K_M y extrae de la ultima capa dos vectores de 5120 dimensiones por texto (media de tokens y estado del ultimo token). Sobre esas caracteristicas calcula la distancia de Mahalanobis a las medias de clase, con una matriz de precision de Ledoit-Wolf estimada por etapas y agrupada por clase. No hay cabezas por tarea ni ajuste fino del modelo base; el autor indica explicitamente que no es un modelo `gov_mask` y que el FGT proviene unicamente de las estadisticas de clase congeladas del router.

El flujo de evaluacion comprende 13 tareas de texto (AG News, SST-2, DBpedia-14, Emotion, Enron spam, IMDB, TREC, BBC, Subjectivity, Yelp, Banking77, Rotten Tomatoes y Amazon) con 126 clases en total, presentadas como un flujo sin identificador de tarea. El router se selecciono en validacion con el criterio FGT <= 7 y ultima tarea >= 85. Los resultados corresponden a un unico modelo fijo, sin semillas multiples, y los intervalos bootstrap cubren solo el ruido de muestreo de los textos de test. El checkpoint se valido de extremo a extremo desde texto crudo a traves del GGUF, y la precision en vivo coincide con la guardada en las 13 tareas.

## Capacidades

- Clasificacion de texto en 126 clases pertenecientes a 13 tareas, sin recibir identificador de tarea en la entrada.
- Inferencia sobre un modelo de lenguaje congelado en 4 bits (Q4_K_M), sin reentrenamiento del modelo base.
- Extraccion de caracteristicas de la ultima capa (media y ultimo token, 5120 dimensiones) para alimentar el router.
- Evaluacion de olvido catastrofico (FGT) en flujos de aprendizaje continuo sin identificador de tarea.
- Carga desde Hugging Face mediante `RouterV2Gemma.from_hub()` y prediccion por lotes con `predict([...])`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking: es un clasificador, no un modelo generativo.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar un mensaje entrante en una de las 126 clases (por ejemplo, Banking77 o Enron spam) para dirigirlo al equipo adecuado, sin necesidad de indicar la tarea de origen.
- Moderacion y filtrado de correo: usar las clases de Enron spam para separar correo no deseado del legitimo en un pipeline de preprocesado.
- Analisis de sentimiento en resenas: aplicar las clases de SST-2, IMDB, Yelp y Rotten Tomatoes para etiquetar polaridad en grandes volumenes de texto.
- Categorizacion de noticias: emplear AG News, BBC y DBpedia-14 para asignar tematica a articulos en un agregador o sistema de recomendacion.
- Deteccion de emociones en texto: utilizar las clases de Emotion para etiquetar estados afectivos en encuestas o redes sociales.
- Clasificacion de intenciones en asistentes conversacionales: usar TREC y Banking77 para identificar la intencion del usuario antes de derivar a un modulo de dialogo.
- Investigacion en aprendizaje continuo: reproducir el flujo de 13 tareas y 126 clases para comparar estrategias de enrutamiento task-free con la metrica TOPO-2026.
- Clasificacion de subjetividad: emplear las clases de Subjectivity para separar opinion de hecho en corpus periodisticos.

## Benchmarks y rendimiento

| Metrica (test, sin task ID) | Valor |
|---|---|
| ACC | 78,55 % (IC 95 % bootstrap: 77,9 – 79,2) |
| FGT | 5,33 % (IC 95 % bootstrap: 5,1 – 5,9) |
| Ultima tarea (M) | 86,40 % (IC 95 % bootstrap: 84,2 – 88,5) |
| TOPO-2026 (ultima tarea >= 85 y FGT <= 10) | certificado |
| P(ultima tarea >= 85), bootstrap | 0,901 |

Precision final por tarea (%): A 90 | B 44 | C 97 | D 63 | E 97 | F 82 | G 92 | H 94 | I 58 | J 90 | K 79 | L 49 | M 86.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es un GGUF Q4_K_M y el router ocupa 0,2 GB en disco.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base en Q4_K_M es un GGUF y, por tamano de archivo, es plausible en GPU de consumo, pero el autor no lo especifica.
- Opciones de despliegue: llama.cpp (libreria declarada) y carga del router mediante `huggingface_hub` y el script `router_v2_gemma.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de enrutamiento task-free ni resultados de alternativas sobre el mismo flujo de 13 tareas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo clasifica.
- El FGT proviene unicamente de las estadisticas de clase congeladas del router; no hay entrenamiento del modelo base ni cabezas por tarea.
- Los resultados corresponden a un unico modelo fijo, sin semillas multiples; los intervalos bootstrap cubren solo el ruido de muestreo de los textos de test.
- Precision desigual entre tareas: B (44 %), L (49 %) e I (58 %) quedan muy por debajo de la media, lo que limita su uso en esos dominios.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles; el flujo evaluado es en ingles.
- El repositorio no incluye los pesos del modelo base, solo los artefactos del router; es necesario descargar el GGUF por separado.
- Riesgo de alucinacion no aplicable al ser un clasificador, pero si de calibracion en clases poco representadas.
- Sin garantias de contexto largo: la longitud de contexto del modelo base no esta declarada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/frankmorales2020/gemma-4-e4b-unesco-optimized-router-v2
- Modelo base: https://huggingface.co/frankmorales2020/gemma-4-e4b-unesco-optimized-GGUF
