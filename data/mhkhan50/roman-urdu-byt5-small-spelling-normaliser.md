# MHkhan50/roman-urdu-byt5-small-spelling-normaliser

## Resumen

El modelo `MHkhan50/roman-urdu-byt5-small-spelling-normaliser` es un ajuste fino de `google/byt5-small` desarrollado por Muzammal Hussain (MHKhan50) para normalizar la ortografía variable del roman urdu, la transliteración latina del urdu que carece de una convención de escritura fija. El problema que resuelve es concreto: variantes como *khushi*, *khushee* y *khooshi* representan la misma palabra, y este modelo mapea cada variante a su forma común.

Al estar basado en ByT5, el modelo procesa bytes brutos en lugar de tokens subword, por lo que no necesita vocabulario específico de roman urdu. Con 299,6 millones de parámetros y licencia Apache 2.0, está pensado para integrarse en pipelines de normalización de texto informal en urdu.

Su relevancia radica en el enfoque de uso: el modelo no funciona de forma autónoma, sino combinado con un lexicón de formas aceptadas y decodificación por haces (8 beams), lo que eleva la precisión top-1 del 33-35 % (haz bruto) al 81-84 % en palabras no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ByT5-small, basado en T5 con tokenización byte-level) |
| Parametros totales | 299.637.760 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Urdu (roman urdu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/byt5-small`, un transformer encoder-decoder de la familia T5 que opera directamente sobre bytes UTF-8 en lugar de tokens subword, lo que elimina la necesidad de un vocabulario adaptado al roman urdu. El ajuste fino se realizó con AdamW, learning rate de 3e-4, batch size de 64, decaimiento lineal con 100 pasos de warm-up y 8 épocas, conservando el checkpoint con menor pérdida de validación (época 3 para esta partición). El entrenamiento se ejecutó en una única GPU Kaggle T4 en aproximadamente 17 minutos.

Los datos provienen de RUWV-NSR (Roman Urdu Word Variations and Normalized Sentiment Review Dataset, Mendeley Data v5, doi:10.17632/v5jfhsvtmd.5, CC BY 4.0), que no se redistribuye con el modelo. La partición de palabras fue 80/10/10 por forma común, de modo que las palabras de test y todas sus variantes quedaron fuera del entrenamiento. El autor comparó con ByT5-base (el doble de tamaño), que solo alcanzó una precisión similar con un learning rate menor (0,833 frente a 0,831 de top-1 medio con lexicón), por lo que se optó por publicar el modelo pequeño.

## Capacidades

- Normalización ortográfica de palabras individuales en roman urdu: mapea variantes a su forma común.
- Decodificación por haces (beam search) con hasta 8 candidatos para filtrar contra un lexicón externo.
- Funcionamiento sin vocabulario específico de roman urdu gracias a la tokenización byte-level de ByT5.
- Procesamiento palabra a palabra, sin contexto de frase.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al roman urdu (etiqueta de idioma `ur`).
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Normalización previa a análisis de sentimiento: el modelo se aplica palabra a palabra sobre reseñas informales en roman urdu antes de pasarlas a un clasificador, reduciendo la dispersión de variantes ortográficas que degrada el rendimiento de modelos de NLP.
- Construcción de índices de búsqueda: al mapear variantes a una forma canónica, las consultas de usuarios con ortografías distintas recuperan los mismos documentos en un motor de búsqueda o base de datos.
- Deduplicación de vocabulario en corpus: en la fase de limpieza de un dataset de roman urdu, el modelo agrupa variantes de una misma palabra y reduce el tamaño efectivo del vocabulario.
- Preprocesado para modelos de lenguaje: antes de alimentar un LLM con texto roman urdu, la normalización mejora la consistencia de los tokens y reduce el ruido ortográfico.
- Etiquetado y anotación asistida: en tareas de anotación manual, el modelo propone la forma común de cada variante y el anotador solo valida contra el lexicón.
- Integración en pipelines de moderación de contenido: para detectar términos ofensivos o sensibles escritos con ortografías alternativas, la normalización previa permite que las listas de bloqueo coincidan con más variantes.
- Normalización de formularios y encuestas: en la recogida de datos de usuarios, el modelo unifica las respuestas de campos de texto libre antes de almacenarlas.

## Benchmarks y rendimiento

Resultados sobre palabras no vistas (partición 80/10/10 por forma común, intervalos bootstrap al 95 %):

| Split | Clave fonética + distancia de edición | Este modelo + lexicón | Haz bruto |
|---|---|---|---|
| Seed 0 (este checkpoint), 1.082 consultas | 0,710 [0,675; 0,744] | 0,811 [0,778; 0,841] | 0,332 |
| Seed 1, 1.062 consultas | 0,715 [0,681; 0,748] | 0,842 [0,813; 0,872] | 0,347 |
| Seed 2, 1.074 consultas | 0,695 [0,663; 0,726] | 0,840 [0,813; 0,867] | 0,345 |

Las ganancias fueron mayores en ortografías a 2 o más ediciones de la forma común (+0,21 a distancia 2, +0,13 a distancia 3 o más).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 299,6 millones de parámetros en fp32 el modelo ocupa aproximadamente 1,2 GB de pesos, y menos en fp16.
- GPU recomendadas: entrenado en una Kaggle T4; para inferencia es suficiente una GPU consumer de gama media o incluso CPU.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoTokenizer` y `T5ForConditionalGeneration`); no se documentan opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el entrenamiento completo llevó unos 17 minutos en una T4, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ByT5-small fine-tuned) | 299,6 M | No disponible | 0,811-0,842 top-1 con lexicón | Apache 2.0 | Hugging Face |
| ByT5-base fine-tuned (comparado por el autor) | El doble | No disponible | 0,833 top-1 medio con lexicón | Apache 2.0 (base) | No publicado como checkpoint |
| Clave fonética + distancia de edición (línea base) | No aplica | No aplica | 0,695-0,715 top-1 | No aplica | Implementación propia |

No se dispone de otros modelos comparables publicados para esta tarea específica en la información proporcionada.

## Limitaciones y advertencias

- Se evalúa palabra a palabra, sin contexto de frase; palabras que comparten familia ortográfica pueden confundirse.
- Vocabulario cerrado: asume que la forma correcta está en el lexicón que se le suministra.
- Entrenado con un único dataset de reseñas informales; otros dominios (médico, SMS) pueden comportarse de forma distinta.
- El modelo se entrenó con el 80 % de las palabras, por lo que el lexicón que se aporte importa más que la predicción propia del modelo.
- El haz bruto acierta solo entre el 33 % y el 35 % de las veces; sin lexicón el modelo no es fiable.
- Riesgo de sesgo derivado del dataset de origen (reseñas informales), no cuantificado en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el dataset RUWV-NSR (CC BY 4.0) no se redistribuye y debe obtenerse por separado.
- No se documentan cuantizaciones ni longitudes de contexto máximas.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/roman-urdu-byt5-small-spelling-normaliser
- Repositorio de código: https://github.com/MHKhan50/roman-urdu-variant-normalisation
- Release archivada (Zenodo): https://doi.org/10.5281/zenodo.25106511
- Dataset RUWV-NSR: https://doi.org/10.17632/v5jfhsvtmd.5
- Modelo base: https://huggingface.co/google/byt5-small
- Perfil del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
- ORCID: https://orcid.org/0009-0001-2570-5686
