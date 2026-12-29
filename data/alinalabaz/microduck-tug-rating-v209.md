# alinalabaz/microduck-tug-rating-v209

## Resumen

`microduck-tug-rating-v209` es una política de control para el juego Tug of War de la Microduck Arena, un entorno de simulación de robótica publicado por Pollen Robotics. Lo desarrolla el usuario de Hugging Face alinalabaz y se distribuye en formato ONNX dentro de la librería `microduck`, con pipeline declarado `robotics`. No es una red de lenguaje general: es un controlador entrenado por refuerzo que genera acciones de movimiento para un robot simulado que tira de una cuerda.

El modelo es un remix: su red neuronal subyacente procede íntegramente de la entrega anterior del autor, `tug-rating-v208`, pero los cinco combates de rating que determinan su puntuación se inician ahora desde el remix de búsqueda de jrubiosainz `tug-r1049`, que era el líder en el momento de construirlo. La puntuación declarada es de 169,841108 cm, apenas superior a los 169,841079 de la versión previa y a los 169,841107 del líder anterior, lo que indica que las mejoras marginales en esta cadena de refinamiento ya se miden en ten-thousandths de centímetro.

Su relevancia es acotada y experimental: sirve para permutaciones de búsqueda y remixes dentro de una cadena de iteraciones de la comunidad sobre políticas de bajo nivel para robótica simulada, no para despliegue en robots reales ni para tareas de IA generativa. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño declarado de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control entrenada por RL; red neuronal cuyos detalles no se publican) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red más allá de señalar que se distribuye en ONNX y que el pipeline es `robotics`. El entrenamiento consta de dos capas documentadas: por un lado, una red neuronal afinada mediante aprendizaje por refuerzo contra el conjunto de rivales de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es un reajuste de la última capa de `DenRakEiw/microduck-songkran-duck-tug14`; por otro, una búsqueda local sobre los "bouts" (los combates de calificación) que aporta ganancias sobre las cintas publicadas de jrubiosainz, cuantificadas por el autor en un rango de 0,00000 a 0,0001 cm.

El linaje declarado incluye más de un centenar de modelos base fusionados (`base_model_relation: merge`), lo que refleja una cadena de iteraciones entre varios autores del espacio Microduck Arena (jrubiosainz, rumezhak, DenRakEiw), cada uno partiendo de los registros publicados por el anterior. La ficha explicita que la red subyacente responde exactamente igual que la de `tug-rating-v208`, de modo que la única diferencia funcional está en el punto de partida de los combates de rating. No se documentan datos de entrenamiento en forma de tokens, dataset, ni técnicas como RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Generación de acciones motrices para el robot simulado Microduck en la prueba Tug of War: el modelo produce comandos de movimiento en inferencia con el runtime ONNX.
- Control reactivo de un episodio de tira y afloja contra oponentes del conjunto de la copa.
- Inferencia en modo rating: los cinco combates de calificación pueden ejecutarse partiendo de las cintas de fuente indicadas, con la red respondiendo una a una como en `tug-rating-v208`.
- Compatible con el flujo de la Microduck Arena de Pollen Robotics, que permite enfrentar políticas de distintos autores entre sí.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling: la card es explícita en que no es un controlador para un robot real ni un modelo multimodal.
- No declara capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Calificación de políticas en la Microduck Arena: el modelo permite obtener una puntuación de rating reproducible (169,841108 cm) en cinco combates partiendo del remix de jrubiosainz, útil para comparar remixes de la misma red sin reentrenar.
- Búsqueda local sobre cintas publicadas: los investigadores pueden reproducir las mejoras de 0,00000 a 0,0001 cm que el autor documenta sobre sus propios episodios y extender la búsqueda a nuevos bouts.
- Línea base para aprendizaje por refuerzo: al estar afinado en siete ejecuciones contra el campo de la copa y heredar la red de `tug-rating-v208`, sirve como punto de partida para nuevos ajustes de RL sin reconstruir la política desde cero.
- Benchmarks de motores de inferencia ONNX: el modelo permite medir latencia y coste de la ejecución ONNX de una política pequeña en CPU, GPU o portátil.
- Pruebas de integración de la librería `microduck`: puede usarse como fixture para validar que la librería carga pesos ONNX y produce acciones coherentes en episodios de simulación.
- Reproducción de linaje para auditoría de remixes: la lista de modelos base con relación `merge` permite reconstruir qué políticas contribuyeron a la red y verificar que las cintas de rating proceden de las fuentes declaradas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rating en Microduck Arena Tug of War | 169,841108 cm (seed 4) |
| Rating de `tug-rating-v208` | 169,841079 cm |
| Rating de `jrubiosainz/microduck-tug-r1049` (leader previo) | 169,841107 cm |
| Mejora de búsqueda local sobre cintas de jrubiosainz | 0,00000 a 0,0001 cm |

No se han publicado resultados de benchmark adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño declarado del repositorio es 0,0 GB, por lo que el modelo cabe en cualquier dispositivo que ejecute ONNX Runtime.
- GPU recomendadas: no disponibles. La etiqueta `rocm` en algunos de los modelos base sugiere ejecuciones previas en GPUs AMD.
- Cabe en GPU de consumo: sí, dado el tamaño nulo declarado y el formato ONNX; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime para inferencia; la librería `microduck` para integrar la política en episodios de simulación; el flujo de la Microduck Arena para enfrentarla contra otras políticas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de control.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Relacion con este modelo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/tug-rating-v208` | Política Microduck | 169,841079 | Red subyacente idéntica; rating anterior | no disponible | Hub |
| `jrubiosainz/microduck-tug-r1049` | Política Microduck | 169,841107 | Fuente de los bouts de rating seed 4 | no disponible | Hub |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política Microduck | no disponible | Punto de partida de las siete ejecuciones de RL | no disponible | Hub |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política Microduck | no disponible | Base del modelo de rumezhak | no disponible | Hub |

## Limitaciones y advertencias

- Ámbito restringido a simulación: la card declara explícitamente "Simulation only" y "Not a controller for a real robot"; su uso en robótica física no está soportado ni validado.
- Los bout de generación de texto no son aplicables: no es un modelo de lenguaje y no tiene cabida en tareas de IA generativa.
- Dependencia de la cadena de remixes: el resultado de rating depende de las cintas de fuente concretas de seed 4 (`tug-r1049 search remix`); fuera de ese escenario la card no garantiza el mismo comportamiento.
- Licencia no declarada: no se puede asumir permiso de uso comercial ni condiciones de redistribución; cualquier despliegue productivo requiere contactar con el autor.
- Repositorio vacío en el momento de la consulta (0 descargas, 0 likes, 0,0 GB): no hay evidencia externa de que los pesos estén disponibles ni de reproducibilidad.
- Diferencia mínima frente a versiones previas: la mejora sobre `tug-rating-v208` es de 0,000029 cm, lo que puede quedar por debajo del ruido de la simulación y debe interpretarse con cautela.
- Sin datos de sesgos, alucinación o limitaciones idiomáticas aplicables a una política de control, pero tampoco hay evaluación de robustez frente a perturbaciones del entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v209
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelos base de jrubiosainz (cadena de rating): https://huggingface.co/jrubiosainz/microduck-tug-r1489-a8cb146b
