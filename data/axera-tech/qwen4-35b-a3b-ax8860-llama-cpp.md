# AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp

## Resumen

Qwen4-35B-A3B-AX8860-llama.cpp es un paquete de despliegue publicado por AXERA-TECH que permite ejecutar el modelo Qwen4-35B-A3B (desarrollado por el equipo Qwen de Alibaba) sobre la NPU Axera AX8860 mediante una bifurcación de llama.cpp denominada ggml-axera. No se trata de un modelo nuevo, sino de una adaptación de inferencia: incluye los pesos en formato GGUF con cuantización NVFP4 para los expertos, los kernels compilados para la NPU, los pesos auxiliares que residen en la NPU y scripts de arranque y benchmark.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 256 expertos y 8 activos por token, con capacidades multimodales de texto e imagen y una ventana de contexto que el paquete permite configurar hasta 262.144 tokens. El repositorio ocupa 69,9 GB e incluye tanto los pesos GGUF (47,3 GB) como los ficheros de pesos específicos para la NPU (19,5 GB y 566 MB), además del codificador visual en BF16 (903 MB).

La relevancia de esta ficha es doble: por un lado documenta un caso poco habitual de inferencia de un MoE grande sobre hardware NPU de borde con llama.cpp; por otro, introduce el uso de decodificación especulativa mediante la cabeza MTP propia del modelo, que eleva el rendimiento de decodificación de unos 36-38 tokens/s a 52-63 tokens/s según el contenido. Es un artefacto orientado a integradores que dispongan de la placa AX8860 y del SDK correspondiente, no a un uso genérico en GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (GDN) y capacidades multimodales; inferencia vía llama.cpp (fork ggml-axera) |
| Parámetros totales | 56.376.731.520 (dato de safetensors); el nombre comercial indica 35B con 3B activos |
| Parámetros activos | 8 expertos de 256 por token (el nombre indica ~3B activos) |
| Longitud de contexto | Hasta 262.144 tokens (configurable con `-c`; por defecto 32.768 en `run.sh`) |
| Tipos de cuantización | Expertos en NVFP4 con tensores `.scale`; resto en BF16 en el GGUF; en NPU, expertos y proyecciones GDN en NVFP4 y resto en FP8 |
| Idiomas soportados | No disponible (la model card muestra pruebas en inglés y chino) |
| Licencia | No disponible |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-NVFP4.gguf`, 47,3 GB) + `mmproj-qwen4-35b-a3b-bf16.gguf` (903 MB) + pesos NPU (`qwen4exp-banks.bin` 19,5 GB, `qwen4exp-gdn-nvfp4.bin` 566 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos y 8 activos por token, que combina mecanismos de atención lineal (denominados GDN en la documentación) con atención dispersa. El paquete de AXERA distribuye los pesos en dos representaciones: un GGUF con expertos cuantizados en NVFP4 y el resto en BF16 para uso en CPU, y unos ficheros de pesos específicos para la NPU en los que los expertos y las proyecciones de atención lineal van en NVFP4 y el resto en FP8. Esta separación implica que la ruta de ejecución en NPU no lee los mismos tensores que la ruta CPU.

La innovación técnica más destacable del paquete es el aprovechamiento de la cabeza MTP (Multi-Token Prediction) del propio modelo para decodificación especulativa: la cabeza propone 2 tokens adicionales por paso y el modelo principal verifica 3 posiciones simultáneamente. Según la model card, esto requiere `llama-server` (no funciona en `llama-completion` ni `llama-mtmd-cli`), consume aproximadamente 1 GiB adicional de memoria de NPU y añade cerca de 1 segundo al tiempo de carga. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino, según las pruebas de la model card.
- Entrada de imágenes: el paquete incluye un codificador visual BF16 (`mmproj`) y el script `run.sh -i` permite pasar una imagen junto con el prompt.
- Razonamiento de contexto largo: se han verificado respuestas correctas a preguntas tipo needle en ventanas de aproximadamente 14k, 31k, 60k y 200k tokens.
- Servidor compatible con la API de OpenAI, lo que facilita la integración con clientes existentes.
- Decodificación especulativa opcional mediante MTP, con tasas de aceptación del 46 % al 69 % según el contenido.
- Conversación multiturno con reutilización de caché KV en el servidor.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local sobre NPU: el paquete permite levantar un servidor compatible con OpenAI en la placa AX8860 y atender conversaciones multiturno con reutilización de caché KV, adecuado para entornos con requisitos de privacidad o sin conectividad.
- Análisis de documentos largos: con contexto configurable hasta 262.144 tokens y respuestas correctas verificadas en pruebas needle a 200k, sirve para resumir o extraer información de contratos, informes o expedientes extensos.
- Descripción y consulta de imágenes: mediante `run.sh -i` y el codificador visual incluido se pueden construir flujos de inspección visual o accesibilidad que describan imágenes en el propio dispositivo.
- Generación de código en el borde: la model card reporta la mayor velocidad de decodificación con MTP en contenido de código (63,2 tokens/s), lo que lo hace apto para autocompletado o generación de fragmentos en estaciones de trabajo con NPU.
- Procesamiento por lotes de prompts largos: el rendimiento de prefill medido (alrededor de 2.100 tokens/s en prompts de 4k-8k y 1.170 tokens/s en 200k) permite procesar corpus de entrada grandes de forma secuencial.
- Despliegue en entornos embebidos o industriales: al ejecutarse sobre una NPU Axera con SDK V0.9.0, encaja en equipos donde no hay GPU dedicada pero se requiere un modelo multimodal de decenas de miles de millones de parámetros.
- Prototipado de decodificación especulativa: el paquete incluye `bench.sh` y comparativas MTP on/off, útil para evaluar el impacto de la verificación especulativa en un hardware concreto.

## Benchmarks y rendimiento

Rendimiento de decodificación y prefill reportado por el autor (generación de 128 tokens, salvo indicación):

| Escenario | Prompt | Prefill | Decode (tokens/s) |
|---|---:|---:|---:|
| Prompt corto | 5 tokens | 0,19 s | — |
| Prompt corto | 47 tokens | 0,27 s | — |
| Contexto medio | 1.963 tokens | 0,94 s | 35,9 |
| Contexto medio | 3.908 tokens | 1,86 s | 35,8 |
| Contexto medio | 7.816 tokens | 3,69 s | 32,5 |
| Contexto largo | 30.936 tokens (`-c 65536`) | 17,8 s (~1.735 tok/s) | 34,7 |
| Contexto largo | 60.122 tokens (`-c 65536`) | 38,1 s (~1.580 tok/s) | 33,5 |
| Contexto muy largo | 200.268 tokens (`-c 262144`) | 171 s (~1.170 tok/s) | 32,3 |

Comparativa MTP activado frente a desactivado (servidor, `-c 32768`, temperatura 0):

| Caso | Prompt | Sin MTP (tok/s) | Con MTP (tok/s) | Aceleración | Aceptación |
|---|---:|---:|---:|---:|---:|
| Código | 35 tokens | 37,7 | 63,2 | 1,68x | 69 % |
| Inglés | 27 tokens | 37,4 | 55,9 | 1,50x | 56 % |
| Chino | 37 tokens | 36,1 | 52,2 | 1,45x | 46 % |
| 8k de contexto | 7.816 tokens | 33,4 | 49,4 | 1,48x | 62 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- NPU Axera AX8860 obligatoria; el paquete está verificado sobre el SDK V0.9.0 y no funciona en GPU ni en CPU genérica para la ruta NPU.
- Almacenamiento: el repositorio completo ocupa 69,9 GB, incluyendo 47,3 GB de GGUF, 19,5 GB de bancos de expertos para NPU, 566 MB de pesos GDN y 903 MB del codificador visual.
- Memoria de NPU para KV de atención dispersa: aproximadamente 5,2 MiB por cada 256 tokens, es decir, unos 0,65 GiB con 32.768 tokens y unos 5,2 GiB con 262.144 tokens.
- Memoria adicional de NPU de aproximadamente 1 GiB si se activa MTP, con cerca de 1 segundo extra de carga.
- Opciones de despliegue: `llama-server` (incluye soporte MTP), `llama-completion` y `llama-mtmd-cli` (sin MTP), más los scripts `run.sh` y `bench.sh` proporcionados.
- Latencia y throughput: prefill entre ~1.170 y ~2.115 tokens/s según longitud; decodificación entre ~32 y ~38 tokens/s sin MTP y entre ~49 y ~63 tokens/s con MTP.
- Nota operativa: el rendimiento de prefill con prompts largos depende de si las páginas del fichero de embeddings n-gram del GGUF están en la caché de páginas del sistema; las primeras ejecuciones tras el arranque pueden ser unos 0,2 s más lentas en prompts de 3.908 tokens.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos comparables en el mismo hardware ni en la misma categoría de MoE multimodal con contexto de 262k, por lo que no es posible establecer una comparación rigurosa sin inventar cifras.

## Limitaciones y advertencias

- El GGUF solo lo carga correctamente la bifurcación ggml-axera incluida en el repositorio; el llama.cpp upstream no soporta los tensores NVFP4 con `.scale` sidecar.
- La ruta NPU utiliza ficheros de pesos propios (`qwen4exp-banks.bin`, `qwen4exp-gdn-nvfp4.bin`) distintos de los tensores del GGUF, que solo se emplean en CPU; esto complica la auditoría y la portabilidad.
- Dependencia estricta de hardware: requiere una NPU AX8860 y el SDK V0.9.0; no hay soporte documentado para otras plataformas.
- Con MTP activado, la salida no está garantizada como idéntica token a token a la de MTP desactivado, incluso con temperatura 0.
- La aceleración por MTP es pequeña en contextos de ~2k y de 200k tokens, y varía varios puntos porcentuales entre ejecuciones.
- El rendimiento de prefill con prompts largos es sensible al estado de la caché de páginas del sistema tras el arranque.
- No se dispone de información sobre licencia, idiomas oficialmente soportados, sesgos conocidos ni políticas de uso comercial; debe consultarse la licencia del modelo base Qwen4-35B-A3B antes de un despliegue en producción.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de fiabilidad factual más allá de las pruebas needle de recuperación en contexto.
- El número de descargas (13) y de likes (0) indica una adopción muy temprana y escasa validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
