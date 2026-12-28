# jrubiosainz/microduck-tug-r681-892a0e72

## Resumen

`microduck-tug-r681-892a0e72` es una política de control para robótica simulada publicada por el usuario jrubiosainz dentro del ecosistema Microduck y la Microduck Arena, concretamente para la prueba de Tug of War (tirar de la cuerda). No es un modelo de lenguaje: es una política entrenada y ajustada para controlar un robot simulado en MuJoCo, exportada en formato ONNX y evaluada con el runner de la Arena. El repositorio pertenece a la librería `microduck` y declara el pipeline `robotics`.

El modelo es un *merge* de hasta 19 políticas base publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), sobre las que se ha aplicado una búsqueda local propia que modifica únicamente unas pocas acciones al final de cada combate. El resultado son cinco combates de rating con distancias entre 168,61 cm y 169,72 cm y una media de 169,195279 cm. La ficha es relevante porque documenta un caso de remezcla y ajuste incremental sobre políticas de código abierto en un banco de pruebas de robótica, con evidencias de reproducibilidad (SHA-256 de la política y recibo de repetición en x86_64).

El aviso del autor es explícito: se trata de un modelo solo para simulación y no de un controlador para un robot real. El repositorio ocupa 0,0 GB según Hugging Face y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para robótica simulada, exportada en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la card menciona "acciones" por combate) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (según la etiqueta `onnx` y la librería `microduck`) |

Otros datos técnicos relevantes:

| Dato | Valor |
|---|---|
| SHA-256 de la política | `892a0e723ea13f23142004a5064bb38d15340bdb19ef9d8ad89fa2b466752ef0` |
| Entorno de ejecución verificado | Linux x86_64, runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) |
| Reproducibilidad | dos procesos separados dieron los mismos cinco resultados y la misma traza (`x86-replay-receipt.json`) |
| Relación con modelos base | `merge` sobre 19 modelos base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de la red (capas, tamaño, tipo de red neuronal ni entrada/salida). Lo que sí se documenta es el procedimiento de construcción: cada combate de rating parte del mejor combate publicado para esa semilla y se le aplica una búsqueda local que altera unas pocas acciones cerca del final del combate; el cambio se reproduce con el código de la propia Arena y se conserva únicamente si mejora la puntuación. Las primeras 26 acciones de cada combate no se tocan.

El resto de combates (todos los de copa) los juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que es un ajuste fino de alinalabaz sobre `rumezhak/tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/songkran-duck-tug14`, con un pequeño ajuste adicional del autor. No se especifican volúmenes de datos de entrenamiento, número de episodios ni si hubo fases de refuerzo o imitación.

Los cinco combates de rating documentados son:

| Combate de rating | cm | Origen |
|---|---|---|
| Seed 1 | 169,71808 | parte de `tug-rating-v88` de alinalabaz (169,19082 cm); la búsqueda añade 0,527257 cm |
| Seed 2 | 169,23261 | parte de `tug-rating-v66` de alinalabaz (169,13251 cm); la búsqueda añade 0,100100 cm |
| Seed 3 | 168,93792 | parte de `tug-rating-v88` de alinalabaz (168,93774 cm); la búsqueda añade 0,000179 cm |
| Seed 4 | 169,47317 | parte de `git-pull-force-v17zm-169009` de DenRakEiw (169,46935 cm); la búsqueda añade 0,003821 cm |
| Seed 5 | 168,61461 | parte de `tug-rating-v94` de alinalabaz (168,55829 cm); la búsqueda añade 0,056326 cm |
| Media | 169,195279 | - |

## Capacidades

- Control locomotor simulado para la prueba Tug of War de la Microduck Arena (tirar de la cuerda en MuJoCo).
- Ejecución de una política ONNX dentro del entorno de la Arena (numpy, MuJoCo, ONNX Runtime).
- Reproducibilidad determinista verificada: dos procesos independientes en Linux x86_64 producen los mismos resultados y la misma traza.
- No es un controlador para robots reales; el autor lo restringe a simulación.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni multilingüismo.
- No se documenta ningún modo especial (pensamiento, audio, agentes) porque el modelo no es de propósito general.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: presentar esta política como entrada en la prueba Tug of War para obtener una puntuación en centímetros y compararla con las políticas publicadas por otros autores.
- Investigación en optimización por búsqueda local sobre políticas ya entrenadas: replicar el procedimiento de partir del mejor combate publicado para cada semilla y aplicar perturbaciones en acciones tardías, validando cada cambio con el código de la Arena.
- Estudio de *merging* de políticas: analizar cómo la combinación de 19 políticas base de distintos autores converge en un comportamiento estable en torno a 169 cm de media.
- Auditoría de reproducibilidad en entornos de simulación: usar el recibo `x86-replay-receipt.json` y el SHA-256 de la política para verificar que una ejecución en un runner Linux x86_64 con las versiones indicadas reproduce los cinco resultados.
- Docencia en robótica simulada: emplear la política como ejemplo de flujo completo de construcción, validación y publicación de una política ONNX en Hugging Face con etiquetas de la Arena.
- Referencia para competidores de la liga: sirve como línea base de puntuación (media 169,195279 cm) contra la que medir nuevas búsquedas o ajustes finos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K, etc.). Los únicos resultados cuantitativos son los combates de rating de la Arena, indicados en la sección de arquitectura y entrenamiento, con una media de 169,195279 cm sobre cinco semillas.

## Requisitos de hardware

- No se especifica el tamaño de la red ni el consumo de memoria; el repositorio ocupa 0,0 GB, lo que sugiere artefactos muy pequeños.
- La verificación del autor se hizo en CPU x86_64 (procesos Linux x86_64) con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin mención de GPU.
- No se indican GPU recomendadas ni si cabe en GPU de consumo, aunque el formato ONNX y el tamaño mínimo permiten inferencia en CPU.
- Opciones de despliegue: ONNX Runtime; el código de ejecución es el de la Microduck Arena (`pollen-robotics/microduck-arena`). No se mencionan vLLM, llama.cpp, Ollama ni TGI porque no son aplicables a una política de robótica.
- No se publican latencias ni throughput.

## Comparativa con modelos similares

La información disponible no permite construir una comparativa con especificaciones completas; se recogen los modelos base citados como referencias directas.

| Modelo | Tipo | Puntuación documenteda | Licencia | Disponibilidad |
|---|---|---|---|---|
| jrubiosainz/microduck-tug-r681-892a0e72 | Política ONNX para Tug of War | 169,71808 / 169,23261 / 168,93792 / 169,47317 / 168,61461 cm (media 169,195279) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v88 | Política base (seeds 1 y 3) | 169,19082 y 168,93774 cm según la card | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v66 | Política base (seed 2) | 169,13251 cm | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v94 | Política base (seed 5) | 168,55829 cm | no disponible | Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17zm-169009 | Política base (seed 4) | 169,46935 cm | no disponible | Hugging Face |
| alexhegit/microduck-tug-rocm | Política base | no disponible | Apache-2.0 | Hugging Face |

El resto de modelos comparables, si existen, no está documentado en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Licencia de la política no disponible; además, las fuentes de las que proviene declaran en su mayoría ninguna licencia y el autor indica que no se relicencia trabajo ajeno ni se pidió permiso previo a los autores, remitiendo a discusiones del repositorio si alguno presenta objeción. Solo alexhegit declara Apache-2.0 y su texto se incluye.
- La contribución propia es muy pequeña en varias semillas (0,000179 cm en Seed 3 y 0,003821 cm en Seed 4), por lo que la mejora sobre las políticas base es marginal en esos casos.
- La información sobre arquitectura, tamaño, cuantización, idiomas y datos de entrenamiento no está disponible; no se puede estimar capacidad de generalización fuera de las cinco semillas documentadas.
- No hay validación en GPU ni en hardware distinto al runner 5 de la Arena x86_64, por lo que la reproducibilidad en otras plataformas no está verificada.
- Riesgo de alucinación no aplica al no ser un modelo de lenguaje.
- El repositorio indica 0 descargas y 0 likes, sin historial de uso comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r681-892a0e72
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Repositorio de rumezhak citado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Repositorio de DenRakEiw citado: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Repositorio de alexhegit citado (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
