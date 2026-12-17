# bhanubathini2002/parsecdoc-template-classifier

## Resumen

`parsecdoc-template-classifier` es un clasificador de texto ligero publicado por Bhanu Prakash Bathini (SLRB Labs) que predice la categoria documental de una plantilla LaTeX (Assignments, Bibliographies, Books, CVs and resumes, Calendars, Formal letters, Journal articles, Newsletters, Posters, Presentations y Theses) a partir unicamente del texto del titulo. No es un modelo neuronal ni un sistema de vision: es un pipeline clasico de scikit-learn que combina vectorizacion TF-IDF con regresion logistica, entrenado sobre las 4.182 plantillas indexadas en el dataset `bhanubathini2002/parsecdoc-metadata`, derivado a su vez de `bhanubathini2002/dataset_parsecdoc.ai`.

El modelo se presenta explicitamente como una linea base honesta para enrutamiento y triaje dentro de pipelines de document intelligence, no como un modelo de layout ni de OCR. Su interes practico esta en el coste de despliegue: el artefacto completo es un fichero `model.joblib` de tamano minimo (el repositorio ocupa 0,0 GB), se carga con `joblib` y se ejecuta en CPU sin GPU, lo que lo hace apto como primer filtro antes de invocar modelos mas costosos.

La relevancia actual es acotada pero clara: en arquitecturas de procesamiento documental, un clasificador de metadatos barato y determinista permite descartar o pre-enrutar plantillas antes de pasar a modelos de vision-lenguaje o a parsers especificos, reduciendo latencia y coste por documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TF-IDF + regresion logistica |
| Parametros totales | No disponible (modelo lineal sobre vocabulario TF-IDF; no se declara el numero de caracteristicas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo consume el texto del titulo; no se declara limite explicito de tokens) |
| Tipos de cuantizacion | No aplica (no es un modelo neuronal; artefacto `joblib` sin cuantizacion) |
| Idiomas soportados | No disponible (los titulos del dataset estan mayoritariamente en ingles, pero no se declara soporte multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.joblib` (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline clasico de procesamiento de lenguaje natural: vectorizacion TF-IDF sobre el texto del titulo seguida de una regresion logistica multinomial con 11 clases. No hay capas neuronales, atencion, ni representaciones contextuales; cada prediccion depende exclusivamente de la frecuencia ponderada de terminos en el titulo.

El entrenamiento se realizo sobre las 4.182 plantillas de `bhanubathini2002/parsecdoc-metadata`, con una particion estratificada 80/20 y semilla 42, resultando en 3.345 ejemplos de entrenamiento y 837 de test. El repositorio incluye un `train.py` que reconstruye el indice de metadatos desde el listado publico del dataset fuente y reentrena el pipeline de extremo a extremo. No se documenta el uso de tecnicas de ajuste fino supervisado adicional, RLHF, DPO ni aumentacion de datos.

## Capacidades

- Clasificacion de texto en 11 categorias documentales de plantillas LaTeX: Assignments, Bibliographies, Books, CVs and resumes, Calendars, Formal letters, Journal articles, Newsletters, Posters, Presentations y Theses.
- Prediccion por lotes mediante `model.predict([...])` sobre listas de titulos.
- Ejecucion en CPU con dependencias minimas (`scikit-learn`, `joblib`, `huggingface_hub`).
- Integracion sencilla en pipelines Python de document intelligence como etapa de enrutamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No dispone de capacidades multilingues declaradas ni de gestion de contexto largo.

## Casos de uso

- Triaje de plantillas en un pipeline de document intelligence: el clasificador recibe el titulo de una plantilla LaTeX y devuelve su categoria para decidir que parser o modelo posterior aplicar, evitando cargar modelos de vision-lenguaje en documentos que se pueden resolver con metadatos.
- Enrutamiento en un explorador de plantillas: la Hugging Face Space `parsecdoc-explorer` del autor puede usar el clasificador para filtrar y agrupar plantillas por categoria antes de mostrar resultados al usuario.
- Etiquetado preliminar de corpus LaTeX: al procesar un repositorio grande de plantillas, el modelo asigna una categoria inicial a cada titulo, que luego se revisa manualmente o se corrige con un modelo mas costoso.
- Deteccion de CVs y tesis en buscadores internos: las clases CVs and resumes (F1 0,883) y Theses (F1 0,874) son las mejor resueltas, por lo que el modelo es util para separar rapidamente estos dos tipos de documentos en un corpus mixto.
- Filtro de calidad en un pipeline de ingesta: descartar plantillas cuyo titulo no permite una clasificacion fiable (por ejemplo, clases con F1 0,0 como Bibliographies o Newsletters) y enviarlas a revision humana o a un modelo mas potente.
- Linea base para experimentos de investigacion: cualquier trabajo posterior sobre clasificacion de plantillas LaTeX puede compararse contra este baseline con metricas publicadas (accuracy 0,833, macro F1 0,583) y una particion reproducible (seed 42).
- Clasificacion de titulos en herramientas de gestion de plantillas: integrado en un formulario o CLI que sugiere la categoria al usuario cuando crea o importa una plantilla nueva.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el split de test de `bhanubathini2002/parsecdoc-metadata` (837 ejemplos, particion estratificada 80/20, seed 42). Los valores no estan verificados por un tercero.

| Metrica | Valor |
|---|---|
| Accuracy | 0,8327 |
| Macro F1 | 0,5834 |

Desglose por clase (precision / recall / F1 / support):

| Clase | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| Assignments | 0,696 | 0,565 | 0,624 | 69 |
| Bibliographies | 0,000 | 0,000 | 0,000 | 2 |
| Books | 0,615 | 0,421 | 0,500 | 19 |
| CVs and resumes | 1,000 | 0,790 | 0,883 | 62 |
| Calendars | 0,053 | 1,000 | 0,100 | 1 |
| Formal letters | 0,765 | 0,867 | 0,812 | 30 |
| Journal articles | 0,867 | 0,881 | 0,874 | 118 |
| Newsletters | 0,000 | 0,000 | 0,000 | 3 |
| Posters | 0,968 | 0,789 | 0,870 | 38 |
| Presentations | 0,919 | 0,845 | 0,880 | 148 |
| Theses | 0,842 | 0,908 | 0,874 | 347 |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo es un pipeline de scikit-learn que se ejecuta integramente en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna; el repositorio ocupa 0,0 GB y el artefacto `model.joblib` es de tamano minimo.
- Opciones de despliegue: carga directa con `joblib.load` tras descargar con `hf_hub_download`; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo neuronal. Se puede servir detras de un endpoint propio (FastAPI, Flask) o dentro de un pipeline de scikit-learn.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del pipeline (TF-IDF + regresion logistica) se espera latencia de milisegundos por prediccion en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. Las alternativas habituales para clasificacion de texto corto en 11 clases (por ejemplo, modelos transformer pequenos como DistilBERT o clasificadores basados en embeddings) no aparecen referenciadas en la model card ni en los datos proporcionados, por lo que no se incluye una comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| parsecdoc-template-classifier | No disponible (pipeline TF-IDF + regresion logistica) | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo consume el texto del titulo; no procesa layout, imagenes, OCR ni el cuerpo de la plantilla. Titulos cortos o genericos producen predicciones poco fiables.
- El macro F1 de 0,583 refleja un desequilibrio fuerte entre clases: Bibliographies y Newsletters obtienen F1 0,000 y Calendars 0,100, con supports de 2, 3 y 1 ejemplo respectivamente. Estas clases no son utiles en produccion con el modelo actual.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de clasificaciones erroneas con alta confianza en titulos ambiguos; no se documenta calibracion de probabilidades.
- Sesgos conocidos: no se documentan analisis de sesgo; el dataset fuente esta compuesto por plantillas LaTeX publicas, mayoritariamente en ingles, lo que sesga el vocabulario hacia terminos en ese idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se declaran restricciones adicionales.
- Caveats para produccion: el autor lo describe explicitamente como baseline de metadatos para enrutamiento y triaje, no como modelo de layout ni de OCR. Los resultados no estan verificados por terceros (`verified: false` en el model-index). El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- No se declara soporte multilingue; el rendimiento en titulos en castellano u otros idiomas no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhanubathini2002/parsecdoc-template-classifier
- Dataset de metadatos: https://huggingface.co/datasets/bhanubathini2002/parsecdoc-metadata
- Dataset fuente: https://huggingface.co/datasets/bhanubathini2002/dataset_parsecdoc.ai
- Space explorador: https://huggingface.co/spaces/bhanubathini2002/parsecdoc-explorer
- Web del autor: https://bhanu.slrblabs.com
- SLRB Labs: https://slrblabs.com
- GitHub del autor: https://github.com/Bhanubathini2002
