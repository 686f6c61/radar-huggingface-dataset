# kkuroma/GraphIV-survey

## Resumen

GraphIV-survey es un clasificador de texto basado en DistilBERT, desarrollado por kkuroma, que estima la probabilidad de que un articulo cientifico sea una revision de literatura (literature review) de un area de investigacion. El modelo resuelve un problema concreto de recuperacion de informacion cientifica: los filtros basados en palabras del titulo (survey, review, overview, etc.) fallan porque el 81% de las revisiones no contienen ninguno de esos terminos en el titulo. Leyendo titulo y resumen, el clasificador alcanza un recall del 87,6% con una precision del 78,3% sobre el corpus GraphIV, y se ha aplicado a los 3,22 millones de articulos de ese dataset.

La relevancia practica del modelo es la de un componente de filtrado en pipelines de revision sistematica y scientometria: permite construir listas de revisiones de alta cobertura sin depender de heuristicas lexicas. El modelo es pequeno (66,9 millones de parametros), se ejecuta en CPU con latencia baja y su licencia Apache 2.0 permite uso comercial sin restricciones.

Se trata de un modelo destilado: las etiquetas de un profesor (Gemma 4 26B) sobre 24.000 articulos se destilaron en DistilBERT, lo que permite obtener un clasificador binario ligero con un coste de inferencia minimo. El contexto de entrada esta limitado a 256 tokens y el idioma soportado es unicamente el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), clasificacion binaria de secuencias |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens de entrada (titulo + resumen) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un modelo de 67M de parametros, la cuantizacion es viable con herramientas estandar) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB, biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo es un DistilBERT-base-uncased afinado como clasificador de secuencias con dos clases (revision / no revision). La entrada es el titulo del articulo, una linea en blanco y el resumen, truncada a 256 tokens. El entrenamiento usa entropia cruzada con un peso de 2,89 para la clase minoritaria (revisiones), dos epocas, batch de 16, optimizador AdamW con weight decay 0,012, learning rate 4,0e-5 con calentamiento lineal sobre el 14,5% de los pasos y decaimiento lineal posterior, y dropout de 0,15 en el clasificador. Los hiperparametros provienen de una busqueda con Optuna y la semilla es 0.

El proceso de anotacion es la innovacion metodologica principal: como las revisiones son solo el 4,4% del corpus, se construyeron dos pilas equilibradas. Una con 12.002 articulos cuyo titulo contiene alguna de 11 expresiones de revision (survey, review, overview, tutorial, taxonom, state of the art, systematic, advances in, progress in, perspectives on, landscape), y otra con 11.998 articulos sin ellas. Gemma 4 26B etiqueto cada articulo con una unica pregunta ("Is this paper a literature review of a research area?") respondida como booleano JSON a temperatura 0 y sin razonamiento, con el resumen truncado a 2.500 caracteres. El etiquetado se valido con Qwen 3.6 35B y GLM 4.7 Flash sobre 400 articulos: los tres modelos respondieron 376 y coincidieron en el 92%, con Gemma discrepando de la mayoria de tres en el 2,1%. Las 24.000 etiquetas se dividieron en 19.200 de entrenamiento y 4.800 de validacion, con particion fija.

## Capacidades

- Clasificacion binaria de articulos cientificos como revision de literatura, devolviendo una probabilidad calibrada (umbral por defecto 0,5).
- Lectura conjunta de titulo y resumen, lo que permite detectar revisiones que no usan terminos como survey o review en el titulo.
- Inferencia por lotes sobre grandes corpus (el autor lo aplico a 3,22 millones de articulos).
- Ejecucion en CPU y GPU con la libreria transformers; compatible con text-embeddings-inference y endpoints compatibles segun los tags del repo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles (modelo base uncased en ingles).
- Ajuste del umbral de decision para priorizar recall o precision segun el caso de uso.

## Casos de uso

- Revision sistematica de literatura: filtrar un corpus de articulos descargados de arXiv para obtener una lista candidata de revisiones que cubra el 87,6% de las reales, y revisar manualmente solo esa lista en lugar de buscar por palabras clave en el titulo.
- Construccion de bases de datos scientometricas: etiquetar automaticamente la columna de probabilidad de revision en un repositorio de articulos; el modelo ya se aplico a los 3,22 millones de GraphIV y puede replicarse sobre snapshots actualizados de arXiv.
- Recomendacion de articulos de sintesis: en una plataforma de lectura cientifica, priorizar revisiones para usuarios que se inician en un area, usando la probabilidad del modelo como senal de ranking.
- Curación de datasets de entrenamiento: identificar revisiones para excluirlas o incluirlas selectivamente en corpus de preentrenamiento o de ajuste, evitando contaminacion por articulos de sintesis.
- Analisis de tendencias por area: contar y agrupar revisiones por tema y ano para estudiar la madurez de campos de investigacion, con un coste de inferencia bajo gracias a los 67M de parametros.
- Enriquecimiento de metabuscadores academicos: anadir una faceta "revision" a los resultados de busqueda combinando el clasificador con otros filtros existentes, con latencia de milisegundos por articulo en CPU.
- Deteccion de articulos mal etiquetados: usar probabilidades altas en articulos sin palabras de revision en el titulo como senal para revisar metadatos de repositorios.

## Benchmarks y rendimiento

Evaluacion sobre los 4.799 articulos de validacion retenidos, contra las etiquetas del profesor:

| Metrica | Valor |
|---|---|
| Average precision, pilas equilibradas tal cual | 0,989 |
| Average precision, reponderada al corpus | 0,920 |
| Average precision, remuestreo 100 no-revisiones por revision (1.000 veces) | 0,877 ± 0,039 |

Comparativa con filtros existentes, reponderada al corpus:

| Filtro | Recall | Precision |
|---|---|---|
| Survey labeler (umbral 0,5) | 0,876 | 0,783 |
| Filtro por palabras del titulo | no disponible en el extracto (el autor indica que encuentra menos de una revision de cada cinco) | no disponible |

No se han publicado resultados en benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible; la evaluacion se limita a la tarea de clasificacion de revisiones sobre GraphIV.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 (67M de parametros, ~268 MB de pesos) y unos 0,5 GB con overhead de activaciones para batch pequeno.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el cuello de botella es el preprocesado de texto, no el modelo.
- Opciones de despliegue: transformers (referencia del autor), text-embeddings-inference, endpoints compatibles, y exportacion a ONNX o cuantizacion dinamica para CPU.
- Latencia y throughput: no se publican cifras; por tamano, se espera un throughput de miles de articulos por minuto en GPU y cientos por minuto en CPU con tokenizacion por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GraphIV-survey | 66,9M | 256 tokens | Clasificacion de revisiones de literatura | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased | 66,4M | 512 tokens | Modelo base generico (masked LM) | Apache 2.0 | Hugging Face |
| Gemma 4 26B (profesor) | no disponible en el extracto | no disponible | Etiquetado generativo | no disponible | no disponible |
| Qwen 3.6 35B / GLM 4.7 Flash (validacion) | no disponible | no disponible | Etiquetado generativo | no disponible | no disponible |

Los modelos generativos usados como profesor y validadores no son alternativas directas de despliegue por su coste, pero sirven de referencia de calidad de etiquetado. No se conocen otros clasificadores publicos especificos de deteccion de revisiones de literatura en la informacion disponible.

## Limitaciones y advertencias

- Entrenado y evaluado solo sobre arXiv (ingles); el rendimiento en otros repositorios, idiomas o dominios no esta validado.
- Las etiquetas de referencia provienen de un unico profesor (Gemma 4 26B), con un 2,1% de discrepancia respecto a la mayoria de tres modelos; los errores del profesor se heredan.
- La evaluacion se hace contra etiquetas del profesor, no contra anotacion humana; la precision y el recall reales pueden diferir.
- Entrada truncada a 256 tokens: resumenes largos se recortan y pueden perder la senal de que el articulo es una revision.
- Riesgo de falsos positivos en articulos con resumenes que mencionan trabajos previos de forma extensa sin ser revisiones formales.
- El umbral de 0,5 es el punto de operacion publicado; cambiarlo altera el equilibrio recall/precision y requiere revalidacion.
- Licencia Apache 2.0 sin restricciones comerciales, pero el uso en produccion debe asumir la ausencia de garantias del autor.
- El modelo no genera texto ni razona: es exclusivamente un clasificador binario y no debe usarse para otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkuroma/GraphIV-survey
- Dataset GraphIV: https://huggingface.co/datasets/kkuroma/GraphIV
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Script de etiquetado (stage4_label_survey.py): https://git.kuroma.dev/kkuroma/graphiv/src/branch/main/scripts/papers_preprocess/stage4_label_survey.py
- Repositorio del proyecto: https://git.kuroma.dev/kkuroma/graphiv
