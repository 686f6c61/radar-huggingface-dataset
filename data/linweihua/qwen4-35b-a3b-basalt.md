# linweihua/Qwen4-35B-A3B-Basalt

## Resumen

Qwen4-35B-A3B-Basalt es un artefacto de pesos cuantizados y reempaquetados del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicado por el usuario linweihua en Hugging Face. No se trata de un modelo entrenado desde cero ni de un fine-tune de comportamiento, sino de una conversión del checkpoint oficial en BF16 a un formato propietario del motor de inferencia Basalt, orientado exclusivamente a GPUs NVIDIA Blackwell (sm_120). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según se deduce del sufijo A3B.

La relevancia de esta ficha es acotada: el artefacto no es utilizable fuera del motor Basalt, no expone pesos en safetensors ni GGUF, y su interés principal reside en las cifras de cuantización y de velocidad que reporta el autor, así como en la inclusión de dos drafters de decodificación especulativa (el MTP propio del modelo y el DFlash 2 de RadixArk) dentro del mismo fichero. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 4 de diciembre de 2026.

El fichero único `Qwen4-35B-A3B-NVFP4.basalt` ocupa 46,2 GB (43,0 GiB) e incluye pesos, tokenizador, protocolo de chat, torre de visión y los drafters. La licencia declarada es Apache-2.0, la misma del modelo original, y el motor Basalt se distribuye bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, capas GDN (gated delta network), shared experts, hyper-connections (4 streams, rank 256), torre de visión y drafter MTP integrado |
| Parámetros totales | 35.000 millones (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3.000 millones por token (top 8 de 256 expertos enrutados por capa) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); por defecto 8.192 tokens |
| Tipos de cuantización | Expertos enrutados en NVFP4; atención, GDN y shared experts en Q6_K con copias int8; router, GDN alpha/beta e indexer en BF16; hyper-connections en int8; tabla n-gram por capa, embedding y cabeza de salida en Q8_0; drafter MTP en Q8_0/BF16 con expertos Q2_0; drafter DFlash 2 en BF16; torre de visión en BF16 con normas y sesgos en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos); motor Basalt MIT; drafter DFlash 2 Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa y 8 activos por token, lo que da 3.000 millones de parámetros activos sobre 35.000 millones totales. La model card del artefacto menciona además capas GDN (gated delta network), matrices de shared experts, un indexer y hyper-connections con 4 streams y rango 256, lo que sugiere una arquitectura híbrida que combina atención con mecanismos de estado recurrente o lineal. También incorpora una torre de visión para imágenes y vídeo, y un drafter MTP (multi-token prediction) que forma parte del propio modelo.

No hay información sobre el entrenamiento del modelo base en la documentación proporcionada: no se indica el número de tokens, la composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Lo que sí se documenta es el proceso de conversión: los expertos enrutados se redondearon de BF16 a NVFP4 siguiendo la regla de Model Optimizer, y el resto de matrices se cuantizaron a Q6_K, Q8_0, int8 o BF16 según su función. El autor reporta una divergencia respecto al BF16 original de KLD media 0,0230 ± 0,0028, acuerdo top-1 del 95,19% y ratio de perplejidad de 1,0015, medidos en modo teacher-forced sobre 28 conversaciones escritas y 12.383 tokens de asistente evaluados.

La innovación técnica destacable es la decodificación especulativa doble: el fichero incluye el drafter MTP propio del modelo y el drafter DFlash 2 de RadixArk (0,8 GB en BF16, que propone bloques de 7 tokens por pasada). Los tokens redactados se verifican, de modo que la salida final es la del modelo, no la del drafter. En una sola tarjeta el drafter por defecto es DFlash 2; en configuraciones multi-GPU se usa el MTP.

## Capacidades

- Generación de texto y conversación multi-turno, con ventana de contexto configurable de hasta 1.048.576 tokens.
- Razonamiento y salida estructurada: la model card reporta velocidades de decodificación específicas para salida estructurada, lo que sugiere soporte para formatos guiados o JSON.
- Procesamiento de imágenes: la torre de visión admite imágenes de hasta 16.384 tokens fusionados.
- Procesamiento de vídeo: 12.288 tokens por defecto, ampliable hasta 262.144 mediante `--video-max-tokens`.
- Decodificación especulativa con dos drafters seleccionables (DFlash 2 por defecto en una tarjeta, MTP en multi-GPU o forzable con `--drafter mtp`), desactivable con `--spec 0`.
- Servicio concurrente: hasta 64 peticiones simultáneas según la model card.
- API compatible con OpenAI y Anthropic a través del motor Basalt.
- Soporte de tool calling y function calling: no se menciona explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking: no se menciona en la información disponible.

## Casos de uso

- Despliegue local en una única GPU Blackwell: el modelo cabe entero en una tarjeta de 32 GB (todos los expertos en VRAM) o en una de 16 GB dejando los expertos que no caben en RAM del sistema, lo que permite servir un MoE de 35B en hardware de gama consumer alta.
- Asistentes conversacionales de contexto largo: con hasta 1.048.576 tokens de ventana, se pueden procesar documentos extensos, historiales de conversación prolongados o bases de código completas sin truncamiento.
- Análisis de documentos con imágenes: la torre de visión con hasta 16.384 tokens fusionados permite procesar páginas escaneadas, capturas o diagramas dentro de un flujo de extracción de información.
- Procesamiento de vídeo: con hasta 262.144 tokens de vídeo configurables, es adecuado para resumen o descripción de clips, aunque el coste de cómputo crece con el número de tokens.
- Servicio de inferencia con concurrencia media: los 64 requests simultáneos y el rendimiento agregado reportado (801 tok/s con 8 peticiones, 1.255 con 32, 1.397 con 64 en una RTX 5090) lo sitúan como backend para aplicaciones multiusuario ligeras o prototipos.
- Integración en herramientas compatibles con la API de OpenAI o Anthropic: al exponer endpoints compatibles, puede sustituir a proveedores cloud en pipelines existentes sin reescribir el cliente.
- Generación de salida estructurada: la velocidad reportada de 1.027 tok/s en structured output con DFlash 2 lo hace apto para extracción de campos, clasificación con formato fijo o generación de JSON en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de calidad y velocidad son los reportados por el autor:

| Métrica | Valor |
|---|---|
| KLD media frente a BF16 (teacher-forced, 28 conversaciones, 12.383 tokens) | 0,0230 ± 0,0028 |
| Acuerdo top-1 | 95,19% |
| Ratio de perplejidad | 1,0015 |

Rendimiento en RTX 5090 a 400 W, `--kv int8`, una petición a la vez:

| Prueba | DFlash 2 (por defecto) | MTP (`--drafter mtp`) |
|---|---|---|
| Lectura de prompt, 16,7K tokens | 16.390 | 16.390 |
| Decodificación, conversación | 472 tok/s | 480 tok/s |
| Decodificación, salida estructurada | 1.027 tok/s | 658 tok/s |
| Decodificación, prosa | 361 tok/s | 392 tok/s |

Rendimiento agregado con el drafter por defecto: 801 tok/s con 8 peticiones concurrentes, 1.255 tok/s con 32 y 1.397 tok/s con 64.

En RTX 5060 Ti (16 GB), con los expertos que no caben en RAM del sistema y el 99,5% de los expertos enrutados encontrados en VRAM: 124 tok/s en conversación, 200 tok/s en salida estructurada y 130 tok/s en prosa.

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa 46,2 GB (43,0 GiB). En una tarjeta de 32 GB caben todos los expertos; en una de 16 GB, los expertos que no caben se mantienen en RAM del sistema, con una tasa de acierto en VRAM del 99,5% reportada.
- GPU recomendadas: cualquier GPU NVIDIA Blackwell (sm_120). Los ejemplos de la model card son RTX 5090 (32 GB) y RTX 5060 Ti (16 GB). No se menciona soporte para A100, H100 ni arquitecturas anteriores.
- Cabe en GPU consumer: sí, en RTX 5090 de forma completa y en RTX 5060 Ti con desbordamiento a RAM.
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.0 o superior (rama `main` hasta la publicación de 0.7.0). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.basalt`.
- Latencia y throughput: ver la tabla de benchmarks. La lectura de un prompt de 16,7K tokens se realiza a 16.390 tok/s; la decodificación oscila entre 361 y 1.027 tok/s según el tipo de salida en RTX 5090.
- La caché KV puede reducirse con `--kv int8`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt (este artefacto) | 35B totales, 3B activos | Hasta 1.048.576 | `.basalt` (solo Basalt) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B totales, 3B activos | No disponible en la información | BF16 (safetensors, presumiblemente) | Apache-2.0 | Hugging Face, checkpoint oficial |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter de 0,8 GB BF16 | No aplica | BF16 | Apache-2.0 | Hugging Face |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. El artefacto Basalt se diferencia del checkpoint oficial en el formato (propietario frente a estándar), en la cuantización (NVFP4/Q6_K/Q8_0 frente a BF16) y en el rendimiento, pero pierde portabilidad: solo se ejecuta en GPUs Blackwell con el motor Basalt.

## Limitaciones y advertencias

- Dependencia total del motor Basalt: el formato `.basalt` no es legible por transformers, vLLM, llama.cpp ni ninguna otra herramienta estándar. Sin Basalt 0.7.0 o superior, el fichero es inutilizable.
- Restricción de hardware: solo funciona en GPUs NVIDIA Blackwell (sm_120). No hay soporte para A100, H100, RTX 4090 ni GPUs AMD o Apple.
- No es una release oficial de Qwen: el autor lo indica explícitamente. Cualquier incidencia debe atribuirse al reempaquetado, no al modelo original.
- Divergencia respecto al BF16: la cuantización introduce un KLD medio de 0,0230 y un acuerdo top-1 del 95,19%, lo que implica aproximadamente un 5% de discrepancias en la predicción del siguiente token respecto al modelo de referencia.
- Idiomas soportados no documentados: no se puede confirmar el comportamiento multilingüe del artefacto.
- Riesgo de alucinación: no cuantificado en la información disponible; es inherente a los modelos de lenguaje y no hay evaluaciones de fidelidad publicadas para este artefacto.
- Sesgos: no documentados en la información disponible.
- Repositorio sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día. No hay evidencia de uso en producción ni de revisión independiente.
- La tabla n-gram por capa se lee desde el SSD, lo que puede introducir latencia dependiente del almacenamiento.
- Uso comercial: permitido por Apache-2.0, pero sujeto a las condiciones de la licencia del modelo base y del motor Basalt (MIT). El drafter DFlash 2 es Apache-2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/linweihua/Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Documentación de Qwen4-35B-A3B en Basalt: https://github.com/jesdga95/basalt/blob/qwen4-35b/docs/models/qwen4-35b-a3b.md
- Sitio web de Basalt: https://basalt.jgulfo.com
