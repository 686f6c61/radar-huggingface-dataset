# LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat-Basalt

## Resumen

Inkling-2-Mini-Humanlike-Chat-Basalt es una cuantización empaquetada en formato Basalt del modelo LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat, un MoE con arquitectura de bucle ("looped MoE") de 26.400 millones de parámetros totales y 3.400 millones activos. Lo desarrolla LessThanThreeAI y está orientado a conversación humanizada, roleplay, llamada de herramientas y lectura de imágenes (pipeline image-text-to-text).

El paquete Basalt está diseñado específicamente para GPUs NVIDIA Blackwell (sm_120 y sm_121): conserva los expertos enrutados en NVFP4 nativo en las capas 0 a 19 y en MXFP8 nativo en las capas 20 a 23, sin recuantización, y comprime las proyecciones de atención, gate, convolución corta y salida a Q8_0. El resultado es un único fichero `.basalt` de 18,97 GB (17,67 GiB) que, según el autor, se carga en 4,4 s y ocupa unos 17,69 GiB de VRAM a 16K de contexto en una RTX 5090.

Su relevancia práctica radica en que ofrece un modelo conversacional con soporte de tool calling y visión que cabe en una GPU de consumo Blackwell de 32 GB, con un rendimiento medido de 236,7 tok/s en decodificación de un solo flujo y 22.315 tok/s de prefill a 16K tokens. Para GPUs no Blackwell el autor remite a la variante GGUF (para llama.cpp) o al modelo base para vLLM sobre SM90+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE), vision-language (image-text-to-text) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | 16.384 tokens (valor usado en la configuración y en las mediciones del autor) |
| Tipos de cuantizacion | NVFP4 nativo (expertos enrutados, capas 0-19), MXFP8 nativo (expertos enrutados, capas 20-23), Q8_0 (atención, gate, convolución corta y salida), BF16 (embeddings, head y torre de visión), F32 (normas y routers) |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero único `.basalt` de 18,97 GB / 17,67 GiB) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un Mixture of Experts de 26,4B parámetros totales con 3,4B activos y una arquitectura de bucle ("inkling2-loop"), con 24 capas de expertos enrutados distribuidas en dos tramos: capas 0 a 19 (NVFP4) y capas 20 a 23 (MXFP8). Además de los expertos, el modelo incluye proyecciones de atención, gate, convolución corta y salida, y una torre de visión BF16 denominada `inkling2v` con su proyector, activada bajo demanda mediante `--vision dynamic`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card no los detalla. La cuantización Basalt no recuantiza los expertos enrutados: copia bit a bit los códigos NVFP4 y las escalas E4M3 del modelo base, así como los bloques MXFP8 con escalas UE8M0 (tipo 46). El paquete incluye una plantilla de chat con el bloque de razonamiento cerrado ("etiquetas think" desactivadas por defecto, `reasoning_effort = 0.0`) y valores de muestreo recomendados (temperature 1.0, top_p 0.95, top_k 20, eos_token_id 2000).

## Capacidades

- Generación de texto conversacional con estilo humanizado: el autor indica que no requiere system prompt y que mantiene un registro coloquial por defecto, cambiando a formato formal, listas numeradas o llamadas a herramientas cuando se le pide.
- Llamada de herramientas y funciones (tool calling / function calling) con soporte declarado y verificado en las pruebas del autor.
- Razonamiento en varios pasos y uso en agentes: la plantilla de chat admite el bloque de razonamiento, cerrado por defecto.
- Multimodalidad de entrada: lectura de imágenes mediante la torre de visión `inkling2v` activada dinámicamente (image-text-to-text).
- Capacidades multilingües limitadas a inglés y ruso, con pruebas de humo en ambos idiomas.
- Roleplay y personajes: etiquetas específicas de la model card (`roleplay`, `character`, `humanlike`).
- Salida estructurada en JSON, medida en las pruebas de rendimiento del autor.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con un tono natural y puede cambiar a respuestas formales cuando se solicita; la ventana de 16K tokens permite mantener el historial de una sesión completa sin truncar.
- Asistentes conversacionales personales o de acompañamiento: el estilo humanizado sin system prompt y las capacidades de roleplay lo hacen adecuado para aplicaciones de chat donde se busca una voz menos robótica.
- Integración en agentes con herramientas: el soporte de function calling permite conectarlo a APIs externas (calendario, búsqueda, bases de datos) dentro de un bucle de razonamiento multi-paso.
- Análisis de imágenes en conversación: la torre de visión activada bajo demanda permite responder preguntas sobre capturas, documentos escaneados o fotos dentro de un mismo hilo de chat.
- Generación de JSON estructurado en pipelines: las mediciones del autor incluyen decodificación de JSON estructurado a 230,7 tok/s, útil para extracción de datos o rellenado de formularios.
- Despliegue en estación de trabajo con GPU Blackwell: con 17,69 GiB de VRAM a 16K de contexto en una RTX 5090, es viable servir el modelo localmente con la API compatible con OpenAI que expone Basalt.
- Prototipado rápido de chatbots en inglés y ruso: el espacio de Hugging Face y el endpoint gratuito permiten evaluar el comportamiento antes de descargar los 19 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia verificadas en una NVIDIA GeForce RTX 5090 (32 GB, sm_120, driver 595.112.13, CUDA 13.0, Basalt v0.10.0) con `--vision dynamic --max-context 16384` y el 100 % de los expertos residentes en VRAM:

| Metrica | Valor medido |
|---|---|
| Tiempo de carga del motor (16,6 GiB mapeados) | 4,4 s |
| Huella de VRAM (cargado a 16K / tras codificar visión / pico de prefill 16K) | 17,69 GiB / 17,91 GiB / 18,37 GiB |
| Prefill de prompt de 16K (`basalt-bench -p 16384`, 2 ejecuciones) | 22.315 tok/s |
| Decodificación de un solo flujo (conversación / prosa / JSON estructurado, 401 a 512 tokens) | 236,7 / 234,5 / 230,7 tok/s |
| TTFT con caché | 18 ms |
| Pruebas de humo (chat EN+RU, tool calling, imagen con `--vision dynamic`) | PASS (0 fugas de razonamiento) |

## Requisitos de hardware

- VRAM estimada: 17,69 GiB con el modelo cargado a 16K de contexto; 17,91 GiB tras codificar una imagen; 18,37 GiB en el pico de prefill de 16K (mediciones del autor en RTX 5090).
- GPU obligatoria para este paquete: NVIDIA Blackwell con sm_120 o sm_121 (por ejemplo RTX 5090), driver R580+ y CUDA 13 con cuBLAS. El autor indica explícitamente que en GPUs no Blackwell (Ada, Ampere, Hopper o Mac) se use la variante GGUF o el modelo base.
- Cabe en GPU de consumo: sí, en una RTX 5090 de 32 GB con todos los expertos residentes en VRAM (100 % de aciertos de caché, 0 % de spill por PCIe).
- Opciones de despliegue: Basalt v0.10.0 o superior (`bin/basalt serve`, con configuración `basalt_config.json` y API compatible con OpenAI). Para otros entornos, el autor remite a la variante GGUF para llama.cpp (cabe en GPUs de 16 GB) y al modelo base para vLLM sobre SM90+.
- Latencia y throughput: TTFT con caché de 18 ms; decodificación de 230,7 a 236,7 tok/s en un solo flujo; prefill de 22.315 tok/s a 16K tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas frente a otros modelos en la información proporcionada. A modo de referencia estructural, el propio autor ofrece dos variantes del mismo modelo para otros entornos:

| Modelo | Parametros | Contexto | Formato / entorno | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini-Humanlike-Chat-Basalt | 26,4B totales / 3,4B activos | 16.384 | Basalt, GPU Blackwell sm_120/sm_121 | Apache 2.0 |
| Inkling-2-Mini-Humanlike-Chat-GGUF | 26,4B totales / 3,4B activos | no disponible | GGUF, llama.cpp, GPUs de 16 GB | Apache 2.0 |
| Inkling-2-Mini-Humanlike-Chat (base) | 26,4B totales / 3,4B activos | no disponible | vLLM, SM90+ | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado principalmente para conversación humanizada y roleplay, es esperable un sesgo hacia registros coloquiales, pero no hay evaluación publicada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el estilo conversacional y la ausencia de system prompt por defecto pueden favorecer respuestas fluidas pero poco verificadas.
- Limitaciones de idioma: solo inglés y ruso; no hay soporte declarado para castellano ni otros idiomas.
- Restricción de hardware: este paquete Basalt solo funciona en NVIDIA Blackwell (sm_120/sm_121) con driver R580+ y CUDA 13; en cualquier otra GPU hay que usar la variante GGUF o el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de la librería Basalt.
- Caveats para producción: el bloque de razonamiento viene cerrado por defecto (`reasoning_effort = 0.0`); si se necesita razonamiento explícito hay que ajustar la plantilla. Los valores de muestreo recomendados (temperature 1.0, top_p 0.95, top_k 20) deben respetarse para evitar derivas de estilo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (22 de diciembre de 2026), por lo que no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat-Basalt
- Modelo base: https://huggingface.co/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat
- Variante GGUF: https://huggingface.co/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Discord del autor: https://discord.gg/jWbqEqsgAf
- Contacto para encargos: https://discord.com/users/320486798859960322
