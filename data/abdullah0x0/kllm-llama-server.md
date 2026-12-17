# abdullah0x0/kllm-llama-server

## Resumen

`abdullah0x0/kllm-llama-server` no es un modelo de lenguaje, sino un artefacto de despliegue: un binario precompilado de `llama-server` (el servidor de inferencia de llama.cpp) empaquetado como archivo tar.gz para su uso en notebooks de Kaggle con GPU T4 x2. Lo mantiene el usuario abdullah0x0 y forma parte del proyecto kagllm, cuyo objetivo es reducir el tiempo de primer despliegue en Kaggle de unos 45 minutos de compilación a unos pocos segundos.

El artefacto contiene una única variante: `llama-server-cuda13.0.88-sm75.tar.gz`, compilada contra CUDA 13.0.88 y con arquitectura CUDA `sm_75` (Turing, propia de la T4), a partir del commit `ed2153e` de llama.cpp. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia MIT.

Su relevancia es acotada pero practica: cualquier usuario que quiera servir un modelo GGUF en Kaggle con llama.cpp puede usar este binario en lugar de compilarlo, siempre que acepte las restricciones de CUDA, arquitectura y ruta de descompresión fijadas por el autor. No incluye pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (binario de servidor de inferencia llama.cpp, no un modelo) |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo GGUF que se sirva) |
| Tipos de cuantizacion | No aplica al artefacto; llama.cpp soporta GGUF (Q4_K_M, Q5_K_M, Q8_0, etc.) |
| Idiomas soportados | No disponible (depende del modelo cargado) |
| Licencia | MIT (llama.cpp); se incluye `LICENSE-llama.cpp` |
| Formato de pesos | No aplica (el repositorio contiene un tar.gz con el binario `llama-server`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Contiene el resultado de compilar el objetivo `llama-server` de llama.cpp en un notebook de Kaggle GPU T4 x2 con el entorno original fijado, usando CMake con `GGML_CUDA=ON`, `CMAKE_CUDA_ARCHITECTURES=75`, `GGML_CUDA_NCCL=OFF`, `GGML_CUDA_NO_VMM=ON`, `GGML_CCACHE=OFF` y `LLAMA_BUILD_TESTS=OFF`, y enlazando contra `/usr/local/nvidia/lib64`. El binario resultante se empaqueta con `tar -czf` incluyendo el directorio `bin`.

El flujo de kagllm descarga el archivo correspondiente a la versión de CUDA de la sesión, verifica su SHA-256 contra `manifest.json` y rechaza la ejecución si no coincide. El usuario puede desactivar esta descarga en `kagllm setup`, en cuyo caso el primer despliegue compila llama.cpp por su cuenta. El archivo debe descomprimirse en `/tmp/qwen-kaggle/llama.cpp/build`, porque la ruta de bibliotecas del binario apunta a esa ubicación.

## Capacidades

- Sirve modelos en formato GGUF mediante la API HTTP de `llama-server` de llama.cpp.
- Soporta las capacidades heredadas del modelo GGUF cargado: generación de texto, razonamiento, código, matemáticas, tool calling y modo agente, en la medida en que el modelo concreto las implemente.
- Compatible con decodificación especulativa y otras optimizaciones de llama.cpp según la versión del commit `ed2153e`.
- Compilado específicamente para CUDA `sm_75` (Turing), lo que cubre las GPU T4 de Kaggle.
- No incluye capacidades propias de visión, audio ni multilingüismo; dependen íntegramente del modelo servido.

## Casos de uso

- Despliegue rápido de un GGUF en Kaggle: evita la compilación de llama.cpp de unos 45 minutos y permite levantar `llama-server` en segundos tras descomprimir el archivo en `/tmp/qwen-kaggle/llama.cpp/build`.
- Prototipado de asistentes conversacionales en notebooks: se carga un GGUF cuantizado (por ejemplo Q4_K_M) y se expone la API HTTP de `llama-server` para pruebas multi-turno.
- Evaluación de modelos en entornos con recursos limitados: al ejecutarse sobre T4 x2 (32 GB de VRAM agregada), permite probar modelos de hasta aproximadamente 14B en cuantización de 4 bits.
- Integración en pipelines de CI o notebooks reproducibles: la verificación SHA-256 contra `manifest.json` aporta integridad verificable del binario antes de ejecutarlo.
- Servicio de inferencia local para pruebas de tool calling y agentes: `llama-server` expone endpoints compatibles con OpenAI, lo que facilita conectar clientes existentes.
- Reproducción de resultados en Kaggle: fijar el commit `ed2153e` y el hash del binario permite repetir experimentos con la misma versión de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto es un binario de servidor, no un modelo, por lo que no procede comparar métricas de calidad. El único dato de rendimiento documentado es el tiempo de compilación evitado (aproximadamente 45 minutos).

## Requisitos de hardware

- GPU: Kaggle T4 x2 (arquitectura `sm_75`). El binario está compilado exclusivamente para `sm_75`, por lo que no funcionará en GPU Ampere, Ada o Hopper sin recompilar.
- CUDA: 13.0.88, la versión contra la que se compiló el artefacto.
- VRAM: depende del modelo GGUF cargado; en T4 x2 se dispone de 16 GB por GPU (32 GB en total).
- Despliegue: `llama-server` de llama.cpp; el archivo debe descomprimirse en `/tmp/qwen-kaggle/llama.cpp/build`.
- Latencia y throughput: no disponibles.
- No cabe en GPU consumer estándar sin recompilación, ya que la arquitectura objetivo es `sm_75` (T4, RTX 20xx y GTX 16xx comparten esa arquitectura, pero el binario está pensado para el entorno de Kaggle).

## Comparativa con modelos similares

| Aspecto | kllm-llama-server | Compilación propia de llama.cpp | Binarios oficiales de llama.cpp |
|---|---|---|---|
| Tipo | Binario precompilado para Kaggle T4 | Compilación desde fuente | Releases oficiales |
| Tiempo de puesta en marcha | Segundos | Aproximadamente 45 minutos | Descarga y configuración manual |
| Arquitectura CUDA | `sm_75` únicamente | Configurable | Múltiples según release |
| Verificación de integridad | SHA-256 contra `manifest.json` | No aplica | Checksums del release |
| Licencia | MIT | MIT | MIT |
| Mantenimiento | Por abdullah0x0, commit `ed2153e` | Usuario | ggml-org |

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni puede generar texto por sí mismo.
- El binario está compilado solo para CUDA `sm_75`; no funcionará en GPU con arquitectura superior sin recompilar.
- Requiere CUDA 13.0.88 y descompresión obligatoria en `/tmp/qwen-kaggle/llama.cpp/build`; otra ruta rompe el enlazado de bibliotecas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en producción.
- El mantenimiento depende de un único autor y de un commit concreto de llama.cpp (`ed2153e`), sin actualizaciones automáticas.
- La licencia MIT cubre llama.cpp; el uso comercial del binario está permitido, pero el modelo GGUF que se cargue tendrá su propia licencia.
- Alucinaciones, sesgos y limitaciones lingüísticas dependen exclusivamente del modelo servido, no de este artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abdullah0x0/kllm-llama-server
- llama.cpp: https://github.com/ggml-org/llama.cpp
