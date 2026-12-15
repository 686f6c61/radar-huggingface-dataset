# 137N/modernbert-tr-corpus-scorer

## Resumen

137N/modernbert-tr-corpus-scorer es un clasificador multi-cabeza basado en ModernBERT-TR, desarrollado por el usuario 137N, disenado para la curacion de corpus de preentrenamiento en turco. El modelo puntua documentos del corpus 137N/zlm-turkish-pretrain (123,9 millones de documentos) en cuatro dimensiones simultaneas: calidad (escala 0-5), NSFW (probabilidad binaria), genero (10 clases) y tema (15 clases). Su relevancia radica en que permite filtrar y priorizar datos de entrenamiento de forma automatizada y calibrada, con metricas de evaluacion detalladas sobre un conjunto de test de 20.000 documentos.

El modelo parte del backbone ytu-ce-cosmos/modernbert-tr-base, un transformer de 22 capas con dimension oculta de 768 y 150,3 millones de parametros totales. Se ha afinado completamente mediante LP-FT con decaimiento de learning rate por capa y destilacion de un profesor Qwen3.5-9B (baselabs/elephant-1) sobre 600.000 documentos turcos etiquetados con distribuciones suaves. La arquitectura anade cuatro cabezas paralelas de clasificacion con pooling medio enmascarado y calibracion post-hoc mediante temperature scaling y Platt scaling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) con 4 cabezas de clasificacion paralelas |
| Parametros totales | 150.335.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (con truncado por secciones: cabeza, centro y cola) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es ytu-ce-cosmos/modernbert-tr-base, con 22 capas y dimension oculta de 768. Sobre la representacion obtenida mediante masked mean pooling se montan cuatro cabezas paralelas con estructura LayerNorm -> Linear -> ReLU^2 -> Dropout -> Linear y dimension intermedia de 512. El afinado completo utiliza LP-FT (linear probing seguido de fine-tuning completo) con decaimiento de learning rate por capa.

El entrenamiento se basa en destilacion de un profesor baselabs/elephant-1 (Qwen3.5-9B) que etiqueta 600.000 documentos turcos con distribuciones suaves. Los datos se dividen en 560.000 de entrenamiento, 20.000 de calibracion y 20.000 de test reservado. Para documentos que exceden los 512 tokens se aplica un recorte estructurado: token [CLS], primer tercio, tercio central, ultimo tercio y token [SEP]. La calibracion post-hoc emplea L-BFGS-B para temperature scaling en calidad, genero y tema, y Platt scaling para NSFW, con parametros almacenados en config.json y calibration.json.

## Capacidades

- Puntuacion de calidad documental en escala continua 0-5 mediante suma ponderada de probabilidades.
- Deteccion de contenido NSFW (adulto, apuestas ilegales, spam adulto) con probabilidad calibrada.
- Clasificacion de genero en 10 clases: news, academic, reference, how_to, dialogue, literary, opinion, commercial, official_legal, other_unclear.
- Clasificacion de tema en 15 clases: science, mathematics, technology, programming, health, economy_business, law, politics_society, history_geography, culture_arts, sports, religion_philosophy, daily_life, education, other_unclear.
- Extraccion de caracteristicas (feature-extraction) mediante el backbone ModernBERT.
- Procesamiento por lotes con score_texts y batch_size configurable.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo discriminativo de clasificacion.

## Casos de uso

- Curacion de corpus de preentrenamiento: filtrar documentos de baja calidad (puntuacion inferior a un umbral) antes de entrenar modelos de lenguaje en turco, reduciendo ruido y spam en el dataset.
- Deteccion de contenido NSFW en pipelines de ingesta: descartar automaticamente documentos con probabilidad NSFW alta para cumplir politicas de contenido antes de almacenar o entrenar.
- Balanceo tematico de datasets: usar las 15 clases de tema para muestrear proporcionalmente documentos de ciencia, derecho, tecnologia, etc., evitando sesgos de dominio en el corpus final.
- Clasificacion de genero para enrutamiento: dirigir documentos academicos o legales a pipelines especializados y separar contenido comercial o spam para revision manual.
- Priorizacion de datos de alta calidad: ordenar documentos por quality_score para seleccionar el subconjunto top-k en entrenamientos con presupuesto de tokens limitado.
- Auditoria de datasets existentes: analizar la distribucion de calidad, genero y tema de un corpus turco ya recolectado para detectar desequilibrios antes de usarlo.
- Filtrado de spam y contenido comercial: identificar documentos de tipo commercial u other_unclear con baja calidad para eliminarlos de corpus de investigacion.

## Benchmarks y rendimiento

Evaluacion sobre 20.000 documentos de test reservado (valores calibrados):

| Cabeza | Metrica | Valor |
|---|---|---:|
| quality | MAE de puntuacion esperada (0-5) | 0,12496 |
| quality | Correlacion de Spearman | 0,93710 |
| quality | Precision top-1 | 0,88600 |
| quality | Divergencia KL suave | 0,02616 |
| nsfw | Precision (accuracy) | 0,99740 |
| nsfw | F1 positivo | 0,95853 |
| nsfw | ECE | 0,01169 |
| genre | Precision top-1 / Macro F1 | 0,93140 / 0,87309 |
| topic | Precision top-1 / Macro F1 | 0,91615 / 0,89591 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en precision completa (fp32) para los 150,3 millones de parametros; alrededor de 300 MB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers con trust_remote_code=True (metodo documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificacion con codigo personalizado no son opciones directas.
- Latencia y throughput: no disponibles en la informacion proporcionada; el procesamiento por lotes con batch_size=32 se sugiere en el ejemplo de uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 137N/modernbert-tr-corpus-scorer | 150,3 M | 512 tokens | Clasificacion multi-cabeza (calidad, NSFW, genero, tema) en turco | no disponible | Hugging Face |
| ytu-ce-cosmos/modernbert-tr-base | no disponible | no disponible | Modelo base ModernBERT en turco | no disponible | Hugging Face |
| baselabs/elephant-1 (Qwen3.5-9B) | ~9 B | no disponible | Profesor generador de etiquetas suaves | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es necesario contactar con el autor antes de usarlo en produccion.
- Modelo especializado exclusivamente en turco; no soporta otros idiomas.
- Ventana de contexto limitada a 512 tokens con truncado por secciones, lo que puede perder informacion en documentos muy largos.
- El modelo es discriminativo (clasificacion), no generativo; no sirve para generacion de texto ni tareas de razonamiento.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo personalizado del autor; revisar el codigo antes de desplegar.
- La calibracion y las metricas se han evaluado sobre un test derivado del mismo corpus de destilacion; el rendimiento en dominios fuera de distribucion puede degradarse.
- Riesgo de falsos positivos en NSFW o falsos negativos en calidad baja segun el umbral elegido; los umbrales deben ajustarse al caso de uso.
- El modelo esta marcado como not-for-all-adultos en el Hub, lo que indica que puede procesar contenido sensible.
- No se han publicado datos sobre sesgos especificos ni sobre latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/137N/modernbert-tr-corpus-scorer
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Dataset: https://huggingface.co/datasets/137N/zlm-turkish-pretrain
- Repositorio de codigo y pipeline: https://github.com/NeoAcar/ZLM
- Profesor de destilacion: https://huggingface.co/baselabs/elephant-1
