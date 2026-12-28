# alinalabaz/microduck-tug-rating-v170

## Resumen

`microduck-tug-rating-v170` es una política de control entrenada para la competición de robótica simulada Microduck Arena, concretamente para la prueba de "Tug of War" (tirar de la cuerda). Lo publica el usuario `alinalabaz` en Hugging Face y forma parte de una cadena extensa de derivaciones y fusiones de políticas anteriores (`tug-r296` hasta `tug-r1104`, además de variantes de `jrubiosainz`, `rumezhak` y `DenRakEiw`).

El modelo es explícitamente una entrada de arena, no un controlador para un robot real. La model card indica que la red subyacente es idéntica a la de `tug-rating-v169` ("answer for answer"), y que la diferencia principal es el origen de los combates de rating: los bouts del seed 4 parten del `tug-r1104 search remix` de `jrubiosainz`. La puntuación de rating declarada es de 169,723324 cm, frente a 169,723158 cm de `tug-rating-v169` y 169,723319 cm del líder `tug-r1104 search remix`.

La relevancia es acotada: se trata de un artefacto de investigación en RL aplicado a locomoción y manipulación robótica simulada, distribuido en formato ONNX y con la librería `microduck`. No hay información pública sobre arquitectura, parámetros ni datos de entrenamiento más allá de lo que describe la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en formato ONNX; librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Tamano del repo | 0,0 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-28 |
| Modelo base | fusion (`merge`) de decenas de políticas `microduck-tug-*` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red. Por los tags (`microduck-policy`, `microduck-arena`, `onnx`, `robotics`) y por el contexto de la model card, se trata de una política de control entrenada mediante aprendizaje por refuerzo para la simulación Tug of War de Microduck Arena. El archivo se distribuye en ONNX y se carga con la librería `microduck`.

El entrenamiento descrito en la model card combina dos componentes. Por un lado, la red de la variante de copa ("cup bout") se obtuvo mediante RL contra el campo de copa en siete ejecuciones sucesivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`. Por otro lado, los cinco combates de rating ("rating bouts") parten de combates publicados por `jrubiosainz` y fueron mejorados de forma iterativa por búsqueda local del autor y de `DenRakEiw`, con ganancias declaradas de entre 0,00000 y 0,0004 cm sobre la fuente de cada bout. La model card indica que, en un combate de copa, este archivo se comporta exactamente igual que `tug-rating-v169`.

## Capacidades

- Control de una política para la prueba Tug of War de Microduck Arena en entorno simulado.
- Inferencia en formato ONNX mediante la librería `microduck`.
- Comportamiento en combates de copa idéntico al de `tug-rating-v169` (misma red subyacente).
- Combates de rating con origen documentado por bout en la model card.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- No tiene capacidades multilingües ni de visión o audio.
- Uso declarado exclusivamente en simulación; no es un controlador para un robot real.

## Casos de uso

- Evaluación comparativa en Microduck Arena: el modelo se inscribe como entrada en la prueba Tug of War y se enfrenta a otras políticas del espacio `pollen-robotics/microduck-arena` para obtener una puntuación de rating reproducible.
- Investigación en aprendizaje por refuerzo aplicado a control motor: sirve como punto de partida o referencia para estudiar cadenas de mejora iterativa (búsqueda local sobre políticas publicadas) en tareas de tracción y locomoción simulada.
- Reproducción de experimentos de fusión de políticas: al ser un `merge` de decenas de políticas base, permite analizar cómo se acumulan mejoras marginales (del orden de 0,0001 a 0,0004 cm) a lo largo de una cadena de derivaciones.
- Benchmark interno de pipelines de RL: útil para validar infraestructura de entrenamiento y evaluación en simulación antes de escalar a tareas de mayor complejidad.
- Estudio de linaje de modelos: la lista extensa de `base_model` y las notas de la model card permiten reconstruir el historial de mejoras y comparar variantes (`tug-rating-v169` frente a `tug-rating-v170`).
- Docencia y divulgación sobre RL en robótica: ejemplo compacto y de bajo coste computacional para ilustrar el ciclo publicar-evaluar-mejorar en un entorno de arena.

## Benchmarks y rendimiento

La model card proporciona únicamente la puntuación de rating de la arena, sin tablas de benchmarks estándar (MMLU, HumanEval, GSM8K u otros, que no aplican a este tipo de modelo).

| Metrica | Valor |
|---|---|
| Rating Tug of War (este modelo) | 169,723324 cm |
| Rating de `tug-rating-v169` | 169,723158 cm |
| Rating de `jrubiosainz/tug-r1104 search remix` (lider al construir) | 169,723319 cm |
| Ganancia de busqueda local por bout | 0,00000 a 0,0004 cm |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo es de 0,0 GB y se distribuye en ONNX, por lo que la huella es muy reducida.
- GPU recomendadas: no disponible; al tratarse de una política de control simulada en ONNX, es previsible que funcione en CPU y en GPU de gama baja, pero no hay datos publicados.
- Cabe en GPU de consumo: presumiblemente si, dado el tamano minimo del artefacto, aunque no se especifica.
- Opciones de despliegue: librería `microduck` con runtime ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v170` | Politica RL (ONNX) | 169,723324 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v169` | Politica RL (ONNX) | 169,723158 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r1104` (search remix) | Politica RL | 169,723319 cm | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica RL | no disponible | no disponible | Hugging Face |

Las diferencias de rating entre las variantes son del orden de 10^-4 cm, por lo que la comparativa debe interpretarse como una cadena de mejoras marginales dentro de la misma familia de políticas, no como modelos de categorías distintas.

## Limitaciones y advertencias

- La model card advierte explicitamente: "Simulation only" y "Not a controller for a real robot". No debe transferirse a hardware fisico sin validacion adicional.
- La red subyacente es identica a la de `tug-rating-v169`; la mejora respecto a esa version es marginal y proviene del origen de los combates de rating, no de cambios en la politica de copa.
- No se dispone de informacion sobre licencia, lo que impide confirmar si el uso comercial esta permitido.
- No hay datos publicados sobre sesgos, alucinacion, contexto o idiomas porque no es un modelo de lenguaje; esas categorias no aplican.
- El repositorio tiene 0 descargas y 0 likes, y el tamano declarado es de 0,0 GB, lo que sugiere un artefacto muy pequeno o posiblemente incompleto en el momento de la consulta.
- La cadena de modelos base es muy extensa y la model card indica que el Hub limita a 100 entradas `base_model`, por lo que el linaje completo solo puede reconstruirse consultando las fichas de entradas anteriores.
- El rating de la arena es una metrica especifica de la simulacion Tug of War y no es comparable con benchmarks de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v170
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base destacado: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
