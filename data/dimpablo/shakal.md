# dimpablo/Shakal

## Resumen

Shakal es una herramienta de linea de comandos (CLI) publicada por el desarrollador independiente dimpablo en Hugging Face, GitHub (`pigeondoves/Shakal`) y Gitee. No es un modelo de lenguaje neuronal: es un conjunto de utilidades para gestionar y comprimir sesiones largas de Google AI Mode (`udm=50`), con gestion de memoria, archivado de hilos y compresion en cascada del historial de dialogo. Su propuesta es evitar cargar un modelo neuronal de varios gigabytes para limpiar texto, usando en su lugar heuristicas y tecnicas clasicas de procesamiento de lenguaje (bs4, RapidFuzz, TF-IDF) con un consumo inferior a 60 MB de RAM y sin GPU.

El proyecto aborda el problema de las sesiones de chat con contexto extenso: los volcados brutos con DOM de navegador, bloques de codigo y tracebacks saturan la memoria y degradan la calidad. Shakal aplica cuatro cascadas de compresion (eliminacion de HTML/JS, poda de errores irrecuperables, deduplicacion difusa de codigo C++ y empaquetado episodico por densidad de informacion) para reducir volcados de 5,86 MB a un digest de 148,2 KB, manteniendo intactos comandos CLI, rutas de ficheros, hashes de commit y DOI. Incluye ademas un proxy TLS local (`ShieldProxy`) y un watchdog de memoria (`MemoryGuard`) para evitar cierres por falta de memoria del navegador.

Es relevante para desarrolladores que trabajen con sesiones de IA extremadamente largas en hardware modesto, o que necesiten archivar conversaciones tecnicas reduciendo el ruido sin perder informacion operativa. No dispone de pesos descargables ni de pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: herramienta CLI, no modelo neuronal (cascadas de bs4/lxml, RapidFuzz, TF-IDF, numpy) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el digest debe encajar en el `--budget-kb` configurable) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Business Source License 1.1 (BSL-1.1), cambia a Apache-2.0 el 2030-12-27 |
| Formato de pesos | No disponible (no contiene pesos) |

## Arquitectura y entrenamiento

Shakal no se entrena: es un conjunto de scripts Python empaquetados para instalacion via `pip install -e .`. Su pipeline tiene cuatro cascadas secuenciales mas dos componentes de instrumentacion. La cascada 1 elimina bloques de HTML/CSS/JS y ruido de navegacion con `bs4`/`lxml`, siguiendo la linea de Selective Context (DOI: `10.18653/v1/2023.emnlp-main.391`). La cascada 2 colapsa tracebacks multilinea y barras de progreso, conservando la causa raiz y los comandos que funcionan (ACON, `10.48550/arXiv.2510.00615`). La cascada 3 realiza deduplicacion difusa con `RapidFuzz` sobre fragmentos de codigo y pegas repetidas (LongCodeZip, `10.48550/arXiv.2510.00446`). La cascada 4 empaqueta por densidad de informacion y recencia del episodio con TF-IDF y numpy, respetando un presupuesto en KB para mitigar *Lost in the Middle* (`10.1162/tacl_a_00638`) y basandose en Recursive Dialogue Memory (`10.48550/arXiv.2308.15022`).

Los componentes operativos son `resurrection.py`, que arranca un proxy TLS MITM local (`ShieldProxy`, por defecto en `127.0.0.1:8899`, puerto configurable con `--port`) para limitar payloads JSON sobredimensionados y evitar que el navegador se quede sin memoria, y un watchdog `MemoryGuard` que lee `/proc/<pid>/smaps_rollup` (PSS) para cerrar procesos antes de que se disparase el OOM kill. El espectrometro de capacidad (`measurement.py`) realiza busqueda binaria del horizonte de contexto, inspirado en RULER (`10.48550/arXiv.2404.06654`) y NoLiMa (`10.48550/arXiv.2502.05167`).

## Capacidades

- Compresion de carpetas de registros de chat (`*.md`, `*.txt`) en un unico digest final con presupuesto configurable en KB (`--budget-kb`).
- Anulacion (resurreccion) de hilos de Google AI Mode y listas de URLs de proyecto, con o sin compresion (`-resurrect`).
- Transferencia de un hilo pesado desde URL, fichero o portapapeles a una sesion nueva, copiando la nueva URL al portapapeles y abriendo el navegador con `xdg-open`.
- Eliminacion de ruido de navegador (HTML/CSS/JS), trazas de error irrecuperables y listados repetidos.
- Deduplicacion difusa de bloques de codigo y pasteos repetidos.
- Conservacion integra de comandos CLI, rutas de ficheros, hashes de commit y DOI.
- Espectrometro de capacidad de contexto largo mediante busqueda binaria (`-measure --min-kb --max-kb --step-kb`).
- Proxy local TLS MITM con cap de payload y watchdog de memoria PSS.
- Modo `-login` para inicializar o refrescar el perfil de navegador `~/.camoufox_profile`.
- Sin soporte de tool calling, agentes, vision, audio ni razonamiento multi-paso propio: la "capacidad conversacional" la proporciona el servicio remoto de Google AI Mode, no Shakal.

## Casos de uso

- Archivado de sesiones de desarrollo largas: ejecutar `shakal ../chat_stories --budget-kb 150` sobre uno o varios volcados reduce el historial a un digest compacto que se puede retomar sin perder comandos ni rutas clave.
- Continuacion de hilos de programacion extensos en hardware modesto: `shakal -resurrect` sobre una URL o un fichero de URLs recupera el hilo en una sesion nueva sin superar la memoria disponible del navegador.
- Limpieza de registros antes de reenviarlos a otro LLM: las cascadas 1 a 3 eliminan DOM, tracebacks vacios y duplicados, dejandomaterial operativo y reduciendo el coste de tokens en la siguiente llamada.
- Calibracion de horizontes de contexto: `shakal -measure --min-kb 32 --max-kb 512 --step-kb 32` permite obtener empiricamente el punto de degradacion de un servicio o modelo antes de fijar politicas de troceado.
- Integracion en flujos de CI o entornos headless: el CLI se instala via `pip install -e .` y puede ejecutarse sin GPU y con menos de 60 MB de RAM, sirviendo como paso de preprocesado de logs tecnicos.
- Analisis forense de conversaciones: la conservacion garantizada de DOI, hashes de commit y rutas de ficheros lo hace adecuado para auditar que se ejecuto en sesiones previas.
- Gestion de proyectos multihilo: `shakal -resurrect project.txt --shakal --save --budget-kb 150` archiva una lista completa de URLs en un unico digest con presupuesto fijo.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre 8 sesiones multiturno (`chat_stories/`, 5,86 MB de registros brutos):

| Etapa del pipeline | Volumen de datos | Bloques | Notas |
|---|---|---|---|
| Volcados brutos (01..08) | 5.856,8 KB | — | Volcados sin filtrar con menus HTML y tracebacks |
| Tras eliminacion de HTML y deduplicacion C++ | 5.021,7 KB | 1.397 | Eliminado ruido de UI, errores sin salida y bloques repetidos |
| Digest final (`shakal_digest.md`) | 148,2 KB | ~37k tokens | `Shakality = 39,5x` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, porque Shakal no es un modelo de lenguaje evaluable con esas metricas.

## Requisitos de hardware

- RAM: menos de 60 MB en ejecucion (dato declarado por el autor); apto para maquinas de gama baja.
- GPU: no requerida. La herramienta no usa CUDA ni inferencia local.
- CPU: cualquier x86_64/ARM capaz de ejecutar Python 3 con las dependencias `bs4`, `lxml`, `rapidfuzz`, `numpy`.
- Almacenamiento: el repositorio y las dependencias no requieren descarga de pesos.
- Despliegue: instalacion via `pip install --break-system-packages -e .` tras clonar `https://github.com/pigeondoves/Shakal.git`; se integra en flujos CLI locales. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Dependencias externas en tiempo de ejecucion: navegador (con soporte para `~/.camoufox_profile`), `xclip`/`xsel`/`wl-copy` para clipboard y `xdg-open` para abrir URLs.
- Latencia y throughput: no disponible en la informacion proporcionada; el unico dato temporal es el proxy local y el watchdog, sin cifras de rendimiento.

## Comparativa con modelos similares

| Herramienta | Naturaleza | Recursos | Reduccion de contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shakal | CLI de compresion de sesiones Google AI Mode | <60 MB RAM, sin GPU | 39,5x (5,86 MB a 148,2 KB) | BSL-1.1 (pasa a Apache-2.0 en 2030-12-27) | GitHub, Gitee, Hugging Face |
| Selective Context (ENLP 2023) | Metodo de compresion de prompts | Requiere LM + embedding por bloque | No disponible | Segun el paper, no es un proyecto distribuido | Paper DOI `10.18653/v1/2023.emnlp-main.391` |
| LongCodeZip (2025) | Metodo de compresion de codigo | Requiere modelo y GPU | No disponible | Segun el paper, no es un proyecto distribuido | Paper DOI `10.48550/arXiv.2510.00446` |
| Recursive Dialogue Memory (2023) | Tecnica de memoria episodica | Variable segun implementacion | No disponible | Paper de referencia | Paper DOI `10.48550/arXiv.2308.15022` |

Shakal se distingue de estas tecnicas por empaquetarlas en una herramienta CLI ejecutable en local, sin modelo neuronal, especifica para sesiones de Google AI Mode. No se han encontrado alternativas directas comparables publicadas.

## Limitaciones y advertencias

- Es un CLI, no un modelo: no genera texto ni razona. La calidad de las sesiones depende integramente del servicio externo Google AI Mode (`udm=50`).
- Compresion con perdida en "ruido de navegador": el propio autor declara *lossy on browser fluff*, por lo que cierta informacion contextual del DOM o de los errores secundarios se descarta.
- Dependencia de Google AI Mode y de un perfil de navegador especifico (`~/.camoufox_profile`): un cambio en el formato o en el protocolo del servicio puede romper la herramienta.
- No se ha publicado evaluacion independiente ni cobertura de idiomas; las pruebas reportadas son 8 sesiones, un conjunto reducido.
- El proxy local `ShieldProxy` realiza inspeccion TLS MITM en `127.0.0.1`; debe habilitarse solo en entornos controlados y revisarse la gestion de certificados.
- Licencia BSL-1.1: el uso comercial puede requerir licencia aparte hasta el cambio a Apache-2.0 el 2030-12-27; conviene consultar el fichero `LICENSE` y contactar con el autor para usos comerciales.
- No hay garantia de soporte: cero descargas y cero likes en el momento de la ficha indican un proyecto muy incipiente, publicado el 2026-12-27 y actualizado el 2026-12-28, sin historial de versiones publico en la informacion disponible.
- Riesgo de alucinacion: no aplica al CLI en si, pero el digest comprimido puede inducir al LLM remoto a perder matices al reducir 39,5x el material original.

## Enlaces

- Hugging Face: https://huggingface.co/dimpablo/Shakal
- GitHub: https://github.com/pigeondoves/Shakal
- Gitee (mirror): https://gitee.com
- Referencia Selective Context: DOI 10.18653/v1/2023.emnlp-main.391
- Referencia ACON: DOI 10.48550/arXiv.2510.00615
- Referencia LongCodeZip: DOI 10.48550/arXiv.2510.00446
- Referencia Recursive Dialogue Memory: DOI 10.48550/arXiv.2308.15022
- Referencia Lost in the Middle: DOI 10.1162/tacl_a_00638
- Referencia RULER: DOI 10.48550/arXiv.2404.06654
- Referencia NoLiMa: DOI 10.48550/arXiv.2502.05167
- Contacto Telegram: https://t.me/pigeondoves
- Contacto email: dimpablo@yandex.ru
