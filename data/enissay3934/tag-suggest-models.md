# ENISSAY3934/tag-suggest-models

## Resumen

`ENISSAY3934/tag-suggest-models` es un repositorio de Hugging Face que agrupa dos clasificadores multi-etiqueta destinados a sugerir los tres tags de Stack Overflow mas probables a partir del titulo de una pregunta. El autor, ENISSAY3934, publica en el mismo espacio dos variantes: un modelo clasico basado en TF-IDF y regresion logistica (carpeta `classic/`, serializado con joblib) y un DistilBERT fine-tuneado a partir de `distilbert-base-uncased` y exportado a ONNX en int8 (carpeta `bert/`).

El problema que resuelve es acotado pero operativo: dada una frase corta en ingles tecnico, predecir hasta tres etiquetas de un vocabulario cerrado de 1795 tags. No es un modelo generativo ni un LLM: es un pipeline de clasificacion de texto supervisado, reeentrenado periodicamente con datos recientes de Stack Overflow (ultimo corte: 22 de diciembre de 2026).

Su relevancia actual es metodologica: el repositorio documenta de forma exhaustiva el proceso de reentrenamiento, las revisiones de datos (hashes sha256), las metricas frente al modelo sustituido y el historial de decisiones de aceptacion o rechazo, lo que lo convierte en un ejemplo trazable de MLOps aplicado a clasificacion multietiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos variantes: TF-IDF + regresion logistica (clasico) y DistilBERT fine-tuneado (transformer encoder) exportado a ONNX |
| Parametros totales | No disponible (DistilBERT base tiene del orden de 66 M de parametros, dato no explicitado en la ficha del autor) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX int8 para la variante DistilBERT; el modelo clasico no se cuantiza |
| Idiomas soportados | No disponibles de forma explicita; los datos de entrenamiento son titulos de preguntas de Stack Overflow, mayoritariamente en ingles |
| Licencia | No disponible |
| Formato de pesos | joblib (variante clasica) y ONNX (variante DistilBERT) |

Otros datos tecnicos relevantes: tamano del repositorio 0.7 GB; pipeline declarado `text-classification`; vocabulario de salida de 1795 tags (aquellos con al menos 10 posts de entrenamiento); pico de memoria durante el entrenamiento de 276 MiB para el modelo clasico y 162 MiB para DistilBERT.

## Arquitectura y entrenamiento

La variante clasica combina vectorizacion TF-IDF con una regresion logistica multietiqueta, serializada con joblib. La variante neuronal parte de `distilbert-base-uncased`, se ajusta con la misma tarea (clasificacion multietiqueta sobre 1795 tags) y se exporta a ONNX en precision int8 para reducir huella de memoria e inferencia en CPU. Ambas se entrenan con la misma revision de datos (`sha256:3dbd982986e7c739133e589300d37b4520d9a4fe4f12653da0dd853443896432`), con posts hasta el 22 de diciembre de 2026, y se comparan contra una linea base con revision de pesos `fe04c1bab5bd0eaffe907c10500f036fc3d4f1cd`.

El proceso de entrenamiento esta automatizado (`tag-suggest-retrain`) y escribe sus resultados en `metrics-history.jsonl`; la model card se regenera en cada publicacion. Se evalua sobre dos conjuntos: un test historico congelado de 386 posts y un test reciente congelado de 1907 posts de los ultimos doce meses. El F1 macro se calcula sobre todo el vocabulario de 1795 tags, contando cero para los tags ausentes en el test, lo que explica sus valores bajos. No se documentan detalles del optimizador, hiperparametros, numero de epocas ni calculo de perdida.

## Capacidades

- Clasificacion multietiqueta de texto corto: sugiere los tres tags mas probables a partir del titulo de una pregunta.
- Vocabulario cerrado de 1795 etiquetas de Stack Overflow, ampliado en cinco respecto al modelo sustituido.
- Inferencia ligera en CPU gracias a la exportacion ONNX int8 y a la variante TF-IDF + regresion logistica.
- Dos niveles de compromiso entre rendimiento y coste: la variante clasica obtiene mejor precision@3 en el test historico, mientras que DistilBERT mejora en el test reciente.
- No soporta tool calling, razonamiento multi-paso ni generacion de texto libre: es un clasificador supervisado, no un modelo generativo.
- No se documenta soporte multilingue ni de capacidades especiales (vision, audio, modo pensamiento).

## Casos de uso

- Etiquetado asistido en un clon o espejo de Stack Overflow: el clasificador propondria tres tags candidatos al publicar una pregunta, reduciendo el tiempo de moderacion y los reciclajes; la variante ONNX se ejecutaria en CPU sin GPU.
- Sugerencia de etiquetas en foros tecnicos internos o bases de conocimiento (Jira, Confluence, repositorios): reutilizando el vocabulario de 1795 tags o reentrenando sobre un corpus propio.
- Enrutado de tickets de soporte tecnico: las tres etiquetas predichas pueden mapearse a colas o equipos (por ejemplo, `python`, `pandas`, `docker`), clasificando el ticket en segundos.
- Clasificacion previa en pipelines de busqueda o deduplicacion: asignar tags a preguntas historicas sin etiquetar para mejorar la recuperacion sobre el archivo.
- Experimentacion docente en clasificacion multietiqueta: el repositorio incluye datos, hashes, metricas e historial de reentrenamiento, por lo que sirve de ejemplo reproducible de evaluacion con test historico y reciente.
- Monitorizacion de deriva de vocabulario: el proceso de reentrenamiento compara sistematicamente el modelo nuevo con el sustituido sobre el mismo test, lo que encaja en pipelines de validacion continua en produccion.
- Sistema de recomendaciones de preguntas relacionadas: al conocer los tags predichos de una pregunta nueva se puede recuperar el top-k de preguntas con etiquetas solapadas.

## Benchmarks y rendimiento

El autor publica metricas sobre dos test sets, precision@3, recall@3, F1 micro y F1 macro. Resultados del modelo publicado (entrenado el 29 de diciembre de 2026) y del modelo sustituido.

Variante clasica (TF-IDF + regresion logistica):

| Test | Posts | precision@3 (nuevo / sustituido) | recall@3 (nuevo / sustituido) | F1 micro (nuevo / sustituido) | F1 macro (nuevo / sustituido) |
|---|---|---|---|---|---|
| Historico | 386 | 0.4344 / 0.4344 | 0.6028 / 0.6084 | 0.4917 / 0.4917 | 0.0624 / 0.0623 |
| Reciente | 1907 | 0.3585 / 0.3583 | 0.5003 / 0.4986 | 0.4093 / 0.4091 | 0.1462 / 0.1441 |

Variante DistilBERT (ONNX int8):

| Test | Posts | precision@3 (nuevo / sustituido) | recall@3 (nuevo / sustituido) | F1 micro (nuevo / sustituido) | F1 macro (nuevo / sustituido) |
|---|---|---|---|---|---|
| Historico | 386 | 0.4318 / 0.4283 | 0.6119 / 0.6025 | 0.4888 / 0.4848 | 0.0516 / 0.0557 |
| Reciente | 1907 | 0.3707 / 0.3674 | 0.5203 / 0.5141 | 0.4232 / 0.4194 | 0.1560 / 0.1519 |

Ademas, sobre los 1713 tags presentes en el modelo sustituido (restriccion informativa), DistilBERT obtiene F1 micro 0.4238 en el test reciente frente a 0.4211 del sustituido, y F1 macro 0.1596 frente a 0.1594. El clasico mantiene F1 micro 0.4105 frente a 0.4113 y F1 macro 0.1515 frente a 0.1511. No hay datos comparativos con modelos externos como BERT-base o setfit en la ficha proporcionada.

## Requisitos de hardware

- Variante clasica (TF-IDF + regresion logistica en joblib): inferencia en CPU, pico de memoria de entrenamiento de 276 MiB y, en inferencia, muy por debajo de 1 GB de RAM.
- Variante DistilBERT ONNX int8: pico de memoria de entrenamiento de 162 MiB; en inferencia, del orden de unos cientos de MiB de RAM con CPU convencional.
- GPU: ninguna necesaria en produccion. Cualquier GPU consumer (RTX 3060, RTX 4090) ejecutaria la variante ONNX con latencias sub-10 ms por peticion, aunque no se ha publicado benchmark.
- Opciones de despliegue: `onnxruntime` para la variante neuronal, `joblib`/`scikit-learn` para la clasica, y exponer como servicio via FastAPI, TorchServe o un microservicio propio. Tambien es embebible en PowerShell/Python sin infraestructura.
- vLLM, llama.cpp, Ollama y TGI no aplican: no son modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario de salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ENISSAY3934/tag-suggest-models` (classic) | TF-IDF + regresion logistica | 1795 tags | No disponible | No disponible | Hugging Face, 0 descargas |
| `ENISSAY3934/tag-suggest-models` (bert) | DistilBERT ONNX int8 | 1795 tags | No disponible | No disponible | Hugging Face, 0 descargas |
| DistilBERT base sin ajustar (Hugging Face) | Transformer encoder | No aplica (features) | 512 tokens (arquitectura base) | Apache 2.0 (licencia del original) | Hugging Face |
| Alternativas de clasificacion de texto multi-etiqueta como SetFit | Sentence-transformer + cabeza clasificadora | Depende del dataset | 512 tokens | Apache 2.0 | Hugging Face |

No hay benchmarks publicados en la ficha del autor frente a modelos alternativos; los datos del repositorio se limitan a la comparacion interna entre el modelo nuevo y el sustituido. Cualquier comparativa externa seria orientativa y sin evidencia en el repositorio.

## Limitaciones y advertencias

- Sesgos: los datos provienen de titulos de preguntas de Stack Overflow, un foro con sesgos conocidos hacia la comunidad angloparlante y ciertos ecosistemas tecnicos (Python, JavaScript, Java). El modelo heredara esa distribucion.
- Idiomas: no se declaran idiomas soportados. Stack Overflow admite preguntas en ingles, por lo que la cobertura fuera de ese idioma es incierta.
- Dominio: la entrada esperada es un titulo corto; el comportamiento con parrafos largos, codigo pegado o JSON no esta documentado.
- Alucinacion: en clasificacion, el riesgo se traslada a falsos positivos que etiquetan una pregunta con tags alejados del tema; el F1 macro bajo (0.05-0.16) indica que los tags poco frecuentes apenas se recuperan.
- Licencia: no disponible, lo que impide afirmar que su uso comercial sea seguro sin consultar al autor.
- Procedencia y trazabilidad: la revision de datos y los hashes se publican, pero no hay informacion del pipeline de extraccion de datos ni de como se obtuvieron los posts de entrenamiento; los datos pueden cambiar con el tiempo.
- Tasa de descargas y likes nula en el momento de la consulta: es un repositorio nuevo, sin validacion externa publica.
- Advertencia de uso: no es un LLM; no genera texto, no admite prompts conversacionales y no tiene tool calling. Integrarlo como si fuera un asistente daria lugar a errores de expectativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ENISSAY3934/tag-suggest-models
- No se han encontrado otros enlaces relevantes (paper, blog, repositorio de codigo o demo) en la informacion proporcionada. La model card menciona un repositorio de codigo que fija la revision desplegada en `models.lock.json`, pero no se incluye URL en los datos disponibles.
