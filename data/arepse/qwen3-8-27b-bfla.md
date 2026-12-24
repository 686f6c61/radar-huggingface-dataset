# Arepse/Qwen3.8-27B-BFLA

## Resumen

Qwen3.8-27B-BFLA es una adaptación de servicio del modelo Qwen3.8-27B de Qwen, publicada por Arepse, que sustituye la atención densa global durante la fase de prefill por Block-Filtered Long-Context Attention (BFLA), un operador de atención dispersa estructurada por bloques. El objetivo es reducir el coste de prefill en ventanas de contexto muy largas manteniendo la calidad de la atención densa, algo crítico en cargas de trabajo de agentes y documentos extensos.

El modelo conserva exactamente los pesos originales de Qwen3.8-27B (27.000 millones de parámetros, arquitectura híbrida con capas de gated delta network y capas de atención global) y solo modifica el camino de cómputo del prefill en esas capas de atención global. La decodificación y las capas de estado lineal se mantienen con FlashAttention-3 nativo en vLLM, de modo que la única variable respecto al modelo base es la estrategia de prefill.

Es relevante ahora porque demuestra que una atención dispersa bien diseñada puede mejorar, y no solo aproximar, el rendimiento en tareas agénticas de largo horizonte: en Terminal Bench 2.1 con el harness Claude Code, BFLA alcanza un 75,28 % de pass@1 frente al 72,66 % de la atención densa con FlashAttention-3, con un tiempo medio por tarea un 4,66 % menor y ventanas de hasta 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: capas de atención global (con BFLA en prefill) y capas de gated delta network; decodificación con FlashAttention-3 |
| Parametros totales | 27B (heredados del modelo base Qwen3.8-27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (configuración de servicio); las evaluaciones se realizaron con ventana de 256K |
| Tipos de cuantizacion | BF16 para pesos y caché KV; no se documentan cuantizaciones alternativas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (tanto launcher como pesos subyacentes) |
| Formato de pesos | Pesos originales de Qwen3.8-27B servidos mediante vLLM con un operador BFLA precompilado, descargado del Hub (`kernels/Arepse/bfla`) |

## Arquitectura y entrenamiento

El modelo no ha sido reentrenado: se trata de un modelo derivado por fine-tuning del checkpoint `Qwen/Qwen3.8-27B` en una revisión fijada del repositorio. La innovación se sitúa en el plano del operador de atención. En las capas de atención global, el prefill aplica BFLA, que selecciona un subconjunto de bloques de clave según un presupuesto Ratio-K de 1/3, con un mínimo de 2.048 y un máximo de 32.768 tokens seleccionados. Las capas de gated delta network, propias de la arquitectura híbrida del modelo base, se ejecutan sin cambios y son las responsables de mantener la eficiencia en secuencias largas. El chunked prefill está activado con `max_num_batched_tokens` de 16.384 tokens por paso de planificador y de forma agregada entre todas las peticiones, junto con automatic prefix caching.

El operador BFLA se distribuye ya compilado como kernel en el Hub de Hugging Face y se carga a través del lanzador `serve.sh`, que también instala las dependencias de vLLM. El entorno requerido es Linux x86-64, Python 3.12, GPU SM90 (H100 o H200) con memoria suficiente para servir en BF16, y driver y toolkit compatibles con CUDA 13.0. La comparativa del autor se realizó con vLLM 0.31, tensor parallelism de dos y dos NVIDIA H200. No se documenta ningún proceso de entrenamiento, RLHF, DPO o reentrenamiento de parámetros adicional, más allá de la adaptación del destino del modelo a una rama específica.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento activable y desactivable mediante `chat_template_kwargs.enable_thinking`.
- Agentes de codificación y ejecución de tareas en terminal, con soporte de hasta 250 turnos por tarea y subagentes.
- Capacidad de manejar contextos muy extensos (131.072 tokens en el servidor y 256K en las evaluaciones) con penalización de latencia reducida en prefill gracias a BFLA.
- Atención dispersa estructurada por bloques con presupuesto configurable (Ratio-K, mínimo y máximo de tokens seleccionados) en las capas de atención global.
- Servicio compatible con la API de chat completions de vLLM, con chunked prefill, tensor parallelism 1 o 2 y automatic prefix caching.
- Despliegue multi-request: hasta 4 peticiones concurrentes según la configuración del lanzador.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible, aunque el modelo participa en flujos agénticos con Claude Code.

## Casos de uso

- Atención al cliente con hilos de conversación muy extensos: el modelo soporta 131.072 tokens de contexto con prefill acelerado por BFLA, lo que permite incorporar historiales largos y documentos de referencia sin penalizar tanto el tiempo hasta el primer token.
- Agentes de codificación en terminal: el escenario validado por el autor (Terminal Bench 2.1 con Claude Code y hasta ocho tareas concurrentes) demuestra que el modelo resuelve tareas de varios turnos con un 75,28 % de pass@1; encaja en pipelines de agentes que editan código, ejecutan comandos y validan resultados.
- Revisión de repositorios y documentación técnica de gran tamaño: la ventana de 131.072 tokens permite cargar ficheros grandes y READMEs completos en una sola petición, con la penalización de latencia inherente a BFLA reducida respecto a la atención densa.
- Generación y análisis de código en producción: la API compatible con chat completions de vLLM y el soporte de tensor parallelism facilitan integrar el modelo en servicios internos con dos GPU H200.
- Procesamiento de historiales largos de soporte técnico o trazabilidad de incidencias: el automatic prefix caching y el chunked prefill reducen el coste cuando varias peticiones comparten un prefijo extenso.
- Investigación sobre atención dispersa: el launcher y el kernel BFLA precompilado permiten reproducir los resultados del paper y sustituir el prefill por defecto en vLLM como base para nuevos experimentos sobre política de selección de bloques.
- Despacho concurrente de tareas de agentes en un servidor modesto: con tensor parallelism de dos y hasta cuatro peticiones concurrentes por defecto, puede atender una cola de tareas agénticas en un nodo de dos H200.

## Benchmarks y rendimiento

Terminal Bench 2.1 (pass@1 medio de 3 ejecuciones sobre las 89 tareas, con Claude Code, hasta 8 tareas concurrentes, límite de 250 turnos, sin búsqueda web ni lectura directa de imágenes y PDF). Datos declarados por el autor del modelo y procedentes de las tablas del paper BFLA:

| Metrica | Dense (FA3) | FlashPrefill V2 | BFLA |
|---|---:|---:|---:|
| Pass@1 | 72,66 % | 67,04 % | **75,28 %** |
| Llamadas al modelo por tarea | 43,1 | **37,8** | 38,4 |
| Tokens de salida por tarea | **68.463** | 82.350 | 68.478 |
| Tokens de razonamiento por tarea | **55.147** | 69.824 | 56.018 |
| Tiempo medio de agente por tarea (min) | 24,69 | 26,73 | **23,54** |

LongBench-v2 (503 preguntas, tres ejecuciones, petición activa única, prefill sin chunking, límite de salida de 2.048 tokens; paper BFLA, tablas 1 y 2):

| Metodo de prefill | Precision | TTFT medio (s) |
|---|---:|---:|
| Dense (FA3) | **52,42 %** | 10,069 |
| FlashPrefill V2 | 46,45 % | **7,482** |
| BFLA | 51,69 % | 8,206 |

RULER (media de 13 tareas a 32K, 64K y 128K; paper, tablas 3 y 5):

| Metodo de prefill | Score global | Aceleracion TTFT a 128K | Aceleracion E2E a 128K |
|---|---:|---:|---:|
| Dense (FA3) | **96,53** | 1,000× | 1,000× |
| FlashPrefill V2 | 92,63 | **1,390×** | **1,378×** |
| BFLA | 96,28 | 1,253× | 1,243× |

InfiniteBench (media igual de 12 tareas; paper, tablas 6 y 7):

| Metodo de prefill | Macro-media | Aceleracion TTFT | Aceleracion E2E |
|---|---:|---:|---:|
| Dense (FA3) | **59,05** | 1,000× | 1,000× |
| FlashPrefill V2 | 55,03 | **1,360×** | **1,216×** |
| BFLA | 58,56 | 1,243× | 1,136× |

Referencia del modelo base: Qwen reporta un 73,0 % en Terminal Bench 2.1 con el harness Terminus, según la model card de Qwen3.8-27B.

## Requisitos de hardware

- GPU SM90 obligatoria: la documentación solo contempla H100 u H200 con memoria suficiente para servir en BF16, según el lanzador y el kernel precompilado.
- Memoria: los pesos en BF16 son de aproximadamente 54 GB; solo caben en una H100 u H200 de 80 GB con una configuración de contexto moderada, y para ventanas de 131.072 o 256K se recomienda tensor parallelism de dos GPUs (dos H200 en la comparativa del autor).
- No se documenta funcionamiento en GPU de consumo (RTX 4090, etc.) ni cuantizaciones que reduzcan la huella a 24-48 GB; con BF16 no cabe en ninguna GPU de consumo actual.
- Despliegue: exclusivamente vLLM (versión 0.31 en la comparativa) con el launcher `serve.sh`; no se documentan opciones para llama.cpp, Ollama ni TGI.
- Configuración de servicio: tensor parallelism 1 por defecto, aumentable a 2 con `TP_SIZE=2`; chunked prefill con 16.384 tokens por paso; hasta 4 peticiones concurrentes; automatic prefix caching activada; presupuesto BFLA Ratio-K 1/3 con mínimo 2.048 y máximo 32.768 tokens.
- Latencia y throughput: no se dan cifras de throughput en tokens por segundo. Como referencia, en LongBench-v2 con 2.048 tokens de salida, el TTFT medio es de 8,206 s con BFLA frente a 10,069 s con atención densa; en RULER a 128K la aceleración E2E es de 1,243× y en Terminal Bench el tiempo medio por tarea es de 23,54 minutos (frente a 24,69 con densa).
- Entorno: Linux x86-64, Python 3.12, CUDA 13.0-compatible driver y toolkit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prefill | Terminal Bench 2.1 | Licencia |
|---|---:|---:|---|---:|---|
| Qwen3.8-27B (base) | 27B | 131.072 (config. de servicio; evaluado a 256K) | Atención densa FA3 | 73,0 % con harness Terminus (dato de Qwen) | Apache-2.0 |
| Qwen3.8-27B con FlashPrefill V2 | 27B | 256K en la comparativa del paper | Atención dispersa de FlashPrefill V2 | 67,04 % | Apache-2.0 (pesos) / licencia del operador no disponible |
| Qwen3.8-27B-BFLA | 27B | 131.072 en servicio; 256K en la evaluación | Atención dispersa BFLA | 75,28 % | Apache-2.0 |

En LongBench-v2, RULER e InfiniteBench, BFLA mantiene la precisión de la atención densa dentro de márgenes de entre 0,25 y 0,73 puntos, mientras que FlashPrefill V2 pierde entre 0,86 y 6,05 puntos según el benchmark, a cambio de una aceleración de prefill ligeramente superior (hasta 1,390× en TTFT en RULER 128K frente a 1,253× de BFLA). No se han identificado comparativas con otros modelos de 27B ni con variantes cuantizadas en la información disponible.

## Limitaciones y advertencias

- Restricción de hardware: el operador BFLA precompilado requiere GPU SM90 (H100/H200) y CUDA 13.0-compatible; no hay soporte documentado para A100, L40S ni GPU de consumo.
- Sin cuantizaciones documentadas: solo se contempla BF16 para pesos y caché KV, por lo que la huella de memoria es de unos 54 GB solo de pesos.
- Licencia: el launcher y los pesos base están bajo Apache-2.0, pero la licencia del kernel precompilado `kernels/Arepse/bfla` no se detalla en la información proporcionada; conviene verificarla antes de uso comercial.
- El modelo se distribuye en una revisión fijada del checkpoint base; cualquier actualización de Qwen3.8-27B requerirá recompilar o revalidar el operador y el lanzador.
- BFLA no mejora el throughput de decodificación ni reduce el coste por token generado: solo acelera el prefill de las capas de atención global mediante selección de bloques, con un presupuesto fijo de Ratio-K 1/3 que puede limitar la fidelidad en documentos donde la información relevante esté fuera de los bloques seleccionados.
- Riesgo de alucinación inherente a un modelo de 27B; los datos de Benchmark solo cubren tareas agénticas y de contexto largo, y no incluyen pruebas de seguridad, sesgos ni idiomas distintos del inglés.
- Restricción de concurrencia: la configuración del lanzador limita a 4 peticiones concurrentes; para mayor concurrencia habrá que ajustar la configuración, con el riesgo de degradar la latencia por chunking.
- Idiomas soportados no documentados en esta ficha; el modelo base Qwen3.8-27B declara multilingüismo en su propia card, pero los detalles deben consultarse allí.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Arepse/Qwen3.8-27B-BFLA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B · https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Kernel BFLA precompilado: https://huggingface.co/kernels/Arepse/bfla
- Repositorio BFLA: https://github.com/Alicewithrabbit/BFLA
- Paper BFLA: https://arxiv.org/abs/2605.12193 · https://huggingface.co/papers/2605.12193 · versión HTML: https://arxiv.org/html/2605.12193v2
- Model card de Qwen3.8-27B (referencia de benchmarks): https://huggingface.co/Qwen/Qwen3.8-27B#benchmark-results
- Dataset Terminal Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
