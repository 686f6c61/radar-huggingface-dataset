# botdevhq/mlx-serve-releases

## Resumen

`botdevhq/mlx-serve-releases` no es un modelo de lenguaje, sino un repositorio de distribucion de binarios precompilados para Apple Silicon del servidor de inferencia `mlx-serve`, mantenido por el usuario `botdevhq` a partir de su fork del proyecto original de David Dalcu (`ddalcu/mlx-serve`). El repositorio aloja los paquetes `darwin/arm64` listos para ejecutar con la CLI `botdev-local`, con el objetivo de evitar compilar MLX y sus dependencias en macOS.

La version mas reciente es `v26.12.4-botdev.9`, publicada en diciembre de 2026 para macOS 26.2 o superior, con un tarball de 107.678.898 bytes y SHA-256 `0e0cf2d94d68492021dee98581a59bafe59f415bb1f812315d2d07f754fe5311`. El repositorio ocupa 0,6 GB e incluye los artefactos de tres releases consecutivas (`botdev.7`, `botdev.8` y `botdev.9`).

La relevancia practica de este repositorio es acotada: interesa a quienes quieran servir discretamente modelos MLX en Macs con chip de Apple, no a quienes busquen evaluar pesos o capacidades de un modelo concreto. La version `botdev.9` anade entrada de imagen para modelos Mistral 5 mediante la torre de vision Pixtral, con carga diferida de la torre y mecanismos de ahorro de memoria en equipos con menos de 6 GiB de margen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de binarios de un servidor de inferencia MLX (no es un modelo de pesos) |
| Parametros totales | No disponible (el repositorio no contiene pesos de modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo y la configuracion del servidor) |
| Tipos de cuantizacion | No disponible (no especificado; gestionado por MLX en tiempo de carga) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica: el repositorio distribuye tarballs `.tar.gz` con binarios `darwin/arm64` (`bin/mlx-serve`, `libmlx.dylib`, `libmlxc.dylib`, `libllama.dylib`, `libjaccl.dylib`, `mlx.metallib`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento en este repositorio. Lo que contiene es un runtime compilado para Apple Silicon construido a partir del codigo fuente de `github.com/botdevhq/mlx-serve`, un fork de `ddalcu/mlx-serve`. El paquete incluye binario ejecutable, bibliotecas dinamicas (incluidas `libllama.dylib` y `libjaccl.dylib`, esta ultima para comunicaciones colectivas) y el kernel compilado `mlx.metallib`.

La ­elaboracion tecnica reseñable esta en el proceso de empaquetado y en las optimizaciones del servidor, no en un modelo: dependencias autocontenidas sin Homebrew ni `/usr/local`, un unico `rpath` (`@executable_path/../lib`), firma ad-hoc y un `MANIFEST.txt` con tamano y SHA-256 de cada fichero. En la version `botdev.9` destaca la gestion de memoria de la torre de vision Pixtral para modelos Mistral 5: la torre se carga al recibir la primera imagen (coste de 0 GiB hasta entonces), se puede desactivar con `--no-vision`, y en Macs con menos de 6 GiB de margen (Macs de 48 GB) las capturas grandes se reducen antes de procesarlas y la torre se descarga antes de que el modelo lea el prompt. La velocidad de decodificacion con una peticion y MTP desactivado queda dentro del 0,4 % de `botdev.8` en M4 Pro y M5 Ultra.

## Capacidades

- Ejecucion de un servidor de inferencia local en macOS sobre Apple Silicon (`darwin/arm64`, macOS 26.2 o superior).
- Servicio de modelos Mistral 5, incluida la variante Mistral 5 Nano 95B, con la aceleracion implementada en releases previas (`botdev.8`).
- Entrada de imagen desde `botdev.9` en modelos Mistral 5 mediante la torre de vision Pixtral, con carga diferida y opcion de desactivarla.
- Gestion de memoria adaptativa para equipos de memoria unificada limitada (Macs de 48 GB).
- Autoactualizacion de CLI y runtime mediante `botdev-local update`, migrando tambien los modelos descargados.
- No se documentan capacidades de tool calling, agentes, razonamiento extendido ni audio; dependen del modelo servido, no del runtime.

## Casos de uso

- Inferencia local en un Mac Apple Silicon sin toolchain de compilacion: instalacion mediante `curl -fsSL https://bot.dev/local/install.sh | sh` y arranque con `~/.local/bin/botdev-local run`, evitando compilar MLX y sus dependencias.
- Procesamiento local de capturas de pantalla con modelos Mistral 5: la torre Pixtral se carga solo al recibir la primera imagen, de modo que un flujo de texto no paga el coste de memoria de la vision.
- Despliegue en Macs de 48 GB con presupuesto de memoria ajustado: el runtime reduce capturas grandes y descarga la torre de vision antes de la lectura del prompt, lo que permite mantener el modelo en memoria.
- Servicio de solo texto con huella de memoria minima: `botdev-local run --no-vision` evita cargar la torre de vision cuando no se necesitan imagenes.
- Reproducibilidad y auditoria de despliegues: el bundle incluye `MANIFEST.txt` con tamano y SHA-256 de cada fichero, y la release publica el SHA-256 del tarball, lo que permite verificar integridad en pipelines internos.
- Automatizacion de actualizaciones en flotas de puestos de desarrollo: `botdev-local update` alinea CLI, runtime y modelos en un solo comando, y los releases antiguos permanecen publicados para no romper enlaces ni instalaciones existentes.
- Integracion en entornos sin permisos de administracion: el bundle no depende de Homebrew ni de bibliotecas en `/usr/local`, por lo que puede instalarse en el directorio de usuario (`~/.local/bin`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Como unica referencia de rendimiento, la model card indica que la velocidad de decodificacion con una peticion y MTP desactivado en `botdev.9` queda dentro del 0,4 % de `botdev.8` en M4 Pro y M5 Ultra; no se ofrecen cifras absolutas de tokens por segundo.

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon (`darwin/arm64`) con macOS 26.2 o superior. No hay binarios para Linux ni x86.
- VRAM: no aplica; en Apple Silicon se usa memoria unificada. La memoria libre necesaria depende del modelo servido, no del runtime.
- Umbrales documentados: en equipos con menos de 6 GiB de margen (mencionados como Macs de 48 GB) se activa el escalado de capturas y la descarga de la torre de vision.
- Hardware de referencia para pruebas: M4 Pro y M5 Ultra segun la model card.
- Coste de memoria de la vision: 0 GiB hasta la primera imagen; se libera con `--no-vision` o al descargar la torre.
- Despliegue: paquete tarball autocontenido (`107.678.898` bytes en `botdev.9`), instalacion mediante `bot.dev/local/install.sh` y ejecucion con la CLI `botdev-local`.
- Firma: ad-hoc, por lo que las descargas con navegador quedan en cuarentena por Gatekeeper; funciona con `curl` o `botdev-local`.
- Latencia y throughput: no disponibles en cifras absolutas.

## Comparativa con modelos similares

Este repositorio no es un modelo, por lo que no se compara con modelos de lenguaje. A continuacion se compara con el proyecto del que deriva y con herramientas de ranuracion equivalentes en Apple Silicon.

| Proyecto | Tipo | Plataforma | Distribucion | Licencia |
|---|---|---|---|---|
| `botdevhq/mlx-serve-releases` (este) | Servidor de inferencia MLX empaquetado | macOS arm64, macOS 26.2+ | Tarball precompilado con CLI `botdev-local` | MIT |
| `botdevhq/mlx-serve` | Codigo fuente del servidor (fork) | macOS arm64 | Compilacion desde fuente | MIT |
| `ddalcu/mlx-serve` | Proyecto original del que deriva el fork | macOS arm64 | Compilacion desde fuente | MIT |
| MLX (Apple) | Framework de aprendizaje automatico | Apple Silicon | Paquete Python / C++ | MIT (ver licencia del proyecto) |

No se dispone de datos comparativos de rendimiento entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no entrena nada y no debe evaluarse por capacidades lingueisticas. Cualquier valoracion de calidad depende del modelo que se sirva.
- Solo macOS arm64 y macOS 26.2 o superior; sin soporte para Linux, Windows ni x86.
- Firma ad-hoc: los tarballs descargados con navegador son bloqueados o puestos en cuarentena por Gatekeeper. Para instalacion automatizada conviene `curl` o `botdev-local`.
- Es un fork de terceros de `ddalcu/mlx-serve`; los avisos de licencia y terceros se reparten entre `LICENSE`, `LICENSE-APACHE-2.0` y `NOTICE`, y conviene revisarlos antes de redistribuir el bundle.
- El repositorio acumula varias releases (`botdev.7`, `botdev.8`, `botdev.9`) en el mismo espacio; verificar el SHA-256 del tarball que se vaya a desplegar para no instalar una version antigua por error.
- Algunas releases son de solo texto (por ejemplo `botdev.8` no incluye vision); las instalaciones fijadas a una version pueden no recibir las capacidades de imagen.
- La model card no documenta cuantizaciones soportadas, idiomas ni requisitos de memoria por modelo; estos datos deben consultarse en `https://bot.dev/local` o en la documentacion del modelo concreto.
- Menciona benchmarks sin cifras publicadas en la informacion disponible; no hay evidencia cuantitativa de rendimiento frente a otras herramientas de ranuracion.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poco soporte comunitario verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/botdevhq/mlx-serve-releases
- Codigo fuente del fork: https://github.com/botdevhq/mlx-serve
- Proyecto original: https://github.com/ddalcu/mlx-serve
- Sitio de la CLI y documentacion: https://bot.dev/local
- Script de instalacion: https://bot.dev/local/install.sh
- Release fuente `v26.12.4-botdev.9`: https://github.com/botdevhq/mlx-serve/releases/tag/v26.12.4-botdev.9
