# infosave/Spark-X2.6-4B-turbo-CUDA-cmf

## Resumen

Spark-X2.6-4B-turbo-CUDA-cmf es una cuantización en 4 y 8 bits del modelo Spark-X2.6-4B (XHToken/Spark-X2.6-4B), empaquetada en formato CMF y distribuida por el usuario infosave para su uso con `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de machine learning. El modelo está pensado para ejecutarse en tarjetas NVIDIA mediante un backend CUDA nativo que compila kernels con NVRTC y usa cuBLAS para los GEMM del prompt.

La ficha destaca por su enfoque en contexto largo: un mecanismo de "far field" que, a partir de 8 192 tokens, sella la atención exacta y mantiene 248 filas exactas más 32 landmarks por cabeza, de modo que el coste por token y la memoria no crecen con la longitud del texto. En una A40, el archivo de 4 bits lee un prompt de 64 000 tokens en 42,3 s y decodifica a 100,7 tok/s usando 3,9 GB de VRAM.

Es relevante porque demuestra una alternativa de despliegue en producción sobre GPU NVIDIA sin stack Python, con API compatible con OpenAI, soporte de tool calling y contexto configurable hasta 131 072 tokens mediante `CMF_MAX_SEQ`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con sliding-window attention y mecanismo "far field" para contexto largo (según tags y model card) |
| Parametros totales | 4B (según el nombre del modelo base Spark-X2.6-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131 072 tokens configurables vía `CMF_MAX_SEQ`; valor por defecto 32 768 |
| Tipos de cuantizacion | q4tp (4 bits) y 8 bits, en formato CMF |
| Idiomas soportados | multilingüe, inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivo único, compatible con Metal, Vulkan, DX12 y CPU además de CUDA) |

## Arquitectura y entrenamiento

El modelo base es Spark-X2.6-4B, de XHToken, con arquitectura transformer y atención de ventana deslizante. Sobre esa base, esta distribución aplica una cuantización q4tp (4 bits) y una variante de 8 bits empaquetadas en un único archivo CMF. El detalle de la arquitectura interna del modelo base, el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación técnica principal de esta ficha es el mecanismo "far field" del motor `cortiq`: a partir de 8 192 tokens, el prompt se lee completo con atención exacta en la GPU y se sella una vez; se conservan 248 filas exactas, las primeras 4 y las últimas 1 800, y 32 landmarks por cabeza para el resto. Con ello, el coste por token y el consumo de VRAM durante la decodificación dejan de crecer con la longitud del texto. El backend CUDA compila kernels con NVRTC y delega los GEMM del prompt en cuBLAS.

## Capacidades

- Generación de texto en inglés, chino y ruso, con soporte multilingüe.
- Razonamiento de varios pasos y modo de pensamiento opcional (etiquetas think), desactivable con `--no-think` o `enable_thinking: false`.
- Tool calling y function calling (según tags del repositorio).
- Contexto largo con atención de ventana deslizante y mecanismo far field: recuperación de contraseñas y códigos plantados en textos de hasta 240 000 caracteres con 8 aciertos de 8.
- Servidor HTTP compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`) con streaming SSE.
- Reutilización de prefijo en conversaciones multi-turno: las filas del comienzo compartido permanecen en la GPU; a partir de 8 192 tokens se relee la conversación.
- Concurrencia de conversaciones mediante `CMF_SERVE_SLOTS=N` (por defecto uno por cada cuatro núcleos de CPU, máximo cuatro).

## Casos de uso

- Análisis de documentos largos: con 131 072 tokens de contexto y el mecanismo far field, el modelo puede procesar informes, contratos o expedientes completos sin truncar y responder preguntas sobre partes alejadas del inicio del texto.
- Atención al cliente multi-turno: el servidor OpenAI-compatible mantiene conversaciones con reutilización de prefijo, de modo que los turnos sucesivos solo procesan lo nuevo y reducen la latencia en diálogos largos.
- Búsqueda de secretos y credenciales en corpus: la model card reporta 8 aciertos de 8 en la localización de contraseñas y códigos plantados en textos de hasta 240 000 caracteres, útil para auditorías de documentación.
- Integración en pipelines con tool calling: el soporte de function calling permite conectar el modelo a herramientas externas (bases de datos, APIs) desde un cliente OpenAI estándar.
- Despliegue en entornos sin Python: al ejecutarse con `cortiq` (Rust) sobre CUDA, encaja en infraestructura donde no se quiere mantener un stack de ML en Python.
- Generación de código y respuestas técnicas en inglés, chino y ruso: adecuado para equipos multilingües que necesitan un único modelo para tres idiomas.
- Servidor local para prototipado: `cortiq serve --host 127.0.0.1` expone una API compatible con OpenAI con dashboard web, útil para pruebas en una estación de trabajo con GPU NVIDIA.

## Benchmarks y rendimiento

Datos publicados en la model card sobre NVIDIA A40 (46 GB), driver 595.91, CUDA 12.8, Ubuntu 24.04, archivo de 4 bits, `cortiq bench --core`, medianas de tres ejecuciones:

| Prompt (tokens) | Ruta | Prompt (tok/s) | Primer token (s) | Decode (tok/s) | Decode 500 tokens (tok/s) | VRAM pico (GB) | VRAM en decode (GB) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 16 000 | Vulkan, far field | 1001 | 16,0 | 83,6 | 85,2 | 4,6 | 4 (dato truncado en la fuente) |

Otros datos reportados en la model card:

| Escenario | Ruta CUDA | Ruta Vulkan |
|---|---:|---:|
| Prompt de 64 000 tokens: lectura | 42,3 s | 60,3 s |
| Prompt de 64 000 tokens: decode | 100,7 tok/s | 85,9 tok/s |
| Prompt de 4 000 tokens: lectura | 6096 tok/s | 3789 tok/s |
| Prompt de 4 000 tokens: decode | 111,5 tok/s | 80,2 tok/s |

Ejemplo de servidor con documento de 20 283 tokens en A40: prompt eval 8334,96 ms (2433,49 tok/s), eval 710,31 ms / 63 tokens (88,69 tok/s), total 9045,26 ms.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3,9-4,6 GB en el archivo de 4 bits según los datos de la A40; el repositorio completo ocupa 6,3 GB (incluye variantes de 4 y 8 bits).
- GPU recomendadas: NVIDIA A40 (probada en la model card); cualquier GPU NVIDIA con driver `libcuda.so.1` y bibliotecas CUDA 12.x (`libnvrtc.so.12`, `libcublas.so.12`).
- GPU de consumo: no se han publicado pruebas en RTX 4090 u otras tarjetas de consumo; el requisito es CUDA 12.x y una tarjeta NVIDIA compatible.
- Opciones de despliegue: `cortiq` 0.8.67 o superior compilado con la feature `cuda` (los binarios precompilados no incluyen el backend CUDA); el mismo archivo CMF funciona sobre Metal, Vulkan, DX12 y CPU.
- Latencia y throughput: en A40 con 4 bits, 100,7 tok/s de decode tras un prompt de 64 000 tokens y 111,5 tok/s tras un prompt de 4 000 tokens; lectura de prompt a 6096 tok/s en el caso corto.
- Requisitos de compilación: Rust estable; no se necesita CUDA Toolkit en tiempo de compilación.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base Spark-X2.6-4B en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-turbo-CUDA-cmf (esta ficha) | 4B | hasta 131 072 (configurable) | Apache 2.0 | CMF / cortiq (CUDA, Vulkan, Metal, DX12, CPU) | Cuantización q4tp y 8 bits; far field a partir de 8 192 tokens |
| Spark-X2.6-4B (base) | 4B | no disponible | no disponible | no disponible | Modelo original de XHToken |
| Alternativas de 4B comparables | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de calidad publicados.
- Idiomas: solo se declaran inglés, chino y ruso; el rendimiento en castellano no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base XHToken/Spark-X2.6-4B, que no aparece en la información disponible.
- El backend CUDA requiere `cortiq` 0.8.67 o superior compilado con la feature `cuda`; los binarios precompilados no lo incluyen.
- El servidor por defecto escucha en `0.0.0.0` y no comprueba claves de API; para uso local hay que pasar `--host 127.0.0.1`.
- El límite de contexto por defecto es 32 768 tokens; hay que elevar `CMF_MAX_SEQ` para aprovechar los 131 072.
- A partir de 8 192 tokens, un nuevo turno de conversación relee la conversación completa, lo que afecta a la latencia en diálogos largos.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones comparativas.
- El mecanismo far field conserva solo 248 filas exactas más 32 landmarks por cabeza, lo que puede afectar a la recuperación de información en posiciones intermedias de textos muy largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Spark-X2.6-4B-turbo-CUDA-cmf
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Imagen de benchmark de contexto largo: https://huggingface.co/infosave/Spark-X2.6-4B-turbo-CUDA-cmf/resolve/main/assets/turbo_en.png
