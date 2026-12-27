# dimpablo/Shakal

## Resumen

Shakal es una herramienta de linea de comandos (CLI) publicada por el usuario dimpablo en Hugging Face bajo el identificador `dimpablo/Shakal`, y no un modelo de lenguaje neuronal: se trata de un kit de utilidades que trabaja sobre sesiones de Google AI Mode (`udm=50`) sin consumo de GPU y con un uso declarado de memoria inferior a 60 MB. Su funcion principal es archivar hilos de conversacion, comprimir dialogos largos en cuatro cascadas sucesivas y medir la capacidad de contexto util de una sesion, eliminando ruido de navegador (HTML, JavaScript, tracebacks) mientras conserva comandos, rutas de archivo, hashes de commit y DOI.

El proyecto esta escrito en Python y se distribuye mediante clonado de repositorio e instalacion editable con `pip install -e .`. Incluye un proxy TLS local (`ShieldProxy`) y un vigilante de memoria basado en `/proc/<pid>/smaps_rollup` (`MemoryGuard`), asi como un "espectrometro" que calibra el horizonte de contexto mediante busqueda binaria sobre el tamano de entrada.

Es relevante porque propone una alternativa determinista y de bajo coste computacional a cargar modelos generativos grandes para tareas de limpieza y destilado de texto, y porque documenta una metodologia reproducible de evaluacion de contexto largo mediante una metrica propia denominada `Shakality`. No se ha publicado informacion sobre arquitectura de red neuronal, parametros, contexto nativo ni licencia, por lo que la ficha refleja esos datos como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; toolkit CLI en Python (procesamiento de texto con `bs4`/`lxml`, `RapidFuzz`, `TF-IDF` + `numpy`) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica; la herramienta mide el contexto propio de las sesiones de Google AI Mode) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (documentacion en ingles y ruso) |
| Licencia | no disponible |
| Formato de pesos | no disponible (distribucion como codigo fuente Python; sin pesos) |
| Consumo de memoria | < 60 MB de RAM declarados |
| Dependencias principales | `bs4`, `lxml`, `RapidFuzz`, `TF-IDF` + `numpy`, proxy TLS local |
| Metrica propia | Escala `Shakality` (ratio de compresion del digest frente al log bruto) |

## Arquitectura y entrenamiento

Shakal no dispone de fase de entrenamiento ni de pesos: su "arquitectura" es un pipeline de cuatro cascadas deterministas aplicadas a transcripciones de sesiones de Google AI Mode. La cascada 1 elimina el chrome web embebido (`bs4`/`lxml`: HTML, CSS, JS y menus de navegacion), en referencia a Selective Context (DOI `10.18653/v1/2023.emnlp-main.391`). La cascada 2 realiza poda guiada por fallos, colapsando volcados multilinea de `Traceback` y barras de progreso y conservando la causa raiz y los comandos que funcionan, en linea con ACON (DOI `10.48550/arXiv.2510.00615`). La cascada 3 aplica deduplicacion difusa sobre fragmentos de codigo C++ con `RapidFuzz`, segun LongCodeZip (DOI `10.48550/arXiv.2510.00446`). La cascada 4 empaqueta bloques por episodios usando `TF-IDF` y `numpy`, ordenando por densidad de informacion y recencia de sesion dentro de un presupuesto en kilobytes, para evitar el efecto Lost in the Middle (DOI `10.1162/tacl_a_00638`) y siguiendo Recursive Dialogue Memory (DOI `10.48550/arXiv.2308.15022`).

A esto se suman dos componentes de infraestructura: `resurrection.py`, con `ShieldProxy` como proxy TLS MITM local y `MemoryGuard` como watchdog basado en `/proc/<pid>/smaps_rollup`, y `measurement.py`, un espectrometro de capacidad de contexto que ejecuta busqueda binaria para encontrar el horizonte de transporte y el horizonte cognitivo, en referencia a RULER (DOI `10.48550/arXiv.2404.06654`) y NoLiMa (DOI `10.48550/arXiv.2502.05167`). El principio declarado es perder el ruido de navegador y conservar intactos comandos CLI, rutas, hashes de commit y DOI.

## Capacidades

- Compresion de carpetas de registros de chat (`*.md`, `*.txt`) en un unico digest limpio con presupuesto configurable en kilobytes (`--budget-kb`).
- Archivado y compresion de listas de hilos de proyecto multiproceso a partir de un archivo de URL (`-resurrect --save project.txt`).
- Traspaso de un hilo pesado (desde URL, archivo o portapapeles) a una sesion nueva (`-resurrect`).
- Limpieza de chrome web embebido (HTML, CSS, JS, menus de navegacion).
- Poda de tracebacks y barras de progreso conservando causas raiz.
- Deduplicacion difusa de fragmentos de codigo, con enfasis en C++.
- Empaquetado de bloques por densidad de informacion (TF-IDF) y recencia de sesion dentro de un presupuesto de tokens/kilobytes.
- Medicion del horizonte de contexto mediante busqueda binaria (`-measure`).
- Inicializacion de un perfil de navegador visible para sesiones de Google AI Mode (`-login`).
- No dispone de generacion de texto, razonamiento, vision, tool calling ni capacidades de agente propias: la generacion la realiza Google AI Mode y Shakal solo gestiona la limpieza, archivado y medicion del entorno de esa sesion.

## Casos de uso

- Depuracion de sesiones largas con IA: consolidar ocho o mas volcados de conversacion en un unico digest manteniendo comandos y rutas, adecuado porque el pipeline elimina HTML y tracebacks repetidos sin perder las cadenas de comandos utiles.
- Archivado de registros de ingenieria para auditoria: comprimir registros extensos a un fichero manejable (`shakal_digest.md`) que conserva hashes de commit y DOI, util para trazabilidad sin almacenar megabytes de ruido.
- Portabilidad de hilos entre sesiones: usar `-resurrect` para trasladar el contexto de un hilo pesado a una sesion nueva, reduciendo el riesgo de agotar el contexto transportado.
- Calibracion de contexto en pruebas internas: usar `-measure` con `--min-kb`, `--max-kb` y `--step-kb` para determinar la capacidad maxima de contexto util antes de fijar tamanos de presupuesto.
- Analisis de duplicacion en repositorios de codigo C++: aplicar la deduplicacion difusa con `RapidFuzz` sobre logs con fragmentos repetidos de codigo.
- Ejecucion en entornos sin GPU o con memoria muy limitada: el requisito declarado de menos de 60 MB de RAM permite ejecutarlo en contenedores ligeros, CI o maquinas modestas.
- Investigacion reproducibe sobre memoria de dialogo: aplicar las cuatro cascadas documentadas con referencias a los articulos citados para replicar el procedimiento de destilado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 8 sesiones de desarrollo multi-turno (`chat_stories/`, 5,86 MB de registros en bruto con DOM y bloques de codigo embebidos):

| Etapa | Volumen | Bloques | Notas |
|---|---|---|---|
| Volcados brutos (`01..08`) | 5.856,8 KB | — | Volcados sin filtrar con menus HTML y tracebacks |
| Tras strip de HTML y dedup C++ | 5.021,7 KB | 1.397 | Ruido de UI, errores sin salida y bloques repetidos eliminados |
| Digest final (`shakal_digest.md`) | 148,2 KB | ~37k tokens | `Shakality = 39,5x`, sin comandos ni DOI perdidos |

No se han publicado resultados de benchmarks comparables a MMLU, HumanEval o GSM8K, dado que la herramienta no es un modelo de lenguaje y no ejecuta evaluaciones de razonamiento. La unica metrica cuantitativa documentada es el ratio `Shakality` y el consumo de memoria inferior a 60 MB.

## Requisitos de hardware

- VRAM: no aplica; la herramienta no requiere GPU.
- Memoria RAM: menos de 60 MB declarados para el proceso.
- CPU: arquitectura x86/ARM con Python; dependencias `bs4`, `lxml`, `RapidFuzz`, `numpy` y capabilities para levantar un proxy TLS local (`ShieldProxy`).
- Caben en hardware de consumo sin restriccion: mini-PC, Raspberry Pi (no verificada), contenedores Docker y runners de CI.
- Opciones de despliegue: instalacion editable con `git clone` y `pip install -e .`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; el coste dominante es el procesamiento de texto y la busqueda binaria en `-measure`, no la inferencia de un modelo.

## Comparativa con modelos similares

No se ha identificado un modelo o herramienta comparables en la informacion proporcionada. Como referencia cualitativa de categoria (herramientas CLI de compresion y gestion de contexto), las alternativas habituales son librerias de limpieza de texto generico o frameworks de gestion de memoria de agentes, pero no se dispone de datos verificados de sus parametros, licencias ni rendimiento en esta fuente, por lo que la comparativa cuantitativa se declara como no disponible.

| Aspecto | Shakal | Alternativas comparables |
|---|---|---|
| Tipo | CLI en Python, sin GPU | no disponible |
| Parametros | no aplica | no disponible |
| Contexto | no aplica (mide contexto ajeno) | no disponible |
| Consumo de RAM | < 60 MB | no disponible |
| Metrica publicada | `Shakality = 39,5x` | no disponible |
| Licencia | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni responde preguntas por si mismo. Depende de Google AI Mode como backend externo.
- La licencia no esta declarada en la model card ni en los metadatos de Hugging Face; no es seguro su uso comercial sin consultar al autor.
- No se documentan idiomas soportados ni calidad multilingue; la documentacion existe en ingles y ruso.
- Riesgo de alucinacion no aplicable al componente de compresion, pero la medicion de contexto depende del comportamiento del backend Google AI Mode, sujeto a cambios no anunciados.
- El proxy TLS MITM local (`ShieldProxy`) intercepta trafico: requiere configuracion y revision cuidadosa en entornos compartidos o corporativos.
- La metrica `Shakality` se ha calculado sobre un corpus propio de 8 sesiones y 5,86 MB; no hay validacion externa ni conjuntos de evaluacion publicos.
- El pipeline es "lossy" sobre el ruido de navegador y declara ser "lossless" sobre comandos, rutas, hashes y DOI, pero esa garantia no se ha verificado con auditoria independiente.
- El espacio de nombres (`dimpablo/Shakal`) en Hugging Face corresponde a una herramienta de codigo, no a un modelo de pesos; los consumidores que esperen un modelo estandar no deberian intentar cargarlo con transformers.

## Enlaces

- Hugging Face: https://huggingface.co/dimpablo/Shakal
- Repositorio GitHub: https://github.com/pigeondoves/Shakal (organizacion: https://github.com/pigeondoves)
- Mirror Gitee: https://gitee.com/dimpablo
- Perfil Hugging Face del autor: https://huggingface.co/dimpablo
- Referencia Selective Context: DOI 10.18653/v1/2023.emnlp-main.391
- Referencia ACON: DOI 10.48550/arXiv.2510.00615
- Referencia LongCodeZip: DOI 10.48550/arXiv.2510.00446
- Referencia Recursive Dialogue Memory: DOI 10.48550/arXiv.2308.15022
- Referencia Lost in the Middle: DOI 10.1162/tacl_a_00638
- Referencia RULER: DOI 10.48550/arXiv.2404.06654
- Referencia NoLiMa: DOI 10.48550/arXiv.2502.05167
