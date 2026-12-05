# abdullah0x0/kagllm-llama-server

## Resumen

`abdullah0x0/kagllm-llama-server` no es un modelo de lenguaje, sino un artefacto de infraestructura: una compilación precompilada del binario `llama-server` de llama.cpp, empaquetada en un archivo tar.gz para su uso en notebooks de Kaggle con GPU T4 x2 (arquitectura CUDA `sm_75`). Lo mantiene el usuario abdullah0x0 y forma parte del proyecto kagllm, cuyo objetivo es reducir el tiempo de primer despliegue en Kaggle de unos 45 minutos de compilación a pocos segundos de descarga.

El repositorio contiene únicamente el binario compilado (0,1 GB), un manifiesto con el hash SHA-256 y la licencia de llama.cpp. No incluye pesos de modelo, tokenizador, configuración de arquitectura ni datos de entrenamiento. Por tanto, no procede evaluarlo como modelo generativo: no tiene parámetros, contexto, idiomas ni capacidades cognitivas propias. Su relevancia es exclusivamente operativa para quienes ejecutan llama.cpp en el entorno gratuito de Kaggle.

Esta ficha documenta el artefacto tal como está publicado, indicando de forma explícita los campos que no aplican o no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (binario de llama.cpp, no es un modelo) |
| Parametros totales | no aplica |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (depende del modelo que cargue el servidor) |
| Tipos de cuantizacion | no aplica al artefacto; llama-server soporta GGUF (Q4_K_M, Q5_K_M, Q8_0, etc.) en tiempo de ejecucion |
| Idiomas soportados | no aplica (depende del modelo cargado) |
| Licencia | MIT (llama.cpp); se incluye `LICENSE-llama.cpp` |
| Formato de pesos | no aplica; el artefacto es `llama-server-cuda13.0.88-sm75.tar.gz` |

Datos adicionales del artefacto:

| Campo | Valor |
|---|---|
| Version CUDA | 13.0.88 |
| Commit de llama.cpp | `ed2153e` |
| SHA-256 | `6a22100fc92e749ee99f0dc4903c03d4ab403c1b97f7ac748cb2e4c03b101792` |
| Arquitectura GPU objetivo | `sm_75` (NVIDIA T4) |
| Ruta de desempaquetado obligatoria | `/tmp/qwen-kaggle/llama.cpp/build` |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento asociado. El artefacto es el resultado de compilar el target `llama-server` de llama.cpp con CMake en modo Release, con `GGML_CUDA=ON`, `CMAKE_CUDA_ARCHITECTURES=75`, `GGML_CUDA_NCCL=OFF`, `GGML_CUDA_NO_VMM=ON`, `GGML_CCACHE=OFF`, `LLAMA_BUILD_TESTS=OFF` y `CMAKE_LIBRARY_PATH=/usr/local/nvidia/lib64`. La compilación se realizó sobre un clon superficial (*shallow clone*) del repositorio de llama.cpp en un notebook de Kaggle GPU T4 x2 con el entorno original fijado.

El paquete se genera con `tar -czf` sobre el directorio `bin` del build. La ruta de librerías del binario apunta a `/tmp/qwen-kaggle/llama.cpp/build`, por lo que el archivo debe desempaquetarse exactamente en esa ubicación para que el enlazador dinámico resuelva las dependencias. kagllm descarga el archivo que coincide con la versión de CUDA de la sesión, verifica el SHA-256 contra `manifest.json` y rechaza el artefacto si no coincide; el usuario puede desactivar esta descarga en `kagllm setup`, en cuyo caso el primer despliegue compila su propia versión.

## Capacidades

- Servir modelos en formato GGUF mediante la API HTTP de `llama-server` (endpoints compatibles con OpenAI en las versiones recientes de llama.cpp).
- Ejecución con aceleración CUDA en GPUs de arquitectura `sm_75` (NVIDIA T4).
- Verificación de integridad mediante SHA-256 contra `manifest.json`.
- Selección automática del binario según la versión de CUDA de la sesión de Kaggle.
- No incluye capacidades de generación, razonamiento, código, visión, tool calling ni multilingüismo por sí mismo: todas ellas dependen del modelo GGUF que el usuario cargue en el servidor.

## Casos de uso

- Despliegue rápido de un servidor de inferencia en notebooks de Kaggle T4 x2: se descarga el tar.gz, se desempaqueta en `/tmp/qwen-kaggle/llama.cpp/build` y se lanza `llama-server` con un GGUF, evitando la compilación de 45 minutos.
- Prototipado de aplicaciones con API compatible con OpenAI en entornos gratuitos: útil para probar clientes, prompts y pipelines antes de migrar a infraestructura de pago.
- Docencia y talleres: permite que varios alumnos levanten un endpoint de inferencia en Kaggle sin depender de compilaciones locales ni de CUDA instalado en sus máquinas.
- Evaluación comparativa de GGUF: al disponer de un binario fijo (commit `ed2153e`), las mediciones de latencia y throughput entre modelos resultan más reproducibles.
- Integración en CI que valide prompts o plantillas de chat contra un servidor real, usando el binario precompilado como dependencia determinista.
- Reproducibilidad de experimentos: el pin de commit y el hash SHA-256 permiten reconstruir exactamente el mismo entorno de servidor en futuras sesiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye mediciones de latencia, throughput ni comparativas de rendimiento; solo documenta el proceso de compilación y el hash del artefacto.

## Requisitos de hardware

- GPU objetivo: NVIDIA T4 (arquitectura `sm_75`). El binario no funcionará en GPUs de arquitecturas distintas sin recompilar.
- Entorno validado: notebooks de Kaggle con GPU T4 x2 y CUDA 13.0.88.
- VRAM: no aplica al artefacto; el consumo depende del GGUF cargado (orientativamente, un modelo de 7B en Q4_K_M ocupa unos 4-5 GB, aunque esta cifra es una estimación genérica, no un dato del repositorio).
- Despliegue: `llama-server` incluido en el tar.gz; alternativas equivalentes son llama.cpp compilado localmente, Ollama, vLLM o TGI, aunque este artefacto solo cubre llama.cpp.
- Latencia y throughput: no disponibles.
- Ruta de instalación obligatoria: `/tmp/qwen-kaggle/llama.cpp/build`.

## Comparativa con modelos similares

| Artefacto | Tipo | Licencia | Uso previsto | Disponibilidad |
|---|---|---|---|---|
| `abdullah0x0/kagllm-llama-server` | Binario precompilado de llama.cpp para `sm_75` | MIT | Kaggle T4 x2 | Hugging Face |
| llama.cpp oficial (compilación local) | Código fuente | MIT | Cualquier GPU soportada | GitHub |
| Ollama | Runtime con binarios precompilados | MIT | Estaciones de trabajo y servidores | ollama.com |
| vLLM | Servidor de inferencia | Apache 2.0 | GPUs de datacenter (A100, H100, etc.) | GitHub / PyPI |

La comparación es aproximada porque el artefacto no es un modelo: se contrasta con otras vías de obtener un servidor de inferencia. La ventaja específica de este paquete es el pin exacto a `sm_75` y CUDA 13.0.88 con verificación de hash, algo que ninguna de las alternativas ofrece de serie para Kaggle.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni tiene pesos; cualquier evaluación de calidad debe hacerse sobre el GGUF que se cargue.
- El binario está compilado exclusivamente para `sm_75`; en A100, H100, RTX 4090 u otras GPUs fallará o requerirá recompilación.
- Depende de la ruta fija `/tmp/qwen-kaggle/llama.cpp/build`; desempaquetarlo en otra ubicación rompe la resolución de librerías.
- Vinculado a CUDA 13.0.88 y al commit `ed2153e` de llama.cpp; cambios en el entorno de Kaggle pueden invalidar el artefacto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni histórico de uso.
- Sin datos de idiomas, pipeline ni benchmarks; la model card no documenta limitaciones adicionales.
- La licencia MIT cubre llama.cpp; conviene revisar también la licencia del GGUF que se sirva con el binario.
- Riesgo de seguridad: ejecutar binarios de terceros implica confiar en el autor; la verificación SHA-256 solo garantiza integridad respecto al manifiesto, no ausencia de código malicioso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abdullah0x0/kagllm-llama-server
- llama.cpp (proyecto original): https://github.com/ggml-org/llama.cpp
- Documentación de `llama-server`: https://github.com/ggml-org/llama.cpp/tree/master/tools/server
- Kaggle (plataforma objetivo): https://www.kaggle.com
