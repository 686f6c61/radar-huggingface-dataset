# jrubiosainz/microduck-tug-r1191-8f466fd5

## Resumen

`jrubiosainz/microduck-tug-r1191-8f466fd5` es una politica neuronal en formato ONNX publicada para la competicion Tug of War de Microduck Arena, un entorno de simulacion de robots (Space de Polen Robotics). No es un modelo de lenguaje: se trata de una policy de robotica entrenada para controlar el comportamiento de un microduck en una prueba de fuerza en simulacion, y el propio autor advierte que no debe usarse como controlador de un robot real.

El modelo es un remix construido mediante fusion (merge) de 20 politicas publicadas por distintos autores (alinalabaz, DenRakEiw, jrubiosainz, rumezhak, alexhegit). El resultado es una red que combina los mejores episodios de rating de cada seed con una busqueda propia aplicada a las acciones finales de cada combate. Las puntuaciones publicadas oscilan entre 169,23 cm y 170,33 cm segun el seed, con una media de 169,724663 cm.

Su relevancia es acotada: sirve como referencia reproducible de entrenamiento por refuerzo/busqueda en entornos fisicos simulados (MuJoCo) y como ejemplo de metodologia de remix de politicas con verificacion via replay. La model card no aporta datos de arquitectura, numero de parametros, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (policy neuronal para simulacion de robotica) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (formato ONNX ya exportado) |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible en la model card (las fuentes declaran que ningun autor relicencia su trabajo; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (no indica capas, dimensiones, tipo de encoder ni tamaño de observacion/acciones). Lo que si documenta es el proceso de construccion: es un merge de 20 politicas base, con relacion `base_model_relation: merge`, sobre las que se aplica una busqueda propia que modifica un pequeno numero de acciones cerca del final de cada combate.

El procedimiento de entrenamiento descrito consta de tres pasos por episodio de rating: (1) se parte del mejor episodio publicado para ese seed por otro autor, (2) se busca una mejora en las acciones finales del combate y (3) se reproduce el episodio con el codigo de la propia Arena (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1) y solo se conserva la modificacion si la puntuacion mejora. Las primeras 26 acciones de cada episodio nunca se tocan. Se indica verificacion en dos procesos Linux x86_64 independientes en el runner 5 de la Arena, con resultados y traza identicos (`x86-replay-receipt.json`). El SHA-256 de la policy es `8f466fd5a05fbc291b40b964ae23684d2711bbf4c9ab97fb9fcaa21a7cdf0160`.

## Capacidades

- Control de politica en simulacion MuJoCo para la prueba Tug of War de Microduck Arena.
- Reproduccion determinista en Linux x86_64 con ONNX Runtime, numpy y MuJoCo.
- Fusion (merge) de politicas de multiples autores con busqueda local de acciones sobre un episodio existente.
- No incluye generation de texto, razonamiento simbolico, codigo, matematicas, vision ni audio.
- No hay soporte de tool calling, function calling ni comportamiento de agente multi-paso.
- Capacidad multilingue no aplicable.
- Capacidades especiales: fijacion de las primeras 26 acciones por epoca y validacion por replay.

## Casos de uso

- Reproduccion de un baseline competitivo en Microduck Arena: se carga la policy ONNX en el runner de la Arena y se ejecuta el combate con las seeds publicadas para verificar las puntuaciones (169,21931 cm en seed 1, 169,23400 cm en seed 2, 170,02007 cm en seed 3, 170,32818 cm en seed 4, 169,32176 cm en seed 5). Es adecuado porque las cifras tienen recibo de replay en dos procesos independientes.
- Benchmark de tecnicas de merge y busqueda: sirve para comparar el efecto de una busqueda de acciones de cola sobre una policy ya publicada (por ejemplo, las mejoras de 0,000197 cm en seed 1 y 0,016284 cm en seed 4).
- Verificacion de pipelines de inferencia ONNX: con solo ONNX Runtime, numpy y MuJoCo se puede montar un test de integracion que compruebe determinismo y equivalencia bit a bit de la salida.
- Estudio de contribuciones en cadenas de fusion: la model card explicita la cadena de dependencias (songkran-duck-tug14 de DenRakEiw -> tug-cup7-tug14-search-own de rumezhak -> tug-cup8 de alinalabaz -> ajuste de jrubiosainz), util para auditar atribuciones.
- Comparativa de ajustes sobre la misma tarea: usar el cup8 de `microduck-tug-cup8-a66-g66-centre` como referencia para medir variaciones de la policy de rating en las otras 19 referencias listadas.
- Entrenamiento de politicas derivadas: partir de esta variante como checkpoint inicial en experimentos de RL o busqueda local dentro de la Arena, siempre en simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de ML en la informacion disponible. Las unicas metricas son las puntuaciones de combate de la Arena (distancia en cm) por seed:

| Episodio de rating | Puntuacion (cm) | Origen | Contribucion propia |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz `tug-rating-v123` (169,71912) | +0,000197 |
| Seed 2 | 169,23400 | jrubiosainz `tug-r806-21fea38e` (169,23400) | sin cambios |
| Seed 3 | 170,02007 | alinalabaz `tug-rating-v176` (170,02007) | sin cambios |
| Seed 4 | 170,32818 | alinalabaz `tug-rating-v157` (170,31189) | +0,016284 |
| Seed 5 | 169,32176 | alinalabaz `tug-rating-v150` (169,32176) | sin cambios |
| Media | 169,724663 | - | - |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada (el tamano de parametros no se publica y el repositorio no tiene contenido descargable apreciable; el campo de tamano del repositorio marca 0,0 GB).
- GPU recomendadas: no disponibles. La validacion reportada se ejecuto con ONNX Runtime 1.24.4 sobre Linux x86_64 sin GPU especificada.
- Compatibilidad con GPU de consumo: no disponible; no se documentan requisitos.
- Opciones de despliegue: ONNX Runtime 1.24.4 (validado), con numpy 2.4.1 y MuJoCo 3.10.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una policy de robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Rendimiento | Notas |
|---|---|---|---|---|---|
| jrubiosainz/microduck-tug-r1191-8f466fd5 | Policy ONNX (merge + busqueda) | no disponible | Hugging Face | Media 169,724663 cm | Ficha actual |
| jrubiosainz/microduck-tug-cup8-a66-g66-centre | Policy ONNX | no disponible | Hugging Face | No disponible | Usada para los episodios de copa de esta entrada |
| rumezhak/microduck-tug-cup7-tug14-search-own | Policy ONNX | no disponible | Hugging Face | No disponible | Fuente en la cadena de merge |
| DenRakEiw/microduck-songkran-duck-tug14 | Policy ONNX | no disponible | Hugging Face | No disponible | Fuente en la cadena de merge |
| alinalabaz/microduck-tug-rating-v176 | Policy ONNX | no disponible | Hugging Face | 170,02007 cm | Precursor directo de seed 3 |

No hay disponibles fichas detalladas de los modelos comparables en la informacion proporcionada; los datos de rendimiento de los precursores son los heredados por esta entrada.

## Limitaciones y advertencias

- Uso exclusivamente en simulacion: el autor advierte que no es un controlador para un robot real.
- No se publican parametros, arquitectura ni tipo de observacion/accion, lo que impide estimar coste computacional o requisitos de memoria.
- Licencias sin definir: las fuentes declaran que no relicencian su trabajo y que no se pidio permiso a los autores; alexhegit aporta codigo bajo Apache-2.0. Para uso comercial o redistribucion es necesario consultar los repositorios originales.
- La model card no documenta sesgos, riesgo de alucinacion, ni limitaciones de idioma (no aplican en sentido estricto al ser una policy).
- El modelo es un remix competitivo dependiente de muchas politicas ajenas; su reproducibilidad depende de las revisiones exactas listadas en `NOTICE`.
- El tamano del repositorio figura como 0,0 GB, por lo que puede ser necesario revisar la disponibilidad real de los pesos antes de integrarlo.
- Las mejoras reportadas son muy pequenas (del orden de 1e-4 a 1e-2 cm), lo que implica que diferencias equivalentes pueden estar dentro de la variabilidad de la simulacion.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1191-8f466fd5
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base de merge: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Base de merge: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Base de merge: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Base de merge: https://huggingface.co/alinalabaz/microduck-tug-rating-v176
- Base de merge: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Base de merge: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Base de merge: https://huggingface.co/alinalabaz/microduck-tug-rating-v22
- Base de merge: https://huggingface.co/alinalabaz/microduck-tug-rating-v21
- Base de merge: https://huggingface.co/alinalabaz/microduck-tug-rating-v20
- Base de merge: https://huggingface.co/alinalabaz/microduck-tug-rating-v19
- Base de merge: https://huggingface.co/alinalabaz/microduck-tug-rating-v7
- Base de merge: https://huggingface.co/alinalabaz/microduck-tug-cup8
- Base de merge: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
- Base de merge: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Base de merge: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
- Base de merge: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Base de merge: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de merge: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Base de merge: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- Base de merge: https://huggingface.co/alexhegit/microduck-tug-rocm
