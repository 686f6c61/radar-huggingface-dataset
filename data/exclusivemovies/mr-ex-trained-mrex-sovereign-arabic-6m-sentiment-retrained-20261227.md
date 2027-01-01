# ExclusiveMovies/MR-EX-trained-mrex-sovereign-arabic-6m-sentiment-retrained-20261227

## Resumen

MR-EX-trained-mrex-sovereign-arabic-6m-sentiment-retrained-20261227 es un checkpoint de un modelo de clasificación de sentimiento y dialecto en arabe de aproximadamente 6 millones de parametros, desarrollado por ExclusiveMovies. Se presenta como un reentrenamiento de los pesos ya publicados ("shipped weights") sobre las filas de entrenamiento de arsarcasm-v2, con el objetivo de mejorar el recuerdo por dialecto (egipcio, golfo, levantino, magrebi) frente al sesgo hacia el arabe estandar moderno (msa).

La relevancia del checkpoint es metodologica: la model card documenta explicitamente que la particion de evaluacion (1216 filas) contiene un 77.7% de msa, de modo que cualquier cifra de precision global es en realidad una cifra de msa, y que el modelo fue entrenado con pesos de clase agresivos ([0.293, 0.938, 3.897, 4.022, 10.0]) para desplazarse hacia el lado dialectal. El resultado publicado es una precision de 0.3997 frente a un suelo de mayoria (predecir siempre msa) de 0.7771.

Es un artefacto de investigacion de nicho, con licencia propietaria y sin datos de arquitectura de gran modelo: no es un LLM generativo sino, por la evidencia disponible, una cabeza de clasificacion de dialecto y sentimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se infiere una red de clasificacion tipo encoder con cabeza de dialecto; la model card menciona "builder" y "tokenizer" propios y una "dialect head") |
| Parametros totales | ~6 millones (segun el identificador del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (variedades msa, egipcio, golfo, levantino, magrebi) segun la particion de evaluacion; oficialmente "no disponibles" en metadatos |
| Licencia | Proprietary-exclusive-movies-ltd (propietaria, todos los derechos reservados) |
| Formato de pesos | No disponible (tamano del repo: 0.0 GB, sin ficheros declarados) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna: la model card indica que el modelo se carga con su propio "builder" y "tokenizer", conservando solo los pesos con formas coincidentes, y que la prediccion final es un argmax codicioso sobre una "dialect head" sin calibracion ni ensamblado. No se documentan capas, dimensiones ocultas, mecanismos de atencion ni tipo de tokenizador.

El entrenamiento se realizo durante una epoca sobre todas las filas de entrenamiento de arsarcasm-v2, con tres variantes de funcion de perdida ("loss variants") que constituyen checkpoints independientes dentro del mismo repositorio. La variante descrita aqui es la ponderada por clase ("weighted"), con pesos [0.293, 0.938, 3.897, 4.022, 10.0]. No hay datos sobre numero de tokens, composicion del dataset, RLHF o DPO.

El resultado medido en la particion fija es una precision de 0.3997 (partiendo de 0.2525 en el checkpoint original), es decir, una mejora de 0.1472 puntos absolutos o del 58% relativo, pero aun 0.3774 puntos por debajo del suelo constante de 0.7771. El desglose por dialecto es: msa recall 0.387, egipcio 0.692, golfo 0.198, levantino 0.316 y magrebi 0.0, con 4 indices emitidos.

## Capacidades

- Clasificacion de sentimiento y dialecto sobre texto en arabe de arsarcasm-v2, con 5 clases dialectales (msa, egipcio, golfo, levantino, magrebi).
- Clasificacion de sentimiento asociada al dataset arsarcasm-v2 (la documentacion no detalla el numero de etiquetas de sentimiento).
- Inferencia determinista y ligera: argmax sobre la cabeza de dialecto, sin calibracion.
- No se documenta soporte de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento.
- No se documenta capacidades multilingues fuera del arabe.

## Casos de uso

- Analisis de sentimiento en redes sociales arabes: el modelo se aplica a publicaciones etiquetadas por dialecto; su peso elevado en las clases minoritarias (msa, egipcio y golfo con pesos 3.897, 4.022 y 10.0) puede ser util cuando interesa detectar dialectos raros aunque se pierda precision global.
- Investigacion de sesgo dialectal: comparar la variante ponderada con el checkpoint original permite cuantificar el compromiso entre precision global y recuerdo por dialecto sobre una misma particion de 1216 filas.
- Reproduccion de lineas base en arsarcasm-v2: el checkpoint sirve como referencia empirica publica para experimentos que usen el mismo split, incluyendo una linea base constante de 0.7771.
- Filtrado de corpus por variedad de arabe: para construir conjuntos equilibrados de msa frente a dialectos, se puede usar el argmax del modelo con umbrales manuales, asumiendo el coste de un recuerdo de magrebi de 0.0.
- Monitorizacion de contenido en entornos con recursos muy limitados: con ~6 millones de parametros, la inferencia cabe en CPU y puede ejecutarse en procesos ligeros donde no es viable un LLM.
- Experimentacion academica sobre reequilibrio de clases: la interpolacion de pesos de clase documentada ([0.293... 10.0]) constituye un parametro replicable para estudiar el efecto de la ponderacion en el olvido de la clase mayoritaria.

## Benchmarks y rendimiento

| Loss | Precision antes | Precision despues | Delta frente al suelo 0.7771 | Indices emitidos | msa recall | Egipcio | Golfo | Levantino | Magrebi |
|---|---|---|---|---|---|---|---|---|---|
| weighted | 0.2525 | 0.3997 | -0.3774 | 4 | 0.387 | 0.692 | 0.198 | 0.316 | 0.0 |

El suelo corresponde a un predictor constante que responde "msa" en cada fila (0.7771 de precision). La model card advierte explicitamente de que la barra de comparacion con modelos competidores no se ha medido: ningun modelo rival ha sido evaluado sobre estas 1216 filas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precision de 32 bits para ~6 millones de parametros; cabe holgadamente en cualquier GPU consumer, incluso en GPU integradas.
- GPU recomendadas: no requiere GPU especifica; se ejecuta en CPU con latencia por debajo de milisegundos por muestra.
- Cabe en GPU consumer: si, en cualquier modelo (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: la model card cita como componentes de terceros del entorno desplegado PyTorch, Redis y Neo4j, ademas de los pesos de facebook/m2m100_418M y microsoft/Phi-3-mini-128k-instruct; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no disponibles para este checkpoint).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la particion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-EX sentimiento arabe (este checkpoint) | ~6 M | No disponible | Precision 0.3997 frente a suelo 0.7771 | Propietaria (EXCLUSIVE MOVIES LTD) | Checkpoint en HF; repo sin ficheros declarados (0.0 GB) |
| Checkpoint previo del mismo modelo (antes del reentrenamiento) | ~6 M | No disponible | Precision 0.2525 | Propietaria (EXCLUSIVE MOVIES LTD) | Referenciado en la model card |
| Modelos competidores | No disponible | No disponible | No medidos sobre la particion | No disponible | No disponible |

La model card deja constancia de que no existe medicion de competidores sobre las 1216 filas, por lo que no es posible afirmar superioridad frente a ningun otro modelo.

## Limitaciones y advertencias

- Sesgo hacia msa: la particion de evaluacion es un 77.7% msa (945 de 1216 filas), de modo que la precision global refleja principalmente el rendimiento en arabe estandar.
- Recuerdo nulo en magrebi (0.0) y bajo en golfo (0.198) y levantino (0.316), con solo 4 indices emitidos en total.
- El modelo queda por debajo de un predictor constante (0.3997 frente a 0.7771), lo que desaconseja su uso en produccion como clasificador por defecto.
- Licencia propietaria con todos los derechos reservados: prohibida la copia, modificacion, fusion, publicacion, distribucion, sublicencia, venta o uso de cualquier forma sin permiso escrito de EXCLUSIVE MOVIES LTD, y sin licencia implicita por el mero acceso. Ley aplicable: Egipto, tribunales de El Cairo.
- Componentes y datos de terceros (arsarcasm-v2, m2m100_418M, Phi-3-mini-128k-instruct, Habibi-TTS) conservan sus propias licencias.
- Todos los ficheros de terceros se obtienen en aprovisionamiento, no se incluyen en el repositorio; el tamano del repo figura como 0.0 GB, por lo que la disponibilidad efectiva de los pesos debe verificarse.
- No se documentan licencias de datos de arsarcasm-v2 para uso comercial, ni calibracion de probabilidades, ni evaluacion fuera de la particion fija.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la ausencia de calibracion implica que las probabilidades de la cabeza de dialecto no deben interpretarse como confianza.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/MR-EX-trained-mrex-sovereign-arabic-6m-sentiment-retrained-20261227
- Contacto para permisos de licencia: info@exclusivemoviess.com
- Repositorios de dependencias citadas (referenciadas, no incluidas): PyTorch (BSD-3-Clause), Redis, Neo4j Community Edition (GPL v3), facebook/m2m100_418M (MIT), microsoft/Phi-3-mini-128k-instruct (MIT), Habibi-TTS (CC BY-NC-SA 4.0)
- No se han proporcionado papers, blogs ni demos adicionales.
