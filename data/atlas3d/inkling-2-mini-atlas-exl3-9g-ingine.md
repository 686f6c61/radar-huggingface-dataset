# Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine

## Resumen

Inkling-2-Mini-atlas-exl3-9g-ingine es una cuantización agresiva del modelo thinkingmachines/Inkling-2-Mini, un Mixture-of-Experts (MoE) con bucles de razonamiento de 26.070 millones de parámetros, publicada por el usuario Atlas3D. El checkpoint resultante almacena 16.958 millones de parámetros efectivos en safetensors (11,4 GB de repositorio) y está pensado para ejecutarse con el motor propio `atlas-ingine`, en la rama `feat/kvq4-elastic-9g`, que implementa cuantización EXL3/Escha sub-3-bit para los pesos MoE, embeddings Q4_0 y una caché KV global de 4 bits (`--kv-q4`).

La propuesta central es hacer viable un contexto de hasta 1.048.576 tokens (1M) en una única GPU de consumo de 24 GB, en concreto una RTX 3090, con un consumo medido de 18,62 GiB incluyendo el prefiller. Para ello separa el codificador visual y el borrador especulativo DSpark MTP en ficheros opcionales, de forma que el núcleo de texto puede cargarse solo cuando no se necesita visión ni decodificación especulativa.

El modelo es relevante porque combina tres técnicas poco habituales juntas: cuantización por niveles según el bucle de razonamiento (mayor precisión en el núcleo de 3 pasadas y en la cola de salida), caché KV cuantizada a 4 bits con atención de ventana deslizante, y decodificación especulativa con un drafter MTP dedicado. Todo ello bajo licencia Apache 2.0, lo que facilita su uso comercial, aunque el motor de inferencia es un proyecto propio del autor y no estándar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con bucle de razonamiento (3 pasadas), visión y MTP especulativo |
| Parametros totales | 26.070 millones (modelo base); 16.958.627.328 en el checkpoint safetensors cuantizado |
| Parametros activos | no disponible (MoE, número de expertos activos no indicado) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens con `--max-ctx 1048576` (verificado) |
| Tipos de cuantizacion | EXL3/Escha sub-3-bit (pesos MoE), Q4_0 (embeddings y KV cache), dense-fp8 (`--dense-fp8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards + `mtp.safetensors` opcional) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE con un núcleo de razonamiento que se ejecuta tres veces en bucle sobre los mismos bloques (looped MoE), lo que incrementa la capacidad de cómputo efectivo sin aumentar el número de parámetros. La cuantización de Atlas3D aplica un esquema "loop-tiered elastic": los bloques del preludio (una sola pasada) se comprimen más agresivamente, mientras que el núcleo de 3 pasadas y la cola de salida conservan mayor precisión. Los embeddings y la cabeza de salida se almacenan en Q4_0, y la caché KV se cuantiza globalmente a 4 bits con atención de ventana deslizante (SWA) de 160 MiB.

El checkpoint incluye además un codificador visual (`model.visual.*`, 0,64 GB) para entrada image-text-to-text y un borrador especulativo DSpark MTP (`mtp.safetensors`, 0,64 GB) que permite decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación destacable es la combinación de cuantización por niveles, KV cache de 4 bits y decodificación especulativa en un único motor, con verificación de kernels (`48/48 kernels_bitlock PASS`) y un registro de recibos ("verified-ledger") para las mediciones publicadas.

## Capacidades

- Generación de texto y razonamiento multi-paso gracias al núcleo MoE de 3 bucles.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador visual opcional.
- Contexto largo extremo: ventana nativa de 262K y hasta 1M tokens con `--max-ctx 1048576`, con recuperación verificada en pruebas needle-in-a-haystack (9/9 aciertos en dos ejecuciones).
- Decodificación especulativa con el drafter DSpark MTP (`--spec`), que eleva el throughput en código y chat.
- Conversación multi-turno (tag `conversational`).
- Cuantización elástica configurable: se pueden omitir visión (`--no-vision`), MTP (`--no-mtp`) o ambos (`--text-only`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto residente en una RTX 3090, el modelo puede ingerir un árbol de código extenso y responder preguntas sobre él sin truncar, usando la ventana de 262K para la mayoría de tareas y la de 1M solo cuando sea necesario.
- Asistente de documentación técnica sobre corpus largos: indexación de manuales, RFCs o papers en una sola pasada de contexto, aprovechando la recuperación verificada a 10%, 50% y 90% de la ventana.
- Generación de código en producción: el throughput medido de 112 tok/s en código (160 con `--spec`) en una RTX 3090 lo hace viable para autocompletado y generación de parches en pipelines de CI/CD, siempre que se integre con el motor `atlas-ingine`.
- Procesamiento de documentos con imágenes: el codificador visual permite extraer información de capturas, diagramas o formularios junto con el texto, útil en pipelines de digitalización.
- Despliegue en hardware de consumo: el paquete de 11,38 GB cabe en GPUs de 12 GB en modo texto a 262K, lo que permite prototipado local sin clúster.
- Evaluación de contexto largo: el modelo sirve como banco de pruebas para medir degradación de atención a 262K, 512K y 1M tokens con métricas de prefill y decode publicadas.
- Servicio de chat de baja latencia en GPUs profesionales: en RTX PRO 6000 Blackwell alcanza 394,7 tok/s en código y 368,5 en chat con `--spec`, adecuado para atención al cliente automatizada de alto volumen.

## Benchmarks y rendimiento

| Prueba | Contexto | RTX 3090 (24 GB) | RTX PRO 6000 Blackwell |
|---|---|---|---|
| VRAM (ventana completa) | 262.144 tokens | 11,64 GiB (`--kv-q4 --dense-fp8`, sin spec) | no disponible |
| Throughput código | 262.144 tokens | 112 tok/s (160 con `--spec`) | 394,7 tok/s con `--spec` |
| Throughput chat | 262.144 tokens | 113–115 tok/s | 368,5 tok/s con `--spec` |
| VRAM contexto 1M | 1.048.576 tokens | 18,62 GiB (17,70 runtime) | no disponible |
| Prefill | 262K / 512K / 1M | 1.168,4 / 925,5 / 673,2 tok/s | no disponible |
| Decode | 262K / 512K / 1M | 64,41 / 45,15 / 29,23 tok/s | no disponible |
| Needle-in-a-haystack | 262K, 512K, 1M | 9/9 (100%) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,64 GiB para 262K tokens en RTX 3090; 18,62 GiB para 1M tokens (incluye prefiller) en la misma GPU; 9,00 GiB de KV Q4_0 más 160 MiB de SWA en el caso de 1M.
- GPU recomendadas: RTX 3090 (24 GB) para contexto largo; RTX PRO 6000 Blackwell para máximo throughput; GPUs de 12 GB en modo texto a 262K.
- Cabe en GPU de consumo: sí, en RTX 3090 y en tarjetas de 12 GB con configuración reducida.
- Opciones de despliegue: exclusivamente el motor `atlas-ingine` (rama `feat/kvq4-elastic-9g` @ `61bfecd` o posterior), compilado con CUDA (`-DCMAKE_CUDA_ARCHITECTURES="86;89;120a"`). No es compatible con vLLM, TGI ni llama.cpp; para llama.cpp existe un GGUF separado en la colección del autor.
- Latencia y throughput: prefill de 673,2 tok/s a 1M tokens (1.485 s) y decode de 29,23 tok/s en RTX 3090; en RTX PRO 6000, hasta 394,7 tok/s en código con decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-atlas-exl3-9g-ingine | 26,07B (16,96B en checkpoint) | 262K nativo, 1M extendido | Apache 2.0 | Hugging Face, motor propio |
| Atlas3D/Inkling-2-Mini-atlas-12g-ingine | 26,07B | 128K (64K medido en 4090) | Apache 2.0 | Hugging Face, motor propio |
| Atlas3D/Inkling-2-Mini-Atlas-Elastic-GGUF | 26,07B | 64K (8G) | Apache 2.0 | Hugging Face, llama.cpp |
| thinkingmachines/Inkling-2-Mini (base) | 26,07B | no disponible | Apache 2.0 | Hugging Face |

Las alternativas de la misma colección priorizan menor VRAM o compatibilidad con llama.cpp, mientras que este checkpoint maximiza la longitud de contexto en GPUs de 24 GB. No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Requiere un motor no estándar (`atlas-ingine`) y una rama concreta del repositorio; no funciona con los runtimes de inferencia habituales.
- La cuantización sub-3-bit de los pesos MoE puede degradar la calidad frente al modelo base; no se han publicado evaluaciones de calidad (MMLU, HumanEval) que lo cuantifiquen.
- El contexto de 1M tokens se ha verificado con needle-in-a-haystack, pero no hay datos sobre degradación en razonamiento multi-paso a esa longitud.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento adecuado en castellano.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado tasas de error ni evaluaciones de fidelidad.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el motor ni sobre el checkpoint cuantizado.
- El rendimiento medido depende de la versión exacta del motor, la rama y los flags (`--kv-q4`, `--dense-fp8`, `--spec`, `--prefill-chunk`); cambios en cualquiera de ellos alteran las cifras publicadas.
- El repositorio tiene un volumen de descargas bajo (111) y una sola valoración, por lo que la validación por parte de la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Atlas 3D Inkling-2-Mini: https://huggingface.co/collections/Atlas3D/inkling-2-mini-atlas-3d-6-gb-to-96-gb-6b054702b9c8001bb2b06675
- Motor atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
- Checkpoint alternativo 10G: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-10g-ingine
- Checkpoint alternativo 12G: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-12g-ingine
- GGUF para llama.cpp: https://huggingface.co/Atlas3D/Inkling-2-Mini-Atlas-Elastic-GGUF
