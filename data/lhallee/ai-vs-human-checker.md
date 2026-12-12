# lhallee/ai-vs-human-checker

## Resumen

`lhallee/ai-vs-human-checker` es un detector de texto generado por modelos, desarrollado por el usuario lhallee, que se apoya en un encoder congelado (ModernBERT-base de AnswerDotAI) y una cabeza perceptrón entrenada específicamente para la tarea. El modelo no entrena el encoder: cada pasaje se reduce a la media y la varianza de los estados del último token (1.536 valores), y un MLP de 26,8 millones de parámetros lo proyecta a un par consulta-clave que permite puntuar la similitud entre dos pasajes. La detección se obtiene comparando la probabilidad media de "mismo origen" frente a un banco de 32.768 pasajes de modelo y otro de 32.768 pasajes humanos.

El entrenamiento se realizó sobre el corpus `many-generator-detection-corpus` (5,17 millones de pasajes de 50 a 2.048 palabras, mitad humanos anteriores a 2022 y mitad de 620 generadores nombrados). La relevancia actual del modelo no radica en ser un detector comercial, sino en servir como artefacto de investigación para estudiar los sesgos de detectores comerciales como Pangram: el proyecto buscaba textos humanos anteriores a 2020 que Pangram etiquetase como IA.

La arquitectura combina un transformer encoder (ModernBERT-base) con una cabeza de alineamiento tipo Atlas, lo que lo aleja de los clasificadores de detección convencionales. Su licencia es un artefacto de investigación con fuentes mixtas, no una licencia de uso comercial estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base congelado + cabeza MLP de alineamiento (estilo Atlas) |
| Parametros totales | 26,8 millones en la cabeza (encoder base no disponible en la información) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 4.096 tokens; entrenado en pasajes de 50 a 2.048 palabras |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | research-artifact-mixed-sources |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo congela por completo el encoder ModernBERT-base y no lo reentrena. Cada pasaje se embebe una sola vez calculando la media y la varianza de los estados del último token, lo que produce un vector de 1.536 valores. Un perceptrón multicapa de 26,8 millones de parámetros (anchuras 1.024 y 8.192, con layer normalization y GELU, y una capa lineal final a 2.048 valores) mapea ese vector a una consulta y una clave unitarias de 1.024 valores cada una. Dos pasajes se puntúan con la fórmula `scale * (q_a · k_b + q_b · k_a) / 2 + bias`, interpretada como el logit de que ambos comparten origen (ambos humanos o ambos de modelo). Como detector, la puntuación de un pasaje es su probabilidad media de mismo origen frente a un banco de 32.768 pasajes de modelo menos la misma frente a un banco de 32.768 pasajes humanos, un valor entre -1 y 1.

El entrenamiento usa dos lotes balanceados de 1.024 pasajes por paso y puntúa los 1.048.576 pares con entropía cruzada binaria, considerando positivo un par del mismo origen y negativo uno de origen mixto. Se emplea AdamW con learning rate 3e-4 tras 500 pasos de warmup, weight decay 0,01 y dropout 0,2. La pérdida de validación se lee cada 500 pasos y el entrenamiento se detiene tras 10 lecturas sin mejora; el checkpoint final corresponde al paso 13.000 de 18.000. Una ejecución completa tarda unos 135 segundos en una GH200. El corpus de entrenamiento contiene 5,17 millones de pasajes de 50 a 2.048 palabras, mitad humanos anteriores a 2022 y mitad de 620 generadores nombrados.

## Capacidades

- Detección binaria de prosa en inglés escrita por modelos frente a escrita por humanos, con una puntuación continua entre -1 y 1.
- Clasificación por pasajes de 50 a 2.048 palabras, con lectura de hasta 4.096 tokens.
- Reducción a prosa corrida antes de embeber: descarta listas, encabezados, código y acotaciones de chat.
- Puntuación determinista en float32, independiente del lote y del dispositivo.
- Capacidad de alineamiento entre pasajes mediante la cabeza de pares (consulta-clave), reutilizable para comparar similitud de origen.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo limitado al inglés.

## Casos de uso

- Auditoría de detectores comerciales: usar el modelo como referencia independiente para contrastar veredictos de herramientas como Pangram sobre textos humanos antiguos, detectando falsos positivos sistemáticos.
- Investigación sobre sesgos de detección: analizar qué tipos de prosa humana (páginas educativas, abstracts de arXiv, posts de Reddit) se clasifican erróneamente como generados, gracias a las tasas de falsos positivos reportadas por categoría.
- Filtrado de corpus de entrenamiento: descartar pasajes generados por modelo en la construcción de datasets, con la cautela de que el modelo rinde peor con generadores de 2023 y anteriores (recall 0,692).
- Verificación de contenido editorial: señalizar textos sospechosos de generación automática en flujos de publicación, usando el umbral 0,0245 y la puntuación continua como indicador de confianza.
- Estudio de procedencia de textos largos: para documentos de 750 palabras o más el modelo alcanza MCC 0,962 y tasa de falsos positivos 0,000, aunque la muestra de test es de solo 55 pasajes.
- Comparación de similitud entre pasajes: reutilizar la cabeza de alineamiento para medir si dos textos comparten origen estilístico, más allá de la tarea de detección pura.
- Docencia y divulgación: ilustrar cómo funcionan los detectores basados en embeddings congelados y por qué sus falsos positivos no equivalen al juicio de un detector comercial.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre validación y test (clusters completos del espacio de embeddings no vistos en entrenamiento, balanceados por clase; MCC balanceado). El checkpoint es el de menor pérdida de pares en validación (paso 13.000 de 18.000) y el umbral 0,0245 el de mayor MCC en validación.

| Modelo | Split | Pasajes | PR AUC | ROC AUC | MCC |
|---|---|---|---|---|---|
| Pair head | validación | 10.000 | 0,990 | 0,989 | 0,898 |
| Pair head | test | 9.995 | 0,979 | 0,976 | 0,829 |
| Regresión logística | validación | 10.000 | 0,903 | 0,888 | 0,663 |
| Regresión logística | test | 9.995 | 0,896 | 0,887 | 0,558 |

Desglose en test al umbral de validación:

| Pasajes de test | Recuento | PR AUC | ROC AUC | MCC | Recall | Tasa de falsos positivos |
|---|---|---|---|---|---|---|
| 50 a 199 palabras | 7.525 | 0,976 | 0,972 | 0,810 | 0,830 | 0,027 |
| 200 a 749 palabras | 2.415 | 0,989 | 0,987 | 0,884 | 0,891 | 0,013 |
| 750 palabras o más | 55 | 0,998 | 0,996 | 0,962 | 0,971 | 0,000 |

Por generador: recall 0,916 en generadores recientes (3.408 pasajes; GPT-5 chat 0,94, Claude Sonnet 4.6 0,98, DeepSeek R1 0,96, Qwen3 0,92) y recall 0,692 en generadores de 2023 y anteriores (1.590 pasajes; GPT-2 0,41, Davinci 0,38, Cohere 0,39, Dolly 0,15). Sobre texto humano (4.997 pasajes), el 2,4 % se lee como escrito por modelo, desde el 0,5 % en posts de Reddit y el 0,6 % en abstracts de arXiv hasta el 8,2 % en páginas web educativas.

En el experimento con Pangram: sobre 297 pasajes que Pangram 4.1 etiquetó como humanos, el modelo los prefiere frente a páginas ordinarias emparejadas con un ROC AUC de 0,75 (tres semillas: 0,754, 0,749, 0,759), frente a 0,72 de Desklib y 0,71 de EditLens; un modelo que juzgase como Pangram leería 0,5. Diez pasajes web antiguos de unas 780 palabras clasificados entre los más "de modelo" de 273.122 fueron leídos por Pangram y los diez volvieron como humanos.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,6 GB y la cabeza tiene 26,8 millones de parámetros; el encoder ModernBERT-base añade su propio peso. No se detalla el consumo exacto en la información disponible.
- GPU recomendadas: el autor reporta entrenamiento en una GH200; para inferencia basta una GPU consumer moderna con suficiente memoria para el encoder y los bancos de referencia.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8-16 GB, aunque el dato exacto no está disponible.
- Opciones de despliegue: el repositorio incluye código propio (`fphunt.pairdetector.PairDetector`) que requiere `torch`, `transformers`, `safetensors` y `numpy`; además `requests` y `beautifulsoup4` para el lector de prosa. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el entrenamiento tarda unos 135 segundos en una GH200; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | ROC AUC (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lhallee/ai-vs-human-checker | Detector con encoder congelado + cabeza de pares | 4.096 tokens | 0,976 | research-artifact-mixed-sources | Hugging Face |
| Desklib (detector) | Detector de texto IA | no disponible | 0,72 (experimento Pangram) | no disponible | no disponible |
| EditLens (detector) | Detector de texto IA | no disponible | 0,71 (experimento Pangram) | no disponible | no disponible |
| Pangram 4.1 (detector comercial) | Detector comercial | no disponible | referencia de 0,5 en el experimento | propietaria | servicio comercial |

## Limitaciones y advertencias

- No modela el juicio de ningún detector comercial; se construyó precisamente para testar esa divergencia.
- Lee mal el texto de generadores de 2023 y anteriores (recall 0,692; Dolly 0,15, Davinci 0,38).
- No ha sido probado con texto editado, parafraseado o escrito para evadir un detector.
- Los falsos positivos son propios: el 2,4 % del texto humano se clasifica como de modelo, con hasta el 8,2 % en páginas web educativas.
- La fila de 750 palabras o más se apoya en solo 55 pasajes y no constituye una medición de texto largo.
- La licencia `research-artifact-mixed-sources` no es una licencia comercial estándar; conviene revisar las condiciones antes de cualquier uso en producción.
- Solo soporta inglés.
- La cabeza es sensible a la precisión: entre dos embeddings en bfloat16 la puntuación varía 0,004 de media y 0,1 o más en algunos pasajes cortos; se recomienda inferencia en float32.
- Un texto sin prosa corrida devuelve `None`, lo que exige gestionar ese caso en producción.
- Riesgo de alucinación no aplicable (es un clasificador, no un generador), pero sí de calibración deficiente fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lhallee/ai-vs-human-checker
- Dataset de entrenamiento: https://huggingface.co/datasets/lhallee/many-generator-detection-corpus
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
