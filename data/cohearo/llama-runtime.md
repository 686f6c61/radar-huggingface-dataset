# cohearo/llama-runtime

## Resumen

`cohearo/llama-runtime` no es un modelo de lenguaje, sino un repositorio de distribucion de binarios compartidos de llama.cpp empaquetados para la aplicacion Cohearo. Concretamente, contiene las bibliotecas compartidas (`libllama`, `libggml*`, `libmtmd`) del tag `b12619` de llama.cpp, junto con `libgomp.so.1` extraido de Ubuntu 22.04, organizadas por plataforma y variante de aceleracion. El autor declara explicitamente que cada fichero es el binario upstream sin modificar y que no hay nada mas en el repositorio.

El proposito es servir como runtime fijado para la funcion opcional de IA local de la app Cohearo: la aplicacion descarga estos binarios por URL anclada a un commit (`resolve/<commit>/...`) y verifica su integridad contra un sha256 embebido en el propio ejecutable. Esto convierte al repositorio en una dependencia binaria reproducible, no en un modelo descargable.

Por tanto, esta ficha describe un artefacto de infraestructura (runtime de inferencia) y no un modelo con pesos. No hay parametros, contexto, tokenizador ni capacidades cognitivas que evaluar; los campos de la ficha relativos a modelo se marcan como no disponibles cuando no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (runtime de inferencia basado en llama.cpp / ggml) |
| Parametros totales | no disponible (no contiene pesos de modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo GGUF que cargue el runtime) |
| Tipos de cuantizacion | no disponible (el runtime soporta los formatos GGUF de llama.cpp, pero no se enumeran en la model card) |
| Idiomas soportados | no disponible |
| Licencia | MIT y GPL-3.0-or-later WITH GCC-exception-3.1 (`mit-and-gpl-3.0-or-later-with-gcc-exception`) |
| Formato de pesos | no aplica; se distribuyen bibliotecas `.so` (ELF) y ficheros fuente de GCC en `llama-b12619/source/` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento: el contenido son bibliotecas compartidas compiladas a partir del codigo de llama.cpp (tag `b12619`) y de ggml. La model card indica que la procedencia se verifico mediante atestacion de CI de upstream, con digest del codigo fuente `cbb1c1c50bba81929387dea473873d1df87a6212`. Los binarios incluidos cubren `libllama.so.1`, `libggml.so.1`, `libggml-base.so.1`, `libmtmd.so.1` (interfaz multimodal de llama.cpp) y una familia de backends CPU especificos por microarquitectura.

Las variantes publicadas son dos: `linux-x86_64-cpu` y `linux-x86_64-vulkan`. La primera incluye kernels optimizados para alderlake, cannonlake, cascadelake, cooperlake, haswell, icelake, ivybridge, piledriver, sandybridge, sapphirerapids, skylakex, sse42, x64 y zen4. La segunda anade `libggml-vulkan.so` (43 981 120 bytes) para aceleracion grafica via Vulkan. `libgomp.so.1` (GNU OpenMP) se incluye porque es dependencia de enlace en tiempo de ejecucion y arrastra la licencia GPL con excepcion de GCC.

## Capacidades

- Ejecucion de inferencia de modelos en formato GGUF mediante la API de `libllama`, con soporte de backend CPU por microarquitectura y backend Vulkan.
- Soporte multimodal a traves de `libmtmd.so.1`, la biblioteca de llama.cpp para modelos con proyeccion de vision/audio.
- Carga de binarios verificada por sha256 anclado a commit, apta para pipelines reproducibles.
- No incluye capacidades de generacion, razonamiento, codigo ni tool calling por si mismo: estas dependen del modelo GGUF que se cargue en el runtime.
- No incluye servidor HTTP, CLI ni herramientas de usuario; solo bibliotecas compartidas.

## Casos de uso

- Distribucion de IA local en aplicaciones de escritorio: Cohearo usa este repositorio como fuente fijada de binarios para su funcion opcional de IA local, descargando por commit y verificando hash antes de cargar.
- Empaquetado reproducible en CI: el anclaje a commit y los sha256 publicados permiten fijar la version exacta del runtime en builds de terceros sin depender de artefactos mutables.
- Inferencia CPU optimizada por microarquitectura: la seleccion de `libggml-cpu-<arch>.so` permite aprovechar AVX-512 (sapphirerapids, icelake), AVX2 (haswell, zen4) o SSE4.2 en equipos sin GPU.
- Aceleracion grafica via Vulkan: la variante `linux-x86_64-vulkan` habilita inferencia en GPU en sistemas Linux sin CUDA, util en estaciones de trabajo con graficas integradas o AMD.
- Integracion multimodal: `libmtmd.so.1` permite cargar modelos con capacidad de vision en aplicaciones que ya usan llama.cpp como backend.
- Auditoria de cadena de suministro: la inclusion de los tarballs fuente de GCC y los hashes de todos los artefactos facilita revisiones de licencias y procedencia en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El rendimiento dependera del modelo GGUF cargado, del backend seleccionado (CPU especifico o Vulkan) y del hardware.

## Requisitos de hardware

- VRAM: no aplica al runtime; dependera del modelo GGUF cargado. La variante Vulkan requiere una GPU compatible con Vulkan y memoria suficiente para el modelo.
- GPU recomendadas: no disponibles en la model card; la variante Vulkan es agnostica de fabricante siempre que haya driver Vulkan funcional.
- CPU: la variante `linux-x86_64-cpu` incluye kernels para microarquitecturas desde sandybridge/ivybridge hasta sapphirerapids y zen4, ademas de fallback `x64` y `sse42`.
- Cabe en consumer: si, al ser bibliotecas; el requisito real lo impone el modelo que se cargue.
- Despliegue: se integra en aplicaciones que enlacen contra `libllama`/`libggml`; no se distribuyen binarios de `llama-server`, `llama-cli` ni de Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Plataformas | Licencia | Notas |
|---|---|---|---|---|
| `cohearo/llama-runtime` | Runtime binario fijado (llama.cpp b12619) | linux-x86_64 (cpu, vulkan) | MIT + GPL-3.0-or-later WITH GCC-exception-3.1 | Solo bibliotecas `.so`, verificadas por sha256 y ancladas a commit |
| llama.cpp upstream (ggml-org) | Codigo fuente y releases | Multiples | MIT | Fuente de la que se derivan estos binarios; no fija version por commit para consumidores |
| Distribuciones de runtime empaquetadas (p. ej. wheels de llama-cpp-python) | Enlaces Python | Multiples | MIT | Enfoque distinto: exponen API Python en lugar de `.so` para enlace nativo |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni responde a prompts por si mismo; requiere un GGUF compatible cargado por la aplicacion anfitriona.
- Solo se publican binarios para `linux-x86_64` (cpu y vulkan); no hay builds para macOS, Windows, ARM ni CUDA/ROCm en este repositorio.
- La licencia combinada incluye GPL-3.0-or-later WITH GCC-exception-3.1 por `libgomp.so.1`; su redistribucion o enlace debe respetar esa licencia, aunque la excepcion de GCC cubre el caso de enlace con codigo no GPL. Conviene revisar el fichero `LICENSE` antes de su uso comercial.
- Dependencia de una version concreta de llama.cpp (tag `b12619`): actualizaciones de upstream no se reflejan automaticamente y los modelos GGUF mas recientes podrian requerir un runtime posterior.
- La verificacion de integridad depende de que el consumidor compruebe los sha256 publicados; el repositorio no impone esa verificacion por si mismo.
- No hay garantias de soporte ni mantenimiento indicadas por el autor; descargas y likes son cero en el momento de la consulta.
- Riesgo de alucinacion y sesgos: no aplica al runtime, sino al modelo que se cargue en el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cohearo/llama-runtime
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Tag `b12619` de llama.cpp: https://github.com/ggml-org/llama.cpp/releases/tag/b12619
- Paquete fuente de GCC 12 (Ubuntu 22.04): https://packages.ubuntu.com/jammy/gcc-12
- Documentacion de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/master/docs
