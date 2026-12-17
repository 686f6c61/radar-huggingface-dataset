# AlekseyCalvin/bistro-vllm-triton

## Resumen

`AlekseyCalvin/bistro-vllm-triton` no es un modelo de lenguaje, sino un repositorio de artefactos de soporte para el proyecto SLM Bistro: cachés precompiladas de Triton JIT para vLLM y wheels precompilados de dependencias que normalmente solo se distribuyen como código fuente. El objetivo es evitar la compilación y el autotune de kernels en la primera sesión de inferencia, algo especialmente costoso en entornos efímeros como Google Colab.

El repositorio contiene un archivo `.tgz` por cada combinación de clave SHA-256 que identifica de forma determinista el entorno de compilación: commit de vLLM, checkpoint y revisión, GPU, versiones de torch/CUDA/Triton, etiqueta de Python, opciones del motor y plugins activos. La aplicación valida la clave y todas las rutas del archivo antes de usarlo.

Además incluye wheels de paquetes que solo publican sdist, como `arctic-inference 0.3.0` de Snowflake, para que la decodificación por sufijos no requiera compilación en tiempo de ejecución. Es relevante para desarrolladores que despliegan vLLM en GPUs de gama baja o entornos sin toolchain de compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de cachés de kernels Triton y wheels, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (las cachés están asociadas a FP8 con Marlin en el ejemplo publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; artefactos en `.tgz` (caché Triton) y `.whl` (wheels) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos ni un modelo entrenado. Su contenido son artefactos de compilación: cachés del compilador JIT de Triton que vLLM genera al cargar un checkpoint concreto en una GPU concreta, y wheels binarios construidos a partir de sdists upstream sin modificar.

La clave de cada caché es un SHA-256 calculado en `bistro_local/engine/vllm_remote.py: _triton_cache` sobre el commit fijado de vLLM, el checkpoint y su revisión, la GPU, las versiones de torch, CUDA y Triton, la etiqueta de Python, las opciones del motor y los interruptores de plugins. La caché publicada en el ejemplo se generó con `Sohailhosseini/Ornith-1.5-9B-FP8` en revisión `d30f70d5`, sobre una Colab T4 gratuita (sm75, fp16), vLLM `59d58fd`, torch `2.14.1+cu130`, Triton 3.8, con Marlin FP8, `TRITON_ATTN` y CUDA graphs de decodificación completa.

El wheel de `arctic-inference 0.3.0` se construyó con `pip wheel --no-deps --no-build-isolation` en una máquina CPU de Colab (Python 3.13.18, glibc 2.39, nanobind 2.9.2) y solo incluye la extensión de decodificación por sufijos, sin enlazar torch ni CUDA. La aplicación lo instala con `--no-deps` cuando se selecciona la especulación `suffix` de vLLM (`bistro_local/engine/vllm_remote.py: _ensure_suffix_decoding`).

## Capacidades

- Distribución de cachés Triton JIT precompiladas para saltar la fase de compilación y autotune en la primera carga de vLLM.
- Validación criptográfica de la clave de caché y de todas las rutas del archivo antes de su uso.
- Wheels binarios precompilados para paquetes sin distribución binaria upstream, en concreto `arctic-inference` para decodificación especulativa por sufijos.
- Soporte documentado para entornos Colab con GPU T4 (sm75) y FP16, con Marlin FP8 y `TRITON_ATTN`.
- No incluye capacidades de generación de texto, razonamiento, visión ni tool calling: no es un modelo.

## Casos de uso

- Arranque rápido de vLLM en Google Colab: al cargar un checkpoint concreto en una T4, la caché precompilada evita el tiempo de compilación y autotune de kernels Triton en la primera sesión.
- Pipelines de CI/CD con entornos efímeros: los runners que recrean el entorno en cada job pueden reutilizar la caché en lugar de recompilar kernels en cada ejecución.
- Despliegue en máquinas sin toolchain de compilación: entornos con Python y CUDA pero sin compilador C++ ni cabeceras pueden instalar el wheel de `arctic-inference` con `--no-deps`.
- Reproducibilidad de entornos de inferencia: la clave SHA-256 fija commit de vLLM, checkpoint, GPU y versiones de la pila, lo que permite verificar que la caché corresponde exactamente al entorno objetivo.
- Decodificación especulativa por sufijos: el wheel de `arctic-inference` habilita la ruta `suffix` de vLLM sin compilar la extensión en tiempo de ejecución.
- Evaluación de modelos en GPUs de gama baja: el ejemplo publicado sobre T4 con FP8 Marlin sirve como referencia para reproducir configuraciones de bajo consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio no ejecuta inferencia por sí mismo; los requisitos dependen del modelo y de vLLM.
- La caché de ejemplo se compiló para NVIDIA T4 (sm75) en FP16, con Marlin FP8 y `TRITON_ATTN`.
- El wheel de `arctic-inference` está etiquetado `cp313-cp313-linux_x86_64` y requiere Python 3.13 sobre Linux x86_64; no enlaza torch ni CUDA.
- Opciones de despliegue: vLLM con las versiones fijadas en la clave (vLLM `59d58fd`, torch `2.14.1+cu130`, Triton 3.8) y la ruta de especulación `suffix` para el wheel de Arctic Inference.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han identificado alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni ofrece capacidades de razonamiento, código o visión.
- Las cachés están ligadas a una clave SHA-256 muy específica; cualquier cambio en commit de vLLM, checkpoint, GPU, versiones de torch/CUDA/Triton, Python u opciones del motor invalida la caché.
- El wheel publicado solo cubre Python 3.13 en Linux x86_64 con glibc 2.39; otras plataformas requieren compilación propia.
- El wheel de `arctic-inference` se construyó sin `ARCTIC_INFERENCE_PRECOMPILED_OPS`, por lo que solo incluye la extensión de decodificación por sufijos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de uso comunitario ni mantenimiento verificado.
- La licencia Apache-2.0 aplica al repositorio; cada wheel conserva la licencia de su proyecto upstream (Apache-2.0 en el caso de Arctic Inference).
- No hay información sobre idiomas, contexto ni cuantizaciones porque el repositorio no define un modelo.

## Enlaces

- Hugging Face: https://huggingface.co/AlekseyCalvin/bistro-vllm-triton
- Arctic Inference 0.3.0 en PyPI: https://pypi.org/project/arctic-inference/0.3.0/
- Checkpoint de referencia citado en la model card: `Sohailhosseini/Ornith-1.5-9B-FP8` (revisión `d30f70d5`)
