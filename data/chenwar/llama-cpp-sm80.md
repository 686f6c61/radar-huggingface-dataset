# chenwar/llama.cpp-sm80

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una compilación binaria de `llama-server`, la herramienta de inferencia del proyecto ggml-org/llama.cpp, publicada por el usuario chenwar. En concreto, se trata del tag b12855 de llama.cpp compilado con SASS nativo para sm_80 (NVIDIA A100) y enlazado contra el runtime de CUDA 13 que incluyen las imágenes de Google Colab. El objetivo es eliminar el coste de compilación JIT de kernels que sufren las VMs con A100 al arrancar la release oficial `ubuntu-cuda`, que solo incluye sm_80 como PTX.

El problema que resuelve es operativo: en hosts con solo CUDA 13, la build oficial de CUDA 12 requiere además el paquete separado cudart-12, y la compilación JIT de los kernels en cada arranque provoca minutos de espera. Esta build incorpora SASS precompilado para sm_80 y enlaza directamente contra `/usr/local/cuda/lib64` y `/usr/lib64-nvidia`, de modo que el servidor arranca sin esa penalización.

Es relevante para quienes despliegan llama.cpp sobre A100 en entornos efímeros (Colab, instancias cloud recién creadas) y necesitan tiempos de arranque predecibles. No aporta pesos, tokenizador ni configuración de modelo: es únicamente un artefacto de infraestructura bajo licencia MIT, y solo funciona en GPUs sm_80.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (binario de inferencia, no modelo) |
| Parametros totales | no disponible (no es un modelo) |
| Parametros activos | no disponible (no es un modelo) |
| Longitud de contexto | no disponible (depende del modelo cargado) |
| Tipos de cuantizacion | no disponible (soporta los formatos GGUF que acepte llama.cpp b12855) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no aplica; el artefacto es un tarball `llama-b12855-bin-ubuntu-cuda13-sm80-x64.tar.gz` |

## Arquitectura y entrenamiento

No hay arquitectura de red ni entrenamiento: el repositorio aloja un binario de `llama-server` compilado con CMake y las flags `-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=80-real -DGGML_NATIVE=OFF -DGGML_AVX2=ON -DLLAMA_CURL=OFF -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_EXAMPLES=OFF -DCMAKE_BUILD_TYPE=Release`, usando nvcc 13.0 (V13.0.88) sobre una VM A100 de Colab.

La innovación técnica es la generación de SASS nativo para sm_80 en lugar de PTX, lo que evita la compilación JIT en el primer arranque, y el enlace contra el runtime de CUDA 13, que elimina la dependencia del paquete cudart-12 en hosts con solo CUDA 13. El tarball incluye la licencia MIT de llama.cpp y las licencias de terceros.

## Capacidades

- Servir modelos en formato GGUF mediante `llama-server`, con la API HTTP que expone llama.cpp.
- Ejecución en GPU con backend CUDA, exclusivamente en hardware sm_80 (A100).
- Verificación de dispositivos disponibles mediante `llama-server --list-devices`.
- Integración en entornos Colab y VMs con CUDA 13 sin pasos adicionales de instalación de cudart.
- No incluye tool calling, agentes, visión ni capacidades multilingües propias: estas dependen del modelo que se cargue.

## Casos de uso

- Arranque rápido en Google Colab: extraer el tarball, exportar `LD_LIBRARY_PATH` y lanzar `llama-server` sin esperar la compilación JIT de kernels en cada sesión nueva.
- Despliegue efímero en instancias A100: útil en pipelines que crean y destruyen VMs con frecuencia y necesitan tiempos de arranque estables.
- Evaluación de modelos GGUF en A100: permite comparar checkpoints con un servidor compatible con la API de llama.cpp sin depender de la release oficial.
- Entornos con solo CUDA 13: evita instalar cudart-12 y resuelve el enlace contra `/usr/local/cuda/lib64` y `/usr/lib64-nvidia`.
- Reproducibilidad de benchmarks: al fijar el tag b12855 y el binario exacto, se reduce la variabilidad introducida por builds distintas.
- Base para imágenes de contenedor: el tarball puede incorporarse a una imagen con verificación previa del sha256 `8e2de3a31ff0baa8b256e9b085d6309a34f089c3421a2d66055880aaaa74e50c`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU exclusivamente sm_80: NVIDIA A100. Otras GPUs deben usar la release oficial de llama.cpp.
- VRAM: no disponible; depende del modelo GGUF cargado y de su cuantización.
- No cabe en GPUs de consumo (RTX 4090, etc.), ya que el binario solo contiene SASS para sm_80.
- Despliegue mediante el propio `llama-server` incluido en el tarball; no se distribuyen builds para vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor solo indica que se evitan los minutos de parada por JIT en el arranque.

## Comparativa con modelos similares

| Artefacto | Hardware objetivo | Runtime | Ventaja principal | Licencia |
|---|---|---|---|---|
| chenwar/llama.cpp-sm80 (b12855) | A100 (sm_80) | CUDA 13 | SASS nativo, sin JIT ni cudart-12 | MIT |
| Release oficial `ubuntu-cuda` de llama.cpp | Varias GPUs | CUDA 12 | Cobertura amplia de arquitecturas | MIT |
| Build desde fuente con `-DCMAKE_CUDA_ARCHITECTURES=80-real` | A100 | Según entorno | Control total de flags | MIT |

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni model card de comportamiento; cualquier evaluación de calidad depende del GGUF que se cargue.
- Solo funciona en sm_80 (A100); en cualquier otra GPU fallará o requerirá la release oficial.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que sugiere que el tarball podría no estar subido o no ser accesible; conviene comprobar los ficheros antes de confiar en él.
- Verificar el sha256 del tarball antes de ejecutarlo, tal como indica el autor.
- El binario está enlazado contra rutas concretas (`/usr/local/cuda/lib64`, `/usr/lib64-nvidia`); fuera de esos entornos habrá que ajustar `LD_LIBRARY_PATH`.
- Sin garantías de mantenimiento: el tag b12855 quedará obsoleto frente a versiones posteriores de llama.cpp.
- Licencia MIT permite uso comercial, pero debe conservarse el aviso de copyright y las licencias de terceros incluidas en el tarball.

## Enlaces

- https://huggingface.co/chenwar/llama.cpp-sm80
- https://github.com/ggml-org/llama.cpp
- https://github.com/ggml-org/llama.cpp/releases/tag/b12855
