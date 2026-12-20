# MMohamedAlZawqari/arabic-sentiment-camel-nb

## Resumen

`arabic-sentiment-camel-nb` es un clasificador de sentimiento en arabe para tres clases (positivo, negativo y mixto) publicado por el usuario MMohamedAlZawqari en Hugging Face. No es una red neuronal ni un modelo de lenguaje: se trata de un pipeline clasico de scikit-learn que combina un vectorizador TF-IDF (con `max_features=10000`) y un clasificador Naive Bayes multinomial (`MultinomialNB`), entrenado sobre el corpus `ar_reviews_100k.tsv` tras un proceso de limpieza y normalizacion del arabe.

Su interes practico esta en que documenta de forma reproducible el efecto del preprocesado morfologico arabe sobre el rendimiento del clasificador. El autor compara tres representaciones del texto: texto limpio estandar, tokenizacion morfologica con `atbtok` mediante el analizador `calima-msa-r13` de CAMeL Tools, y representacion basada en raices. La tokenizacion morfologica obtiene el mejor resultado (accuracy 0,65300 y macro-F1 0,653041 sobre 20.000 muestras de test), mientras que la representacion por raices degrada drasticamente el rendimiento (accuracy 0,34290).

El repositorio es ante todo un cuaderno didactico (`assignment_a.ipynb`) mas que un artefacto listo para produccion: no distribuye pesos serializados ni el dataset de entrenamiento, y las cifras de rendimiento son moderadas, propias de una linea base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico de scikit-learn: TfidfVectorizer + MultinomialNB (Naive Bayes multinomial) |
| Parametros totales | no disponible (no es un modelo neuronal; no se publican conteos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (modelo de bolsa de palabras con vocabulario de 10.000 terminos) |
| Tipos de cuantizacion | no aplica (no hay pesos en punto flotante que cuantizar) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos serializados; solo el cuaderno `assignment_a.ipynb` y el README) |

## Arquitectura y entrenamiento

El sistema es un clasificador supervisado de texto clasico. El preprocesado (`clean_text`) elimina diacriticos (`dediac_ar`), normaliza alef y teh marbuta, unifica alef maqsura con ya, elimina caracteres de elongacion (tatweel), colapsa repeticiones de caracteres, retira puntuacion y digitos (arabes e indios) y aplica una lista de 19 palabras vacias personalizadas. Sobre el texto limpio se construye un `TfidfVectorizer` limitado a 10.000 caracteristicas, seguido de `MultinomialNB`.

El entrenamiento se realizo sobre `ar_reviews_100k.tsv`, con 99.999 filas tras limpieza y deduplicacion, divididas de forma estratificada 80/20 (20.000 muestras de test). La distribucion de clases en test es equilibrada: 6.667 positivas, 6.667 negativas y 6.666 mixtas. Se evaluaron tres variantes de representacion: texto limpio estandar, tokenizacion morfologica con esquema `atbtok` (analizador `calima-msa-r13` de CAMeL Tools) y extraccion de raices. El cuaderno reporta ademas que 1.313 casos difieren entre los dos modelos principales, y realiza pruebas con frases nuevas y re-inflexion morfologica (por ejemplo, la palabra *شوارع*). No se documenta uso de tecnicas de ajuste fino neuronal, RLHF ni DPO.

## Capacidades

- Clasificacion de sentimiento en arabe en tres categorias: positivo, negativo y mixto.
- Preprocesado y normalizacion de texto arabe (diacriticos, alef, teh marbuta, alef maqsura, elongacion, digitos).
- Tokenizacion morfologica mediante CAMeL Tools (`atbtok`, `calima-msa-r13`).
- Extraccion de raices y analisis morfologico auxiliar (re-inflexion, extraccion de rasgos).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multimodales (ni vision ni audio).
- Capacidad multilingue limitada al arabe; no se documenta soporte de otros idiomas.

## Casos de uso

- Analisis de opiniones de clientes en arabe: el clasificador puede etiquetar resenas de productos o servicios en tres polaridades, siendo adecuado por su bajo coste de inferencia y su dependencia minima de GPU.
- Monitorizacion de redes sociales: procesado por lotes de comentarios arabes para detectar sentimiento negativo o mixto y activar alertas de reputacion.
- Moderacion de contenido en plataformas arabes: filtrado previo de mensajes con polaridad negativa o mixta para revision humana, aprovechando la velocidad de un modelo de bolsa de palabras.
- Investigacion linguistica comparativa: el cuaderno permite reproducir el efecto de la tokenizacion morfologica frente al texto limpio, util en estudios sobre procesamiento morfologico del arabe.
- Linea base para proyectos de NLP arabe: sirve como referencia rapida (accuracy ~0,65) contra la que medir modelos neuronales o transformers mas complejos.
- Clasificacion de encuestas abiertas: etiquetado de respuestas de texto libre en arabe en encuestas de satisfaccion, con la ventaja de no requerir GPU ni infraestructura de inferencia pesada.
- Docencia y formacion: el cuaderno `assignment_a.ipynb` es un ejemplo completo de pipeline de NLP arabe con scikit-learn y CAMeL Tools, reutilizable en cursos de procesamiento de lenguaje natural.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 20.000 muestras de test:

| Representacion | Accuracy | Macro-F1 | Observacion |
|---|---|---|---|
| Texto limpio estandar | 0,65285 | 0,652890 | Linea base rapida y equilibrada |
| Tokenizacion morfologica (`atbtok`) | 0,65300 | 0,653041 | Mejor rendimiento |
| Texto basado en raices | 0,34290 | 0,308579 | Caida pronunciada por perdida de contexto de la palabra |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un pipeline de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna.
- Cabe en consumer GPU: si, aunque no es necesario; tambien funciona en CPU y en entornos gratuitos como Google Colab.
- Opciones de despliegue: ejecucion directa en Python con scikit-learn y CAMeL Tools; el autor recomienda Google Colab (`!pip install camel-tools scikit-learn pandas` y `!camel_data -i light`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de entorno: el autor advierte de posibles conflictos con NumPy 2.x en entornos locales y recomienda Colab o fijar `numpy<2`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, este clasificador TF-IDF + Naive Bayes se situa en la categoria de lineas base clasicas de analisis de sentimiento en arabe, frente a las cuales no se aportan metricas comparativas en el repositorio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-sentiment-camel-nb | no disponible (clasico) | no aplica | Accuracy 0,653 (test propio) | MIT | Hugging Face (solo cuaderno y README) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento es moderado (accuracy ~0,653 en tres clases), propio de una linea base y no de un sistema de produccion de alta precision.
- El repositorio no incluye pesos serializados ni el dataset `ar_reviews_100k.tsv`; para reproducir el modelo hay que reentrenar desde el cuaderno con el corpus original.
- La representacion por raices degrada el rendimiento de forma severa (accuracy 0,343), por lo que no se recomienda para clasificacion.
- El modelo esta limitado al arabe y a un vocabulario de 10.000 terminos; textos fuera de dominio o con vocabulario no visto pueden clasificarse mal.
- Riesgo de sesgo derivado de la distribucion del corpus de entrenamiento (resenas), no documentado por el autor.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos o mixtos.
- La licencia MIT permite uso comercial, pero la ausencia de pesos y de datos limita su uso directo en produccion sin reentrenamiento.
- El cuaderno contiene salidas y advertencias del entorno local del autor (NumPy/pyarrow), lo que puede confundir al reproducirlo.
- No se documentan evaluaciones fuera del conjunto de test propio ni validacion cruzada adicional.

## Enlaces

- Hugging Face: https://huggingface.co/MMohamedAlZawqari/arabic-sentiment-camel-nb
- Cuaderno: https://huggingface.co/MMohamedAlZawqari/arabic-sentiment-camel-nb/blob/main/assignment_a.ipynb
- Descarga directa del cuaderno: https://huggingface.co/MMohamedAlZawqari/arabic-sentiment-camel-nb/resolve/main/assignment_a.ipynb
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- scikit-learn: https://scikit-learn.org/
