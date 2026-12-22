# disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-Basalt

## Resumen

Qwen3.8-27B-Uncensored-CyberStrike-v2-Basalt es un empaquetado en formato Basalt del checkpoint NVFP4 `disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4`, orientado a servir el modelo en una única GPU NVIDIA Blackwell (RTX 5090, sm_120) con decodificación especulativa y caché KV en int8. El modelo subyacente es un fine-tune LoRA de `orcarouter/Qwen3.8-27B-Uncensored` entrenado con datos de seguridad y uso de herramientas generados por autodestilación, fusionado en BF16 y cuantizado a NVFP4 (4 bits).

La relevancia de esta variante es de despliegue: Basalt es un motor de inferencia para single-GPU Blackwell que incluye en un único fichero `.basalt` los pesos, el tokenizador, la plantilla de chat, el torre de visión y los drafters (la cabeza MTP del modelo y DFlash 2 de `z-lab/Qwen3.8-27B-DFlash2`), con una ventana de contexto configurada de 262.144 tokens y una caché KV de 8 bits. Según los benchmarks del autor, esto permite decodificar a 440-530 tok/s en código y 187-191 tok/s en chat sobre una RTX 5090, frente a 94-109 tok/s con vLLM 0.34.0 sobre el mismo checkpoint NVFP4.

El modelo está pensado para red-teaming y tareas de ciberseguridad ofensiva/defensiva, con capacidades de visión, function calling y razonamiento, y está publicado con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Basalt `qwen35`, receta de 27B); pesos lineales en NVFP4 |
| Parametros totales | 27B (según denominación del checkpoint) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en la configuración Basalt; 131.072 en el benchmark de vLLM |
| Tipos de cuantizacion | NVFP4 (4 bits) con escalas; caché KV en int8 en Basalt y FP8 en el benchmark de vLLM |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (empaquetado propio de Basalt); origen NVFP4 / compressed-tensors |
| Tamano del repositorio | 21,1 GB |
| Pipeline | image-text-to-text (visión-lenguaje) |
| Drafters incluidos | Cabeza MTP del modelo y DFlash 2 (`z-lab/Qwen3.8-27B-DFlash2`), usado por defecto |
| VRAM reportada | Aproximadamente 16 GB en RTX 5090 con caché KV int8 |

## Arquitectura y entrenamiento

El modelo parte de `orcarouter/Qwen3.8-27B-Uncensored`, un Qwen3.8 de 27B con capacidad de visión-lenguaje, y sobre él se aplica un fine-tune LoRA con datos de seguridad y uso de herramientas generados mediante autodestilación. El resultado se fusiona en BF16 (`disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2`) y se cuantiza a NVFP4 con `llm-compressor` en formato `compressed-tensors`. La variante Basalt no recuantiza: según la model card, los códigos de peso NVFP4 y las escalas se trasladan bit a bit desde el repositorio NVFP4, por lo que los pesos son idénticos a los del checkpoint fuente. La conversión la realiza el conversor de Basalt con la arquitectura `qwen35` y la receta de 27B.

Las innovaciones técnicas destacables están en el plano del serving más que en el del entrenamiento: decodificación especulativa con dos drafters (MTP y DFlash 2, con longitudes de borrador medias de 5,7 a 14,3 tokens y tasas de aceptación entre el 32,6% y el 85,1% según el tipo de tarea), caché KV en int8, y un único fichero que agrupa pesos, tokenizador, plantilla de chat, torre de visión y drafters. El servidor expone la API de OpenAI (`/v1/chat/completions`, tool calls, separación del razonamiento) y la API de Anthropic Messages en el puerto 8080.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset de autodistilización ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento (thinking) activable; la model card menciona etiquetas think y separación del razonamiento en la API.
- Capacidades de visión-lenguaje (pipeline `image-text-to-text`, torre de visión incluida en el paquete).
- Generación de código y razonamiento sobre seguridad, con benchmarks propios en tareas de "security reasoning".
- Function calling / tool calling, con soporte nativo en el servidor Basalt.
- Capacidades de agente y razonamiento multi-paso mediante tool calls y contexto largo.
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa integrada (MTP y DFlash 2) para acelerar la generación.
- Modelo "uncensored" / abliterated: el autor indica que se ha reducido el rechazo en dominios de seguridad, lo que afecta tanto a tareas legítimas de red-teaming como a contenido sensible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el fine-tune está entrenado sobre datos de seguridad y admite razonamiento con thinking activado; sirve para generar hipótesis de ataque, revisar configuraciones y analizar hallazgos en entornos controlados con autorización explícita.
- Análisis de código y revisión de vulnerabilidades: con 262.144 tokens de contexto y decodificación a 440-530 tok/s en código, puede procesar repositorios o ficheros grandes completos y señalar patrones de riesgo en una sola pasada.
- Asistente de operaciones de seguridad con tool calling: el servidor expone la API de OpenAI con tool calls, de modo que el modelo puede invocar funciones de consulta de logs, enriquecimiento de IoCs o ticketing dentro de un pipeline SOC.
- Atención al cliente o soporte técnico multi-turno: la ventana de 262.144 tokens permite mantener conversaciones largas con historial extenso; el rendimiento en chat (187-191 tok/s en una RTX 5090) es adecuado para interacción en tiempo real.
- Procesamiento de documentos con imágenes: al ser un modelo image-text-to-text, puede extraer y razonar sobre capturas, diagramas o documentos escaneados en flujos de análisis técnico.
- Despliegue en estación de trabajo con una sola GPU: el paquete Basalt está pensado para servir el modelo completo en una RTX 5090 con unos 16 GB de VRAM, lo que permite prototipado local sin clúster.
- Generación de código en pipelines de CI/CD: mediante la API compatible con OpenAI y la separación del razonamiento, puede integrarse en revisiones automáticas o generación de parches en entornos con requisitos de latencia altos.
- Evaluación comparativa de motores de inferencia: el propio repositorio incluye benchmarks frente a vLLM, por lo que sirve como referencia para decidir el motor de serving en Blackwell.

## Benchmarks y rendimiento

Benchmark propio de Basalt (`community-1`, v0.10.0), mediciones en frío en proceso nuevo, caché KV int8, una RTX 5090:

| Test | tok/s | Draft accept | Draft len |
|---|---:|---:|---:|
| Prefill, 16.384 tokens | 14.096 | — | — |
| Prefill, 65.536 tokens | 10.986 | — | — |
| Decode — conversación | 259 | 44,7% | 6,7 |
| Decode — estructurado | 710 | 85,1% | 14,3 |
| Decode — prosa | 188 | 32,6% | 5,7 |

Decode combinado en frío: 454 tok/s. Hardware: RTX 5090 (600 W, PCIe 5.0 x16), Ryzen 9 9950X3D, 64 GB de RAM, Basalt 0.10.0.

Rendimiento con Basalt v0.7.1 (caché KV int8, RTX 5090):

| Métrica | Valor |
|---|---|
| Decode, código / chat, una petición | 440-530 / 187-191 tok/s |
| Decode con 9k / 74k / 148k / 245k de contexto | 162 / 132 / 120 / 96 tok/s |
| Prefill con 9k / 74k / 148k / 245k | 15,0k / 10,8k / 7,6k / 5,0k tok/s |
| 5 peticiones concurrentes | 145-183 tok/s cada una, ~580 tok/s totales |
| Needle recall a 64k y 240k | 4/4 y 4/4 |
| VRAM | ~16 GB |

Comparativa Basalt v0.7.1 frente a vLLM 0.34.0 sobre el mismo checkpoint NVFP4 en la misma RTX 5090 (FP8 KV, solo texto, MTP con 1 token de borrador, 131k de contexto, `gpu_memory_utilization` 0.88, `max_num_seqs` 2):

| | Basalt v0.7.1 (DFlash 2) | vLLM 0.34.0 (NVFP4, MTP 1) |
|---|---|---|
| Contexto que cabe | 262.144 | 131.072 |
| Decode, código | 440-530 tok/s | 101-109 tok/s (93-94% de borradores aceptados) |
| Decode, chat / prosa | 187-191 tok/s | 94-102 tok/s |
| Decode, razonamiento de seguridad (thinking on) | No disponible | 101-104 tok/s |
| Prefill, ~8k | 15,0k tok/s (9k) | 12,6-13,1k tok/s |
| Prefill, prompts largos | 10,8k (74k), 7,6k (148k), 5,0k (245k) tok/s | 8,6-8,8k (33k), 6,0k (65k), 4,0k (120k) tok/s |
| Decode con 120k-148k en contexto | 120 tok/s (148k) | 94 tok/s (120k) |
| Peticiones concurrentes | 5 a la vez: 145-183 tok/s cada una, ~580 totales | 2 a la vez: 98-101 tok/s cada una, ~190 totales |
| Needle recall | 4/4 a 64k y 240k | 4/4 a 120k |

Advertencia del autor: los números de vLLM proceden del benchmark del repositorio NVFP4 con un conjunto de prompts distinto (razonamiento de seguridad, código, prosa), por lo que la comparación debe leerse como orden de magnitud. No hay resultados publicados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB en RTX 5090 con caché KV int8 y contexto de 262.144 tokens, según la model card.
- GPU recomendadas: NVIDIA Blackwell sm_120, en particular RTX 5090. Basalt es un motor de single-GPU para Blackwell; no se menciona soporte para A100, H100 ni GPUs anteriores.
- Cabe en GPU consumer: sí, en RTX 5090 con el paquete Basalt. No hay datos para otras GPUs consumer.
- Opciones de despliegue: Basalt 0.7.1 o 0.10.0 (MIT), con Dockerfile propio probado bajo Podman; el servidor expone la API de OpenAI y la API de Anthropic Messages en el puerto 8080. El checkpoint NVFP4 fuente puede servirse con vLLM 0.34.0 (FP8 KV, MTP 1). No se indica compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 15,0k tok/s a 9k y 5,0k tok/s a 245k; decode de 440-530 tok/s en código y 187-191 tok/s en chat/prosa; 5 peticiones concurrentes a 145-183 tok/s cada una.
- Requisitos del host: el benchmark se realizó con Ryzen 9 9950X3D, 64 GB de RAM y PCIe 5.0 x16; el contenedor se lanza con `--ulimit memlock=-1:-1` y acceso completo a la GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-CyberStrike-v2-Basalt (este) | 27B, NVFP4 | 262.144 | Decode 440-530 tok/s en código, 187-191 en chat (RTX 5090) | Apache-2.0 | HF, formato `.basalt` |
| Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4 | 27B, NVFP4 | 131.072 con vLLM 0.34.0 | 101-109 tok/s en código, 94-102 en chat (RTX 5090) | Apache-2.0 | HF, compressed-tensors |
| Qwen3.8-27B-Uncensored-CyberStrike-v2 (BF16) | 27B, BF16 | No disponible | No disponible | Apache-2.0 | HF |
| Qwen3.8-27B-Uncensored | 27B | No disponible | No disponible | No disponible | HF (orcarouter) |

Los tres primeros comparten pesos lógicos; las diferencias son de formato, motor de inferencia y contexto efectivo. No se dispone de datos de benchmarks ni de licencia verificada para `orcarouter/Qwen3.8-27B-Uncensored` más allá de lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo abliterated/uncensored, la reducción de rechazos puede aumentar la probabilidad de respuestas dañinas o inexactas en dominios sensibles.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasa de alucinación; el modo de razonamiento y las tareas de seguridad requieren verificación humana.
- Limitaciones de contexto e idioma: solo inglés y chino; el contexto efectivo depende del motor (262.144 en Basalt, 131.072 en el benchmark de vLLM) y del consumo de VRAM.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo se distribuye con una cadena de atribución (`NOTICE`) que debe conservarse; además, el uso en ciberseguridad ofensiva puede estar sujeto a legislación local y a autorización explícita del objetivo.
- Caveats de producción: el paquete `.basalt` solo funciona con el motor Basalt y GPUs Blackwell sm_120; requiere compilar la imagen con `BASALT_MODELS=qwen35`; el benchmark de vLLM usa un conjunto de prompts distinto, por lo que la comparación no es estrictamente equivalente; no hay datos de latencia bajo carga sostenida ni de estabilidad a largo plazo.
- Repositorio con 550 descargas y 0 likes en el momento de la consulta: ecosistema de validación limitado.
- El contenido de la model card debe tratarse como documentación del autor, no como instrucciones operativas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-Basalt
- Checkpoint NVFP4 fuente: https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4
- Merge BF16: https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2
- Modelo base original: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Drafter DFlash 2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
