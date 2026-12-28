# jrubiosainz/microduck-tug-r644-6ed19d80

## Resumen

`jrubiosainz/microduck-tug-r644-6ed19d80` es una política de control para robótica simulada, concretamente una entrada para la modalidad Tug of War de la [Microduck Arena](https://huggingface.co/spaces/pollen-robotics/microduck-arena). Lo publica el usuario de Hugging Face `jrubiosainz` y se distribuye en formato ONNX dentro de la librería `microduck`, con pipeline declarado `robotics`. No es un modelo de lenguaje ni un controlador para un robot físico: es una política entrenada para la simulación.

El modelo es un remix construido sobre 19 políticas base publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz) mediante el mecanismo `base_model_relation: merge`. La model card detalla que, para cada uno de los cinco "rating bouts", la política parte de la mejor política publicada para esa semilla y aplica una búsqueda local que modifica unas pocas acciones cerca del final del episodio, conservando el cambio solo si la puntuación en el código de la Arena mejora. Las primeras 26 acciones de cada episodio no se tocan.

Su relevancia es acotada: se trata de un artefacto de competición publicado el 28 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, y con una declaración explícita de que es solo para simulación. El interés técnico reside en el método de búsqueda y verificación reproducible (dos procesos independientes en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 dieron los mismos resultados y la misma traza).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (formato ONNX); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el horizonte es el episodio de simulación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (la model card indica que las fuentes de terceros no declaran licencia salvo alexhegit, Apache-2.0) |
| Formato de pesos | ONNX (SHA-256 de la política: `6ed19d809aca843f7dab0407526c8d6c47116478a65495eab87edbbf6d7ee5ed`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: solo indica que la política se exporta a ONNX y se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0. El objeto entrenado es una política de control por episodio, no un modelo generativo. Los episodios se evalúan en el entorno Tug of War de la Microduck Arena, con un horizonte de acciones por episodio del que la card solo revela que las primeras 26 acciones permanecen intactas.

El entrenamiento es un proceso de fusión y búsqueda, no de preentrenamiento desde cero. Para los cinco "rating bouts" (semillas 1 a 5), la política arranca de la mejor política publicada para esa semilla y aplica una búsqueda local que altera unas pocas acciones cerca del final del episodio; cada cambio se reproduce con el código propio de la Arena y se conserva únicamente si la puntuación aumenta. El resto de episodios, incluidos los de copa, los resuelve la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, que a su vez parte de `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste del autor de esta ficha. No se indica número de tokens, composición de dataset ni uso de RLHF o DPO.

## Capacidades

- Control de política para la modalidad Tug of War del simulador Microduck Arena, en episodios evaluados por distancia en centímetros.
- Ejecución de inferencia en ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0, con resultados reproducibles entre procesos independientes.
- Búsqueda local de acciones aplicada al final de cada episodio, con verificación contra el código de la Arena antes de aceptar cambios.
- Puntuaciones medias de 169,180278 cm en los cinco rating bouts.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No es un controlador para un robot físico; la model card lo declara explícitamente una política de simulación.

## Casos de uso

- Competición en la Microduck Arena, modalidad Tug of War: la política se presenta como entrada directa en el space de la Arena y se evalúa con sus bouts y semillas oficiales.
- Investigación en búsqueda local de políticas: el método de modificar unas pocas acciones finales y aceptar solo las mejoras reproducibles sirve como línea base para estudiar optimización post-hoc sobre políticas preentrenadas.
- Reproducción de experimentos: el repositorio incluye la evidencia `x86-replay-receipt.json` con dos procesos independientes que obtienen los mismos cinco resultados y la misma traza, útil para validar pipelines de evaluación reproducibles con MuJoCo y ONNX Runtime.
- Benchmarking de técnicas de merge de políticas: al derivar de 19 modelos base con relación `merge`, permite comparar el ajuste de una búsqueda de 0,000012 cm a 0,525409 cm según semilla y medir cuánto aporta la optimización marginal.
- Pruebas de integración de ONNX en entornos de simulación robótica: la política sirve como carga de trabajo pequeña para verificar versiones concretas de numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en máquinas x86_64.
- Referencia para trazabilidad de créditos y revisiones: el archivo `NOTICE` lista todas las fuentes con su revisión exacta y el texto de la licencia Apache-2.0 de alexhegit, lo que lo convierte en un ejemplo práctico de gestión de atribución en modelos derivados publicados sin licencia en las fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card proporciona únicamente las puntuaciones de los cinco rating bouts en la modalidad Tug of War:

| Episodio | Puntuacion (cm) | Fuente de partida | Mejora de la busqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,71623 | `tug-rating-v88` de alinalabaz (169,19082 cm) | 0,525409 |
| Seed 2 | 169,21842 | `tug-rating-v66` de alinalabaz (169,13251 cm) | 0,085908 |
| Seed 3 | 168,93792 | `tug-rating-v88` de alinalabaz (168,93774 cm) | 0,000179 |
| Seed 4 | 169,47052 | `git-pull-force-v17zm-169009` de DenRakEiw (169,46935 cm) | 0,001168 |
| Seed 5 | 168,55830 | `tug-rating-v94` de alinalabaz (168,55829 cm) | 0,000012 |
| Media | 169,180278 | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y la model card no indica tamaño de la red ni memoria del entorno MuJoCo.
- GPU recomendadas: no disponible. La evidencia de evaluación se obtuvo en procesos Linux x86_64 con ONNX Runtime 1.24.4 y numpy 2.4.1, sin que se especifique aceleración por GPU.
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: ejecución como política ONNX en ONNX Runtime 1.24.4 dentro del entorno MuJoCo 3.10.0 que utiliza la Microduck Arena; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible. La única garantía de determinismo publicada es que dos procesos independientes obtuvieron las mismas cinco puntuaciones y la misma traza.

## Comparativa con modelos similares

La model card identifica las políticas base de las que deriva; sus datos completos no están en la información disponible, por lo que solo se comparan los valores publicados en la card.

| Modelo | Tipo | Puntuacion Tug of War (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r644-6ed19d80` (este) | Merge + búsqueda local | 169,180278 de media en 5 semillas | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v88` | Política base | 169,19082 (seed 1) y 168,93774 (seed 3) | no declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política base | 169,13251 (seed 2) | no declarada | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política base | 169,46935 (seed 4) | no declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v94` | Política base | 168,55829 (seed 5) | no declarada | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política base | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que es una entrada para la Microduck Arena y que no es un controlador para un robot real.
- Componentes de terceros sin licencia: las fuentes de alinalabaz, DenRakEiw, rumezhak y jrubiosainz no declaran licencia; el autor aclara que no se relicencia su trabajo y que no les consultó antes de publicar. Solo el trabajo de alexhegit declara Apache-2.0, con su texto de licencia incluido en `NOTICE`. Cualquier uso comercial queda sujeto a la licencia de cada componente original, no determinada en la información disponible.
- Ausencia de licencia propia: el campo de licencia del repositorio figura como no disponible.
- Riesgo de alucinación: no aplica de forma directa al no ser un modelo de lenguaje, pero no hay garantía de generalización fuera de las semillas y condiciones de la Arena.
- Alcance y sesgos: no se documentan sesgos ni limitaciones de idioma porque no es un modelo textual; no hay datos sobre funcionamiento en entornos distintos de MuJoCo 3.10.0 con las versiones de numpy y ONNX Runtime empleadas.
- Mejoras marginales: en las semillas 3 y 5 la búsqueda aporta 0,000179 cm y 0,000012 cm respectivamente, diferencias que pueden quedar dentro del ruido numérico de la simulación.
- Mantenimiento: 0 descargas y 0 likes, creado y actualizado en minutos el mismo día; no hay indicios de soporte, versionado posterior ni comunidad activa.
- Advertencia de uso en producción: el artefacto está pensado para competición en un space concreto, no como componente de un sistema en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r644-6ed19d80
- Microduck Arena (space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
