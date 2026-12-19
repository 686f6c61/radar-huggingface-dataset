# AJ0015/inkling-2-mini-looped-lens

## Resumen

inkling-2-mini-looped-lens es un conjunto de lentes de interpretabilidad (lenses) entrenadas sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario AJ0015 en Hugging Face bajo licencia MIT. No es un modelo de lenguaje en si mismo, sino un paquete de artefactos de interpretabilidad mecanistica desarrollados para el Looped Lens Challenge de NDIF (https://ndif.us/looped-lens-challenge/). El repositorio ocupa aproximadamente 0,1 GB y contiene varios ficheros safetensors con mapas de baja dimension y tablas de estados.

El contenido se organiza en varias entradas del desafio: una lente de baja dimension (low-rank lens) que lee el estado de entrada de la parte MoE en cada visita de capa y lo decodifica con el norm final y el unembedding del modelo; mapas run-on que reescriben el estado en las visitas de capa 34, 36, 38, 39 y 40; y tres entradas de la fase 2 (correcciones de rango 16 en las visitas 36 y 43-47, una tabla de estados de palabras para tokens de imagen y lectores especializados para tokens numericos). Todos los artefactos se entrenaron con datos propios del autor, sin usar preguntas del desafio ni de WorkspaceBench.

La relevancia de este repositorio es metodologica: documenta tecnicas de lectura del estado interno de un transformer con capas en bucle (looped layers) y MoE, incluyendo advertencias honestas sobre las limitaciones de las lentes run-on y sobre el escaso valor predictivo real de algunas correcciones entrenadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefactos de interpretabilidad sobre el modelo base thinkingmachines/Inkling-2-Mini (transformer con capas en bucle y componentes MoE, segun la model card) |
| Parametros totales | No disponible (el repositorio contiene lentes y tablas, no pesos del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los ficheros son float32) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

Detalle de los ficheros principales:

| Fichero | Contenido | Dimensiones |
|---|---|---|
| Lente low-rank | Claves `<shape>.<visit>.<A\|B\|c>`, con `shape` = `chat` o `plain` | No disponible |
| `runon_maps_step*.safetensors` | Mapas run-on para visitas 34, 36, 38, 39 y 40 | `X` [5, 2304, 32], `Y` [5, 32, 2304], `z` [5, 2304] |
| `p2_maps_v1.safetensors` | Correcciones para visitas 12, 24, 36 y 43-47 | `read.N` [2304, 16], `write.N` [16, 2304], `offset.N` [2304] |
| `p4_table_v1.safetensors` | Tabla de estados de palabras para tokens de imagen | `states` [6453, 2304], `word` [6453], `token` [1486] |
| `p8_sums_v1.safetensors` | Lectores para visitas 43-47 | `read.N` [11520, 256], `write.N` [256, 2304], `offset.N` [2304], `scale.N` [1] |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo de lenguaje, sino lentes que leen y, en algunos casos, modifican el estado interno de Inkling-2-Mini. La lente low-rank lee la entrada de la parte MoE de cada visita de capa (`post_attention_layernorm`'s input) en un token, la escala a tamano unitario (z), anade una correccion de baja dimension `z + (z A) B + c` y decodifica con el norm final y el unembedding del propio modelo. Con A, B y c a cero equivale a la logit lens clasica. Se entreno con unas 2.000 preguntas propias (hechos consultados en formato chat; hechos de dos pasos, otros idiomas y palabras mal escritas en texto plano), con la perdida del token de respuesta mas una perdida de cinco opciones contra las opciones incorrectas.

Los mapas run-on sustituyen el estado `h` a la salida de las visitas 34, 36, 38, 39 y 40 (tercera pasada de las capas en bucle) por `h' = rms(h) * (x + (x X) Y + z)` con `x = h / rms(h)`, y dejan que las capas posteriores del modelo operen sobre el estado reescrito. Se entrenaron en NDIF con gradientes a traves de las capas posteriores, dentro de una sesion nnsight por peticion, sobre unas 6.000 preguntas propias con perdida de entropia cruzada sobre cualquier forma de un token de la palabra oculta. La entrada `p2_maps_v1` aplica un mapa de rango 16 mas un offset fijo antes del unembedding, entrenada con 2.057 prompts propios y 150 pasos de 256 filas por visita. La entrada `p4_table_v1` no tiene entrenamiento: compara por similitud coseno el estado de entrada de un token de imagen con 6.453 estados almacenados de 2.000 palabras frecuentes en 5.021 frases de imagen del corpus publico del paper LatentLens (Krojer et al., 2026; frases de Visual Genome). La entrada `p8_sums_v1` entrena lectores con unos 41.000 prompts propios, siete de cada diez aritmeticos, para dar probabilidad al primer paso de una suma.

## Capacidades

- Lectura del estado interno de Inkling-2-Mini en visitas de capa concretas mediante logit lens y lentes de baja dimension.
- Decodificacion de estados en dos formatos de prompt: `chat` (regla de lectura: ultimo "?" del prompt) y `plain` (ultimo token que no sea solo espacios).
- Reescritura controlada del estado en las visitas 34, 36, 38, 39 y 40 mediante mapas run-on de rango 32.
- Correcciones de rango 16 para las visitas 12, 24, 36 y 43-47 (entrada `p2_maps_v1`).
- Identificacion de palabras asociadas a tokens de imagen (parches) mediante busqueda por similitud coseno en una tabla de 1.486 palabras distintas (entrada `p4_table_v1`).
- Lectores especializados para visitas 43-47 que se activan cuando al menos cinco de los diez tokens de la logit lens escriben un numero entero (entrada `p8_sums_v1`).
- No es un modelo generativo: no tiene capacidades de generacion de texto, codigo, tool calling, agentes ni multilingues propias.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: usar la lente low-rank para inspeccionar que representaciones intermedias contiene el modelo en cada visita de capa y comparar con la logit lens clasica.
- Analisis de capas en bucle: aplicar los mapas run-on en las visitas 34, 36, 38, 39 y 40 para estudiar como las capas posteriores procesan un estado reescrito, teniendo en cuenta la advertencia del autor de que un readout run-on no es evidencia de que el estado original contuviera la palabra.
- Evaluacion de tecnicas de lectura: reproducir el protocolo de entrenamiento (preguntas propias, perdidas de respuesta y de cinco opciones) para comparar variantes de lentes sobre el mismo modelo base.
- Analisis de representaciones visuales: con `p4_table_v1`, dado el estado de entrada de un token de imagen, recuperar las diez palabras mas cercanas por similitud coseno; el autor reporta 0,50 de acierto del objeto en el parche frente a 0,07 por azar y 0,18 de la logit lens en su mejor visita.
- Estudio de razonamiento aritmetico: con `p8_sums_v1`, analizar la probabilidad del primer paso de una suma en las visitas 43-47 cuando el modelo esta a punto de escribir un numero.
- Auditoria de metodologias de interpretabilidad: el repositorio incluye un control con objetivos barajados dentro de cada tipo de pregunta que muestra que la correccion de `p2_maps_v1` aprende sobre todo el tipo de palabra esperada y anade poco sobre la lectura de la palabra oculta, util como caso de estudio de validacion.
- Reproduccion de experimentos del Looped Lens Challenge: los ficheros estan etiquetados por entrada (entry 8, entry 9, entry 10) y documentan hiperparametros y tamanos de dataset para replicar o extender el trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente metricas internas de sus lentes:

| Medicion | Resultado | Referencia |
|---|---|---|
| `p4_table_v1`: acierto del objeto en el parche (903 tokens de 63 fotos COCO) | 0,50 | 0,07 por azar; 0,18 logit lens en su mejor visita |
| `p2_maps_v1`: comparacion con la lente inicial en familias no entrenadas | Vota por la palabra oculta mas a menudo en la mayoria de familias y menos en dos | Control con objetivos barajados gana casi lo mismo |
| `p2_maps_v1`: con el estado de otra pregunta | Cae al azar | No disponible |

## Requisitos de hardware

- VRAM para inferencia de las lentes: no disponible de forma explicita; los ficheros son float32 y el repo completo ocupa 0,1 GB, por lo que la memoria de los artefactos es minima.
- La inferencia real requiere cargar el modelo base thinkingmachines/Inkling-2-Mini, cuyos requisitos de VRAM no se detallan en la informacion disponible (las dimensiones de estado de 2304 sugieren un modelo de varios miles de millones de parametros, pero no se confirma).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el entrenamiento de los mapas run-on se realizo en NDIF mediante nnsight, con una sesion por peticion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada otros repositorios de lentes comparables para Inkling-2-Mini ni alternativas equivalentes del Looped Lens Challenge.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde peticiones; solo lee o modifica estados internos del modelo base.
- Advertencia del autor sobre los mapas run-on: una lente run-on cambia lo que el modelo calcula despues de la visita; el readout muestra lo que las capas posteriores hacen con el estado reescrito y, por si solo, no es evidencia de que el estado original contuviera la palabra.
- La entrada `p2_maps_v1` tiene poder predictivo limitado: un control entrenado con objetivos barajados dentro de cada tipo de pregunta gana casi lo mismo, lo que indica que la correccion aprende principalmente el tipo de palabra esperada (por ejemplo, convertir una linea de palabras sobre aritmetica en una linea de numeros) y anade poco sobre la lectura de la palabra oculta.
- La entrada `p4_table_v1` no tiene entrenamiento y depende de la cobertura de la tabla: 2.000 palabras frecuentes y 5.021 frases del corpus de LatentLens; las palabras fuera de esa lista no se recuperan.
- Los conjuntos de entrenamiento son propios del autor y de tamano reducido (2.000, 2.057, 6.000 y 41.000 prompts segun la entrada); no se usaron preguntas del desafio ni de WorkspaceBench, por lo que la generalizacion a otros dominios no esta establecida.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones de uso comercial mas alla de la licencia MIT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AJ0015/inkling-2-mini-looped-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
- Paper de referencia citado en la model card: LatentLens, Krojer et al., 2026 (sin enlace disponible)
