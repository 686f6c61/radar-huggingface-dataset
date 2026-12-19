# adambuttrick/ror-set-point-matching-fast

## Resumen

`ror-set-point-matching-fast` es un modelo de enlazado de entidades (entity linking) especializado en afiliaciones institucionales: recibe una cadena de afiliación (por ejemplo, la afiliación de un autor en un articulo cientifico) y devuelve cero, uno o varios identificadores ROR (Research Organization Registry) de la version ROR v2.14. Lo desarrolla el usuario adambuttrick y se publica bajo licencia MIT en Hugging Face.

No es un modelo generativo, sino un sistema de recuperacion y ranking compuesto por un retriever, un indice lexico, un modelo de conjunto (set model) y un reviewer final que decide que candidatos se aceptan. Se apoya en los pesos de `intfloat/multilingual-e5-base` y `jhu-clsp/mmBERT-base`, ambos con licencia MIT. Su relevancia radica en la velocidad: segun la model card, procesa 3.257 cadenas distintas por segundo en una NVIDIA H200, frente a 640 del matcher completo `ror-set-point`, con precision ligeramente inferior pero muy alta (F1 entre 90,85 % y 96,47 % en los cuatro conjuntos de prueba).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de recuperacion y ranking (retriever + indice lexico + set model + scorer + reviewer); no es un transformer generativo unico |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingue (etiqueta `multilingual`; no se detalla la lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`scorer.safetensors`, `reviewer.safetensors`, `router.safetensors`) y directorios `retriever/` y `set_model/` |

## Arquitectura y entrenamiento

El sistema combina varias etapas: un retriever que localiza 32 candidatos ROR, un indice lexico que anade hasta diez candidatos adicionales, y un scorer pequeno que los ordena usando los vectores de tokens del retriever y los resultados de busqueda. La regla de seleccion (`router.safetensors`) toma los cuatro mejores candidatos si la segunda puntuacion mas alta es inferior a 0,1; en caso contrario, toma los ocho mejores. Ademas, anade cualquier candidato con puntuacion igual o superior a 0,5. El reviewer lee la cadena y la lista barajada de candidatos y devuelve cada registro con puntuacion de reviewer igual o superior a 0,4377.

El entrenamiento excluyo las dos particiones de validacion y las cuatro de test por texto normalizado, asi como las etiquetas positivas de 1.255 instituciones. Se entrenaron cinco matchers sobre grupos distintos de instituciones; cada uno puntuo filas de instituciones que no habia visto como etiquetas positivas, con etiquetas humanas como referencia. La pasada final uso la semilla 1363 y 9.395 cadenas (7.516 ejemplos ordinarios y 1.879 dificiles), disponibles en `institution_replay` del dataset de entrenamiento.

## Capacidades

- Enlazado de afiliaciones institucionales a registros ROR (v2.14), devolviendo cero, uno o varios identificadores.
- Recuperacion hibrida: busqueda semantica con el retriever y busqueda lexica complementaria.
- Ranking de candidatos con un scorer basado en vectores de tokens.
- Revision final con un reviewer que filtra candidatos por umbral (0,4377).
- Soporte multilingue (etiqueta `multilingual`; no se especifican idiomas concretos).
- Procesamiento por lotes de ficheros de texto, con salida JSONL (un objeto por linea con `ror_ids` y puntuaciones `p`).
- Soporte de multiples workers lexicos (21 en las pruebas de velocidad).

## Casos de uso

- Desambiguacion de afiliaciones en bases bibliograficas: procesar ficheros de afiliaciones extraidas de articulos (Crossref, OpenAlex, DataCite) y mapearlas a identificadores ROR para normalizar la afiliacion institucional de autores.
- Enriquecimiento de metadatos en repositorios institucionales: vincular las afiliaciones declaradas por investigadores a registros ROR canonicos para construir grafos de colaboracion fiables.
- Analisis bibliometrico a gran escala: con 3.257 cadenas por segundo en una H200, procesar corpus de decenas de miles de afiliaciones (la prueba de OpenAlex usa 40.000 cadenas) en minutos.
- Limpieza de datos de publicaciones cientificas: detectar afiliaciones sin registro ROR o con multiples instituciones (afiliaciones conjuntas) y separar los enlaces correctos.
- Integracion en pipelines de ingestao de datos: el comando de inferencia escribe JSONL con `ror_ids` y puntuaciones, facil de consumir por etapas posteriores de validacion o indexacion.
- Evaluacion de calidad de datos de afiliaciones: usar las puntuaciones del reviewer como senal de confianza para marcar registros que requieran revision humana (advertencia: no son probabilidades calibradas).
- Procesamiento de afiliaciones en entornos academicos con GPU de gama alta: el modelo esta pensado para ejecutarse en GPU con CUDA (probado en H200).

## Benchmarks y rendimiento

Resultados publicados en la model card (exact match = respuesta completa; precision, recall y F1 cuentan enlaces individuales):

| Test | Cadenas | Exact match | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|
| Affiliations | 1.947 | 91,53 % | 96,28 % | 93,79 % | 95,02 % |
| DataCite | 3.000 | 94,00 % | 97,50 % | 95,47 % | 96,47 % |
| OpenAlex sample | 40.000 | 91,13 % | 95,80 % | 93,88 % | 94,83 % |
| Unseen institutions | 1.957 | 84,31 % | 94,63 % | 87,37 % | 90,85 % |

Datos adicionales: el modelo rapido encontro 1.572 de 1.755 enlaces a instituciones retenidas (89,57 % de micro recall y 88,84 % de macro recall). En velocidad, el modelo rapido procesa 3.257 cadenas por segundo en una H200, frente a 640 del matcher completo `ror-set-point`; ambos con la misma particion estricta de entrenamiento. El matcher completo tuvo mayor precision en las cuatro pruebas.

## Requisitos de hardware

- VRAM: la carga del indice puede requerir mas de 24 GB de memoria de GPU, segun la model card.
- GPU recomendadas: NVIDIA H200 (entorno de pruebas y medicion de velocidad); se requiere Linux con CUDA para la instalacion con `uv sync --extra gpu`.
- GPU de consumo: no se indica compatibilidad; el requisito de mas de 24 GB para el indice descarta tarjetas de consumo de 24 GB o menos en la configuracion probada.
- Despliegue: paquete Python `ror-set-point-matching` con el modulo `ror_set_point.inference.match run`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 3.257 cadenas por segundo en H200 con 21 workers lexicos (mediana de tres ejecuciones tras calentamiento, sobre 20.000 cadenas de entrenamiento distintas; incluye recuperacion, scoring y salida JSON en memoria, excluye carga de modelo, indexacion y acceso a disco).

## Comparativa con modelos similares

| Modelo | Tipo | Velocidad (H200) | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ror-set-point-matching-fast` | Matcher rapido | 3.257 cadenas/s | Menor que el matcher completo en las cuatro pruebas | MIT | Hugging Face |
| `ror-set-point` | Matcher completo | 640 cadenas/s | Mayor en las cuatro pruebas | no disponible | Referenciado en el repositorio del autor |

No se dispone de comparaciones con otros sistemas de enlazado ROR en la informacion proporcionada.

## Limitaciones y advertencias

- Las puntuaciones `p` provienen del reviewer y no deben interpretarse como probabilidades calibradas.
- El rendimiento cae en instituciones no vistas durante el entrenamiento: exact match del 84,31 % y F1 del 90,85 %, frente a mas del 91 % de exact match y 94 % de F1 en los conjuntos generales.
- Requiere usar todos los ficheros de la misma release; el reviewer necesita los embeddings del set model de este repositorio.
- La carga del indice puede superar los 24 GB de VRAM, lo que limita el despliegue en GPU de consumo.
- El modelo esta especializado en afiliaciones a registros ROR v2.14; no es un modelo generativo ni sirve para otras tareas de texto.
- No se detalla la lista concreta de idiomas soportados ni datos de sesgo.
- Licencia MIT para los pesos E5 y mmBERT; los terminos de cada fuente de datos se remiten a la dataset card del dataset de entrenamiento.
- La evaluacion de instituciones no vistas se realizo mas de una vez, segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/adambuttrick/ror-set-point-matching-fast
- Dataset de entrenamiento: https://huggingface.co/datasets/adambuttrick/ror-set-point-matching-train-validation-test
- Repositorio: https://github.com/adambuttrick/ror-set-point-matching
- Diagrama de ambos matchers: https://github.com/adambuttrick/ror-set-point-matching#how-the-matcher-works
- Guia de entrenamiento: https://github.com/adambuttrick/ror-set-point-matching/blob/main/docs/training-5-fast.md
- Mediciones de velocidad: https://github.com/adambuttrick/ror-set-point-matching/blob/main/docs/inference.md#speed-on-one-h200
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
