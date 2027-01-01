# ExclusiveMovies/MR-EX-SACT-v3-edge-small-dialect-trained-20261223-retrained-20261227

## Resumen

MR-EX-SACT-v3-edge-small-dialect-trained-20261223-retrained-20261227 es un checkpoint de clasificacion de dialecto arabe desarrollado por ExclusiveMovies, obtenido al reentrenar los pesos ya publicados de la familia MR-EX-SACT-v3 sobre el conjunto de entrenamiento de arsarcasm-v2 (fecha de reentrenamiento: 27 de diciembre de 2026). El modelo resuelve una tarea concreta: asignar a un texto en arabe una de cinco etiquetas de variante linguistica (msa, egyptian, gulf, levantine, maghrebi) mediante una cabeza de clasificacion sobre la que se aplica argmax codicioso.

El repositorio agrupa dos checkpoints diferenciados por la funcion de perdida empleada (weighted y unweighted), entrenados una epoca sobre las mismas filas y evaluados sobre una misma porcion fija de 1216 ejemplos del test de arsarcasm-v2. El resultado mas relevante es que existe un compromiso explicito entre precision mayoritaria (msa) y recall por dialecto: la variante weighted alcanza un accuracy de 0,4696 con mejor recall en egyptian (0,708) y gulf (0,207), mientras que la variante unweighted sube a 0,7582 de accuracy a costa de reducir el recall dialectal casi a cero. El autor advierte de que la porcion esta dominada por msa (945 de 1216 filas, 77,7 %), por lo que cualquier cifra de accuracy es esencialmente una cifra de msa.

El checkpoint es relevante ahora por su transparencia metodologica: publica los resultados frente a un predictor constante (linea base de 0,7771) y declara explicitamente que no se ha medido ningun modelo competidor sobre esas filas, por lo que no respalda afirmaciones de superioridad. El tamano del repositorio figura como 0,0 GB, sin pipeline declarado, sin idiomas declarados y con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor solo indica que se carga con el builder y el tokenizer propios del modelo, y que existe una "dialect head") |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la tarea es de clasificacion de dialecto arabe, sin lista de idiomas publicada) |
| Licencia | proprietary-exclusive-movies-ltd (propietaria, todos los derechos reservados) |
| Formato de pesos | No disponible (el repositorio figura con 0,0 GB de tamano) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (tipo de transformer, capas, dimensiones o mecanismo de atencion). Lo que el autor documenta es el metodo de reentrenamiento: se cargan los pesos publicados anteriormente con el builder y el tokenizer propios del modelo, se conservan unicamente los pesos que coinciden en forma ("only shape-matching weights kept") y se ejecuta una epoca sobre la totalidad de las filas de entrenamiento de arsarcasm-v2 para cada variante. La clasificacion final se obtiene con argmax codicioso sobre la cabeza de dialecto, sin calibracion ni ensamblado de ningun tipo.

Las dos variantes se diferencian solo en la ponderacion por clase de la funcion de perdida. La variante weighted emplea pesos [0,293, 0,938, 3,897, 4,022, 10,0] por clase y se situa en el lado dialectal de la frontera; la variante unweighted emplea pesos [1,0, 1,0, 1,0, 1,0, 1,0] y se situa en el lado de la precision mayoritaria. No se menciona en la documentacion el uso de RLHF, DPO ni decodificacion especulativa. La licencia cita como componentes de terceros PyTorch (BSD-3-Clause), Redis, Neo4j Community Edition (GPL v3), facebook/m2m100_418M (MIT), microsoft/Phi-3-mini-128k-instruct (MIT) y Habibi-TTS (CC BY-NC-SA 4.0), aunque la relacion exacta de cada uno con este checkpoint concreto no se detalla.

## Capacidades

- Clasificacion de dialecto arabe en cinco clases: msa, egyptian, gulf, levantine y maghrebi.
- Inferencia por argmax codicioso sobre la cabeza de dialecto, sin calibracion ni ensamblado.
- El autor indica que la variante weighted emite 4 indices y la unweighted tambien 4 indices en la porcion evaluada.
- No se documenta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni de agentes.
- No se documenta capacidad multilingue fuera de la tarea de dialecto arabe.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Etiquetado de corpus arabes en pipelines de investigacion: el modelo asignaria una variante linguistica a cada documento para segmentar un corpus por dialecto antes de analisis posteriores, aunque el sesgo hacia msa en la porcion de evaluacion obliga a validar el recall dialectal por separado.
- Moderacion y analisis de comentarios en redes sociales: clasificar la variante de un mensaje entrante permitiria enrutar respuestas o activar reglas regionales, siempre que la precision por dialecto se mida sobre datos propios y no se asuma el accuracy agregado.
- Sistemas de atencion al cliente para el mundo arabe: la etiqueta de dialecto puede actuar como senal para seleccionar un modelo de respuesta o un tono adecuado; la variante unweighted seria la opcion si el objetivo es detectar correctamente el arabe estandar.
- Construccion de lineas base y evaluacion comparativa: el par de checkpoints permite reproducir el compromiso entre accuracy mayoritaria y recall por dialecto sobre arsarcasm-v2, util como referencia metodologica en articulos y auditorias internas.
- Filtrado de datos para entrenamiento de otros modelos: identificar y separar filas dialectales (la variante weighted es la adecuada para recuperar mas ejemplos de egyptian y gulf) de las filas en arabe estandar.
- Investigacion sociolinguistica asistida: medir la distribucion de variantes en un corpus temporal o por fuente, con la advertencia de que las clases gulf, levantine y maghrebi muestran recall muy bajo en el unweighted y solo gulf y levantine aparecen con valores no nulos en el weighted.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a la clasificacion sobre una porcion fija de 1216 filas del fichero de test de arsarcasm-v2 (las primeras 1216 cuyo dialecto cae en la lista de cinco clases), de las cuales 945 son msa (77,7 %). La linea base de un predictor constante que responde siempre msa es 0,7771.

| Variante | Accuracy antes | Accuracy despues | Delta vs linea base 0,7771 | Indices emitidos | Recall msa | Egyptian | Gulf | Levantine | Maghrebi |
|---|---|---|---|---|---|---|---|---|---|
| weighted | 0,3783 | 0,4696 | -0,3075 | 4 | 0,478 | 0,708 | 0,207 | 0,105 | 0,0 |
| unweighted | 0,3783 | 0,7582 | -0,0189 | 4 | 0,931 | 0,3 | 0,025 | 0,0 | 0,0 |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte de que la barra de comparacion con modelos competidores no esta medida: ningun modelo competidor se ha ejecutado sobre esas 1216 filas, de modo que los datos solo indican la variacion frente al punto de partida propio y frente al predictor constante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, porque el numero de parametros y el formato de pesos no se publican y el repositorio figura con 0,0 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el autor solo menciona la carga mediante el builder y el tokenizer propios del modelo, y cita PyTorch entre los componentes de terceros.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativa cuantitativa publicada. El autor declara de forma explicita que no se ha ejecutado ningun modelo competidor sobre la porcion de evaluacion y que cualquier afirmacion de superioridad seria no respaldada.

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-EX-SACT-v3 edge small dialect (este modelo) | No disponible | No disponible | Accuracy 0,4696 (weighted) / 0,7582 (unweighted); linea base 0,7771 | Propietaria, todos los derechos reservados | Repositorio de Hugging Face, 0 descargas |
| facebook/m2m100_418M (mencionado como dependencia) | 418 M | No disponible | No medido en esta porcion | MIT | Publica |
| microsoft/Phi-3-mini-128k-instruct (mencionado como dependencia) | Mini, no disponible | 128 k | No medido en esta porcion | MIT | Publica |

No se ha identificado en la informacion proporcionada ningun clasificador de dialecto equivalente que haya sido medido sobre las mismas 1216 filas.

## Limitaciones y advertencias

- Sesgo de la porcion de evaluacion: 945 de 1216 filas son msa (77,7 %), por lo que la accuracy agregada mide esencialmente el comportamiento en arabe estandar.
- Ambas variantes quedan por debajo del predictor constante que responde siempre msa (0,7771): la weighted con un delta de -0,3075 y la unweighted con -0,0189.
- Los recalls de las clases minoritarias son muy bajos: en la variante unweighted maghrebi y levantine quedan en 0,0 y gulf en 0,025; incluso en la weighted, maghrebi queda en 0,0.
- No hay medicion frente a competidores, de modo que no existe evidencia publicada de superioridad frente a otros clasificadores.
- Riesgo de alucinacion y sesgos: no hay evaluacion de sesgos publicada; el modelo es una cabeza de clasificacion, no un generador, y el autor no documenta analisis de sesgos por origen geografico o genero.
- Longitud de contexto y numero de parametros no publicados, lo que impide estimar el coste de inferencia y los requisitos de memoria a partir de la documentacion.
- Restricciones de licencia: la licencia es propietaria de Exclusive Movies Ltd con prohibicion expresa de copiar, reproducir, modificar, fusionar, publicar, distribuir, sublicenciar, vender o usar de cualquier forma y por cualquier medio, en todo o en parte, sin autorizacion previa por escrito (contacto: info@exclusivemoviess.com). No concede licencia implicita alguna. La legislacion aplicable es la de la Republica Arabe de Egipto, con jurisdiccion exclusiva de los tribunales de El Cairo.
- El uso comercial esta, por tanto, sujeto a autorizacion expresa del titular, sin garantia de ningun tipo y con limitacion de responsabilidad.
- Los datos de terceros (arsarcasm-v2) conservan sus propias condiciones, que la licencia del modelo no reclama.
- La model card no publica el pipeline, los idiomas ni el formato de pesos, y el repositorio aparece con 0,0 GB y cero descargas, lo que dificulta verificar que los pesos esten realmente disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/MR-EX-SACT-v3-edge-small-dialect-trained-20261223-retrained-20261227
- Contacto de licencias indicado en la model card: info@exclusivemoviess.com
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
