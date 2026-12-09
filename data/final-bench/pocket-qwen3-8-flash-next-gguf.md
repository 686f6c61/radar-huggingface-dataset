# FINAL-Bench/POCKET-Qwen3.8-Flash-Next-GGUF

## Resumen

POCKET-Qwen3.8-Flash-Next-GGUF es una cuantización GGUF del modelo Qwen3.8-Flash-Next (176.943.899.520 parámetros totales, aproximadamente 180B, con 6B activos por token) publicada por FINAL-Bench. Su propósito es permitir la ejecución de un modelo de escala frontera en hardware de consumidor: el autor reporta 4,17 ± 0,17 tok/s en un portátil con GPU de 8 GB de VRAM y 32 GB de RAM, usando llama.cpp estándar sin servidor ni nube. El archivo Q4_K_M ocupa 111 GiB, es decir, 3,5 veces la RAM del portátil y 14 veces su VRAM.

La relevancia del artefacto no reside en el modelo base, sino en la técnica de despliegue: al ser un MoE con 6B de parámetros activos de un total de 180B (10 de 512 expertos por token), llama.cpp mapea en memoria el archivo y mantiene las capas siempre activas en la GPU mientras los expertos residen en RAM y en el SSD NVMe. Cada token solo toca los expertos que necesita, de modo que la RAM determina la velocidad, no la viabilidad de la ejecución.

El modelo base es Qwen3.8-Flash-Next, de Qwen, con licencia Qwen Community 1.0. La model card incluye etiquetas que indican soporte conversacional, orientación on-device y local-llm, y menciona coreano entre los idiomas de interés, aunque no se detalla la cobertura lingüística completa. La cuantización está pensada para offload de expertos a CPU y para su uso en portátiles y GPU de consumidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer; 512 expertos, 10 activos por token |
| Parametros totales | 176.943.899.520 (aprox. 180B) |
| Parametros activos | 6B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q4_K_M-v2 (variantes publicadas); otras no disponibles |
| Idiomas soportados | no disponible (la model card menciona coreano y etiqueta korean) |
| Licencia | Qwen Community 1.0 (license: other, license_name: qwen-community-1.0) |
| Formato de pesos | GGUF (llama.cpp); shards Q4_K_M-00001-of-00003.gguf y siguientes |

Datos adicionales: tamaño del repositorio 219,3 GB; tamaño del archivo Q4_K_M 111 GiB; runtime llama.cpp estándar; pipeline text-generation; 5.580 descargas y 61 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con arquitectura Mixture of Experts: 180B parámetros totales y 6B activos por token, con 512 expertos de los cuales se seleccionan 10 por token. La cuantización de FINAL-Bench preserva esa estructura y la explota para el offload: las capas densas y siempre utilizadas se colocan en la GPU (unos 4,1 GB de VRAM en la configuración medida), mientras que las capas de expertos se envían a CPU y RAM mediante `-ot "exps=CPU"`. El archivo se mapea en memoria desde el SSD NVMe (1,6 GB/s de lectura secuencial), lo que permite que un archivo de 111 GiB se ejecute en un sistema con 32 GB de RAM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación; la model card de la cuantización no los detalla. La innovación técnica documentada es el esquema de despliegue: offload selectivo de expertos, uso de mmap y la observación medida de que llenar la VRAM de la GPU empeora el rendimiento (de 4,1 GB a 7,9 GB de VRAM, la velocidad cae de 3,10 a 1,75 tok/s porque el driver empieza a paginar VRAM a RAM del sistema). También se menciona la etiqueta vidraft, sin más detalle en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.8-Flash-Next; no se detallan capacidades específicas en la model card de la cuantización.
- Ejecución local y privada en hardware de consumidor, sin servidor ni nube.
- Soporte de llama.cpp con endpoints compatibles (etiqueta endpoints_compatible), lo que facilita su integración en servidores compatibles con la API de llama.cpp.
- Uso en portátiles y GPU de consumidor mediante offload de expertos a CPU.
- Idiomas: no disponible; la model card menciona coreano y la etiqueta korean, sin especificar cobertura multilingüe completa.
- Tool calling, function calling, agentes, visión, audio y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente local privado en portátil: un desarrollador puede ejecutar un modelo de escala 180B en su propio equipo con 8 GB de VRAM y 32 GB de RAM, manteniendo los datos fuera de la nube. Es adecuado para consultas cortas y respuestas de lectura (unas 4 tok/s), no para chat de ritmo alto.
- Prototipado y evaluación de modelos frontera sin infraestructura: permite probar el comportamiento de Qwen3.8-Flash-Next en local antes de contratar GPU en la nube, con la ventaja de que el archivo GGUF se mapea desde disco y no requiere convertir pesos.
- Desarrollo de aplicaciones con llama.cpp: al ser un GGUF estándar con endpoints compatibles, se puede integrar en servidores llama.cpp y en pipelines que ya hablan la API de OpenAI-compatible, útil para pruebas de integración en local.
- Educación e investigación sobre MoE y offload: sirve para estudiar empíricamente cómo afectan el número de hilos, el tamaño de VRAM asignada y el offload de expertos al throughput, con comandos reproducibles de llama-bench.
- Procesamiento por lotes de baja urgencia: tareas de generación de texto donde la latencia no es crítica (resúmenes, clasificación, extracción) pueden ejecutarse en un portátil durante la noche, con prompts cortos para mitigar el lento procesamiento de prompt (1–2 tok/s).
- Demostraciones y docencia sobre modelos grandes en hardware pequeño: el caso medido (111 GiB en 32 GB de RAM) es un ejemplo reproducible para explicar mmap, offload y selección de expertos en un MoE.
- Uso en equipos con 64 GB de RAM: según el autor, más parte del modelo permanece en RAM y la velocidad mejora, aunque no se han publicado medidas; adecuado para quienes quieran experimentar con configuraciones mayores.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un Samsung Galaxy Book6 Ultra (RTX 5060 Laptop de 8 GB, 32 GB de RAM, Intel Core Ultra 7 356H de 16 núcleos, SSD NVMe de 1,6 GB/s), con llama-bench, 2 repeticiones por medida:

| Build | Hilos | Generacion (tg256) | Prompt (pp64) | VRAM usada |
|---|---|---|---|---|
| Q4_K_M | 8 | 4,17 ± 0,17 tok/s | 1,02 ± 0,12 tok/s | 4,1 GB |
| Q4_K_M | 4 | 2,80 ± 0,56 tok/s | 1,18 ± 0,06 tok/s | 4,1 GB |
| Q4_K_M-v2 | 8 | 2,93 ± 1,92 tok/s | 1,21 ± 0,03 tok/s | 3,7 GB |
| Q4_K_M-v2 | 4 | 2,55 ± 0,14 tok/s | 2,32 ± 0,27 tok/s | 3,7 GB |

Observación medida: aumentar la VRAM ocupada de 4,1 GB a 7,9 GB redujo la generación de 3,10 a 1,75 tok/s por paginación de VRAM a RAM del sistema. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 4,1 GB con Q4_K_M y 8 hilos en la configuración medida; 3,7 GB con Q4_K_M-v2. No se recomienda llenar la VRAM disponible.
- RAM: 32 GB es el mínimo medido para ejecutar el archivo de 111 GiB con mmap; con 64 GB parte del modelo permanece en RAM y el autor espera mejora de velocidad (no medida).
- Almacenamiento: SSD NVMe con lectura secuencial de 1,6 GB/s en el caso medido; el archivo Q4_K_M ocupa 111 GiB y el repositorio completo 219,3 GB.
- GPU recomendadas: el caso medido usa una RTX 5060 Laptop de 8 GB. No hay datos publicados para A100, H100 ni RTX 4090; el esquema de offload está pensado para GPU de consumidor.
- Cabe en GPU de consumidor: sí, con offload de expertos a CPU (`-ot "exps=CPU"`); la GPU solo aloja las capas siempre activas.
- Opciones de despliegue: llama.cpp estándar (llama-cli, llama-bench) y servidores compatibles con endpoints; no se mencionan vLLM, TGI, Ollama ni MLX para esta variante concreta.
- Latencia y throughput: 4,17 tok/s de generación y 1,02 tok/s de procesamiento de prompt con 8 hilos y Q4_K_M; el procesamiento de prompt es lento (1–2 tok/s), por lo que conviene mantener prompts cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| POCKET-Qwen3.8-Flash-Next-GGUF | 180B | 6B | no disponible | GGUF Q4_K_M | Qwen Community 1.0 | Offload de expertos a CPU; 4,17 tok/s en portátil de 8 GB VRAM y 32 GB RAM |
| POCKET-35B-GGUF (FINAL-Bench) | 35B | no disponible | no disponible | GGUF | no disponible | Misma familia POCKET, orientada a portátil |
| POCKET-26B-GGUF (FINAL-Bench) | 26B | no disponible | no disponible | GGUF | no disponible | Misma familia POCKET, menor tamaño |
| POCKET-KR-GGUF / POCKET-KR-MLX (FINAL-Bench) | no disponible | no disponible | no disponible | GGUF / MLX | no disponible | Variantes orientadas a coreano e iPhone |

No se dispone de datos de benchmarks de calidad ni de comparaciones con modelos de otros autores en la información proporcionada; la comparativa se limita a las variantes de la misma familia POCKET enlazadas en la model card.

## Limitaciones y advertencias

- Velocidad baja: 4,17 tok/s de generación es velocidad de lectura para respuestas cortas, no de chat para respuestas largas; el procesamiento de prompt es de 1–2 tok/s, por lo que los prompts largos son lentos.
- No llenar la VRAM: el autor midió que asignar más capas de expertos a la GPU empeora el rendimiento por paginación de VRAM a RAM del sistema.
- El rendimiento depende de la RAM y del SSD: con menos de 32 GB de RAM o un disco lento, la ejecución puede volverse inviable o mucho más lenta.
- Sin benchmarks de calidad publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares para esta cuantización; el impacto de la cuantización Q4_K_M en la calidad no está documentado.
- Idiomas: la cobertura lingüística no está detallada; la model card menciona coreano, pero no se especifica el soporte de castellano ni de otros idiomas.
- Contexto: la longitud de contexto no está disponible; no se puede planificar su uso en conversaciones de contexto largo sin ese dato.
- Licencia: Qwen Community 1.0 (license: other); es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; se aplican los riesgos habituales de los modelos de lenguaje, sin documentación adicional.
- La model card incluye promociones de otros modelos de FINAL-Bench y badges; no debe interpretarse como validación independiente del rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-Qwen3.8-Flash-Next-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/FINAL-Bench/POCKET-Qwen3.8-Flash-Next-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Colección POCKET Models: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- Colección Darwin Family: https://huggingface.co/collections/FINAL-Bench/darwin-family-699987b1f652864af0122193
- Colección Aether Foundation: https://huggingface.co/collections/FINAL-Bench/aether-foundation-model-6a5c7f2fa1a4165c0414e53a
- Colección VKAE Accelerated: https://huggingface.co/collections/FINAL-Bench/vkae-accelerated-6a47231d7e7999dd8227675a
- POCKET-35B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-26B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF
- POCKET-KR-GGUF: https://huggingface.co/FINAL-Bench/POCKET-KR-GGUF
- POCKET-KR-MLX: https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- POCKET-EN-GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- POCKET-Image-Zimage: https://huggingface.co/FINAL-Bench/POCKET-Image-Zimage
- POCKET-Zimage-CPU: https://huggingface.co/FINAL-Bench/POCKET-Zimage-CPU
- Space POCKET-Zimage-CPU: https://huggingface.co/spaces/FINAL-Bench/POCKET-Zimage-CPU
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- POCKET-Darwin-35B-ZTC-ColdWeight-GGUF: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight-GGUF
