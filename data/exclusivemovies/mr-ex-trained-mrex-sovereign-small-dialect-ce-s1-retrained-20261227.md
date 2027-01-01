# ExclusiveMovies/MR-EX-trained-mrex-sovereign-small-dialect-ce-s1-retrained-20261227

## Resumen
MR-EX-trained-mrex-sovereign-small-dialect-ce-s1-retrained-20261227 es un checkpoint de clasificacion de dialecto arabe desarrollado por ExclusiveMovies. Se ha reentrenado a partir de los pesos ya publicados del modelo sobre la particion de entrenamiento de arsarcasm-v2, con tres variantes de funcion de perdida que se almacenan como checkpoints independientes en el mismo repositorio.

La tarea concreta del modelo es asignar a un texto arabe una de cinco etiquetas de dialecto: msa, egyptian, gulf, levantine y maghrebi. La evaluacion se realiza sobre un corte fijo de 1216 filas del archivo de test de arsarcasm-v2, donde el 77,7% de las muestras son msa, lo que condiciona la interpretacion de la exactitud global.

El modelo es relevante como ejemplo de entrenamiento con ponderacion de clases orientada a mejorar el recall de dialectos minoritarios a costa de la precision en la clase mayoritaria. No se publican datos de arquitectura, parametros ni contexto, y el repositorio aparece vacio en el momento de la consulta (tamano 0,0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se menciona un "dialect head" sobre un modelo builder propio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea sobre texto en arabe con cinco etiquetas de dialecto) |
| Licencia | proprietary-exclusive-movies-ltd (propietaria, todos los derechos reservados) |
| Formato de pesos | no disponible (el repositorio figura con 0,0 GB) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo. Si detalla el procedimiento de reentrenamiento: el modelo se carga con su propio builder y tokenizer, conservando unicamente los pesos cuyo shape coincide con el modelo base, y se entrena durante una epoca por variante sobre la totalidad de las filas de entrenamiento de arsarcasm-v2.

La variante publicada en la tabla de resultados es la de perdida ponderada (weighted), con pesos por clase [0,293, 0,938, 3,897, 4,022, 10,0]. El incremento de peso de la clase msa hacia los dialectos minoritarios (en especial maghrebi, con peso 10,0) desplaza la frontera de decision hacia la deteccion de dialectos. La puntuacion se obtiene mediante argmax codicioso sobre la cabeza de dialecto, sin calibracion ni ensamblado. No se menciona RLHF, DPO ni otra fase de alineamiento.

## Capacidades
- Clasificacion de texto arabe en cinco clases de dialecto: msa, egyptian, gulf, levantine y maghrebi.
- Inferencia por argmax sobre la cabeza de dialecto, con los indices 3, 4 y 5 practicamente sin predicciones en la evaluacion reportada (se emiten 3 indices distintos).
- Capacidad de recall por dialecto: msa 0,571, egyptian 0,6, gulf 0,364, levantine 0,0, maghrebi 0,0.
- Generacion de texto: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el unico ambito documentado es el arabe dialectal.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso
- Enrutamiento de contenidos por dialecto: clasificar comentarios y publicaciones en redes sociales para dirigir cada mensaje a un equipo o modelo especializado en arabe egipcio, del Golfo, levantino o magrebi, aprovechando el sesgo a favor de las clases minoritarias de la variante ponderada.
- Analisis de opinion regional: segmentar encuestas y resenas por variante linguistica antes de aplicar modelos de sentimiento especificos, evitando que los textos no msa queden absorbidos en la clase mayoritaria.
- Investigacion sociolinguistica: cuantificar la proporcion real de produccion dialectal frente a arabe estandar en un corpus, siempre que se acepte la limitacion de recall cero en levantine y maghrebi.
- Construccion de datasets de dialecto: usar el modelo como anotador preliminar para pretriaje de grandes volumenes de texto antes de una revision humana, con umbral de confianza que no comprometa las clases con recall bajo.
- Deteccion de variante para localizacion de producto: identificar en que variante conviene responder a un usuario en un flujo de soporte, aunque con cobertura efectiva limitada a msa, egyptian y gulf.
- Prueba comparativa interna de estrategias de ponderacion de clases: el repositorio separa por checkpoints tres variantes de perdida sobre los mismos datos, lo que permite reproducir experimentos de desequilibrio de clases en una tarea de cinco clases.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre el corte fijo de 1216 filas del test de arsarcasm-v2 (945 filas msa, 77,7%):

| Variante (loss) | Exactitud antes | Exactitud despues | Delta frente al suelo 0,7771 | Indices emitidos | msa recall | egyptian | gulf | levantine | maghrebi |
|---|---|---|---|---|---|---|---|---|---|
| weighted | 0,1069 | 0,5444 | -0,2327 | 3 | 0,571 | 0,6 | 0,364 | 0,0 | 0,0 |

El suelo (floor) es un predictor constante que responde msa en todas las filas y obtiene 0,7771 de exactitud. No se ha medido ningun modelo competidor sobre las mismas 1216 filas; el autor advierte explicitamente de que ninguna afirmacion de superioridad frente a otros modelos esta respaldada por estos datos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; no se publica el numero de parametros ni el tamano de los pesos (el repositorio figura con 0,0 GB).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la model card solo menciona el uso del builder y tokenizer propios del modelo.
- Latencia y throughput estimados: no disponible.
- Nota: el licenciamiento propietario requiere autorizacion previa por escrito del titular para copiar, distribuir o usar el repositorio, lo que condiciona cualquier despliegue en produccion.

## Comparativa con modelos similares

| Aspecto | MR-EX dialect-ce (esta ficha) | Predictor mayoritario (suelo msa) | Modelos competidores en la misma tarea |
|---|---|---|---|
| Parametros | no disponible | no aplica | no disponible |
| Contexto | no disponible | no aplica | no disponible |
| Exactitud en el corte de 1216 filas | 0,5444 | 0,7771 | no medida |
| Recall maghrebi / levantine | 0,0 / 0,0 | 0,0 / 0,0 | no medido |
| Licencia | propietaria, todos los derechos reservados | no aplica | no disponible |
| Disponibilidad | en el repositorio de Hugging Face del autor, con licencia restrictiva | no aplica | no disponible |

No se proporcionan datos de ningun otro modelo de clasificacion de dialecto que pueda servir de referencia cuantitativa; el propio autor indica que la barra de comparacion no esta medida.

## Limitaciones y advertencias
- La exactitud global esta dominada por la clase msa (77,7% del corte), de modo que 0,5444 queda por debajo del suelo constante de 0,7771; la variante ponderada mejora el recall de dialectos a costa de la precision mayoritaria.
- Recall nulo en levantine y maghrebi y bajo en gulf (0,364): en la practica el modelo no discrimina esas dos clases en el corte evaluado.
- El corte de evaluacion es fijo y de 1216 filas; no hay resultados sobre otros conjuntos ni validacion cruzada reportada.
- No hay calibracion ni ensamblado; las probabilidades de la cabeza de dialecto no estan calibradas.
- No se han medido modelos competidores sobre las mismas filas, por lo que no hay evidencia de rendimiento relativo.
- Sesgos y desequilibrios de datos: el entrenamiento y la evaluacion usan exclusivamente arsarcasm-v2, con fuerte predominio de msa y preponderancia egipcia entre los dialectos.
- Riesgo de alucinacion: no aplicable a una tarea de clasificacion de etiquetas fijas, pero no hay datos de comportamiento fuera de dominio.
- Licencia propietaria: prohibido copiar, modificar, publicar, distribuir o usar el repositorio en cualquier forma sin permiso previo por escrito; derecho aplicable egipcio y jurisdiccion exclusiva de los tribunales de El Cairo.
- El repositorio figura con tamano 0,0 GB y cero descargas, por lo que la disponibilidad real de los pesos no esta confirmada en la informacion proporcionada.
- Los componentes de terceros citados (PyTorch, Redis, Neo4j, facebook/m2m100_418M, microsoft/Phi-3-mini-128k-instruct, Habibi-TTS) se rigen por sus propias licencias y se descargan en aprovisionamiento, no se incluyen en el repositorio.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/MR-EX-trained-mrex-sovereign-small-dialect-ce-s1-retrained-20261227
- Contacto para permisos de licencia: info@exclusivemoviess.com
- Dataset arsarcasm-v2: no se proporciona enlace en la informacion disponible
- Paper o blog adicional: no disponible
- Demo: no disponible
