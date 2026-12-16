# FrozenWolf/xenon-llama

## Resumen

FrozenWolf/xenon-llama no es un modelo de lenguaje, sino un repositorio de distribucion de binarios de llama.cpp compilados especificamente para la aplicacion movil y de escritorio llamada xenon. El autor, FrozenWolf, publica aqui las bibliotecas nativas que su aplicacion descarga en tiempo de ejecucion para ejecutar modelos locales en Android (con y sin aceleracion Hexagon NPU de Qualcomm Snapdragon), macOS con Apple silicon, Linux x64 y Windows x64.

El contenido del repositorio son tarballs de las versiones b12675 (actual) y b12283 (retenida por compatibilidad con builds antiguas de xenon) de llama.cpp, junto con parches propios que corrigen regresiones de rendimiento en CPU y errores en el backend Hexagon. El repositorio pesa aproximadamente 0,2 GB y se distribuye bajo licencia MIT.

Su relevancia es practica para desarrolladores que quieran reproducir el entorno de inferencia local de xenon o auditar que binarios y parches ejecuta la aplicacion en cada plataforma. No contiene pesos de ningun modelo, ni ficha de arquitectura, ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de binarios de llama.cpp (no es un modelo) |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo GGUF que cargue el usuario) |
| Tipos de cuantizacion | No disponible (los binarios de llama.cpp soportan las cuantizaciones habituales del proyecto, pero no se detallan en la model card) |
| Idiomas soportados | No disponible |
| Licencia | MIT (llama.cpp, ggml y parches) |
| Formato de pesos | No aplica: los artefactos son tarballs `.tar.gz` con bibliotecas `.so`/`.dylib`/`.dll` y ejecutables de llama.cpp |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento asociado: el repositorio empaqueta compilaciones de llama.cpp. Las versiones corresponden a los commits `c212d25ad34ff1fdf775793cda07e009560cf66b` (b12675) y `f3b407ca1bfeeecebf9e9ef19fcd6eed565bd70a` (b12283) del proyecto upstream.

Los builds para Snapdragon se generan con la imagen de toolchain oficial de llama.cpp (`ghcr.io/snapdragon-toolchain/arm64-android`, Hexagon SDK 6.7.0.0, NDK r29), preset `arm64-android-snapdragon-release` y `GGML_RPC=ON`. Incluyen backend Hexagon NPU (HTP v73 a v85), CPU, RPC y OpenCL (aunque xenon no usa OpenCL en telefono). Los builds Android genericos usan solo backends de CPU. El build de macOS incluye Metal, BLAS (Accelerate) y CPU, con libreria Metal embebida y soporte desde macOS 13.3. Los builds de Linux y Windows incluyen Vulkan y todas las variantes de CPU de la release de llama.cpp, cargadas en tiempo de ejecucion; el de Linux requiere glibc 2.34 o superior y el de Windows se compila con `llvm-mingw` sin OpenMP y con runtime C++ enlazado.

Los parches aplicados sobre b12675 (`llama-b12675.patch`) revierten en CPU el comportamiento introducido por el PR upstream 31854 para multiplicar pesos F16 en F16 (el autor reporta 21,5 s frente a 8 s codificando una captura en la CPU de un Galaxy A33), corrigen la lectura de vistas de pesos en el backend Hexagon (issue upstream 31104, abierto) y fuerzan reasignacion cuando falla una reserva en `ggml-alloc`. Sobre b12283 (`llama.patch`) se aplican los mismos parches mas el tile GEMM ancho para NEON (portado de b12330).

## Capacidades

- Distribucion de binarios de llama.cpp listos para ejecutar modelos GGUF en local.
- Backend Hexagon NPU (HTP v73 a v85) en builds Snapdragon, con backend CPU, RPC y OpenCL disponibles en las bibliotecas.
- Backend Metal y BLAS (Accelerate) en macOS con Apple silicon.
- Backend Vulkan y multiples variantes de CPU en Linux x64 y Windows x64.
- Soporte de RPC (`GGML_RPC=ON`) en los builds Snapdragon.
- No incluye herramientas, servidor ni libreria comun (`common`): solo las bibliotecas y ejecutables minimos que xenon necesita.
- No incluye pesos de modelos, tokenizadores ni datasets.

## Casos de uso

- Reproducir el entorno de inferencia de xenon en Android: descargar el tarball correspondiente a Snapdragon o generico segun el dispositivo y desplegar las `.so` en `llama-<version>/lib/` para ejecutar modelos GGUF con el mismo binario que usa la aplicacion.
- Auditar la cadena de suministro de la aplicacion: verificar los hashes SHA-256 publicados de cada tarball frente al binario que descarga xenon en primer uso.
- Despliegue en macOS con Apple silicon: usar el build con Metal y Accelerate para inferencia local de modelos GGUF en portatiles y equipos de escritorio con chip M.
- Despliegue en Linux x64: emplear el build con Vulkan y las variantes de CPU de llama.cpp cargadas en tiempo de ejecucion en servidores o estaciones con GPU compatible con Vulkan, teniendo en cuenta el requisito de glibc 2.34.
- Despliegue en Windows x64: usar el build cross-compilado con `llvm-mingw` sin dependencias externas salvo el driver de GPU para Vulkan.
- Integracion en pipelines de build propios: reutilizar `android/build-llama.sh` del proyecto xenon para regenerar los binarios con los mismos flags y parches.
- Evaluacion comparativa de rendimiento en telefono: comparar el efecto de los parches de F16 en CPU y de la lectura de vistas en Hexagon NPU frente a los binarios oficiales de llama.cpp b12675 y b12283.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una medicion puntual del autor: la codificacion de una captura de pantalla en la CPU de un Galaxy A33 pasa de 21,5 s (con el PR upstream 31854) a 8 s con el parche aplicado. No hay datos de throughput, latencia ni comparativas sistematicas.

## Requisitos de hardware

- VRAM: no disponible; depende del modelo GGUF que se cargue, no del repositorio.
- GPU recomendadas: no disponibles; los builds habilitan Hexagon NPU (HTP v73 a v85) en Snapdragon, Metal en Apple silicon y Vulkan en Linux y Windows.
- Compatibilidad con GPU de consumo: si, en la medida en que llama.cpp soporte el backend correspondiente (Metal en Mac, Vulkan en GPUs de escritorio).
- Opciones de despliegue: los propios binarios de llama.cpp incluidos en los tarballs; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles, salvo la medicion aislada de 8 s para codificar una captura en la CPU de un Galaxy A33.
- Requisitos de sistema: macOS 13.3 o superior en Apple silicon; glibc 2.34 o superior en Linux x64; Windows x64 sin dependencias adicionales salvo driver Vulkan.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo, por lo que no hay comparativa con modelos de lenguaje. Como referencia de categoria, los binarios equivalen a las releases oficiales de llama.cpp para las versiones b12675 y b12283, con la diferencia de los parches descritos y de la omision de herramientas, servidor y libreria comun.

## Limitaciones y advertencias

- No es un modelo: no incluye pesos, tokenizador ni datos de entrenamiento; no se puede evaluar su calidad como modelo de lenguaje.
- Los binarios omiten las herramientas, el servidor y la libreria comun de llama.cpp, por lo que no sirven para levantar directamente un servidor HTTP de llama.cpp.
- Los parches modifican el comportamiento upstream (por ejemplo, revierten el PR 31854 en CPU); los resultados pueden diferir de las releases oficiales de llama.cpp.
- El build de Linux exige glibc 2.34 o superior; el de macOS exige macOS 13.3 o superior.
- El build de Windows no incluye OpenMP y enlaza el runtime C++ estaticamente.
- El backend OpenCL esta presente en los builds Snapdragon pero xenon no lo usa en telefono; su comportamiento no esta validado por el autor en ese contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validacion por terceros.
- La licencia MIT cubre llama.cpp, ggml y los parches; no se especifican condiciones adicionales para el codigo de xenon, que no forma parte de este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FrozenWolf/xenon-llama
- Proyecto llama.cpp (upstream): https://github.com/ggml-org/llama.cpp
- Commit b12675: https://github.com/ggml-org/llama.cpp/commit/c212d25ad34ff1fdf775793cda07e009560cf66b
- Commit b12283: https://github.com/ggml-org/llama.cpp/commit/f3b407ca1bfeeecebf9e9ef19fcd6eed565bd70a
- Issue upstream 31104 (lectura de vistas de pesos en Hexagon): https://github.com/ggml-org/llama.cpp/issues/31104
- PR upstream 31854 (multiplicacion de pesos F16 en CPU): https://github.com/ggml-org/llama.cpp/pull/31854
