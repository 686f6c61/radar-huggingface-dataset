# botdevhq/mlx-serve-releases

## Resumen
`botdevhq/mlx-serve-releases` no es un modelo de lenguaje, sino un repositorio de distribucion de binarios precompilados para Apple Silicon del proyecto `mlx-serve`, una herramienta de inferencia basada en MLX (el framework de Apple para aceleracion en chips de la serie M). El autor, `botdevhq`, publica aqui los bundles de macOS arm64 generados directamente desde el codigo fuente de su fork de `ddalcu/mlx-serve`, pensados para usarse con la CLI `botdev-local` alojada en `bot.dev/local`.

La ultima release documentada es `v26.12.4-botdev.7`, dirigida a macOS 26.2 o superior en arquitectura `darwin/arm64`, con un tarball de 108.256.757 bytes y hash SHA-256 publicado. El paquete incluye binarios y librerias dinamicas (`mlx-serve`, `libmlx.dylib`, `libmlxc.dylib`, `libllama.dylib`, `libjaccl.dylib`, `mlx.metallib`) sin dependencias de Homebrew ni de `/usr/local`, lo que simplifica el despliegue en equipos Apple Silicon.

Su relevancia es operativa: permite ejecutar un servidor de inferencia MLX local en Macs sin compilar desde fuente ni gestionar dependencias externas, con firma ad-hoc que funciona al descargar con `curl` o mediante `botdev-local`, aunque Gatekeeper pondra en cuarentena las descargas hechas desde navegador. No contiene pesos de modelo ni datos de arquitectura neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es un runtime de inferencia (MLX) empaquetado como binarios para Apple Silicon |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el runtime puede cargar modelos MLX, pero la card no detalla cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo contiene binarios `.dylib`/`.metallib` y un tarball `.tar.gz`, no pesos) |

## Arquitectura y entrenamiento
El repositorio no contiene entrenamiento ni pesos. Distribuye un runtime compilado desde el fork `botdevhq/mlx-serve` del proyecto original `ddalcu/mlx-serve`, construido sobre MLX, el framework de arrays y aprendizaje automatico de Apple optimizado para GPU unificada de Apple Silicon (Metal). El bundle incluye `libmlx.dylib`, `libmlxc.dylib`, `libllama.dylib` (integracion con llama.cpp), `libjaccl.dylib` (comunicacion colectiva JACCL de Apple) y `mlx.metallib` (kernels Metal precompilados).

La release `v26.12.4-botdev.7` corresponde al tag de fuente homonimo (commit `f66308fe`, con commit de codigo `e876f715`) y se compila para `darwin/arm64` sobre macOS 26.2 o superior. El enlazado usa un unico rpath `@executable_path/../lib`, lo que elimina la necesidad de Homebrew o librerias en `/usr/local`. La firma es ad-hoc. Los avisos de licencias de terceros se recogen en `LICENSE-APACHE-2.0` y `NOTICE`, ademas del `LICENSE` MIT heredado de `ddalcu/mlx-serve`.

## Capacidades
- Ejecucion de inferencia local de modelos en formato MLX sobre Apple Silicon mediante el servidor `mlx-serve`.
- Carga de modelos a traves de la libreria `libllama.dylib`, lo que sugiere soporte de modelos en formatos compatibles con llama.cpp ademas de MLX puro.
- Comunicacion colectiva entre dispositivos mediante JACCL (`libjaccl.dylib`), util para inferencia distribuida en clusters de Macs.
- Kernels Metal precompilados (`mlx.metallib`) para aceleracion en GPU unificada.
- Instalacion mediante script (`curl -fsSL https://bot.dev/local/install.sh | sh`) y ejecucion con `botdev-local run`.
- Distribucion autocontenida sin dependencias externas de sistema.
- No se documentan capacidades de generacion, vision, tool calling, agentes ni multilingues porque el artefacto no es un modelo.

## Casos de uso
- Despliegue de servidor de inferencia local en Macs Apple Silicon: el bundle permite arrancar `mlx-serve` sin compilar desde fuente ni instalar Homebrew, reduciendo el tiempo de puesta en marcha en estaciones de desarrollo.
- Entornos de investigacion con hardware Apple: investigadores que necesitan ejecutar modelos MLX en Mac Studio o MacBook Pro pueden usar el tarball y el script de instalacion para tener un runtime reproducible con hash SHA-256 verificable.
- Pipelines de CI/CD para proyectos MLX en macOS: al fijar una release concreta (`v26.12.4-botdev.7`) y su SHA-256, se puede integrar el binario en runners macOS arm64 para pruebas de inferencia deterministas.
- Distribucion interna en empresas: el binario firmado ad-hoc y sin dependencias de `/usr/local` facilita empaquetarlo en imagenes o perfiles corporativos de macOS 26.2 o superior.
- Clusters de Macs para inferencia distribuida: la inclusion de `libjaccl.dylib` habilita escenarios de comunicacion colectiva entre nodos Apple Silicon, util en laboratorios con varios equipos.
- Evaluacion de rendimiento en hardware Apple: la card remite a `bot.dev/local` para benchmarks y seleccion de hardware, por lo que el bundle sirve como base para reproducir esas mediciones en equipos propios.
- Uso con la CLI `botdev-local`: el flujo documentado (`botdev-local run`) esta pensado para usuarios que quieren lanzar el servidor con un solo comando en su Mac.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `https://bot.dev/local` para consultar benchmarks y recomendaciones de hardware, pero no incluye cifras en el repositorio.

## Requisitos de hardware
- Plataforma obligatoria: Apple Silicon (`darwin/arm64`), es decir, chips de la serie M (M1, M2, M3, M4 y variantes Pro, Max y Ultra).
- Sistema operativo: macOS 26.2 o superior.
- VRAM: no aplica en el sentido tradicional; el runtime usa memoria unificada del chip Apple. No se publican requisitos minimos de memoria en la card.
- GPU recomendadas: no disponibles; cualquier SoC Apple Silicon compatible con Metal y macOS 26.2 o superior.
- Tamano del paquete: 108.256.757 bytes comprimidos (tarball `v26.12.4-botdev.7/mlx-serve-v26.12.4-botdev.7-darwin-arm64.tar.gz`); el repo ocupa 0,1 GB.
- Opciones de despliegue: script oficial `curl -fsSL https://bot.dev/local/install.sh | sh` y CLI `botdev-local run`; tambien descarga manual del tarball verificando el SHA-256 `d8c7adb1e767965d26438c384890cd9ce64332e4174077d2e4e30f1e4b6d7c53`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No disponible. El artefacto es un runtime de inferencia empaquetado, no un modelo, por lo que no hay comparativa directa con modelos de lenguaje. Como referencias del ecosistema podrian citarse `ddalcu/mlx-serve` (proyecto original del que este es fork) y `mlx-lm` de Apple, pero la informacion proporcionada no incluye datos comparativos de rendimiento, tamano ni funcionalidad entre ellos.

| Proyecto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|
| `botdevhq/mlx-serve-releases` | Bundles precompilados de runtime MLX para macOS arm64 | MIT | Hugging Face y GitHub (`botdevhq/mlx-serve`) |
| `ddalcu/mlx-serve` | Proyecto original del que deriva el fork | MIT | GitHub |
| `mlx-lm` (Apple) | Libreria de inferencia MLX | MIT | GitHub |

## Limitaciones y advertencias
- No es un modelo: no genera texto, codigo ni imagenes por si mismo; requiere cargar pesos MLX o compatibles con llama.cpp por separado.
- Exclusivo de Apple Silicon y macOS 26.2 o superior; no funciona en Linux, Windows ni Macs Intel.
- Firma ad-hoc: las descargas realizadas desde navegador quedan en cuarentena por Gatekeeper; hay que usar `curl` o `botdev-local` para evitar el bloqueo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto de nicho sin validacion comunitaria amplia.
- La card no documenta que modelos concretos soporta, ni cuantizaciones, ni requisitos de memoria, lo que obliga a consultar `bot.dev/local` o el repositorio fuente.
- El fork depende de un proyecto upstream (`ddalcu/mlx-serve`) y de librerias de terceros con avisos en `LICENSE-APACHE-2.0` y `NOTICE`; conviene revisar esas licencias antes de uso comercial.
- No hay informacion sobre sesgos, alucinacion ni limitaciones linguisticas porque el artefacto no es un modelo de lenguaje.
- El tag de release usa numeracion de fecha futura (`v26.12.4-botdev.7`, creado el 2026-12-18 segun los metadatos), lo que puede indicar una convencion de versionado propia y no una fecha real de publicacion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/botdevhq/mlx-serve-releases
- Proyecto fuente (fork): https://github.com/botdevhq/mlx-serve
- Release concreta: https://github.com/botdevhq/mlx-serve/releases/tag/v26.12.4-botdev.7
- Proyecto original: https://github.com/ddalcu/mlx-serve
- Pagina de la CLI y documentacion: https://bot.dev/local
- Script de instalacion: https://bot.dev/local/install.sh
