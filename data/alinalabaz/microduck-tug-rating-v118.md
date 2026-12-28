# alinalabaz/microduck-tug-rating-v118

## Resumen

`alinalabaz/microduck-tug-rating-v118` es una entrada para la competición Tug of War de la Microduck Arena, un entorno de simulación gestionado por el espacio de Hugging Face de Pollen Robotics. El modelo es una política de control entrenada para el juego de tirar de la cuerda entre patos simulados, no un controlador para un robot real. Lo publica el usuario `alinalabaz` y pertenece a la familia de modelos `microduck`, con pipeline declarado `robotics` y librería `microduck`.

Técnicamente, la ficha se presenta como un remix de `tug-rating-v117` en el que solo cambian las cintas de rating: la red subyacente es idéntica "respuesta por respuesta", según la model card. La política de la red se obtuvo por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`. La relevancia es acotada al ecosistema de la arena y a la investigación en políticas de control jugadas en simulación.

El dato numérico destacado es el rating de 169,196219 cm en la liga de rating, ligeramente superior al de su predecesor `tug-rating-v117` (169,196204 cm) y muy cercano al del líder en el momento de la construcción, `jrubiosainz/microduck-tug-r744-search-remix` (169,196216 cm). El repositorio ocupa 0,0 GB, el modelo tiene 0 descargas y 0 likes, y la model card no documenta arquitectura de red, número de parámetros, contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación; red de `tug-rating-v117` reutilizada sin cambios) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona formato ONNX en las etiquetas, sin detallar cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (según etiqueta `onnx`; no se detalla variante ni cuantización) |

Otros metadatos relevantes: ID `alinalabaz/microduck-tug-rating-v118`, librería `microduck`, pipeline `robotics`, región `us`, creado el 2026-12-28T04:57:39Z y actualizado el 2026-12-28T04:57:43Z. Tamaño del repo: 0,0 GB. Relación con el modelo base: `merge`, con una lista de más de 100 repositorios base encabezada por `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `DenRakEiw/microduck-songkran-duck-tug14`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: no especifica si es un MLP, una política recurrente o un transformer, ni aporta parámetros, capas o tamaño de observación. La única información de entrenamiento explícita es que la política de la red se obtuvo por aprendizaje por refuerzo en siete ejecuciones consecutivas contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, derivada a su vez de `DenRakEiw/microduck-songkran-duck-tug14`. No se documentan volúmenes de datos, composición de trayectorias, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal.

Lo que sí se detalla es el procedimiento de rating. La entrada es un remix de `tug-rating-v117` en el que solo difieren las cintas de rating: la búsqueda local del autor sobre los mismos combates aporta una ganancia de entre 0,00000 y 0,0007 cm según el combate, y la red subyacente es la de `tug-rating-v117` "respuesta por respuesta", de modo que en un combate de copa este archivo se comporta exactamente igual que aquel. Los cinco combates de rating proceden de combates publicados por `jrubiosainz` y han sido mejorados por turnos por la búsqueda local del autor y por la de `DenRakEiw`, cada uno partiendo de las cintas publicadas por el otro. La lista de `base_model` del encabezado está limitada a 100 entradas por el Hub y conserva el linaje de la red, todos los repositorios nombrados en el texto de la card y los pasos más recientes de la cadena de combates.

## Capacidades

- Control de políticas en simulación para el juego Tug of War de la Microduck Arena, con pipeline declarado `robotics`.
- Participación en combates de copa con el mismo comportamiento que `tug-rating-v117`, según declara el autor.
- Participación en la liga de rating con un rating de 169,196219 cm.
- Formato de pesos ONNX, coherente con la etiqueta `onnx` y con la librería `microduck`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni multilingüismo.
- No se documenta ningún modo especial de inferencia (por ejemplo, modo de pensamiento) ni etiquetas think.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: cargar el archivo como entrada de la arena y enfrentarlo a las políticas publicadas para obtener una medida de rating reproducible en cm.
- Investigación en búsqueda local sobre políticas de control: usar la entrada como punto de partida para aplicar búsqueda local sobre las cintas de rating, replicando el procedimiento descrito (ganancias de 0,00000 a 0,0007 cm por combate).
- Estudio de remixes y linajes de modelos: analizar la cadena de derivaciones (`tug-cup7-rocm`, `songkran-duck-tug14`, `tug-cup7-tug14-search-own`, `tug-rating-v117`) para trazar cómo evoluciona el rating a lo largo de fusiones y remixes.
- Reproducción de combates de copa: verificar experimentalmente la afirmación de que la red es idéntica a la de `tug-rating-v117` ejecutando los mismos combates en ambos archivos.
- Integración en pipelines de simulación con librería `microduck`: desplegar el modelo en un entorno de simulación que consuma políticas en ONNX para ejecutar combates automatizados.
- Referencia para comparativas de rating: usar el valor 169,196219 cm como línea base frente a `tug-rating-v117` (169,196204 cm) y `microduck-tug-r744-search-remix` (169,196216 cm).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el rating de la liga, que se recoge en la tabla siguiente junto con los valores citados en la model card.

| Metrica | microduck-tug-rating-v118 | microduck-tug-rating-v117 | microduck-tug-r744-search-remix |
|---|---|---|---|
| Rating (cm) | 169,196219 | 169,196204 | 169,196216 |
| Ganancia de búsqueda local por combate (cm) | 0,00000 a 0,0007 | no disponible | no disponible |
| Red subyacente | idéntica a `tug-rating-v117` | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card no publica número de parámetros ni tamaño de tensores, y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no disponibles; no se documenta ningún requisito de GPU.
- Viabilidad en GPU de consumo: no disponible; no hay datos de tamaño que permitan confirmarlo.
- Opciones de despliegue: librería `microduck` y formato ONNX según las etiquetas; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de despliegue: el autor indica explícitamente que el modelo es solo para simulación y que no es un controlador para un robot real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (rating, cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v118 | no disponible | no disponible | 169,196219 | no disponible | Hub de Hugging Face (0 descargas, 0 likes) |
| alinalabaz/microduck-tug-rating-v117 | no disponible | no disponible | 169,196204 | no disponible | Hub de Hugging Face (referenciado en la card) |
| jrubiosainz/microduck-tug-r744-search-remix | no disponible | no disponible | 169,196216 | no disponible | Hub de Hugging Face (líder al construir la entrada) |
| rumezhak/microduck-tug-cup7-tug14-search-own | no disponible | no disponible | no disponible | no disponible | Hub de Hugging Face (modelo base de la política de copa) |

Las diferencias de rating entre las tres entradas de `alinalabaz`/`jrubiosainz` citadas son del orden de 0,000005 a 0,000015 cm, dentro del margen de ganancia de la búsqueda local declarada (hasta 0,0007 cm).

## Limitaciones y advertencias

- El autor advierte de que el modelo es solo para simulación ("Simulation only") y que no es un controlador para un robot real.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial ni bajo qué condiciones.
- Idiomas no disponibles: no aplica a este tipo de política, pero el campo está vacío en los metadatos.
- La model card no documenta arquitectura, parámetros, contexto ni composición de datos de entrenamiento, por lo que no es posible auditar el comportamiento de la red.
- La lista de `base_model` está truncada a 100 entradas por el límite del Hub; el linaje completo no es visible en esta ficha.
- La afirmación de que la red es idéntica a la de `tug-rating-v117` proviene del autor y no está verificada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, sin señales de uso o validación por terceros.
- No se documentan sesgos ni riesgo de alucinación, dado que no es un modelo de lenguaje generativo; las advertencias se centran en la ausencia de documentación técnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v118
- Espacio Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de la política de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la política de copa (DenRakEiw): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entrada líder citada: https://huggingface.co/jrubiosainz/microduck-tug-r744-search-remix (referenciada como "r744 search remix"; la URL no aparece literal en la información proporcionada)
- Predecesor citado: `tug-rating-v117` (referenciado en la card; no se proporciona URL)
- No se proporcionan papers, blogs, repositorios de código ni demos adicionales en la información disponible.
