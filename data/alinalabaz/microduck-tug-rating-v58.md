# alinalabaz/microduck-tug-rating-v58

## Resumen

`alinalabaz/microduck-tug-rating-v58` es una política de control para robótica publicada en el Hub de Hugging Face, etiquetada con el pipeline `robotics` y la librería `microduck`. Se trata de un único archivo ONNX que define una política de 61 observaciones de entrada y 14 acciones de salida, diseñada como candidata para la competición Tug of War de la Microduck Arena. El autor es el usuario `alinalabaz` y la ficha se actualizó el 27 de diciembre de 2026.

El modelo es un remix deliberado: combina cinco "rating bouts" (cintas de acciones en lazo abierto grabadas desde modelos de `jrubiosainz`) con una red neuronal afinada mediante aprendizaje por refuerzo contra el campo de competición "cup". La red subyacente parte de `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14`, y ha sido afinada por el autor en siete ejecuciones sucesivas, en esta última moviendo todos los pesos por debajo de 0,09 en magnitud.

Es relevante ahora porque la entrada declara una puntuación de rating de 169,009821 cm, ligeramente superior a sus inmediatos competidores en el momento de la publicación (su propio `tug-rating-v57` con 169,009806 cm y la versión líder de `jrubiosainz` con 169,009807 cm), lo que ilustra la dinámica de refinamiento incremental típica de las competiciones de políticas robóticas dentro de esta arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy network) en formato ONNX; 61 observaciones de entrada y 14 acciones de salida |
| Parametros totales | No disponible (el repo ocupa 0,0 GB y no se detalla el recuento) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (política reactiva por paso) |
| Tipos de cuantizacion | No disponible (único artefacto ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política es un artefacto ONNX de tipo "tug" que actúa de dos maneras según el tipo de combate. En los cinco *rating bouts*, la política reconoce un inicio de rating a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones en lazo abierto, indexada por la acción emitida en el paso anterior. En el resto de combates (en particular todos los de tipo *cup*), actúa la red afinada desde el primer paso; como un combate de copa parte de una semilla aleatoria secreta, ninguna cinta se dispara en ese modo.

El entrenamiento de la red subyacente parte de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que es a su vez `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada. El autor afina esa red contra el campo de competición "cup" en siete ejecuciones consecutivas de aprendizaje por refuerzo; esta ficha corresponde a la séptima. En la última iteración se movieron todas las cuatro capas con una magnitud máxima de cambio de 0,09 por peso, y el normalizador de observaciones queda intacto. Las cintas de rating provienen de entradas publicadas de `jrubiosainz` (por ejemplo `tug-r179-645fe756`, `tug-r187-35f36e4a`, `tug-r134-d7d8e28d`, `tug-r192-7812414f` y `tug-r190-3c0703fc`) y fueron refinadas por búsqueda local del autor, con ganancias de entre 0,00000 y 0,00033 cm por cinta.

## Capacidades

- Política de control robótico para tareas de tirar de cuerda (tug of war) en simulación.
- Reconocimiento de inicios de combate de rating a partir de la pose articular inicial y reproducción exacta de cintas grabadas.
- Ejecución de la red afinada en combates no reconocidos (incluidos todos los de tipo copa con semilla aleatoria).
- Política reactiva paso a paso: entrada de 61 dimensiones (observaciones), salida de 14 dimensiones (acciones).
- No dispone de capacidades de generación de texto, visión, audio, tool calling, razonamiento simbólico ni multilingüismo: no es un modelo de lenguaje.
- Solo funciona en el entorno de la Microduck Arena; no es un controlador para robot real.

## Casos de uso

- Competición Microduck Arena, modalidad Tug of War (rating): el archivo se sube como candidato y la política reproduce las cintas de rating afinadas para alcanzar la puntuación de 169,009821 cm declarada por el autor.
- Competición Microduck Arena, modalidad cup: un combate con semilla aleatoria dispara la red afinada, entrenada específicamente contra el campo de competición de copa en siete ejecuciones de RL.
- Investigación sobre aprendizaje por refuerzo incremental en políticas pequeñas: sirve como referencia reproducible de cómo se encadenan merges y fine-tunings (siete iteraciones, cambios de peso acotados a 0,09) sobre `microduck-tug-cup7-tug14-search-own`.
- Estudio de remixes de cintas en lazo abierto: los cinco rating bouts documentados con su fuente y ganancia local (0,00000 a 0,00033 cm) permiten analizar qué parte del rendimiento procede de la cinta y qué parte del afinado de la red.
- Banco de pruebas de formatos ONNX para políticas robóticas ligeras: el modelo es un único archivo ONNX, útil para validar pipelines de carga y evaluación de políticas sin dependencias de un framework de deep learning completo.
- Docencia o demostración de control en simulación: se puede emplear como caso de estudio de política determinista reactiva con 61 observaciones y 14 acciones en entornos simulados de la arena.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son las puntuaciones de la competición Tug of War en centímetros:

| Concepto | Valor |
|---|---|
| Puntuación de rating declarada | 169,009821 cm |
| Referencia: `alinalabaz/microduck-tug-rating-v57` | 169,009806 cm |
| Referencia: `jrubiosainz/microduck-tug-r192 search remix` | 169,009807 cm |
| Rating bout semilla 1 | 169,07101 cm (+0,00033 cm por búsqueda local del autor) |
| Rating bout semilla 2 | 169,12693 cm (+0,00000 cm) |
| Rating bout semilla 3 | 168,82381 cm (+0,00000 cm) |
| Rating bout semilla 4 | 169,46935 cm (+0,00000 cm) |
| Rating bout semilla 5 | 168,55801 cm (+0,00000 cm) |

No se han publicado resultados de benchmarks de tipo MMLU, HumanEval, GSM8K ni equivalentes en la información disponible; estos no aplican a una política robótica.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único archivo ONNX de política pequeña, presumiblemente en el rango de kilobyte a baja decena de megabytes.
- GPU recomendadas: no disponible; por el formato ONNX y el tamaño, debería ejecutarse en CPU sin problemas, y en GPU consumer (cualquier RTX o integrada) sin requisitos especiales.
- Cabe en GPU consumer: sí, con práctica totalidad de hardware comercial; no se detalla un mínimo.
- Opciones de despliegue: librería `microduck` (según la etiqueta `library_name`); formato ONNX compatible con `onnxruntime` y similares; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.
- Advertencia de entorno: el modelo es solo de simulación y no debe usarse para controlar un robot real.

## Comparativa con modelos similares

| Modelo | Puntuación de rating (cm) | Tipo | Formato | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v58` | 169,009821 | Remix: 5 cintas + red afinada en RL | ONNX | No disponible |
| `alinalabaz/microduck-tug-rating-v57` | 169,009806 | Versión previa del mismo autor | ONNX | No disponible |
| `jrubiosainz/microduck-tug-r192` (search remix) | 169,009807 | Remix de `jrubiosainz` | No disponible | No disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | No disponible | Punto de partida de la red de cup | No disponible | No disponible |
| `DenRakEiw/microduck-songkran-duck-tug14` | No disponible | Punto de partida de rumezhak | No disponible | No disponible |

La comparativa se limita al entorno Microduck Arena; no hay modelos de propósito general equiparables a esta política.

## Limitaciones y advertencias

- El propio autor indica explícitamente que es solo de simulación y que no es un controlador para un robot real.
- La puntuación de rating se declara como un remix sobre entradas de otros autores y depende de la precisión de las cintas grabadas; las ganancias del refinado local están en el orden de 0,00000 a 0,00033 cm, por lo que la mejora frente a las alternativas inmediatas es mínima (del orden de 10⁻⁵ cm).
- La red subyacente no ha cambiado respecto a su versión anterior en los rating bouts ("the network underneath is tug-rating-v57's, answer for answer"), por lo que en rating el modelo se comporta igual que `v57`.
- Las cintas solo se disparan cuando la pose inicial coincide con las de un inicio de rating reconocido; cualquier combate de copa usa la red afinada, no las cintas.
- No se especifica licencia, por lo que no puede asumirse uso comercial sin consultar al autor.
- El modelo no ofrece garantías de generalización fuera del campo de la Microduck Arena; el entrenamiento de RL se hizo específicamente contra el campo de competición "cup".
- La ficha no documenta el recuento de parámetros, la arquitectura exacta de las cuatro capas, ni los datos de entrenamiento (número de episodios, semillas o episodios por ejecución).
- Existe riesgo de sobreajuste al campo de competición actual, dado que se han encadenado siete ejecuciones de RL contra el mismo entorno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v58
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base (parte de cup): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Modelo base más atrás en la cadena: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelos previos del autor citados: `alinalabaz/microduck-tug-rating-v57` (no se enlaza URL explícita en la información disponible)
- Fuentes de cintas citadas: `jrubiosainz/microduck-tug-r179-645fe756@013b05e2`, `jrubiosainz/microduck-tug-r187-35f36e4a@7c92220f`, `jrubiosainz/microduck-tug-r134-d7d8e28d@7791fff0`, `jrubiosainz/microduck-tug-r192-7812414f@dc2825ce`, `jrubiosainz/microduck-tug-r190-3c0703fc@77664dc7` (no se enlazan URL explícitas en la información disponible)
