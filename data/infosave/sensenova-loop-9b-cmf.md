# infosave/SenseNova-Loop-9B-cmf

## Resumen

SenseNova-Loop-9B-cmf es una cuantización del modelo multimodal SenseNova-Loop-9B (publicado originalmente el 17 de noviembre de 2026) distribuida en el formato CMF, un contenedor propio del motor de inferencia `cortiq`, escrito en Rust y sin dependencias de Python ni de frameworks de machine learning. El modelo base es un transformer con arquitectura de bucle ("looped transformer"): 24 de sus 32 capas de decoder se ejecutan dos veces, lo que da 56 pasadas de capa, con dos flujos residuales (mHC) dentro del bucle, atención mixta (lineal y completa) y una ventana de contexto de 512 000 tokens.

La relevancia de esta ficha está en el empaquetado: el autor (infosave) ofrece dos ficheros CMF, uno en 4 bits con GPTQ (`q4tp`, 5,74 GB) y otro en 8 bits (`q8_2f`, 10,16 GB), que incluyen el codificador de visión en 16 bits, la cabeza MTP para decodificación especulativa, el plan de bucle y el procesador de imágenes. Con ello, un modelo de 9B con visión y contexto de 512K puede ejecutarse en una GPU de consumo o incluso en un MacBook Air M4, con backend CUDA, Vulkan/DX12, Metal o CPU.

El modelo está orientado a tareas de image-text-to-text, con soporte de inglés, ruso y chino, y se distribuye bajo licencia Apache 2.0. Su interés práctico es doble: por un lado, demuestra que una arquitectura looped transformer con MTP puede mantener velocidades de decodificación competitivas en hardware modesto; por otro, valida un ecosistema de inferencia alternativo (Rust + CMF) que evita la pila Python habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (32 capas de decoder, 24 de ellas ejecutadas dos veces = 56 pasadas), atención mixta lineal/completa, dos flujos residuales (mHC), cabeza MTP |
| Parametros totales | 9B (según el nombre del modelo base; no se detalla el desglose en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 000 tokens (512K); YaRN con factor 2 aplicado en todas las longitudes |
| Tipos de cuantizacion | `q4tp` (4 bits, GPTQ, 5,74 GB) y `q8_2f` (8 bits, 10,16 GB); codificador de visión en 16 bits; routers mHC en float32 |
| Idiomas soportados | Inglés (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (contenedor propio del motor `cortiq`); no se distribuye en safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura de transformer con bucle: de las 32 capas de decoder, las capas 4 a 27 se ejecutan dos veces, cada pasada con su propia caché, lo que resulta en 56 pasadas de capa efectivas. Dentro del bucle se mantienen dos flujos residuales (mHC, *multi-stream hidden carry*) y los routers asociados se conservan en float32 tal como se publicaron. La atención es mixta, combinando mecanismos lineales y completos, y el modelo incorpora una cabeza MTP (*multi-token prediction*) que genera tokens borrador que luego se verifican en un solo lote, habilitando decodificación especulativa.

La ventana de contexto es de 512 000 tokens, con YaRN (factor 2) aplicado en todas las longitudes, tanto en el release original como en los ficheros CMF. El codificador de visión se mantiene en 16 bits y el procesador de imágenes va incluido en el contenedor. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización `q4tp` se calibró sobre respuestas generadas por el propio modelo `q8_2f` a un conjunto de prompts, y el autor reporta que el texto greedy de `q8_2f` coincide con el del modelo en float32 en los prompts de referencia, tanto en CUDA como en Vulkan.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activado por defecto (se puede desactivar con `--no-think`; las etiquetas think cuentan dentro de `--max-tokens`).
- Comprensión de imágenes: pipeline `image-text-to-text`, con soporte de múltiples imágenes por prompt (`--image` admite ruta local, data URL o URL HTTP(S) y puede repetirse).
- Generación de código: el autor reporta velocidades específicas para prompts de código (88,1 tok/s en CUDA con borradores) y el ejemplo de inicio rápido es una función Python.
- Decodificación especulativa mediante la cabeza MTP incluida en los ficheros (`--greedy` activa los tokens borrador; `CMF_MTP=0` los desactiva).
- Contexto largo de hasta 512K tokens, con rendimiento medido hasta 128 000 tokens en una RTX A5000.
- Capacidades multilingües en inglés, ruso y chino.
- Ejecución multiplataforma: CUDA, Vulkan 1.3, DX12, Metal y CPU.
- No se menciona en la información disponible soporte explícito de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar prompts de hasta 128 000 tokens (medido: 141,9 s hasta el primer token y 30,5 tok/s de decodificación en una RTX A5000) combinando texto e imágenes, adecuado para informes técnicos, contratos o expedientes con figuras.
- Asistente de código en local: con 88,1 tok/s en CUDA sobre una RTX A5000 y 57,5 tok/s en Vulkan, es viable integrarlo en un flujo de autocompletado o generación de funciones en un puesto de trabajo con GPU de gama profesional.
- Descripción y etiquetado de imágenes en lote: el pipeline image-text-to-text y el procesador de imágenes incluido permiten generar descripciones o metadatos a partir de fotografías, con la ventaja de que el modelo cabe en 7,8 GB de VRAM en `q4tp`.
- Procesamiento de conversaciones multilingües (en/ru/zh): útil para atención al cliente o moderación de contenido en entornos con esos tres idiomas, aprovechando el contexto largo para mantener el historial completo.
- Inferencia en portátiles Apple silicon: con Metal y 14,4 tok/s con borradores en un MacBook Air M4, es adecuado para prototipado y demos sin GPU dedicada.
- Despliegue en entornos sin Python: al ejecutarse con `cortiq` (binario Rust), encaja en contenedores mínimos, sistemas embebidos con Vulkan o pipelines de CI/CD donde no se quiere arrastrar la pila de ML en Python.
- Evaluación comparativa de cuantizaciones: los dos ficheros (`q4tp` y `q8_2f`) permiten medir el impacto de la cuantización en perplejidad (11,90 en float32 frente a 11,78 en `q8_2f` y 12,95 en `q4tp` sobre wikitext-2) antes de decidir el despliegue.

## Benchmarks y rendimiento

Perplejidad reportada por el autor:

| Modelo | wikitext-2, primeros 2048 tokens | Chat text, 4096 tokens |
|---|---:|---:|
| Transformers, float32 | 11,90 | — |
| `q8_2f` | 11,78 | 1,848 |
| `q4tp` | 12,95 | 1,942 |

Rendimiento en NVIDIA RTX A5000 (24 GB), CUDA, cortiq 0.9.5, 256 tokens, `--greedy --no-think`:

| Prompts | Con borradores (tok/s) | Sin borradores (tok/s) | Borradores aceptados |
|---|---:|---:|---:|
| Código | 88,1 (74,4–98,9) | 51,0 | 30–52 % |
| Preguntas generales | 57,9 (52,7–62,4) | 49,8 | 19–40 % |

Escalado con la longitud del prompt (CUDA, sin borradores, 128 tokens tras el prompt):

| Prompt (tokens) | Primer token (s) | Decodificación (tok/s) | Memoria pico (GB) |
|---:|---:|---:|---:|
| 1 000 | 1,5 | 51,9 | 7,8 |
| 4 000 | 2,3 | 50,4 | 8,0 |
| 16 000 | 10,1 | 47,1 | 8,9 |
| 32 000 | 22,6 | 43,5 | 10,0 |
| 64 000 | 53,0 | 38,1 | 12,2 |
| 128 000 | 141,9 | 30,5 | 16,5 |

Con `q8_2f` en CUDA: 34,0 / 33,7 / 32,1 tok/s y 9,1 / 9,3 / 10,1 GB a 1 000 / 4 000 / 16 000 tokens. En Vulkan sobre la misma tarjeta: código a 57,5 tok/s con borradores y 49,3 sin ellos; preguntas generales a 42,4 tok/s con borradores y 47,4 sin ellos (los borradores solo compensan en código en Vulkan). En Apple M4 (MacBook Air), Metal: 14,4 tok/s con borradores y 9,5 sin ellos. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7,8 GB en `q4tp` y 9,1 GB en `q8_2f` con prompts cortos en CUDA (RTX A5000); en Vulkan, 4,8 GB y 8,2 GB respectivamente. Con prompts de 128 000 tokens, `q4tp` alcanza 16,5 GB de pico.
- GPU recomendadas: NVIDIA RTX A5000 (24 GB) es la plataforma de referencia medida; cualquier GPU NVIDIA con CUDA 12.x (`libnvrtc` y `libcublas` en tiempo de ejecución) o con Vulkan 1.3 / DX12; Apple silicon con Metal.
- Cabe en GPU de consumo: sí, `q4tp` con 7,8 GB de VRAM entra en tarjetas de 8-12 GB para prompts cortos; para contextos muy largos se recomienda el fichero Turbo, que mantiene memoria y velocidad estables más allá de 64 000 tokens.
- Opciones de despliegue: `cortiq-cli` (Rust) con backend CUDA (`--features cuda`), Vulkan/DX12 (por defecto), Metal o CPU. Requiere cortiq 0.9.5 o superior; la versión 0.9.4 lee los ficheros pero en GPU los ejecuta operación por operación. En Linux sin cabecera con Vulkan hacen falta `libvulkan1 libglvnd0 libegl1 libgl1 libglx0` y `XDG_RUNTIME_DIR=/tmp`.
- Latencia y throughput: primer token en 1,5 s con 1 000 tokens de prompt y 141,9 s con 128 000 tokens (CUDA, RTX A5000); decodificación de 88,1 tok/s en código con borradores y 51,0 sin ellos.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (9B multimodales con contexto largo) para elaborar una tabla rigurosa. Como referencia interna, la comparación entre las dos cuantizaciones del propio modelo es la siguiente:

| Variante | Bits | Tamano | Perplejidad wikitext-2 | Decodificación CUDA (tok/s) | Memoria CUDA (GB) |
|---|---|---:|---:|---:|---:|
| `q4tp` | 4 (GPTQ) | 5,74 GB | 12,95 | 51,0 (88,1 con borradores) | 7,8 |
| `q8_2f` | 8 | 10,16 GB | 11,78 | 34,0 | 9,1 |
| Float32 (referencia) | 32 | — | 11,90 | — | — |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al estar entrenado principalmente en inglés, ruso y chino, el rendimiento en castellano no está garantizado ni medido.
- Riesgo de alucinación: no se reportan evaluaciones específicas de fidelidad; el modo de pensamiento activado por defecto consume tokens del presupuesto `--max-tokens`, lo que puede truncar respuestas si no se ajusta.
- Limitaciones de contexto e idioma: el contexto máximo es de 512K, pero el rendimiento cae con la longitud (de 51,9 a 30,5 tok/s entre 1 000 y 128 000 tokens) y la memoria crece hasta 16,5 GB; más allá de 64 000 tokens el autor recomienda el fichero Turbo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `sensenova/SenseNova-Loop-9B` por si impone condiciones adicionales.
- Caveats de producción: los ficheros requieren cortiq 0.9.5 o superior (la 0.9.4 funciona pero sin aceleración por operaciones en GPU); en Vulkan los borradores MTP solo compensan en código y en preguntas generales conviene desactivarlos con `CMF_MTP=0`; el autor advierte que cuatro de las ocho respuestas se apartaron del plan en una prueba no detallada en la información disponible; el formato CMF no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración con el ecosistema habitual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/SenseNova-Loop-9B-cmf
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Variante Turbo para documentos largos: https://huggingface.co/infosave/SenseNova-Loop-9B-Turbo-cmf
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
