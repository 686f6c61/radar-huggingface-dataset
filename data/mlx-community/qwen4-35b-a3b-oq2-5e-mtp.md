# mlx-community/Qwen4-35B-A3B-oQ2.5e-mtp

## Resumen

Qwen4-35B-A3B-oQ2.5e-mtp es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y visión con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. El checkpoint lo publica mlx-community, la comunidad que adapta modelos al framework MLX de Apple para su ejecución eficiente en silicio unificado (chips M-series). El modelo base combina 35.000 millones de parámetros en la torre de lenguaje con solo 3.000 millones activados por token, más un codificador visual de 447 millones y una tabla de embeddings n-gram de 20.480 millones de parámetros.

La relevancia de esta build concreta está en su tamaño: 27,8 GB en disco (25,9 GiB de pesos), lo que la convierte en la variante oQ más pequeña del modelo y la hace viable en equipos Apple con 32-48 GB de memoria unificada, donde las builds de 3 bits o superiores no caben. Incorpora la cabeza de predicción multi-token (MTP) para decodificación especulativa, que acelera la generación entre un 21% y un 41% según la build, manteniendo la misma salida en decodificación greedy.

El checkpoint usa cuantización mixta oQ (oMLX v0.8.5) con un promedio efectivo de 3,308 bits por peso excluyendo la tabla n-gram, o 3,918 bits por peso contando el checkpoint completo. La licencia es Apache 2.0, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder y cabeza MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (35.038B lenguaje + 20.480B embeddings n-gram + 0.447B vision + 0.859B MTP) |
| Parametros activos | 3B (torre de lenguaje, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixta: affine 2-bit grupo 64, 3-bit grupo 64, 4-bit grupo 64, 8-bit grupo 64 y 128, BF16, n-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tokenizer.json + plantilla Jinja (sin remote code) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con torre de lenguaje de 35B parámetros totales y 3B activos por token, un codificador visual de 447M y una tabla de embeddings n-gram de 20.480M parámetros que se almacena en 4 bits (grupo 32) y ocupa 11,9 GiB de los 25,9 GiB totales. La cabeza MTP de 859M parámetros permite decodificación especulativa: en oMLX, activar MTP produce la misma salida greedy que desactivarlo, pero acelera la decodificación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La model card de esta build se centra en el proceso de cuantización: distribución de bits por componente, evaluación de fidelidad frente a la referencia oQ8h y mediciones de velocidad en Apple M3 Max. El checkpoint evita requerir remote code al incluir el tokenizer en formato JSON plano y una plantilla de chat Jinja que reproduce los mismos token ids y prompts (herramientas, thinking on/off, razonamiento previo) que la implementación de referencia.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el codificador visual de 447M permite entrada multimodal.
- Generación de código: evaluado en HumanEval con 90,9 de puntuación en esta build.
- Razonamiento matemático: evaluado en GSM8K con 92,4.
- Soporte de tool calling y plantillas de chat con herramientas (la plantilla Jinja reproduce los prompts de tools de la referencia).
- Modo thinking on/off, con soporte de razonamiento previo en el historial de conversación.
- Decodificación especulativa mediante cabeza MTP (aceleración x1,41 en esta build).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: con 27,8 GB de pesos cabe en equipos Apple de 32-48 GB de memoria unificada, permitiendo un asistente multimodal privado sin conexión, con contexto conversacional y modo thinking configurable.
- Análisis de documentos e imágenes en escritorio: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en local.
- Generación de código en el editor: con 90,9 en HumanEval y soporte de tool calling, puede integrarse en flujos de autocompletado y refactorización ejecutados en el propio portátil, sin enviar código a la nube.
- Resolución de problemas matemáticos paso a paso: 92,4 en GSM8K y modo thinking permiten usarlo como tutor o verificador de cálculos en entornos educativos o de ingeniería.
- Prototipado de agentes multi-paso: la plantilla de chat soporta herramientas y razonamiento previo, lo que facilita construir agentes que encadenan llamadas a funciones en local antes de desplegarlos en infraestructura mayor.
- Evaluación de cuantizaciones en investigación: la model card documenta fidelidad frente a oQ8h (83,7% de respuestas idénticas) y velocidad con y sin MTP, lo que lo convierte en un punto de comparación útil para estudiar el daño de cuantización en modelos MoE multimodales.
- Inferencia en el borde con memoria limitada: al ser la build oQ más pequeña, sirve para desplegar el modelo en equipos donde las variantes de 30,9 GB o superiores no caben, aceptando una pérdida de fidelidad medible.

## Benchmarks y rendimiento

Evaluación en oMLX v0.8.5, decodificación greedy, thinking off, mismas preguntas semilladas (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164). La última columna mide la coincidencia de respuesta con oQ8h en todas las preguntas.

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval | Igual que oQ8h |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h (referencia) | 69,2 | 90,7 | 96,4 | 92,1 | referencia |
| Qwen4-35B-A3B-oQ6e-mtp | 72,2 | 90,7 | 95,6 | 89,6 | 91,7% |
| Qwen4-35B-A3B-oQ4h | 72,0 | 94,0 | 95,6 | 90,9 | 89,6% |
| Qwen4-35B-A3B-oQ3e-mtp | 74,2 | 92,3 | 94,4 | 90,2 | 87,5% |
| **Qwen4-35B-A3B-oQ2.5e-mtp** (este modelo) | 71,8 | 90,7 | 92,4 | 90,9 | 83,7% |
| Qwen4-35B-A3B-3bit | 51,6 | 78,3 | 75,2 | 62,2 | 62,4% |

Velocidad en oMLX v0.8.5 sobre Apple M3 Max de 128 GB, greedy, thinking off, media de tres prompts (relato, código y matemáticas, unos 600 tokens cada uno):

| Modelo | MTP off | MTP on | Aceleración |
|---|---|---|---|
| **Qwen4-35B-A3B-oQ2.5e-mtp** | 84,7 tok/s | 119,6 tok/s | x1,41 |
| Qwen4-35B-A3B-oQ8h-mtp | 73,0 tok/s | 92,4 tok/s | x1,27 |
| Qwen4-35B-A3B-oQ3e-mtp | 101,8 tok/s | 122,9 tok/s | x1,21 |
| Qwen4-35B-A3B-oQ6e-mtp | 86,1 tok/s | 109,0 tok/s | x1,27 |
| Qwen4-35B-A3B-oQ4h-mtp | 80,8 tok/s | 104,2 tok/s | x1,29 |
| Qwen4-35B-A3B-3bit | 89,9 tok/s | sin cabeza MTP | n/a |

## Requisitos de hardware

- VRAM/memoria: 27,8 GB en disco (25,9 GiB de pesos). En memoria unificada de Apple conviene reservar al menos 32 GB; con 48 GB se gana margen para contexto largo y caché KV.
- Plataforma: exclusivamente MLX (Apple Silicon). No es un checkpoint GGUF ni safetensors estándar de PyTorch.
- GPU recomendadas: chips Apple M-series con memoria unificada de 32 GB o más. Las mediciones de velocidad se hicieron en un M3 Max de 128 GB.
- Cabe en GPU de consumo: no aplica en el sentido habitual (NVIDIA/AMD); requiere Apple Silicon. En un MacBook Pro o Mac Studio con 32-48 GB es viable.
- Opciones de despliegue: oMLX v0.8.5 o superior (necesario para activar la cabeza MTP); el resto de runtimes MLX pueden cargarlo sin MTP. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 84,7 tok/s con MTP off y 119,6 tok/s con MTP on en M3 Max de 128 GB. La aceleración por MTP en esta build es la mayor de la familia (x1,41).

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño | MMLU | HumanEval | Licencia | Plataforma |
|---|---|---|---|---|---|---|---|
| **Qwen4-35B-A3B-oQ2.5e-mtp** | 56,8B (3B activos) | oQ mixta 3,918 bits/peso | 27,8 GB | 71,8 | 90,9 | Apache 2.0 | MLX |
| Qwen4-35B-A3B-oQ3e-mtp | 56,8B (3B activos) | oQ mixta | 30,9 GB | 74,2 | 90,2 | Apache 2.0 | MLX |
| Qwen4-35B-A3B-oQ4h | 56,8B (3B activos) | oQ mixta | no disponible | 72,0 | 90,9 | Apache 2.0 | MLX |
| Qwen4-35B-A3B-3bit | 56,8B (3B activos) | affine 3-bit plano | 25,2 GB | 51,6 | 62,2 | Apache 2.0 | MLX |

Frente a la 3bit plana, esta build es sensiblemente más fiel (83,7% frente a 62,4% de coincidencia con oQ8h, p < 0,001) porque mantiene la tabla n-gram a 4 bits. Frente a la oQ3e-mtp, que ocupa 3,1 GB más, cede 3,8 puntos porcentuales de fidelidad y decodifica más lento con MTP off, pero es la única opción cuando 30,9 GB no caben.

## Limitaciones y advertencias

- Pérdida de fidelidad medible: solo el 83,7% de las respuestas coinciden con la referencia oQ8h; si el equipo admite 30,9 GB, la oQ3e-mtp es preferible (87,5%).
- Cuantización agresiva: el 49,1% de los pesos lógicos están a 2 bits (grupo 64), lo que puede degradar tareas no cubiertas por los benchmarks (generación larga, idiomas de bajos recursos, razonamiento visual fino).
- Sesgos: no se documentan en la información proporcionada; hereda los del modelo base Qwen4-35B-A3B, no auditados aquí.
- Alucinación: riesgo estándar de los modelos generativos, agravado por la cuantización de 2 bits en parte de la torre de lenguaje.
- Idiomas y contexto: no disponibles; conviene verificar la ventana de contexto real del modelo base antes de desplegarlo con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero debe revisarse la licencia y condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Dependencia de plataforma: solo Apple Silicon con MLX; no hay ruta a GPU NVIDIA ni a servidores x86 convencionales.
- MTP requiere oMLX: activar la cabeza de decodificación especulativa exige oMLX v0.8.5 o superior; otros runtimes MLX no la aprovechan.
- Sin remote code: la plantilla de chat Jinja sustituye al tokenizer Python; si se modifica la plantilla, los prompts pueden divergir de la referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ2.5e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build oQ3e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Build oQ4h: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h
- Build oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Build oQ8h: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h
- Build 3bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit
- Herramienta de cuantización oMLX: https://github.com/jundot/omlx
