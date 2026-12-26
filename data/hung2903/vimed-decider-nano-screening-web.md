# hung2903/vimed-decider-nano-screening-web

## Resumen

ViMed-Decider-Nano es un cross-encoder de reordenamiento (text-ranking) afinado por el usuario hung2903 a partir de ibm-granite/granite-embedding-reranker-english-r2, con pesos cuantizados a 4 bits y empaquetados para ejecutarse en el navegador mediante onnxruntime-web. Resuelve la fase de cribado por titulo y resumen (title and abstract screening) en revisiones sistematicas: ordena los registros segun su adecuacion al titulo y a los criterios de elegibilidad de la revision para que las inclusiones probables se lean primero.

El modelo ocupa 104 MiB en disco y no requiere etiquetas de la revision del usuario; el CSV no sale de la maquina local. Su relevancia actual reside en combinar privacidad (inferencia local en el navegador), bajo coste computacional (CPU de portatil) y control del riesgo de omision mediante un umbral de corte calibrado (conformal risk control). Es unicamente en ingles y no se ha evaluado sobre articulos en vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (base: granite-embedding-reranker-english-r2, afinado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 768 tokens (title + criteria + record title + abstract, truncado) |
| Tipos de cuantizacion | 4 bits (pesos cuantizados); archivo de 104 MiB |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Modelo cross-encoder de reordenamiento derivado de ibm-granite/granite-embedding-reranker-english-r2 (revision d09d3d6971b689bf9c23839e45a470874d46e13a). Donde el base produce representaciones de embeddings, aqui se explota como reranker que puntua la relevancia de cada registro frente a la consulta formada por el titulo y los criterios de la revision.

Entrenamiento sobre 195 revisiones: 114 de SYNERGY+ 4.0 (licencia CC0 1.0) y 81 temas de entrenamiento de CLEF TAR 2019 (etiquetas bajo MIT), con criterios extraidos por los autores de LGAR (MIT). Dos epocas, entropia cruzada binaria, learning rate 2e-5, longitud maxima 768 tokens, semilla 0. En cada epoca se toman hasta 16 inclusiones por revision, cada una con 7 exclusiones de la misma revision; en el 15 % de los casos se oculta el titulo de la revision. Tres semillas dieron AP cruzada de 0.439, 0.437 y 0.437 y se eligio la semilla 0 por ser la primera. Posteriormente se aplico compresion a 4 bits: la caida de AP fue de 0.008 (intervalo -0.016 a 0.000) medida sobre registros ya vistos por el modelo.

## Capacidades

- Reordenamiento de registros de revision sistematica por relevancia frente al titulo y criterios de la revision.
- Puntuacion cross-encoder de pares (consulta, registro) en una sola pasada.
- Inferencia local en navegador mediante onnxruntime-web, sin enviar datos a un servidor.
- Salida de recomendacion por registro: "cần đọc" (leer) o "gợi ý loại" (por debajo del corte).
- Regla de seguridad: un registro sin titulo o sin resumen se marca siempre para leer.
- Guardado de los resultados del ranking en CSV.
- Ejecucion sobre CPU domestica sin GPU ni dependencias de nube.

## Casos de uso

- Cribado inicial en revisiones sistematicas: el revisor introduce el titulo y los criterios en ingles y sube un CSV con columnas title y abstract; el modelo ordena los registros y la interfaz indica que leer primero, reduciendo el volumen de lectura preliminar (en el test, el corte deja fuera de lectura el 49.7 % de los registros conservando el 98.4 % de las inclusiones).
- Revisiones con datos confidenciales o no compartibles: al ejecutarse integramente en el navegador con onnxruntime-web, el CSV y las etiquetas no abandonan el equipo del investigador.
- Investigadores sin recursos de GPU: con 104 MiB y unos 1.6-2 segundos por registro en CPU de portatil con 4 hilos, es viable en equipos portatiles estandar.
- Prototipado de flujos de cribado: permite ordenar rapidamente una lista de candidatos y guardar el resultado en CSV para integrarlo despues en una herramienta de revision o en una hoja de calculo.
- Educacion y formacion en metodologia de revisiones: ilustra el uso de modelos de ranking y de umbrales de corte calibrados sin infraestructura de servidor.
- Triaje de correo o alertas bibliograficas: reutilizando la interfaz de puntuacion (consulta, texto) puede priorizar notificaciones de articulos nuevos frente a unos criterios dados, aunque el modelo no fue entrenado para ese dominio y sus resultados deberian validarse.

## Benchmarks y rendimiento

Resultados sobre 30 revisiones Cochrane de los temas de test de CLEF TAR 2019, con 9,622 registros muestreados reponderados al tamano completo de cada revision. Modelo, archivo, corte y analisis fijados antes de comparar con etiquetas; test abierto una sola vez. Medias sobre revisiones con intervalos bootstrap del 95 % entre revisiones.

| Medida | Similitud TF-IDF | Version Qwen | Este archivo |
|---|---|---|---|
| Average precision | 0.242 (0.179 a 0.315) | 0.434 (0.364 a 0.507) | 0.517 (0.432 a 0.602) |
| WSS@95 | 0.455 (0.362 a 0.553) | 0.632 (0.554 a 0.706) | 0.666 (0.580 a 0.744) |
| Proporcion de inclusiones encontradas en el corte | - | 0.983 (0.966 a 0.995) | 0.984 (0.974 a 0.992) |
| Proporcion de registros a leer en el corte | - | 0.612 (0.539 a 0.683) | 0.497 (0.417 a 0.576) |
| Proporcion minima de inclusiones encontrada en una revision | - | 0.791 | 0.909 |

- Frente a TF-IDF: +0.275 de average precision (0.206 a 0.349), mejor en las 30 revisiones.
- Frente a la version Qwen: +0.083 de average precision (0.031 a 0.137), mejor en 19 de 30 revisiones; la diferencia en WSS@95 (+0.034, -0.004 a 0.069) no se separa de cero. Este archivo aprendio de mas revisiones (195 frente a 65), 81 de las cuales pertenecen a la misma coleccion CLEF TAR que el test.
- WSS@95 se define como la proporcion de registros no leidos al detenerse en el 95 % de las inclusiones, menos el 5 % que daria un orden aleatorio.
- Coincidencia navegador/servidor: mismo orden y misma recomendacion en 24 de 24 registros de prueba.

## Requisitos de hardware

- Inferencia solo en CPU: 104 MiB de pesos cuantizados a 4 bits; no precisa GPU.
- Latencia medida: 1.6-2 segundos por registro en CPU de portatil con 4 hilos.
- Despliegue: navegador actual con onnxruntime-web, servida por el script serve.py incluido (Python 3, http://127.0.0.1:8787). Tambien ejecutable como ONNX en servidor CPU con onnxruntime.
- No se publican requisitos de VRAM ni datos de throughput para GPU.
- Cabe en cualquier equipo con Python 3 y un navegador moderno; no se requiere GPU de consumo ni acelerador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AP / WSS@95) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViMed-Decider-Nano (este archivo) | no disponible (104 MiB a 4 bits) | 768 tokens | 0.517 / 0.666 | Apache 2.0 | Hugging Face; ejecucion en navegador |
| ViMed-Decider-Nano (version Qwen) | no disponible | no disponible | 0.434 / 0.632 | Apache 2.0 | huggingface.co/hung2903/vimed-decider-nano-screening |
| Similitud TF-IDF (linea base) | no aplica | no aplica | 0.242 / 0.455 | no aplica | Algoritmica |
| ibm-granite/granite-embedding-reranker-english-r2 (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

Nota: el autor indica que no se comparo con herramientas de aprendizaje activo como ASReview ni con modelos de lenguaje grandes.

## Limitaciones y advertencias

- Omision de inclusiones: fuera del test puede fallar mucho. En validacion cruzada sobre las 195 revisiones de entrenamiento (modelos sin comprimir y sin ver la revision), la AP fue 0.439 y el corte capturo el 95.5 % de las inclusiones de media: 98.2 % en las 81 revisiones CLEF TAR y 93.5 % en las 114 de SYNERGY+. En 25 revisiones encontro menos del 90 %, con casos como 73 % en neuroblastoma, 75 % en enfermedad de Wilson y 79 % en pruebas de deshidratacion en mayores; en una revision de revisiones solo alcanzo el 4 %, y en otras sobre comunicacion climatica e periodismo inmersivo, 17 % y 45 %.
- El corte no debe usarse para excluir registros sin revision humana: solo ordena y sugiere.
- El corte se fijo sobre los modelos no comprimidos de validacion cruzada, no sobre este archivo cuantizado; no hay garantia formal de que el riesgo de omision <= 5 % se cumpla en este archivo, aunque el test aporta evidencia empirica.
- Solo ingles; no se han evaluado resultados sobre registros en vietnamita.
- Dominio acotado: el test cubre exclusivamente revisiones Cochrane de medicina.
- El modelo base podria haber visto algunas revisiones publicadas durante su propio entrenamiento; no se comprobo.
- Truncado a 768 tokens: titulo, criterios, titulo del registro y resumen comparten el limite y pueden recortarse.
- La compresion se evaluo sobre registros ya vistos; la perdida en registros nuevos puede ser mayor.
- Pequenas diferencias entre equipos (hasta 0.05 en la prueba de 24 registros, mismo orden y recomendacion); un registro proximo al corte puede recibir una recomendacion distinta en otra maquina.
- La comparativa no incluye herramientas de aprendizaje activo (ASReview) ni modelos de lenguaje grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hung2903/vimed-decider-nano-screening-web
- Version Qwen del autor: https://huggingface.co/hung2903/vimed-decider-nano-screening
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-reranker-english-r2
- Referencia (ID arXiv): arxiv:2508.21085
