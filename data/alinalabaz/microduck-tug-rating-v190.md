# alinalabaz/microduck-tug-rating-v190

## Resumen

`alinalabaz/microduck-tug-rating-v190` es un modelo de política para robótica (pipeline `robotics`) publicado por el usuario alinalabaz en Hugging Face el 29 de diciembre de 2026. Se trata de una entrada para la competición de Tug of War de la Microduck Arena, un espacio de simulación gestionado por el ecosistema Microduck de Pollen Robotics. El modelo está pensado exclusivamente para simulación y el propio autor advierte de que no es un controlador para un robot real.

La ficha corresponde a un "rating refresh" (remix de la versión `tug-rating-v189`). La única diferencia con la versión previa son las "rating tapes" (los registros de combates de evaluación): el autor ha añadido más resultados de su búsqueda local sobre los mismos combates. La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v189`, por lo que en un combate de copa se comporta exactamente igual. La puntuación de rating declarada es 169,726655 cm, apenas unas centésimas por encima de su versión anterior.

La relevancia de este modelo es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino una política entrenada mediante aprendizaje por refuerzo para una competición de simulación muy concreta. La información pública disponible no incluye arquitectura de red, número de parámetros, contexto ni idiomas, y el repositorio ocupa 0,0 GB con los pesos en formato ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de politica para simulacion, libreria `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

El autor describe un proceso de entrenamiento por aprendizaje por refuerzo (RL) en el que una política se ajusta para las competiciones de copa ("cup bouts") contra un campo de rivales, en siete ejecuciones encadenadas. El punto de partida es el modelo de rumezhak `tug-cup7-tug14-search-own`, que a su vez deriva del `songkran-duck-tug14` de DenRakEiw con la última capa reajustada por rumezhak.

El modelo es el resultado de una cadena larga de fusiones e iteraciones: la lista de `base_model` incluye decenas de versiones previas de jrubiosainz, rumezhak y DenRakEiw, lo que indica un linaje de refinamiento incremental distribuido entre varios autores. La model card no detalla la arquitectura interna de la política (red neuronal concreta, capas, función de pérdida), ni la composición de los datos de entrenamiento, ni hiperparámetros de RL, ni si se emplearon técnicas como DPO o recompensa humana. Todo ello queda fuera de la información disponible.

## Capacidades

- Control de política para el juego de Tug of War en entornos de simulación Microduck.
- Participación en la Microduck Arena, incluyendo los "cup bouts" contra el campo de rivales fijado por la competición.
- Evaluación mediante "rating tapes": conjuntos de combates registrados que el autor sube para medir la puntuación.
- No dispone de generación de texto, visión, código, matemáticas ni capacidades multilingües.
- No soporta tool calling ni razonamiento multi paso; es una política de acción, no un agente.
- Capacidades especiales: no disponibles.

## Casos de uso

- Participación en la Microduck Arena: el modelo se expone en el espacio de simulación de Pollen Robotics para competir en Tug of War; encaja porque cumple el formato de entrada del espacio (una política `microduck` en ONNX) y la puntuación de rating está verificada frente a los combates públicos.
- Experimentación académica en RL para robótica de simulación: se puede cargar el modelo como política base y continuar su entrenamiento contra rivales del espacio para estudiar búsqueda local en torneos multiagente.
- Investigación en fusiones de modelos de políticas: la larga cadena de `base_model` y `base_model_relation: merge` lo convierte en un ejemplo documentado de refinamiento ponderado entre varios autores, útil como caso de estudio de merge de políticas.
- Benchmark de sistemas de ranking/rating: las "rating tapes" y el rating en centímetros sirven para validar algoritmos de estimación de puntuación en competiciones de simulación.
- Reproducción de resultados de simulación: al ser la red idéntica a `tug-rating-v189`, permite reproducir exactamente los combates registrados y verificar la tubería de evaluación.
- Pruebas de integración de tooling `microduck`: el modelo en ONNX con librería `microduck` sirve para validar el pipeline de carga y ejecución del stack en un entorno controlado.
- No es adecuado para control de un robot real; el autor lo advierte explícitamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la puntuación de rating en el juego, comparada con versiones vecinas del autor y de terceros:

| Modelo | Rating (cm) | Notas |
|---|---|---|
| `alinalabaz/microduck-tug-rating-v190` | 169,726655 | version evaluada en esta ficha |
| `alinalabaz/microduck-tug-rating-v189` | 169,726565 | red idéntica, rating anterior |
| `jrubiosainz/tug-r1247 search remix` | 169,726639 | lider del ranking en el momento de construirlo |

Las diferencias entre las tres puntuaciones son del orden de microcentímetros (0,0001 cm), lo que indica que las mejoras provienen de búsqueda local marginal sobre los mismos combates.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es 0,0 GB en el Hub, lo que sugiere artefactos ONNX sin los pesos completos, pero no permite estimar memoria.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumidor: no disponible (no se publican dimensiones de las capas ni memoria requerida).
- Opciones de despliegue: librería `microduck`; inferencia en ONNX Runtime. El modelo no es compatible con vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Pipeline | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v190` | robotics | 169,726655 | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v189` | robotics | 169,726565 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r1247` | robotics | 169,726639 | no disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | robotics | no disponible | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | robotics | no disponible | no disponible | Hugging Face |

Todos los modelos comparables pertenecen al mismo ecosistema Microduck y la diferencia entre ellos se mide con el rating de Tug of War. No existen alternativas equivalentes fuera de este ecosistema en la información disponible.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Sesgos conocidos: no disponibles; el dominio de entrenamiento es exclusivamente el entorno de simulación de Microduck, por lo que no hay indicios de generalización fuera de él.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un LLM), pero el modelo puede sobreajustarse a los rivales del campo de entrenamiento y perder rendimiento frente a políticas nuevas.
- Contexto e idioma: no aplican; no hay ventana de contexto ni soporte lingüístico.
- Licencia: no disponible; al no figurar, el uso comercial queda en un limbo legal y conviene consultar al autor antes de reutilizar los artefactos.
- Ratings casi idénticos: las diferencias de 0,0001 cm entre versiones están en el ruido de la medición y no deben interpretarse como mejoras significativas.
- Artefactos mínimos: el repositorio ocupa 0,0 GB, por lo que los pesos pueden no estar completos en el Hub y la reproducibilidad directa no está garantizada.

## Enlaces

- Modelo: https://huggingface.co/alinalabaz/microduck-tug-rating-v190
- Microduck Arena (espacio de competición): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Versión anterior del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v189
- Modelo base de rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Lider comparable de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-r1247
- Papers, blogs y demos adicionales: no disponibles.
