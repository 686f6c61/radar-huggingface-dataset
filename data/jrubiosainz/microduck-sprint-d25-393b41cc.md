# jrubiosainz/microduck-sprint-d25-393b41cc

## Resumen

`microduck-sprint-d25-393b41cc` es una política de control para robótica simulada publicada en Hugging Face por el usuario jrubiosainz dentro del ecosistema Microduck, orientado a la competición Microduck Arena (prueba de sprint de 2 metros). No es un modelo de lenguaje: se distribuye como política ONNX para el pipeline `robotics` y la librería `microduck`, y su función es reproducir trayectorias de acción pregrabadas sobre cinco posiciones de salida oficiales del entorno de simulación.

El modelo es un remix (merge) de dos entradas previas: `jrubiosainz/microduck-sprint-d18` y `DenRakEiw/microduck-quacktum-leap-v1-0809`. La única modificación respecto a `sprint-d18` es que la trayectoria de la semilla 3 se sustituye por la de DenRakEiw, reproduciéndola sin cambios; las demás semillas mantienen el comportamiento de `sprint-d18`.

Su relevancia es acotada pero concreta: documenta un resultado reproducible de 0,810 s de media en el sprint de 2 m, verificado dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y con un SHA-256 de política fijado. El autor advierte explícitamente de que es solo para simulación y no un controlador para robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en formato ONNX; no se describe la red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (las fuentes declaran no tener licencia; no se relicencia nada) |
| Formato de pesos | ONNX (repo de tamano 0.0 GB) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna de la política: la model card no detalla capas, tipo de red ni numero de parametros. Lo unico que se indica es que el artefacto es una política ONNX ejecutable con ONNX Runtime y que el entorno de evaluacion es MuJoCo (version 3.10.0) a traves del runner 5 de la Microduck Arena, con numpy 2.4.1 y ONNX Runtime 1.24.4.

El metodo de generacion de comportamiento se describe de forma indirecta: el modelo es un merge de `sprint-d18` y `quacktum-leap-v1-0809`, y la idea de busqueda por fila mas cercana ("nearest-row lookup") se atribuye a `a1rb4Ck/microduck-heist`. Esto sugiere un enfoque de recuperacion de acciones por vecino mas proximo sobre trayectorias registradas, pero la model card no ofrece detalles tecnicos adicionales sobre datos de entrenamiento, numero de episodios, funcion de recompensa ni proceso de optimizacion.

## Capacidades

- Reproduccion de trayectorias de accion pregrabadas sobre las cinco salidas oficiales del sprint de 2 m de la Microduck Arena.
- Inferencia en simulacion con MuJoCo mediante ONNX Runtime.
- Ejecucion determinista: el autor reporta las mismas marcas de tiempo y la misma traza en dos ejecuciones independientes.
- Integracion como entrada de competicion en la Microduck Arena (etiquetas `microduck-arena` y `microduck-policy`).
- No es un walker general: no se le atribuye capacidad de locomocion fuera de las salidas oficiales.
- No se documentan capacidades de lenguaje, vision, tool calling, razonamiento multi-paso ni multilingues.

## Casos de uso

- Evaluacion reproducible de políticas de sprint en simulacion: sirve como referencia con tiempo medio documentado (0,810 s) y hash de política fijado, lo que permite comparar entradas de la Arena con una linea base verificable.
- Benchmarking de runners de simulacion: al fijar versiones concretas de MuJoCo, numpy y ONNX Runtime, el artefacto permite comprobar si un cambio en el runner altera tiempos o trazas.
- Pruebas de regresion de infraestructura de evaluacion: el par de tiempos y traza identicos en dos ejecuciones permite detectar no determinismo introducido por actualizaciones de dependencias.
- Estudio de merges de políticas: el modelo documenta un caso controlado de merge donde se sustituye una sola semilla, util para analizar como afecta el intercambio de trayectorias al resultado agregado.
- Docencia y divulgacion sobre competiciones de robótica simulada: el formato ONNX y el runner de la Arena facilitan montar un entorno de practicas sin infraestructura de GPU.
- Auditoria de atribucion de autoría: el repo incluye `CREDITS` y `NOTICE` con revisiones exactas de cada fuente, lo que sirve como ejemplo de trazabilidad en modelos derivados.

## Benchmarks y rendimiento

Resultados reportados por el autor en el sprint de 2 m de la Microduck Arena (runner 5, Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4):

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0.810 | `sprint-d18` sin cambios |
| 2 | 0.810 | `sprint-d18` sin cambios |
| 3 | 0.810 | DenRakEiw, `quacktum-leap-v1-0809`, sin cambios |
| 4 | 0.810 | `sprint-d18` sin cambios |
| 5 | 0.810 | `sprint-d18` sin cambios |
| Media | 0.810 | Medido dos veces con los mismos tiempos y traza |

SHA-256 de la política: `393b41cc0a0a7204181bac1240b4dded5e00949fd7c6a9830a95b620f1088af0`. Existe un fichero `x86-replay-receipt.json` con el recibo de la reproduccion. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K y similares no aplican a este tipo de artefacto).

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0.0 GB y la política es un fichero ONNX, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponibles; el autor no especifica requisitos de aceleracion.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras; el entorno de referencia es CPU sobre Linux x86_64.
- Despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1, ejecutado por el runner 5 de la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles mas alla del tiempo de sprint por semilla (0,810 s) y de la reproducibilidad reportada entre dos ejecuciones.

## Comparativa con modelos similares

| Modelo | Tipo | Relacion | Tiempo en sprint (s) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| `jrubiosainz/microduck-sprint-d25-393b41cc` | Politica ONNX para Microduck Arena | Merge de `sprint-d18` y `quacktum-leap-v1-0809` | 0.810 (media de 5 semillas) | no disponible | Hugging Face |
| `jrubiosainz/microduck-sprint-d18` | Politica ONNX para Microduck Arena | Modelo base del merge | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| `DenRakEiw/microduck-quacktum-leap-v1-0809` | Politica ONNX para Microduck Arena | Modelo base del merge (semilla 3) | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| `a1rb4Ck/microduck-heist` | Politica Microduck | Inspiracion del metodo de busqueda por fila mas cercana | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de parametros, contexto ni rendimiento mas alla de los tiempos de sprint listados.

## Limitaciones y advertencias

- Solo simulacion: el autor declara explicitamente que no es un controlador para un robot real.
- No es un walker general: reproduce acciones grabadas sobre las cinco salidas oficiales y no generaliza a otras condiciones iniciales.
- Dependencia fuerte del entorno de evaluacion: los resultados estan ligados a versiones concretas (MuJoCo 3.10.0, numpy 2.4.1, ONNX Runtime 1.24.4) y al runner 5 de la Arena.
- Licencia incierta: las fuentes declaran no tener licencia y el autor indica que no se relicencia nada; no se pidio permiso a los autores antes de publicar la entrada. El uso comercial queda sin claridad juridica.
- Atribucion parcial: el resultado de la semilla 3 pertenece a DenRakEiw; el autor lo reconoce y remite a `CREDITS` y `NOTICE`.
- Repositorio sin soporte: 0 descargas y 0 likes en el momento de la consulta, con licencia e idiomas marcados como no disponibles.
- No se documentan sesgos ni riesgo de alucinacion por tratarse de una politica de control y no de un modelo generativo de texto, si bien no hay informacion tecnica suficiente para evaluar su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sprint-d25-393b41cc
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-sprint-d18
- Modelo base 2: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v1-0809
- Inspiracion del metodo: https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros citados en la model card (sin URL directa): `CREDITS`, `NOTICE`, `x86-replay-receipt.json`
