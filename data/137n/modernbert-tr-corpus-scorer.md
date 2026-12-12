# 137N/modernbert-tr-corpus-scorer

## Resumen

137N/modernbert-tr-corpus-scorer es un clasificador multietiqueta en turco desarrollado por el usuario 137N, afinado a partir del backbone ModernBERT turco `ytu-ce-cosmos/modernbert-tr-base`. Su proposito no es la generacion de texto, sino la curacion de corpus de preentrenamiento: evalua cada documento con cuatro cabezas calibradas que predicen calidad (escala 0-5), probabilidad de contenido NSFW, genero textual (10 clases) y tematica (15 clases). Esta pensado para filtrar y ordenar los 110,3 millones de documentos del corpus turco `137N/zlm-turkish-pretrain` antes de usarlos en el entrenamiento de modelos de lenguaje.

El modelo resuelve un problema concreto de los pipelines de datos: la necesidad de puntuar masivamente documentos en turco con un coste computacional bajo. Con 150,3 millones de parametros (aproximadamente 150M) y una ventana de 512 tokens, es lo bastante pequeno para ejecutarse en GPU de consumo y lo bastante preciso como para sustituir a un profesor mucho mayor (un Qwen3.5-9B via `baselabs/elephant-1`) mediante destilacion. La calibracion post-hoc de las cuatro cabezas permite usar las probabilidades directamente como umbrales de filtrado sin reescalado adicional.

Es relevante ahora porque la disponibilidad de datos turcos de calidad sigue siendo limitada en comparacion con el ingles, y las herramientas de curacion especificas para esta lengua son escasas. El modelo ofrece una solucion lista para produccion con metricas de test retenido publicadas y un esquema de etiquetas detallado, lo que facilita integrarlo en pipelines de deduplicacion y filtrado existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con masked mean pooling y 4 cabezas MLP paralelas |
| Parametros totales | 150.335.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (con estrategia de recorte para documentos largos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | ytu-ce-cosmos/modernbert-tr-base |
| Capas del backbone | 22 |
| Hidden size | 768 |
| Dimension de las cabezas MLP | 512 |
| Dataset de entrenamiento | 137N/zlm-turkish-pretrain (560.000 train / 20.000 calibracion / 20.000 test) |
| Profesor de destilacion | baselabs/elephant-1 (Qwen3.5-9B) |
| Tamano del repo | 0,6 GB |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de `ytu-ce-cosmos/modernbert-tr-base`, un encoder ModernBERT de 22 capas y hidden size 768, que se afino completamente con la tecnica LP-FT (linear probing seguido de fine-tuning) y decaimiento de learning rate por capas. Sobre la representacion pooled (masked mean pooling) se anaden cuatro cabezas paralelas con la estructura `LayerNorm -> Linear -> ReLU^2 -> Dropout -> Linear` y `mlp_dim=512`. Cada cabeza produce una distribucion distinta: `quality` devuelve una distribucion sobre 6 niveles (puntuacion esperada 0,0-5,0), `nsfw` una probabilidad binaria, `genre` 10 clases y `topic` 15 clases.

El entrenamiento se basa en destilacion desde un profesor mucho mayor: 600.000 documentos turcos etiquetados con `baselabs/elephant-1` (Qwen3.5-9B) como distribuciones soft, divididos en 560.000 para entrenamiento, 20.000 para calibracion y 20.000 para test retenido. Para documentos de mas de 512 tokens se aplica una estrategia de recorte por secciones: `[CLS] + head(1/3) + middle(1/3) + tail(1/3) + [SEP]` con `max_tokens=512`. Tras el entrenamiento se aplica calibracion post-hoc: temperature scaling con L-BFGS-B para `quality`, `genre` y `topic`, y Platt scaling para `nsfw`, con parametros almacenados en `config.json` y `calibration.json`.

## Capacidades

- Clasificacion de calidad de documentos en una escala continua 0-5 derivada de una distribucion sobre 6 niveles.
- Deteccion de contenido NSFW (adulto explicito, apuestas ilegales, spam adulto) como probabilidad calibrada.
- Clasificacion de genero textual en 10 clases: news, academic, reference, how_to, dialogue, literary, opinion, commercial, official_legal, other_unclear.
- Clasificacion tematica en 15 clases: science, mathematics, technology, programming, health, economy_business, law, politics_society, history_geography, culture_arts, sports, religion_philosophy, daily_life, education, other_unclear.
- Extraccion de caracteristicas (feature-extraction) mediante el backbone ModernBERT.
- Procesamiento por lotes (`batch_size` configurable) para puntuar grandes volumenes de documentos.
- Manejo de documentos largos mediante recorte por secciones (cabeza, centro y cola).
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un encoder discriminativo.

## Casos de uso

- Curacion de corpus de preentrenamiento: puntuar los 110,3 millones de documentos de `137N/zlm-turkish-pretrain` y filtrar por umbral de calidad (por ejemplo, descartar documentos con `quality_score < 2,0`) antes de entrenar un modelo turco. Es adecuado por su bajo coste por documento y sus metricas de correlacion (Spearman 0,937).
- Filtrado de seguridad en datasets: eliminar documentos con `nsfw_prob` alta (ECE de 0,0117, lo que permite fijar umbrales fiables) en pipelines de datos destinados a modelos de proposito general.
- Enrutamiento por genero textual: separar noticias, articulos academicos, documentacion legal y contenido comercial para construir subcorpus especializados o balancear la mezcla de datos de entrenamiento.
- Etiquetado tematico para busqueda y analisis: clasificar documentos por area (ciencia, derecho, programacion, etc.) para indexar corpus turcos o construir datasets tematicos de evaluacion.
- Deteccion de spam y contenido de baja calidad en crawls web turcos: la cabeza de calidad distingue entre escritura academica/de referencia y spam o texto inutilizable, util para limpiar datos raspados.
- Preetiquetado para anotacion humana: usar las predicciones calibradas como punto de partida en tareas de anotacion, reduciendo el esfuerzo manual en la construccion de datasets turcos supervisados.
- Monitorizacion de contenido en plataformas: detectar genero y tematica de textos enviados por usuarios para moderacion o analitica, dado el bajo coste de inferencia del modelo.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (20.000 documentos, calibrados):

| Cabeza | Metrica | Valor calibrado |
|---|---|---:|
| quality | MAE de puntuacion esperada (0-5) | 0,12496 |
| quality | Correlacion de Spearman | 0,93710 |
| quality | Precision top-1 | 0,88600 |
| quality | Divergencia KL suave | 0,02616 |
| nsfw | Precision (accuracy) | 0,99740 |
| nsfw | F1 de la clase positiva | 0,95853 |
| nsfw | ECE (error de calibracion esperado) | 0,01169 |
| genre | Precision top-1 / F1 macro | 0,93140 / 0,87309 |
| topic | Precision top-1 / F1 macro | 0,91615 / 0,89591 |

No se han publicado comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB para los pesos; en fp16/bf16, alrededor de 0,3 GB. Con overhead de activaciones y lotes grandes, el consumo se mantiene por debajo de 2 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100; en estas ultimas el throughput por lotes es muy alto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para volumenes moderados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (metodo `score_texts`), y potencialmente ONNX Runtime o TorchScript tras exportacion (no documentado por el autor). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano del modelo y la ventana de 512 tokens, se espera un throughput alto por lotes en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 137N/modernbert-tr-corpus-scorer | 150,3M | 512 tokens | Clasificacion multietiqueta de curacion (calidad, NSFW, genero, tema) en turco | no disponible | Hugging Face |
| ytu-ce-cosmos/modernbert-tr-base | no disponible | no disponible | Encoder base turco (feature-extraction) | no disponible | Hugging Face |
| baselabs/elephant-1 (Qwen3.5-9B) | ~9B | no disponible | Etiquetado generativo de datos (profesor de destilacion) | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada. La comparacion principal es funcional: el scorer destilado replica el etiquetado de un profesor de ~9B con un modelo 60 veces menor, a costa de una ventana de contexto limitada a 512 tokens y de no ser generativo.

## Limitaciones y advertencias

- Solo soporta turco; no se ha entrenado ni evaluado en otras lenguas.
- Ventana de contexto de 512 tokens: los documentos largos se truncan por secciones, lo que puede perder informacion relevante en el centro o en partes no muestreadas.
- Es un modelo discriminativo: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar los terminos antes de usarlo en produccion.
- Depende de `trust_remote_code=True` y de codigo personalizado (`custom_code`), lo que implica revisar el codigo del repositorio antes de ejecutarlo en entornos sensibles.
- El modelo esta marcado como `not-for-all-anatiences` por su cabeza NSFW; las predicciones pueden incluir contenido sensible y deben tratarse con las salvaguardas adecuadas.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de falsos positivos/negativos en las clasificaciones; las metricas reportadas son sobre test retenido del mismo dominio, por lo que el rendimiento puede degradarse en dominios distintos.
- La calibracion esta ajustada al corpus de entrenamiento; si se aplica a otros datos turcos, conviene recalibrar o validar los umbrales.
- No hay informacion publicada sobre sesgos especificos ni sobre el impacto de la destilacion en subgrupos minoritarios del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/137N/modernbert-tr-corpus-scorer
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Dataset de entrenamiento: https://huggingface.co/datasets/137N/zlm-turkish-pretrain
- Profesor de destilacion (`baselabs/elephant-1`): https://huggingface.co/baselabs/elephant-1
