# cohearo/llama-runtime

## Resumen

`cohearo/llama-runtime` no es un modelo de lenguaje, sino un repositorio de artefactos binarios: las bibliotecas compartidas de llama.cpp correspondientes a la etiqueta `b12619` (libllama, libggml*, libmtmd) junto con las bibliotecas OpenMP que estas requieren (libomp y libgomp). Lo publica el usuario `cohearo` como dependencia fija de la funcion opcional de IA local de su aplicacion Cohearo, que descarga los ficheros por URL anclada a un commit concreto y los verifica contra un sha256 embebido en la app.

El contenido son binarios upstream sin modificar, compilados por la CI de ggml-org a partir del commit `c622f623fca9f0f085eb82f38874d1ab4a1791cd`, con atestacion de procedencia. El repositorio ocupa 0,2 GB y se organiza en rutas `llama-b12619/<os>-<arch>-<variant>/<file>`; las variantes documentadas son `linux-x86_64-cpu` (con kernels ggml especificos por microarquitectura: alderlake, cannonlake, cascadelake, cooperlake, haswell, icelake, ivybridge, piledriver, sandybridge, sapphirerapids, skylakex, sse42, x64 y zen4) y `linux-x86_64-vulkan` (con `libggml-vulkan.so` de 43.981.120 bytes).

Su relevancia es de empaquetado y reproducibilidad, no de modelado: permite fijar una version exacta del runtime de inferencia GGUF y sus dependencias, con hashes por fichero, de modo que una aplicacion de escritorio pueda ejecutar modelos GGUF en local sin depender de la evolucion de upstream. El 8 de diciembre de 2026 se creo el repositorio y el 18 de diciembre de 2026 se actualizo; figuran 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: bibliotecas compartidas del runtime llama.cpp / ggml (no es un modelo de pesos) |
| Parametros totales | No disponible (no contiene pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (depende del modelo GGUF cargado por el runtime) |
| Tipos de cuantizacion | No aplica al repositorio; el runtime llama.cpp soporta las cuantizaciones GGUF propias de upstream (no se detallan en la informacion disponible) |
| Idiomas soportados | No disponibles |
| Licencia | `mit-and-apache-2.0-with-llvm-exception-and-gpl-3.0-or-later-with-gcc-exception` |
| Formato de pesos | No aplica; se distribuyen ficheros ELF (`.so`) y DLL (`libomp.dll`) |
| Tag de llama.cpp | `b12619` |
| Commit upstream | `c622f623fca9f0f085eb82f38874d1ab4a1791cd` |
| Variantes incluidas | `linux-x86_64-cpu`, `linux-x86_64-vulkan` |
| Tamano del repo | 0,2 GB |
| Fecha de creacion | 2026-12-08 |
| Ultima actualizacion | 2026-12-18 |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento: el repositorio contiene bibliotecas dinamicas compiladas de llama.cpp. La variante `linux-x86_64-cpu` incluye `libllama.so.1` (5.638.904 bytes), `libggml.so.1` (51.040 bytes), `libggml-base.so.1` (937.600 bytes), `libmtmd.so.1` (3.040.056 bytes) y un conjunto de kernels CPU especializados por microarquitectura, de `libggml-cpu-x64.so` y `libggml-cpu-sse42.so` (993.520 bytes cada uno) hasta `libggml-cpu-sapphirerapids.so` (1.918.320 bytes). La variante `linux-x86_64-vulkan` es identica pero anade `libggml-vulkan.so` (43.981.120 bytes) para ejecucion en GPU via Vulkan.

La dependencia OpenMP se resuelve con `libomp.dll` en Windows (Apache-2.0 WITH LLVM-exception) y `libgomp.so.1` en Linux (298.776 bytes, GPL-3.0-or-later WITH GCC-exception-3.1), este ultimo extraido del paquete de Ubuntu 22.04 `libgomp1` 12.3.0-1ubuntu1~22.04.3 (paquete fuente `gcc-12`). El repositorio publica el codigo fuente correspondiente de GCC en `llama-b12619/source/` (ficheros `.debian.tar.xz`, `.dsc` y `.orig.tar.gz` con sus sha256) para cumplir con la licencia GPL. La procedencia del binario se verifico contra los archivos de la CI de upstream: sha256 `0af971ffc7047966fe6593ea99ad93eae00bb552b86a199f15a63f097cad045a` para la variante CPU y `1f104d687a139dd42b802a42ed6805ff56e0d9a54df54984df39d06bc58de4c4` para la variante Vulkan.

## Capacidades

- Carga y ejecucion de modelos en formato GGUF mediante llama.cpp (tag `b12619`), lo que habilita inferencia local de texto en CPU o GPU Vulkan.
- Aceleracion CPU selectiva por microarquitectura Intel y AMD: alderlake, cannonlake, cascadelake, cooperlake, haswell, icelake, ivybridge, piledriver, sandybridge, sapphirerapids, skylakex, sse42 y x64, ademas de zen4.
- Ejecucion en GPU via el backend Vulkan de ggml en la variante `linux-x86_64-vulkan`.
- Soporte multimodal de proyecto a traves de `libmtmd.so.1` (libreria de llama.cpp para modelos multimodales; su uso concreto depende del modelo y de la version del runtime).
- Aprovisionamiento reproducible desde una aplicacion cliente: descarga por URL anclada a commit y verificacion sha256 por fichero.
- No es una capacidad del repositorio, pero el runtime habilita las funciones propias de llama.cpp (generacion de texto, tool calling, modo conversacional) siempre que el modelo GGUF cargado las soporte.
- Sin soporte nativo documentado para Windows de GPU, audio, agentes o capacidades multilingues a nivel de repositorio.

## Casos de uso

- Empaquetado de una aplicacion de escritorio con IA local opcional: Cohearo fija `b12619` y descarga los binarios desde `https://huggingface.co/cohearo/llama-runtime/resolve/<commit>/...`, validando cada fichero con el sha256 integrado en la app para evitar ejecutar librerias no verificadas.
- Integracion continua con versiones congeladas: builder que ancla el commit del repositorio para que las builds sean reproducibles y no cambien silenciosamente al actualizarse llama.cpp en upstream.
- Despliegue en Linux sin GPU: la variante `linux-x86_64-cpu` permite ejecutar modelos GGUF en servidores o equipos de escritorio con kernels especificos de la microarquitectura del procesador.
- Inferencia acelerada en GPU por Vulkan: la variante `linux-x86_64-vulkan` es util en equipos con GPU AMD o Intel (o NVIDIA fuera de CUDA) donde se quiera descargar el trabajo del CPU.
- Auditoria de cadena de suministro: el listado de sha256 y la atestacion de procedencia de la CI de ggml-org permiten verificar que los binarios coinciden con los publicados por upstream.
- Cumplimiento licencial en productos distribuidos: al incluir `libgomp.so.1` bajo GPL-3.0-or-later WITH GCC-exception-3.1, distribuir tambien `llama-b12619/source/` y las notas de licencia facilita cumplir con la obligacion de acompanar el codigo fuente correspondiente.
- Seleccion de kernel en tiempo de ejecucion: la aplicacion puede elegir entre los distintos `libggml-cpu-*.so` segun la CPU detectada, aprovechando instrucciones vectoriales especificas (por ejemplo `sapphirerapids` frente a `sse42`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni metricas de calidad de modelo; solo binarios de runtime. Tampoco se publican medidas de latencia o throughput para las variantes CPU y Vulkan.

## Requisitos de hardware

- VRAM: no disponible. Depende del modelo GGUF que se cargue con el runtime; el repositorio no fija requisitos de memoria de GPU.
- GPU compatibles: cualquier GPU con soporte Vulkan 1.x en la variante `linux-x86_64-vulkan` (no se listan modelos concretos, validaciones ni drivers minimos en la informacion disponible).
- CPU: los kernels incluidos cubren desde x86-64 generico (`libggml-cpu-x64.so`) y SSE4.2 hasta Sapphire Rapids, Zen 4, Ice Lake, Cascade Lake, Cooper Lake y Alder Lake, entre otros; la aplicacion debe seleccionar el kernel adecuado.
- Cabe en GPU consumer: si, via la variante Vulkan, sujeto al modelo GGUF y a la memoria de la GPU; no se especifican modelos de consumer GPU recomendados ni minimos.
- Opciones de despliegue: carga directa de las `.so` mediante aplicacion propia (caso de uso del autor) o uso del runtime llama.cpp del que proceden; el repositorio no incluye ejecutables de servidor ni endpoints compatibles con OpenAI. No se documenta integracion con vLLM, Ollama ni TGI, que no forman parte de estos artefactos.
- Sistema operativo: Linux x86_64 documentado en las variantes publicadas; se menciona `libomp.dll` para Windows, pero no se listan variantes de Windows en el contenido visible.
- Latencia y throughput estimados: no disponibles.
- Dependencia de sistema: `libgomp.so.1` debe resolverse en el entorno; en Linux procede del paquete `libgomp1` 12.3.0-1ubuntu1~22.04.3.

## Comparativa con modelos similares

| Artefacto | Que es | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cohearo/llama-runtime` | Binarios de runtime llama.cpp `b12619` | `libllama`, `libggml*`, `libmtmd`, `libgomp`/`libomp`; variantes CPU y Vulkan para linux-x86_64 | MIT + Apache-2.0 WITH LLVM-exception + GPL-3.0-or-later WITH GCC-exception | Repositorio HF, 0 descargas |
| Publicaciones oficiales de llama.cpp (ggml-org/llama.cpp) | Releases binarias de upstream | Binarios y librerias de la misma base de codigo | MIT (y licencias de terceros por dependencia) | GitHub Releases y repositorios del proyecto |
| Distribuciones que empaquetan llama.cpp (por ejemplo Ollama, LM Studio) | Aplicaciones completas de inferencia local | Runtime + gestor de modelos + interfaz | Varían segun proyecto | No disponible en la informacion proporcionada |

La informacion disponible no permite comparar rendimiento, tamano ni ambito de soporte con otras distribuciones de runtime mas alla de lo indicado.

## Limitaciones y advertencias

- No es un modelo: no hay pesos, no tiene parametros, ventana de contexto ni capacidades de lenguaje por si mismo; cualquier expectativa de calidad de generacion debe resolverse con el modelo GGUF que se cargue.
- Licencias mixtas: aunque el README declara `license: other` con el identificador compuesto, los binarios agregan licencias distintas (MIT para llama.cpp/ggml, Apache-2.0 con excepcion LLVM para `libomp.dll`, GPL-3.0-or-later con excepcion GCC 3.1 para `libgomp.so.1`). Es necesario revisar `llama-b12619/licenses/` y conservar `llama-b12619/source/` al redistribuir.
- Solo se documentan variantes `linux-x86_64-cpu` y `linux-x86_64-vulkan`; para otras plataformas (macOS, Windows GPU, ARM) no hay artefactos listados en la informacion disponible.
- Ausencia de mantenimiento visible: 0 descargas y 0 likes, y el repositorio se actualizo por ultima vez el 18 de diciembre de 2026; no hay compromiso documentado de seguir la evolucion de llama.cpp mas alla de `b12619`.
- Riesgo de seguridad en cadena de suministro si se descarga sin verificar el sha256: la propia model card indica que la aplicacion ancla el commit y verifica hashes; otros consumidores deben replicar ese control porque las URL `resolve/main` no son reproducibles.
- No hay validacion publicada de rendimiento ni de compatibilidad con drivers Vulkan concretos; hay que probar en el hardware objetivo.
- Los ficheros pueden contener rutas de enlace a `libgomp.so.1` y a versiones mayores de las bibliotecas (`libllama.so.1`, `libggml*.so.1`); el entorno de destino debe satisfacer esos sonames o no cargara.
- Sesgos y alucinacion: no aplica al runtime; son propiedades del modelo que se le cargue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cohearo/llama-runtime
- Fuente upstream de llama.cpp / ggml (etiqueta `b12619`): https://github.com/ggml-org/llama.cpp
- Commit upstream: https://github.com/ggml-org/llama.cpp/commit/c622f623fca9f0f085eb82f38874d1ab4a1791cd
- Ejecucion de CI que genero los archivos: https://github.com/ggml-org/llama.cpp/actions/runs/44908779707
- Patron de descarga anclada a commit: https://huggingface.co/cohearo/llama-runtime/resolve/<commit>/...
- Fichero de licencia del repositorio: https://huggingface.co/cohearo/llama-runtime/blob/main/LICENSE
- Licencias de terceros incluidas en el repo: ruta `llama-b12619/licenses/`
