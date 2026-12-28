# jrubiosainz/microduck-tug-r810-3bb613a6

## Resumen

`microduck-tug-r810-3bb613a6` es una política de robótica publicada por el usuario `jrubiosainz` para la competición Tug of War de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics. El modelo no es un LLM ni un sistema multimodal al uso: es una policy neuronal exportada en ONNX que controla el comportamiento de un robot simulado en una tarea de tira y afloja (tug of war). Se etiqueta como `microduck-policy`, `microduck-arena`, `robotics` y `onnx`, y la librería declarada es `microduck`.

Técnicamente es un merge (campo `base_model_relation: merge`) a partir de veinte políticas base publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, jrubiosainz, alexhegit). El autor combina los mejores resultados por semilla de esa competición y añade una búsqueda propia que modifica un pequeño número de acciones al final de cada bout, manteniéndolas solo si el replay en el código de la Arena mejora la puntuación. El resultado publicado alcanza una media de 169,337574 cm en los cinco bouts de rating, con datos de reproducibilidad (dos procesos Linux x86_64 independientes, numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4) que producen los mismos resultados y traza.

Es relevante ahora por su carácter de benchmark abierto de políticas robóticas de bajo nivel: el modelo se enmarca en una competición comunitaria donde distintas variantes compiten por distancia arrastrada, y este remix documenta explícitamente qué aporta su búsqueda sobre las políticas precedentes. Su repo ocupa 0,0 GB según la información de Hugging Face, lo que sugiere un artefacto de muy pequeño tamaño típico de una policy compacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para robótica, exportada a ONNX (arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de acciones, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible (código Apache-2.0 de alexhegit incluido; resto sin licencia declarada) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| SHA-256 de la policy | `3bb613a653b3b15a26ef399683deed3f983352196dba9fc594b04be56eb222d3` |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

La ficha pública no describe la arquitectura interna de la red (número de capas, dimensiones, tipo de capa). Lo que sí se documenta es que el artefacto es una política neuronal serializada en ONNX y ejecutada por ONNX Runtime (versión 1.24.4 en las pruebas de reproducibilidad) sobre un entorno MuJoCo 3.10.0 con numpy 2.4.1. El modelo es el resultado de un `merge` de veinte políticas base: `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, las variantes `alinalabaz/microduck-tug-rating-v7`, `v19`, `v20`, `v21`, `v22`, `v66`, `v94`, `v126`, `v127` y `tug-cup8`, las `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, `v16-169004`, `v17-169005` y `songkran-duck-tug14`, las `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `acf0caaa` y `r613-89c70ab5`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `alexhegit/microduck-tug-rocm`.

El proceso de construcción se describe con precisión: cada bout de rating parte del mejor bout publicado para esa semilla; la tabla del README indica el autor de origen y cuánto añade la búsqueda propia. La búsqueda modifica un número reducido de acciones cerca del final del bout, reproduce el episodio con el código propio de la Arena y conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada bout no se tocan. Para los bouts de cup se utiliza la red de `microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un ajuste propio de `jrubiosainz`.

No hay información sobre número de tokens, composición del dataset, RLHF ni DPO; la naturaleza del objeto es una policy de control, no un modelo de lenguaje entrenado sobre corpus textuales.

## Capacidades

- Control de política para la tarea Tug of War en la Microduck Arena (simulación).

- Ejecución de una secuencia de acciones sobre el entorno MuJoCo, con supuesta política estado-acción y horizonte de episodio completo.

- Resultado por bout de rating publicado: semilla 1 con 169,71921 cm (sin cambios sobre `tug-rating-v127` de alinalabaz); semilla 2 con 169,23400 cm desde 169,13251 cm (+0,101489 cm); semilla 3 con 168,93792 cm (sin cambios sobre `tug-r613-89c70ab5`); semilla 4 con 169,47539 cm (sin cambios sobre `tug-rating-v126`); semilla 5 con 169,32135 cm desde 168,55829 cm (+0,763065 cm).

- Media agregada de 169,337574 cm en los cinco bouts de rating.

- Reproducibilidad verificada con dos procesos Linux x86_64 independientes en el runner 5 de la Arena, con resultados y traza idénticos.

- No dispone de capacidades de lenguaje, visión, audio, generación de código, tool calling, razonamiento multi-paso ni agentes.

- No es un controlador válido para un robot físico.

## Casos de uso

- Evaluación comparativa de políticas de robótica en simulación: sirve como referencia en la tabla de clasificación de la Microduck Arena para comparar futuras variantes de Tug of War con una media establecida de 169,337574 cm y una traza reproducible.

- Investigación en optimización de políticas por búsqueda local sobre acciones terminales: el método documentado (modificar unas pocas acciones cerca del final del episodio y validar por replay) es replicable para estudiar cómo de sensible es la métrica de la Arena a perturbaciones tardías.

- Validación de pipelines de evaluación en MuJoCo + ONNX Runtime: el modelo y la versión exacta del stack (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) permiten verificar una instalación de evaluación frente a un resultado público, dado el SHA-256 publicado.

- Estudio de reproducibilidad entre plataformas: las pruebas documentadas son en Linux x86_64; el modelo sirve de control para comprobar si la misma policy reproduce los mismos resultados en ARM, ROCm u otras combinaciones, comparando con los números por semilla publicados.

- Base para nuevos merges en la Arena: al ser un merge documentado de veinte políticas, es un punto de partida trazable para que otros autores compongan nuevas variantes y comparen sus incrementos sobre la media de referencia.

- Análisis de herencia de comportamiento en políticas fusionadas: la ficha detalla la cadena de dependencias (por ejemplo, `microduck-tug-cup8-a66-g66-centre` sobre `rumezhak/microduck-tug-cup7-tug14-search-own` sobre `DenRakEiw/microduck-songkran-duck-tug14`), lo que permite estudiar qué componentes contribuyen a cada resultado.

## Benchmarks y rendimiento

| Bout de rating | Resultado (cm) | Origen del mejor previo | Incremento por búsqueda propia |
|---|---|---|---|
| Semilla 1 | 169,71921 | alinalabaz/`tug-rating-v127` (169,71921) | 0,00000 |
| Semilla 2 | 169,23400 | alinalabaz/`tug-rating-v66` (169,13251) | +0,101489 |
| Semilla 3 | 168,93792 | jrubiosainz/`tug-r613-89c70ab5` (168,93792) | 0,00000 |
| Semilla 4 | 169,47539 | alinalabaz/`tug-rating-v126` (169,47539) | 0,00000 |
| Semilla 5 | 169,32135 | alinalabaz/`tug-rating-v94` (168,55829) | +0,763065 |
| **Media** | **169,337574** | — | — |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K ni similares) en la información disponible; la única métrica es el desplazamiento en centímetros en la Microduck Arena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tamaño del repo es de 0,0 GB, lo que indica una policy de muy pocos parámetros que en la práctica cabe en cualquier GPU y probablemente en CPU.

- GPU recomendadas: no hay recomendaciones publicadas por el autor. Dado el formato ONNX y el consumo de memoria asociado a un artefacto de 0,0 GB, cualquier GPU con soporte ONNX Runtime (A100, H100, RTX 4090, RTX 3090 o incluso integradas) es suficiente para la inferencia.

- Cabe en GPU de consumo: sí, sin datos específicos de modelo; la evaluación documentada se hizo en CPU (dos procesos Linux x86_64) con numpy 2.4.1 y ONNX Runtime 1.24.4.

- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 (versiones de la evaluación de referencia). No se documentan vLLM, llama.cpp, Ollama, TGI ni otros runtimes de LLM, que no aplican a este artefacto.

- Latencia y throughput: no disponibles. Solo se indica que los dos procesos independientes produjeron los mismos resultados y traza, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r810-3bb613a6` | Policy ONNX para Tug of War, merge de 20 políticas | Media de 169,337574 cm en 5 bouts de rating | no disponible (Apache-2.0 del código de alexhegit incluido) | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v127` | Policy de rating (fuente del bout de semilla 1) | 169,71921 cm en semilla 1 | no disponible | Pública en Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Fine-tuning sobre `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible en esta ficha | no disponible | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v94` | Policy de rating (fuente del bout de semilla 5) | 168,55829 cm en semilla 5 | no disponible | Pública en Hugging Face |

Las alternativas directas son las propias políticas base de la Arena; no se dispone de comparación con modelos fuera de la competición.

## Limitaciones y advertencias

- El propio README advierte: "Simulation only. Not a controller for a real robot." La policy no debe trasladarse a hardware físico.

- Los resultados se han obtenido en un entorno concreto (runner 5 de la Arena, Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambiar versiones o plataformas puede invalidar la reproducibilidad.

- La licencia no está declarada en la información disponible. Solo se incluye el texto Apache-2.0 de `alexhegit`; el resto de fuentes (alinalabaz, DenRakEiw, rumezhak, GinDuck) no declaran licencia y no se relicencian. No hay permiso explícito para uso comercial.

- El autor indica que no se pidió permiso a los autores de las políticas base antes de publicar; si algún autor objeta, se solicita abrir una discusión en el repositorio, lo que hace la persistencia del artefacto dependiente de la aceptación tácita de esos autores.

- La ganancia documentada de la búsqueda propia es muy pequeña (0,101489 cm y 0,763065 cm en dos de las cinco semillas; cero en las otras tres), por lo que parte de la mejora atribuida es heredada de las políticas base.

- La arquitectura interna, los parámetros y el método de entrenamiento original no están documentados; la ficha no permite auditar cómo se generaliza la policy a condiciones fuera de la Arena.

- El artefacto no tiene ninguna capacidad lingüística, multimodal ni de razonamiento; no debe evaluarse como modelo generativo.

- No consta número de idiomas, sesgos conocidos ni tasa de alucinación porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r810-3bb613a6
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuentes base citadas en el README y campo `base_model` (repositorios accesibles en Hugging Face): `alinalabaz/microduck-tug-rating-v127`, `alinalabaz/microduck-tug-rating-v66`, `alinalabaz/microduck-tug-rating-v126`, `alinalabaz/microduck-tug-rating-v94`, `alinalabaz/microduck-tug-rating-v22`, `alinalabaz/microduck-tug-rating-v21`, `alinalabaz/microduck-tug-rating-v20`, `alinalabaz/microduck-tug-rating-v19`, `alinalabaz/microduck-tug-rating-v7`, `alinalabaz/microduck-tug-cup8`, `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, `DenRakEiw/microduck-git-pull-force-v16-169004`, `DenRakEiw/microduck-git-pull-force-v17-169005`, `DenRakEiw/microduck-songkran-duck-tug14`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa`, `jrubiosainz/microduck-tug-r613-89c70ab5`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm`
- Fichero de evidencia mencionado en el README: `x86-replay-receipt.json` (en el repositorio del modelo)
- Fichero de créditos y licencias mencionado: `NOTICE` (en el repositorio del modelo)
