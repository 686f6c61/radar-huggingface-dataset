# heliophage/Inkling-2-Small-EXL3-2.59bpw-TensorFold

## Resumen

Inkling-2-Small-EXL3-2.59bpw-TensorFold es un paquete de pesos cuantizados del modelo Inkling-2-Small de Thinking Machines, preparado por el usuario heliophage para su ejecución en Apple Silicon mediante el motor TensorFold. No es un modelo nuevo ni un fine-tune: es un empaquetado de inferencia que combina el backbone denso en BF16 original con los expertos enrutados (MoE) cuantizados a 2,59375 bits por peso mediante EXL3, más una cabeza de borrador especulativa DSpark. El resultado ocupa unos 193,4 GiB en disco y está diseñado para servirse en un único Mac con 256 GiB de memoria unificada.

La relevancia de este paquete es práctica: permite ejecutar un modelo MoE de gran tamaño (48 capas y 384 expertos por capa, según la model card) en hardware de consumo de gama alta Apple, algo que los checkpoints estándar en BF16 no permiten. La cuantización agresiva de los expertos a ~2,59 bpw reduce el peso de los mismos a 177,83 GiB, mientras que el backbone, las normas y el unembedding se mantienen en BF16 para preservar calidad en las partes críticas.

El paquete no es compatible con transformers, vLLM, SGLang ni servidores ExLlamaV3 estándar: requiere el runtime TensorFold-inkling2-support, escrito en Zig con soporte Metal. Está publicado con licencia Apache 2.0 y pensado explícitamente para macOS sobre Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con backbone denso, convoluciones cortas y attention-residual queries; 48 capas, 384 expertos por capa |
| Parametros totales | no disponible (el paquete pesa 193,4 GiB; el modelo base no declara el recuento en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de servicio) |
| Tipos de cuantizacion | Expertos en EXL3 a 2,59375 bpw (trellis, codebook mul1); backbone y draft head en BF16; draft head opcionalmente a 8-bit affine en carga |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-dense.safetensors, mtp.safetensors, experts/), empaquetado propietario TensorFold |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Small es un transformer con mezcla de expertos: 48 capas con 384 expertos enrutados por capa. La model card del paquete detalla que la capa 0 y las capas 40 a 47 usan proyecciones K3, mientras que las capas 1 a 39 combinan 192 proyecciones K3 y 192 K2, sumando 14.976 proyecciones K2 y 21.888 K3 en total. El backbone incluye embeddings, normas, atención, convoluciones cortas, attention-residual queries, routers y unembedding, todos conservados en BF16 desde el checkpoint original de thinkingmachines/Inkling-2-Small (commit b0e7afb).

La innovación técnica principal del paquete es la cuantización EXL3 de los expertos a 2,59375 bpw mediante trellis y un codebook calibrado (kortexa-inkling2-exl3-v1, mul1), procedente de kortexa-ai/Inkling-2-Small-EXL3-2.59bpw. Además, incluye una cabeza de borrador especulativa DSpark (mtp.safetensors, 3,19 GiB en BF16) que permite decodificación especulativa; en carga se cuantiza por defecto a 8-bit affine (~1,9 GiB) y puede mantenerse en BF16 con INKLING_DRAFT_BITS=16 (~3,3 GiB). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno, con soporte de modo thinking (desactivable con --no-thinking).
- Razonamiento de varios pasos y decodificación especulativa mediante la cabeza DSpark, que acelera la generación.
- Procesamiento de contextos muy largos: hasta 262.144 tokens configurados, con caché de prefijo de prompt en memoria para reutilización bit-idéntica.
- Servicio concurrente: hasta 8 flujos paralelos con decodificación por lotes y prefill fragmentado intercalado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Vision o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local de contexto largo: con 262.144 tokens de ventana y caché de prefijo de 8 GiB por defecto, puede mantener conversaciones multi-turno con documentos extensos sin reenviar el contexto completo en cada turno.
- Análisis de repositorios de código completos: la ventana de 128k-256k tokens permite cargar varios ficheros y mantener el hilo entre ellos; el modo thinking ayuda en tareas de razonamiento sobre el código.
- Procesamiento de documentación técnica extensa: resúmenes y preguntas sobre manuales de cientos de páginas, aprovechando la caché de prefijo para consultas repetidas sobre el mismo documento (TTFT de 0,23 s con 100% de acierto en caché a 32k).
- Servicio de inferencia en estación de trabajo Apple: un único Mac de 256 GiB puede atender hasta 4 flujos concurrentes con ~102 tok/s agregados en decodificación corta, adecuado para equipos pequeños o uso individual intensivo.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking y la decodificación especulativa permiten cadenas de razonamiento largas con latencia controlada, siempre que se valide el soporte de tool calling en el runtime.
- Evaluación de calidad de modelos MoE cuantizados: el paquete permite comparar el rendimiento de los expertos a 2,59 bpw frente al checkpoint BF16 en tareas reales, útil para investigar el impacto de la cuantización agresiva en modelos de mezcla de expertos.
- Generación de texto por lotes en local: con --parallel 4 y prefill fragmentado, se pueden procesar varios prompts simultáneamente sin salir del hardware local, útil para tareas de etiquetado o generación masiva con requisitos de privacidad.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento en un Apple M5 Ultra con 256 GiB, servido con --context 262144 --parallel 4 --load-limit-gb 236 y borradores DSpark activados:

| Carga de trabajo | Concurrencia | Tokens de prompt | TTFT p50 | Decode por flujo (tok/s) | E2E agregado (tok/s) | RSS pico |
|---|---:|---:|---:|---:|---:|---:|
| Decodificación corta | 1 | 139 | 0,37 s | 65,5 | 64,7 | 197,3 GiB |
| Decodificación corta | 2 | 139 | 0,40 s | 41,7 | 82,1 (1,27x) | 198,0 GiB |
| Decodificación corta | 4 | 139 | 0,49 s | 28,1 | 102,6 (1,59x) | 199,1 GiB |
| Contexto 8k | 1 | 10.274 | 5,81 s | 51,6 | 40,0 | 202,1 GiB |
| Contexto 32k | 1 | 40.269 | 23,40 s | 56,1 | 24,2 | 206,0 GiB |
| Contexto 32k con caché (100% acierto) | 1 | 40.247 | 0,23 s | 51,0 | 49,0 | 205,3 GiB |
| Contexto 32k frío (estrés) | 4 | 40.270 | 35,18 s | 9,4 (22,4 en estrés) | 28,2 | 211,7 GiB |
| Contexto 128k | 1 | 155.163 | 112,80 s | 42,2 | 7,5 | 209,5 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 256 GiB en un Mac Apple Silicon; el motor se lanza con --load-limit-gb 236 (219,8 GiB) para dejar ~36 GiB a macOS y a la GPU.
- Peso cargado: 190,2 GiB entre expertos y backbone denso, más 1,9 GiB de draft head a 8-bit (3,3 GiB en BF16) y 2,67-2,78 GiB de scratch de prefill.
- Presupuesto de KV y caché de prompt: 22,9 GiB en modo individual y 22,5 GiB con --parallel 4, suficiente para ~693k tokens de contexto totales entre flujos activos.
- GPU recomendadas: Apple M5 Ultra con 256 GiB es el hardware medido; no hay datos para M4 Ultra, M3 Ultra ni GPUs NVIDIA.
- GPU de consumo: no cabe en ninguna GPU de consumo NVIDIA ni en Mac con menos de 256 GiB de memoria unificada.
- Despliegue: exclusivamente mediante TensorFold-inkling2-support (Zig + Metal); no es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni ExLlamaV3 estándar.
- Latencia y throughput: TTFT de 0,37 s en prompts cortos y hasta 112,8 s en 128k tokens fríos; decodificación de 65,5 tok/s en un flujo y 102,6 tok/s agregados con 4 flujos en decodificación corta.
- Almacenamiento: descarga de ~193,4 GiB; se recomienda verificar el paquete con tf-inkling-run antes de servir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Inkling-2-Small-EXL3-2.59bpw-TensorFold (este) | no disponible (MoE 48 capas x 384 expertos) | 262.144 | EXL3 2,59 bpw en expertos, BF16 en backbone | Apache 2.0 | TensorFold en Apple Silicon 256 GiB |
| thinkingmachines/Inkling-2-Small (base) | no disponible | no disponible | BF16 | no disponible | transformers/vLLM/SGLang (segun model card) |
| kortexa-ai/Inkling-2-Small-EXL3-2.59bpw | mismo modelo base | no disponible | EXL3 2,59 bpw | no disponible | servidores ExLlamaV3 estándar |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento real frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un checkpoint estándar: no funciona con transformers, vLLM, SGLang ni ExLlamaV3; requiere el runtime TensorFold y macOS sobre Apple Silicon.
- Requiere un Mac con 256 GiB de memoria unificada; no cabe en hardware de consumo convencional ni en GPUs NVIDIA.
- La cuantización de los expertos a 2,59375 bpw es muy agresiva y puede degradar la calidad frente al modelo en BF16; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- El límite de carga por defecto (75% de RAM) es insuficiente para este paquete; hay que pasar --load-limit-gb 236 explícitamente.
- El draft head DSpark se cuantiza a 8-bit por defecto; si se necesita fidelidad total, hay que usar INKLING_DRAFT_BITS=16 a cambio de ~1,4 GiB adicionales.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe sin evaluación.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el paquete EXL3 intermedio podrían tener condiciones adicionales no detalladas; conviene verificar los repositorios de origen antes de producción.
- El paquete tiene 99 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 23 de noviembre de 2026) sin validación comunitaria extensa.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/heliophage/Inkling-2-Small-EXL3-2.59bpw-TensorFold
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Paquete EXL3 intermedio: https://huggingface.co/kortexa-ai/Inkling-2-Small-EXL3-2.59bpw
- Runtime TensorFold para Inkling 2: https://github.com/trozzelle/TensorFold-inkling2-support
- Documentación del motor (receta Metal): https://github.com/trozzelle/TensorFold-inkling2-support/blob/main/docs/recipes/inkling2-exl3-metal.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
