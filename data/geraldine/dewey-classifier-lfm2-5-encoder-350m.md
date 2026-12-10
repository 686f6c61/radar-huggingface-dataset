# Geraldine/dewey-classifier-lfm2-5-encoder-350m

## Resumen

Dewey classifier LFM2.5 Encoder 350M es un modelo de clasificación de texto en francés desarrollado por el usuario Geraldine, orientado a la asignación automática de códigos Dewey a tesis doctorales. Concretamente, dado un texto plano con la disciplina, el título y el resumen de una tesis, devuelve una puntuación independiente para cada una de las 98 clases Dewey del esquema TEF utilizado por theses.fr. Se trata de un fine-tuning completo del encoder bidireccional LiquidAI/LFM2.5-Encoder-350M, con una cabeza lineal de 98 salidas sobre el vector de mean-pooling.

El modelo resuelve un problema de clasificación multietiqueta: cada tesis puede llevar un código Dewey primario (oai.0) y hasta siete secundarios (oai.1 a oai.7), de modo que se entrena con pérdida BCE sobre logits sigmoideos, no con softmax. Está pensado para su integración en pipelines de catalogación y enriquecimiento de registros bibliográficos, y su relevancia actual radica en que ofrece una alternativa ligera (354 millones de parámetros) y desplegable en hardware modesto frente a soluciones basadas en LLM generativos para una tarea acotada y bien definida.

La información disponible se limita a la model card y a los metadatos de Hugging Face; no se han publicado detalles adicionales sobre sesgos, composición lingüística fina del corpus ni resultados frente a otros clasificadores Dewey.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (Lfm2BidirectionalModel) + mean-pooling + cabeza lineal |
| Parametros totales | 354.584.418 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (longitud de entrenamiento y truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | francés (entrenado sobre tesis francesas; acepta títulos en otros idiomas como fallback) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Numero de clases | 98 códigos Dewey (TEF) |
| Tipo de clasificacion | multietiqueta (sigmoide/BCE) |
| Tamano del repo | 4,3 GB |
| Modelo base | LiquidAI/LFM2.5-Encoder-350M |

## Arquitectura y entrenamiento

El modelo parte del encoder bidireccional LFM2.5-Encoder-350M de LiquidAI y se fine-tunea de extremo a extremo: cuerpo del encoder, mean-pooling sobre los tokens no de padding y una capa lineal de 1024 a 98 dimensiones. La entrada es una concatenación plana con separador ". " en el orden disciplina, título y resumen; se omite el resumen si no existe y se usa el token [NO_DISCIPLINE] cuando falta la disciplina. El truncado se fija en 384 tokens, igual que en entrenamiento.

El entrenamiento utiliza el dataset Geraldine/dewey-thesis-training-data v3, con 411.987 ejemplos de entrenamiento (356.652 originales y 55.335 sintéticos solo de entrenamiento), 44.581 de validación y 44.581 de test, estratificados 80/10/10 por etiqueta con semilla 42. La fuente es el conjunto "Thèses soutenues en France depuis 1985" de data.gouv.fr. La pérdida es entropía cruzada binaria multietiqueta sobre logits sigmoideos, con peso 1.0 para el código primario y 0.5 para los secundarios. La receta sigue las indicaciones de LiquidAI: learning rate 3e-5, warmup ratio 0.1, weight decay 0.1 (sin decay en sesgos y normas), decaimiento lineal, autocast bf16 con pesos maestros fp32, batch 32, AdamW, grad clip 1.0 y hasta 4 épocas con early stopping (paciencia 3) sobre macro-F1 de validación; se ejecutaron las 4 épocas completas. Es una ejecución de una sola semilla, sin barrido de semillas.

Como alternativa, el repositorio del dataset incluye embeddings de 1024 dimensiones en float16 de las 501.149 filas, centroides por clase y un índice FAISS plano exacto para búsqueda por similitud coseno, lo que permite un clasificador k-NN sobre el propio espacio de embeddings del modelo.

## Capacidades

- Clasificación multietiqueta de textos de tesis en 98 clases Dewey, devolviendo una probabilidad sigmoidea independiente por clase (las puntuaciones no suman 1).
- Clasificación de etiqueta única mediante argmax sobre las 98 puntuaciones.
- Salida ordenada mediante top-k o umbral sobre las probabilidades, útil para recuperar códigos secundarios.
- Procesamiento de entradas con disciplina, título y resumen concatenados; tolera ausencia de disciplina mediante token especial y ausencia de resumen.
- Capacidad multilingüe limitada al fallback de títulos en inglés u otros idiomas, tal como aparece en los datos de entrenamiento.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un encoder de clasificación, no un modelo generativo.
- No dispone de capacidades de visión, audio ni generación de texto.

## Casos de uso

- Catalogación automática de tesis doctorales: dado el registro de una tesis (disciplina, título y resumen), el modelo asigna el código Dewey primario mediante argmax y los secundarios mediante umbral o top-k, reduciendo el trabajo manual en bibliotecas universitarias y repositorios institucionales.
- Enriquecimiento de registros en theses.fr o repositorios OAI-PMH: integrado como paso de un pipeline de ingesta, clasifica cada tesis entrante y propone códigos TEF antes de la revisión humana.
- Control de calidad de metadatos existentes: comparar la predicción del modelo con el código Dewey ya asignado permite detectar registros mal clasificados o con códigos obsoletos para su revisión.
- Búsqueda facetada y navegación por disciplina: las 98 puntuaciones permiten construir índices de facetas Dewey y ordenar resultados por relevancia temática sin depender de palabras clave.
- Triaje y priorización en flujos de revisión: usar la confianza del argmax para enrutar automáticamente los casos claros y derivar a revisión humana solo los de baja confianza, optimizando el esfuerzo del personal catalogador.
- Clasificación por similitud como alternativa o complemento: emplear los embeddings de 1024 dimensiones y el índice FAISS incluido para un k-NN (k=10) sobre el mismo espacio, útil cuando se quiere una segunda opinión o un método sin cabeza supervisada.
- Análisis bibliométrico y estudios sobre producción doctoral: clasificar grandes volúmenes de tesis por disciplina Dewey para agregar estadísticas por área y periodo, con la ventaja de que el modelo cabe en una GPU de consumo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test reservado (comparación argmax frente al código primario):

| Metrica | Valor |
|---|---|
| Accuracy (argmax vs código primario) | 0,8152 |
| Macro-F1 | 0,4887 |
| Weighted-F1 | 0,8107 |
| Top-5 accuracy | 0,9806 |
| Mejor macro-F1 de validación (checkpoint usado) | 0,4831 |

Nota de la model card: con una planificación de 1 época y la misma receta, el macro-F1 de test alcanzó 0,5131, lo que indica que el macro-F1 alcanza su máximo pronto en este setup y las planificaciones más largas tienden al sobreajuste. El macro-F1 es la señal honesta dada la distribución de cola larga de las 98 clases; la accuracy está inflada por las clases dominantes. No se han publicado comparaciones con otros clasificadores Dewey en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 354 millones de parámetros, en fp32 los pesos ocupan aproximadamente 1,4 GB; en bf16/fp16, unos 0,7 GB. Sumando activaciones y overhead, la inferencia cabe holgadamente en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 8 GB, como RTX 3060, RTX 4060, RTX 4090, A100 o H100. Para lotes grandes, A100/H100 ofrecen mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6-8 GB o más; incluso es viable en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con AutoModelForSequenceClassification y trust_remote_code (requerido por el código personalizado del encoder LFM2.5); también es posible exportar a ONNX o usar un servidor de inferencia compatible con modelos de clasificación. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros clasificadores Dewey ni con modelos de clasificación de tesis en la información proporcionada. Como referencia estructural, el modelo se basa en LiquidAI/LFM2.5-Encoder-350M (mismo tamaño, encoder bidireccional, licencia del modelo base), pero no se han encontrado datos de rendimiento de alternativas comparables para esta tarea concreta.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geraldine/dewey-classifier-lfm2-5-encoder-350m | 354,6 M | 384 tokens | Clasificación Dewey multietiqueta (98 clases) | other | Hugging Face |
| LiquidAI/LFM2.5-Encoder-350M | no disponible | no disponible | Encoder base | no disponible | Hugging Face |
| Alternativas de clasificación Dewey | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el entrenamiento se basa en tesis francesas desde 1985, lo que puede reflejar sesgos históricos en la asignación de disciplinas y en la representación de áreas de conocimiento.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir asignaciones erróneas con alta confianza, especialmente en clases poco representadas (macro-F1 de 0,4887 indica dificultad en la cola larga).
- Limitaciones de contexto e idioma: la ventana es de 384 tokens y el modelo está entrenado principalmente en francés; aunque acepta títulos en otros idiomas como fallback, su rendimiento fuera del francés no está evaluado.
- Restricciones de licencia: la licencia es "other" y no se detallan sus términos en la información disponible; es imprescindible revisar las condiciones del modelo base LiquidAI/LFM2.5-Encoder-350M y del autor antes de cualquier uso comercial.
- Caveats para producción: ejecución de una sola semilla sin barrido; el macro-F1 es sensible a la planificación de entrenamiento (1 época dio 0,5131 frente a 0,4887 con 4 épocas); las puntuaciones sigmoideas no están calibradas como probabilidades multietiqueta, por lo que conviene ajustar umbrales sobre un conjunto de validación; requiere trust_remote_code por el código personalizado del encoder.
- El formato de entrada debe construirse exactamente como en entrenamiento (concatenación con ". ", orden disciplina-título-resumen, truncado a 384 tokens); cualquier desviación puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geraldine/dewey-classifier-lfm2-5-encoder-350m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/Geraldine/dewey-thesis-training-data
- Especificación de clases TEF: https://theses.fr/schemas/tef/recommandation/oai_sets.html
- Registro de entrenamiento (Trackio): https://huggingface.co/spaces/Geraldine/lfm25-encoder-350m-dewey-trackio
- Dataset espejo en Zenodo: https://huggingface.co/datasets/Zenodo-ML/Doctoral-Theses-France-1985-2025-19453191
- Guía de fine-tuning de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M
