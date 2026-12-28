# alinalabaz/microduck-tug-rating-v166

## Resumen

`alinalabaz/microduck-tug-rating-v166` es una política de control para el escenario Tug of War del simulador Microduck Arena, un entorno de robótica publicado por Pollen Robotics en Hugging Face Spaces. El modelo no es un modelo de lenguaje: es una red neuronal de política entrenada para competir en el juego de simulación de tira y afloja, y su autor la describe explícitamente como una entrada de clasificación ("rating") del ranking diario de la arena, no como un controlador válido para un robot físico.

La ficha corresponde a una actualización diaria del 2026-12-28. El modelo es un remix que combina las cintas de combate ("bouts") de la semilla 4 tomadas de la variante `tug-r1078 search remix` de jrubiosainz con la red subyacente de `tug-rating-v165` de alinalabaz. La puntuación declarada es de 169,722797 cm, frente a los 169,722655 cm de su versión inmediatamente anterior y los 169,722782 cm del líder en el momento de la construcción.

El interés técnico radica en su cadena de ascendencia: más de cien fusiones sucesivas (`base_model_relation: merge`) sobre políticas entrenadas con aprendizaje por refuerzo, con mejoras incrementales de búsqueda local en el orden de 0,00000 a 0,0004 cm por paso. Es un ejemplo de optimización de precisión extrema sobre un benchmark de simulación de robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal para simulacion robotica (topologia no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica: modelo de control, no de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0.0 GB |
| Puntuacion de rating | 169,722797 cm |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-28 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (numero de capas, dimensiones, funciones de activacion ni tipo de red). Si se sabe que la red subyacente es identica, respuesta por respuesta, a la de `tug-rating-v165`, por lo que los cambios de esta version se concentran en las cintas de combate de las rondas de rating de la semilla 4, que arrancan desde la variante `tug-r1078 search remix` de jrubiosainz.

Para las pruebas de copa (cup bouts), el autor indica que la politica fue afinada mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14` con su ultima capa reajustada. Las etapas posteriores de la cadena combinan mejoras de busqueda local del propio autor y de DenRakEiw, cada uno partiendo de las grabaciones publicadas del otro, con ganancias de entre 0,00000 y 0,0004 cm por iteracion. La model card conecta la linea de `tug-rating-v7` a `tug-rating-v19` como el primer tramo de esa cadena, aunque el texto se corta antes de completar la descripcion.

## Capacidades

- Control de politica para el escenario Tug of War del simulador Microduck Arena (entorno de robótica de Pollen Robotics).
- Participacion en rondas de clasificacion ("rating bouts") de la arena, con cintas de combate heredadas de la semilla 4.
- Participacion en rondas de copa ("cup bouts"), donde la red subyacente reproduce el comportamiento de `tug-rating-v165`.
- Fusion de linajes: el repositorio declara relacion `merge` sobre más de cien modelos base.
- Distribucion en formato ONNX para inferencia en el entorno de la arena.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Evaluacion en Microduck Arena: cargar el modelo como entrada de la arena de Tug of War para obtener una puntuacion de rating de referencia (169,722797 cm) y comparar politicas.
- Investigacion sobre optimizacion de politicas RL: utilizar la cadena de fusiones y las ganancias por iteracion (0,00000 a 0,0004 cm) como caso de estudio de busqueda local de alta precision en entornos simulados.
- Reproduccion de experimentos: reproducir las rondas de clasificacion de la semilla 4 partiendo de las cintas de `tug-r1078 search remix`.
- Benchmarking de entornos de simulacion: medir la sensibilidad de la puntuacion de la arena ante cambios minimos en la politica (diferencias del orden de 1e-4 cm entre versiones consecutivas).
- Docencia sobre linajes de modelos fusionados: ilustrar un caso extremo de `base_model` con relacion `merge` y mas de 100 ascendientes declarados.
- Validacion de pipelines ONNX para politicas de control: comprobar la carga e inferencia de pesos ONNX en el framework `microduck`.

## Benchmarks y rendimiento

La model card proporciona unicamente la puntuacion de rating del propio autor y comparaciones internas, no benchmarks estandar (MMLU, HumanEval, GSM8K u otros equivalentes de robótica):

| Metrica | Valor |
|---|---|
| Rating `tug-rating-v166` | 169,722797 cm |
| Rating `tug-rating-v165` (version anterior del autor) | 169,722655 cm |
| Rating `jrubiosainz/tug-r1078 search remix` (lider al construir) | 169,722782 cm |
| Ganancia de busqueda local por iteracion | 0,00000 a 0,0004 cm |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repositorio figura como 0.0 GB y no se declaran parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el peso del repositorio es nulo, lo que sugiere que no hay artefactos de pesos publicados en este momento.
- Opciones de despliegue: formato ONNX con la libreria `microduck`; uso previsto en el entorno de Microduck Arena.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Licencia | Notas |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v166` | Politica de rating | 169,722797 | no disponible | Red de `tug-rating-v165`; cintas de semilla 4 de `r1078 search remix` |
| `alinalabaz/microduck-tug-rating-v165` | Politica de rating | 169,722655 | no disponible | Version anterior del autor |
| `jrubiosainz/microduck-tug-r1078-291c0550` (search remix) | Politica de rating | 169,722782 | no disponible | Lider de la clasificacion en el momento de construccion |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica de copa | no disponible | no disponible | Base del RL de copa; derivada de `songkran-duck-tug14` |
| `DenRakEiw/microduck-songkran-duck-tug14` | Politica de copa | no disponible | no disponible | Ajuste de ultima capa sobre `songkran-duck-tug14` |

## Limitaciones y advertencias

- Solo para simulacion: la model card advierte expresamente de que no es un controlador para un robot real.
- Las diferencias de rating entre versiones consecutivas son del orden de 1e-4 cm, lo que exige cautela al atribuir mejoras a cambios concretos.
- No se declara licencia, por lo que el uso comercial queda sin autorizacion explicita.
- No se declara informacion sobre sesgos, datos de entrenamiento ni composicion del dataset.
- No hay artefactos de pesos publicados (tamano del repositorio 0.0 GB, 0 descargas), lo que impide verificacion independiente del contenido.
- La puntuacion de rating es relativa al campo de la arena y a la fecha de evaluacion; no es una medida absoluta de calidad de control.
- El texto de la model card esta truncado, por lo que parte de la descripcion de la cadena de entrenamiento y del tramo `tug-rating-v7` a `tug-rating-v19` no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v166
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base del RL de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base `songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Lider citado en la model card: https://huggingface.co/jrubiosainz/microduck-tug-r1078-291c0550
- Version anterior del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v165
