# jrubiosainz/microduck-tug-r157-d60acdcd

## Resumen

`microduck-tug-r157-d60acdcd` es una política neuronal para el escenario Tug of War de la Microduck Arena, un entorno de simulación de robots articulados publicado por el autor jrubiosainz. El modelo no controla un robot real: es una entrada de competición que predice acciones de control a partir del estado de la simulación, evaluada con MuJoCo 3.10.0 y ejecutada mediante ONNX Runtime 1.24.4.

Su relevancia radica en que es un *remix* declarado: cada una de las cinco rondas de rating parte de la mejor política publicada para esa semilla por otros autores (alinalabaz, DenRakEiw) y añade una búsqueda propia que ajusta unos pocos valores de acción al final de la ronda, manteniendo solo los cambios que mejoran la puntuación en el código de la Arena. Las primeras 26 acciones de cada ronda quedan intactas.

La arquitectura concreta, el número de parámetros y la longitud de contexto no se detallan en la información disponible. El repositorio declara un tamaño de 0,0 GB y una política identificada por el hash SHA-256 `d60acdcde3f94352c573cd4da53b912084f5d37cc9daf646c88972ba7902ddc9`, reproducible en dos procesos Linux x86_64 independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para robótica simulada; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política de control por pasos, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es ONNX |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible; el autor indica que las fuentes de terceros no declaran licencia y que el trabajo de alexhegit es Apache-2.0 |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repo | 0,0 GB |
| Hash de la politica | d60acdcde3f94352c573cd4da53b912084f5d37cc9daf646c88972ba7902ddc9 |
| Relacion con modelos base | merge |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada para la tarea Tug of War de la Microduck Arena, un entorno de simulación física de robots tipo Microduck. La model card no describe la arquitectura interna (capas, dimensiones, mecanismo de atención o si emplea redes fully-connected, CNN o transformer), por lo que no es posible detallar su diseño. Lo que sí se documenta es el procedimiento de construcción: es un *merge* de veinte modelos base publicados por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz).

El entrenamiento combina dos componentes. Por un lado, cada ronda de rating arranca de la mejor política publicada para esa semilla y se aplica una búsqueda propia que modifica únicamente unos pocos valores de acción cerca del final de la ronda, reejecutando la simulación con el código de la Arena y conservando el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada ronda no se tocan. Por otro lado, todas las rondas de copa (el resto de enfrentamientos) las juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`.

No se menciona el uso de RLHF, DPO ni ningún método de alineación, lo cual es coherente con el dominio de control robótico simulado.

## Capacidades

- Generación de acciones de control para el escenario Tug of War de la Microduck Arena en simulación.
- Reproducibilidad determinista: dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 produjeron los mismos cinco resultados y la misma traza, documentado en `x86-replay-receipt.json`.
- Ejecución sobre el código oficial de la Arena para validar cada modificación introducida por la búsqueda.
- Evaluación por semillas: cinco rondas de rating independientes (Seed 1 a Seed 5) con puntuaciones individuales verificables.
- No tiene capacidades de razonamiento, generación de texto, código, matemáticas, visión ni tool calling; no es un modelo de lenguaje.
- No está indicado que soporte agentes ni multi-step reasoning en el sentido de un LLM.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: el modelo se inscribe como entrada en el espacio `microduck-arena` y se enfrenta a otras políticas en el escenario Tug of War, sirviendo para medir distancias recorridas en centímetros por semilla.
- Reproducción de resultados de investigación en robótica simulada: gracias al hash SHA-256 de la política y al recibo de repetición `x86-replay-receipt.json`, otro investigador puede reinstanciar el entorno con MuJoCo 3.10.0 y ONNX Runtime 1.24.4 y verificar los 169,008689 cm de media.
- Punto de partida para búsqueda evolutiva de políticas: al conservar intactas las primeras 26 acciones y documentar exactamente qué cambios se introdujeron al final de cada ronda, el modelo sirve como base reproducible para experimentar con ajustes locales de acciones.
- Estudio de técnicas de *model merging* en robótica: agregando veinte políticas de cinco autores distintos con relación `merge`, el repositorio documenta un caso real de combinación de pesos y de asignación de créditos entre autores.
- Benchmark de pipelines de inferencia ONNX en entornos de simulación física: la combinación fija numpy 2.4.1 + MuJoCo 3.10.0 + ONNX Runtime 1.24.4 permite probar el rendimiento y la consistencia de un stack de inferencia en un entorno controlado.
- Referencia sobre prácticas de atribución y licencias en modelos derivados: la model card detalla créditos por autor, la inclusión del texto Apache-2.0 de alexhegit y la ausencia de licencias declaradas en el resto de fuentes, lo que lo convierte en un ejemplo documentado de merging con trazabilidad legal.

## Benchmarks y rendimiento

| Ronda de rating | Resultado (cm) | Origen | Aportacion de la busqueda propia |
|---|---|---|---|
| Seed 1 | 169,06554 | Bout de alinalabaz `tug-rating-v47` (169,05892 cm) | +0,006616 cm |
| Seed 2 | 169,12681 | Bout de DenRakEiw `git-pull-force-v17v-169007` (169,12681 cm) | Sin cambios |
| Seed 3 | 168,82381 | Bout de alinalabaz `tug-rating-v23` (168,82331 cm), sobre DenRakEiw `git-pull-force-v16-169004` | +0,000495 cm |
| Seed 4 | 169,46930 | Bout de DenRakEiw `git-pull-force-v17i-169006` (169,46826 cm) | +0,001037 cm |
| Seed 5 | 168,55799 | Bout de alinalabaz `tug-rating-v45` (168,55799 cm) | Mismo resultado; 28 valores de acción ajustados |
| Media | 169,008689 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni equivalentes de robótica) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB y el artefacto es ONNX, pero no se detalla el número de parámetros ni la huella de memoria.
- GPU recomendadas: no disponibles; la model card no menciona hardware concreto. Se documenta ejecución en Linux x86_64 con ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no confirmada. Existen modelos hermanos del mismo ecosistema con sufijo `rocm` (por ejemplo `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` y `alexhegit/microduck-tug-rocm`), lo que sugiere ejecuciones en hardware AMD ROCm, pero este modelo en concreto no lo aclara.
- Opciones de despliegue: ONNX Runtime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0. No se citan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles. Sí se documenta que dos procesos separados obtuvieron los mismos resultados y la misma traza, lo que apunta a reproducibilidad determinista.

## Comparativa con modelos similares

| Modelo | Tamano / parametros | Contexto | Resultado en Arena | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r157-d60acdcd` (este) | no disponible (repo 0,0 GB, ONNX) | no aplica | Media 169,008689 cm en 5 semillas | no disponible | Público en HF, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v47` | no disponible | no aplica | 169,05892 cm (Seed 1) | no disponible | Público en HF |
| `DenRakEiw/microduck-git-pull-force-v17v-169007` | no disponible | no aplica | 169,12681 cm (Seed 2) | no disponible | Público en HF |
| `alinalabaz/microduck-tug-rating-v45` | no disponible | no aplica | 168,55799 cm (Seed 5) | no disponible | Público en HF |

El modelo es un refinamiento marginal sobre políticas existentes del mismo ecosistema Microduck, con ganancias de entre 0 y 0,0066 cm por semilla. La licencia de los modelos comparables no está declarada en la información disponible, por lo que no es posible comparar condiciones de reutilización.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que este modelo no es un controlador para un robot real.
- Dominio muy restringido: la política está entrenada exclusivamente para el escenario Tug of War de la Microduck Arena; no generaliza a otras tareas ni a entornos no vistos.
- Mejora marginal: las ganancias sobre las políticas base son del orden de milésimas de centímetro (0,000495 cm en Seed 3, 0,006616 cm en Seed 1) y nulas en Seed 2; no debe esperarse una mejora sustancial.
- Sesgos y alucinaciones: no aplica el concepto de alucinación en modelos de control, pero el comportamiento está condicionado por los sesgos heredados de las veinte políticas base con las que se hizo el *merge*.
- Idioma y contexto: no aplica; no es un modelo de lenguaje y no tiene longitud de contexto definida en la información disponible.
- Riesgo legal en producción: la model card reconoce que las fuentes de terceros no declaran licencia y que no se pidió permiso a sus autores antes de publicar. Solo el trabajo de alexhegit es Apache-2.0 (con su texto incluido). El autor pide que cualquier autor que objete abra una discusión en el repositorio. No hay licencia propia declarada, por lo que el uso comercial queda sin marco claro.
- Trazabilidad de atribuciones: el repositorio depende de un archivo `NOTICE` que lista cada fuente con su revisión exacta; si se redistribuye el modelo, debe conservarse dicha atribución.
- Baja señal de adopción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia independiente de uso más allá de la reproducción documentada en el runner 5 de la Arena.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r157-d60acdcd
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de la red de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base de las rondas de rating: https://huggingface.co/alinalabaz/microduck-tug-rating-v47
- Modelo base de las rondas de rating: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17v-169007
- Modelo base de las rondas de rating: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Modelo base de las rondas de rating: https://huggingface.co/alinalabaz/microduck-tug-rating-v45
- Modelo base de la cadena de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la cadena de la red de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
