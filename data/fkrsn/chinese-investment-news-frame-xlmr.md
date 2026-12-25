# fkrsn/chinese-investment-news-frame-xlmr

## Resumen

El modelo `fkrsn/chinese-investment-news-frame-xlmr` es un clasificador de texto basado en `xlm-roberta-base` (278 millones de parametros) afinado para predecir el marco interpretativo dominante en articulos periodisticos en ingles e indonesio sobre inversion china en Indonesia. Lo desarrolla el autor fkrsn como parte de su tesis de master titulada *Does the Label Matter?*, cuyo objetivo es comprobar si un modelo pequeno entrenado puede aprender las etiquetas definidas en un libro de codigos de analisis de marcos.

El modelo resuelve una tarea concreta de analisis de medios: dada la primera parte de un articulo (hasta 512 tokens), asigna una de cinco categorias: Economic Pragmatism, Sovereignty and Debt, Social and Identity Friction, Governance and Environmental Justice y Geopolitics and Alignment. Es relevante para investigadores en comunicacion politica y economia politica que quieran automatizar el etiquetado de corpus periodisticos, aunque con un rendimiento modesto y un conjunto de test muy pequeno (113 articulos).

El proyecto incluye un modelo complementario de clasificacion de postura (stance) y todo el codigo y libro de codigos publicados en GitHub. La ventana de contexto efectiva es de 512 tokens y el modelo cuenta con soporte para `text-embeddings-inference` y endpoints compatibles, pero no tiene licencia declarada ni uso comercial garantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.047.493 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), indonesio (id) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-classification (5 clases) |
| Modelo base | FacebookAI/xlm-roberta-base |
| Tamano del repositorio | 1,1 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de `xlm-roberta-base`, un encoder transformer multilingue con 278 millones de parametros y representaciones compartidas entre idiomas. Sobre ese backbone se anadio una cabeza de clasificacion de secuencia para 5 clases, afinada mediante fine-tuning supervisado durante 4 epocas con learning rate 3e-5, batch size 16 y funcion de perdida ponderada por clase para compensar el desbalance entre categorias. Los hiperparametros se seleccionaron sobre el conjunto de validacion y solo despues se evaluo una unica vez sobre el conjunto de test.

Los datos de entrenamiento consisten en 753 articulos periodisticos de Kompas, Tempo y The Jakarta Post publicados entre 2013 y 2024, de los cuales 530 estan en ingles y 223 en indonesio. La particion fue 527 articulos de entrenamiento, 113 de validacion y 113 de test. Las etiquetas no provienen de codificacion humana independiente: un LLM aplico el libro de codigos del autor a los articulos y este audito a mano un pequeno conjunto de casos dificiles. No se aplico RLHF ni DPO, al tratarse de un clasificador encoder. El texto de los articulos esta sujeto a licencia y no se distribuye.

## Capacidades

- Clasificacion de texto en 5 clases de marco interpretativo sobre noticias de inversion china en Indonesia.
- Procesamiento de articulos completos truncados a 512 tokens, en ingles o indonesio.
- Etiquetado automatico de corpus periodisticos para analisis de medios cuantitativo.
- Funcionamiento en pipeline de `transformers` y despliegue via `text-embeddings-inference` y endpoints compatibles.
- Modelo complementario de clasificacion de postura disponible en `fkrsn/chinese-investment-news-stance-xlmr`.
- No soporta generacion de texto, tool calling, agentes, vision ni razonamiento multi-paso: es exclusivamente un clasificador de secuencia.
- No tiene modo "thinking" ni capacidades de razonamiento explicito.

## Casos de uso

- Analisis de framing en corpus periodisticos: para un investigador que compile cientos o miles de articulos de Kompas, Tempo o The Jakarta Post sobre inversion china, el modelo asigna la categoria de marco dominante de forma automatica y permite agregar distribuciones por medio, periodo o tono editorial.
- Monitorizacion de cobertura mediatica: un observatorio de economia politica puede ejecutar el modelo en flujo continuo sobre articulos recien publicados para detectar cambios en el encuadre (por ejemplo, aumento de la clase Sovereignty and Debt durante periodos de crisis).
- Triangulacion con clasificacion de postura: combinado con el modelo companion `stance-xlmr`, permite cruzar marco interpretativo con postura editorial en el mismo articulo, algo util para estudios de sesgo.
- Filtrado previo en pipelines de investigacion comparada: sirve como triaje para priorizar que articulos requieren codificacion humana detallada, dado que el modelo cubre cinco marcos definidos en un libro de codigos publicado.
- Docencia y reproduccion de experimentos: el codigo del proyecto de tesis (`nlp-thesis`) permite reproducir el pipeline completo de entrenamiento y evaluacion, un caso de uso didactico en cursos de NLP aplicado a ciencias sociales.
- Validacion de metodologias de etiquetado con LLM: el experimento compara etiquetas generadas por LLM con auditoria humana parcial, y el modelo sirve como referencia para estudiar la fiabilidad de pipelines de anotacion asistida.
- Clasificacion de corpus bilingue en investigacion: al soportar ingles e indonesio con un unico encoder, permite analizar de forma homogenea articulos en ambos idiomas sin traducir previamente.

## Benchmarks y rendimiento

Evaluacion sobre los mismos 113 articulos de test segun la model card:

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| Baseline TF-IDF (una ejecucion) | 0,699 | 0,685 |
| Este modelo (una ejecucion) | 0,673 | 0,707 |
| XLM-R base, media de 5 semillas | 0,669 ± 0,071 | 0,669 ± 0,115 |
| XLM-R large, media de 5 semillas | 0,775 ± 0,033 | 0,784 ± 0,045 |

Rendimiento por clase (este modelo):

| Clase | Precision | Recall | F1 | Articulos de test |
|---|---|---|---|---|
| Economic Pragmatism | 0,786 | 0,512 | 0,620 | 43 |
| Sovereignty and Debt | 0,609 | 0,875 | 0,718 | 16 |
| Social and Identity Friction | 0,800 | 1,000 | 0,889 | 4 |
| Governance and Environmental Justice | 0,500 | 0,545 | 0,522 | 22 |
| Geopolitics and Alignment | 0,727 | 0,857 | 0,787 | 28 |

La model card advierte que este resultado esta por encima de la media de 5 semillas de la misma configuracion, por lo que una copia reentrenada deberia rendir alrededor de 0,67 de macro F1. XLM-R large fue el mejor modelo del proyecto, pero sus pesos no se conservaron.

## Requisitos de hardware

- Con 278 millones de parametros, la inferencia en FP32 ocupa aproximadamente 1,1 GB de VRAM, por lo que cabe sin problema en cualquier GPU de consumo.
- En FP16 o BF16 la huella ronda los 550-600 MB, compatible con RTX 3060, RTX 4060, RTX 4090, A10, A100 o H100.
- Tambien funciona en CPU para volumenes moderados; con 512 tokens de entrada la latencia por articulo en GPU de consumo sera de decenas de milisegundos (no se han publicado cifras de latencia o throughput).
- El repositorio ocupa 1,1 GB, principalmente por los pesos en safetensors.
- Opciones de despliegue: `transformers` (pipeline de text-classification), `text-embeddings-inference` y endpoints compatibles; no hay confirmacion de pesos GGUF para `llama.cpp` u Ollama, pero al ser un encoder pequeno es convertible.
- Para procesar grandes corpus en lote se recomienda GPU y batching, con truncation y max_length=512 como marca la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fkrsn/chinese-investment-news-frame-xlmr | 278 M | 512 | 0,707 | No disponible | Hub de Hugging Face |
| XLM-R large (misma tarea, proyecto) | ~560 M | 512 | 0,784 (media 5 semillas) | No disponible | Pesos no conservados |
| Baseline TF-IDF (misma tarea) | No aplica | Bolsa de palabras | 0,685 | No disponible | Codigo en `nlp-thesis` |
| XLM-R base generico (sin fine-tuning) | 278 M | 512 | No disponible | MIT (original) | Hub de Hugging Face |

No se han identificado modelos comparables publicados para esta tarea concreta (clasificacion de marcos sobre noticias de inversion china en Indonesia); las alternativas son el propio XLM-R base sin afinamiento, el XLM-R large del mismo proyecto y un baseline TF-IDF.

## Limitaciones y advertencias

- Las etiquetas provienen de un LLM que aplico el libro de codigos con auditoria humana parcial: las metricas miden concordancia con esas etiquetas, no con codificacion humana independiente.
- La clase Governance and Environmental Justice es la mas debil: solo 12 de 22 articulos de test fueron correctamente etiquetados (F1 0,522).
- Social and Identity Friction tiene solo 4 articulos de test, por lo que su F1 de 0,889 es muy fragil.
- El conjunto de test es pequeno (113 articulos): diferencias de pocos puntos entre modelos pueden no ser significativas.
- El modelo fue entrenado sobre articulos completos y lee solo los primeros 512 tokens; titulares y frases sueltas estan fuera de la distribucion de entrenamiento.
- Cobertura limitada a tres medios indonesios (Kompas, Tempo, The Jakarta Post) y a un unico tema; no se ha probado en otros medios, paises ni tematicas.
- No debe usarse para juzgar a un medio o a un periodista individual.
- La licencia no esta declarada, por lo que no hay garantia de uso comercial; ademas, los textos originales estan sujetos a licencia y no se distribuyen.
- No debe emplearse en tareas generativas ni como modelo de razonamiento; es un clasificador de secuencia acotado a cinco etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fkrsn/chinese-investment-news-frame-xlmr
- Modelo complementario de stance: https://huggingface.co/fkrsn/chinese-investment-news-stance-xlmr
- Codigo, resultados y analisis de errores: https://github.com/FaizKrisnadi/nlp-thesis
- Libro de codigos, prompts y etiquetas: https://github.com/FaizKrisnadi/master-thesis
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
