# AdityaKhowal/Inkling-2-Mini-Base-Polytopia

## Resumen

Inkling 2 Mini Base Polytopia es un conjunto de parches de pesos (model delta) sobre el modelo base thinkingmachines/Inkling-2-Mini-Base, publicado por el usuario AdityaKhowal en Hugging Face. No se trata de un checkpoint independiente, sino de dos actualizaciones nativas de pesos (01-parent.safetensors y 02-policy.safetensors) junto con una tabla de puntuaciones exportada (policy.json) que permiten jugar a Polytopia en mapas Lakes de 14×14 en modo Perfection. El modelo base es una arquitectura de mezcla de expertos (MoE) segun las etiquetas del repositorio.

El problema que resuelve es acotado y especifico: dotar a un modelo de lenguaje de la capacidad de puntuar y seleccionar movimientos legales en un juego de estrategia por turnos, mediante un encoder explicito de movimientos legales y un ajuste supervisado de descripciones de jugadas puntuadas manualmente, combinado con recompensas de juego. La relevancia es principalmente metodologica: demuestra que un ajuste fino selectivo de un subconjunto de proyecciones de expertos (32 down projections en la capa 23 y dos filas de salida) puede producir una mejora medible en la tasa de victoria frente al oponente integrado del juego.

El repositorio es muy pequeno (0,4 GB), tiene cero descargas y cero likes en el momento de la consulta, y no incluye informacion sobre licencia, idiomas ni pipeline. La model card es transparente sobre el alcance: no mide el modelo base sin modificar y advierte que los cambios en representacion del tablero, etiquetas de estrategia y pesos se evaluaron conjuntamente, por lo que no es posible atribuir la mejora a un unico factor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun etiquetas; modelo base transformer con routing de expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los parches se aplican en FP32 de forma aditiva) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (parches de delta) y JSON (policy.json) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos (MoE) de la familia Inkling 2 Mini de Thinking Machines, segun las etiquetas del repositorio. El ajuste publicado no reentrena el modelo completo: la actualizacion final ajusta 32 down projections de expertos existentes en la capa 23 y dos filas de la matriz de salida. Las capas anteriores y el routing de expertos permanecen fijos en esta actualizacion. El entrenamiento combino recompensas de juego con ajuste supervisado de descripciones de movimientos puntuadas manualmente, y enseno preferencias por mejoras (upgrades), despliegue de unidades y ahorro de estrellas para investigacion.

La inferencia requiere un cargador personalizado compatible con los parches nativos; no es un checkpoint estandar de Transformers. El flujo es: aplicar primero el parche padre (01-parent.safetensors), que contiene cuatro deltas de proyeccion, la query de salida, convolucion, normalizacion y filas de salida; despues el parche final (02-policy.safetensors), con los deltas de proyeccion relativos al padre mas normalizacion y filas de salida. Los deltas FP32 se suman de forma aditiva a las salidas de proyeccion de los expertos correspondientes, y para el resto de tensores se usan los ultimos valores suministrados, reemplazando solo las filas A/B indicadas de la matriz de salida. Para rankear movimientos ya codificados se suman los valores de los fragmentos coincidentes en la tabla de puntuaciones (1.569 fragmentos cacheados); en movimientos con marco espacial se anade cada puntuacion de vecino ponderada menos la puntuacion del centro ponderada de forma correspondiente, y se selecciona el primer maximo entre los movimientos legales. La tabla exportada permite puntuar sin reejecutar el decodificador.

## Capacidades

- Seleccion de movimientos legales en Polytopia sobre mapas Lakes de 14×14 en modo Perfection.
- Puntuacion de descripciones de movimientos ya codificadas mediante tabla de fragmentos cacheada, sin reejecutar el decodificador.
- Razonamiento espacial limitado: incorporacion de puntuaciones de vecinos ponderadas en movimientos con marco espacial.
- Preferencias estrategicas aprendidas: mejoras, despliegue de unidades y ahorro de estrellas para investigacion.
- No soporta tool calling ni function calling segun la informacion disponible.
- No se documentan capacidades de agentes multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles (el modelo esta especializado en un juego, no en texto general).
- No es un modelo de proposito general: no se documenta generacion de texto libre, codigo ni matematicas.

## Casos de uso

- Investigacion en aprendizaje por refuerzo aplicado a juegos: el parche sirve como punto de partida reproducible para estudiar como un ajuste selectivo de expertos en una sola capa afecta a la politica de juego, con resultados y semillas publicados en results.csv.
- Evaluacion de metodos de model delta: util para comparar tecnicas de parcheo aditivo de pesos frente a reentrenamiento completo, dado que el repositorio separa explicitamente parche padre y parche final con checksums.
- Benchmark de agentes de juego en entornos por turnos: el modelo puede integrarse como oponente o como politica de referencia en un host de juego que implemente el encoder de tablero y el protocolo de Polytopia.
- Estudio de puntuacion sin decodificador: la tabla de 1.569 fragmentos cacheados permite experimentar con heuristicas de ranking de movimientos a bajo coste computacional, sin cargar el modelo completo.
- Analisis de estrategia asistida: las preferencias aprendidas (upgrades, despliegue, ahorro de estrellas) pueden extraerse y compararse con heuristicas humanas en estudios de comportamiento estrategico.
- Reproduccion de resultados academicos: los intervalos bootstrap y los recuentos por dificultad permiten replicar el analisis estadistico del autor sobre las mismas semillas y asientos.
- Prototipado de cargadores personalizados: el repositorio documenta el orden de aplicacion de parches, checksums y sustitucion de filas, lo que lo convierte en un caso de prueba para herramientas de carga de deltas nativos.

## Benchmarks y rendimiento

Resultados publicados por el autor contra el oponente integrado del juego, jugando ambos asientos de inicio en cada mapa. La dificultad Hard fue el test principal.

| Dificultad | Mapas | Victorias | Tasa de victoria |
|---|---:|---:|---:|
| Hard | 120 | 219 / 240 | 91,25% |
| Crazy | 24 | 37 / 48 | 77,1% |
| Easy | 6 | 12 / 12 | 100% |

Los dos paneles de Hard arrojaron 108/120 y 111/120. El intervalo bootstrap del 95% agrupado por mapa es de 87,5% a 94,6%. El jugador entrenado precedente gano 205/240 en los mismos inicios; el nuevo jugador gano 20 y perdio 6, para una ganancia neta de 14. Los chequeos de dificultad menor son exploratorios. Un jugador entrenado anterior gano 71/240 (29,6%) en un conjunto distinto de mapas Hard. Ningun resultado mide el modelo base sin modificar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio solo contiene parches de 0,4 GB, no el checkpoint base completo.
- GPU recomendadas: no disponible para el modelo base; los parches son ligeros y su aplicacion en FP32 no requiere hardware especial.
- Cabe en GPU de consumo: no determinado; depende del modelo base Inkling 2 Mini, cuyas especificaciones no se detallan en la informacion proporcionada.
- Opciones de despliegue: no se soporta vLLM, llama.cpp, Ollama ni TGI de forma estandar; requiere un cargador personalizado compatible con parches nativos, ademas del encoder de tablero y el host del juego.
- Latencia y throughput: no disponibles. La puntuacion mediante tabla de fragmentos cacheada evita reejecutar el decodificador, lo que reduce el coste frente a inferencia completa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Base Polytopia (este) | no disponible | no disponible | 91,25% en Hard (240 partidas) | no disponible | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini-Base | no disponible | no disponible | no disponible (sin medicion publicada) | no disponible | Hugging Face |
| Otros agentes para Polytopia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un checkpoint independiente: requiere el modelo base Inkling 2 Mini y un cargador personalizado; no funciona con Transformers estandar.
- El alcance esta restringido a Polytopia, mapas Lakes de 14×14 y modo Perfection; no se documenta generalizacion a otros mapas, modos o juegos.
- La evaluacion no mide el modelo base sin modificar, por lo que la mejora absoluta atribuible a los pesos no puede aislarse.
- Los cambios en representacion del tablero, etiquetas de estrategia y pesos se evaluaron conjuntamente; no hay ablaciones publicadas.
- Los resultados en dificultades Crazy y Easy son exploratorios y con muestras pequenas (24 y 6 mapas).
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion.
- Sesgos conocidos: no documentados; las preferencias aprendidas (upgrades, despliegue, ahorro de estrellas) pueden reflejar heuristicas del autor y no estrategias optimas.
- Riesgo de alucinacion: no aplica en el sentido de texto libre, pero el ranking por tabla de fragmentos puede seleccionar movimientos suboptimos si la descripcion codificada no cubre la situacion de tablero.
- Idiomas no disponibles; el modelo no esta orientado a tareas de lenguaje natural.
- Repositorio sin descargas ni likes y con fecha de creacion en 2026, lo que limita la validacion comunitaria.
- La tabla de puntuaciones cacheada (1.569 fragmentos) es una exportacion de inferencia; su cobertura fuera de las situaciones entrenadas no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdityaKhowal/Inkling-2-Mini-Base-Polytopia
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Resultados de partidas (results.csv): https://huggingface.co/AdityaKhowal/Inkling-2-Mini-Base-Polytopia/blob/main/results.csv
- Parche padre (01-parent.safetensors): https://huggingface.co/AdityaKhowal/Inkling-2-Mini-Base-Polytopia/blob/main/01-parent.safetensors
- Parche final (02-policy.safetensors): https://huggingface.co/AdityaKhowal/Inkling-2-Mini-Base-Polytopia/blob/main/02-policy.safetensors
- Especificacion de politica (policy.json): https://huggingface.co/AdityaKhowal/Inkling-2-Mini-Base-Polytopia/blob/main/policy.json
