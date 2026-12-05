# duckpage/qwen4-35b-a3b-mls4

## Resumen

Qwen4-35B-A3B MLS4 es una conversión del checkpoint Qwen/Qwen4-35B-A3B (Apache-2.0) al formato MLS4 del motor de inferencia Malleus, desarrollado por el usuario duckpage. El modelo original es un transformer MoE multimodal (image-text-to-text) de aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token, basado en la misma arquitectura que Qwen3.8-Flash-Next: hyper-connections, embeddings n-gram PLE, indexador QSA y atención híbrida DeltaNet/atención completa con cabeza MTP.

La conversión no altera la arquitectura: cambia el formato de almacenamiento y la precisión de los pesos. El fichero resultante ocupa 41,9 GB en disco en 4 bits (W4A8 en prefill) y 20,8 GB en el dispositivo, con los mixers de hyper-connections a 8 bits y la tabla n-gram (unos 20 GB, 160 millones de filas en int8) permaneciendo en disco y leída por filas desde el page cache.

Su relevancia es doble: por un lado, demuestra que un MoE de 35B-A3B puede ejecutarse en una APU AMD RDNA 3.5 (gfx1150/gfx1151) con 20,8 GB de pesos residentes; por otro, sirve como banco de pruebas para técnicas de decodificación especulativa (cabeza MTP) y de atención de contexto largo (indexador QSA) en hardware de consumo. El modelo es nativo a 1 048 576 posiciones de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe, 40 capas [lin, lin, lin, full] × 10; DeltaNet híbrido + atención completa con indexador QSA |
| Parametros totales | ~35 B (~33 B en expertos + ~20,5 B en tabla n-gram + ~3 B resto) |
| Parametros activos | ~3 B por token (MoE top-8 de 256 expertos + 1 experto compartido) |
| Longitud de contexto | 1 048 576 posiciones nativas |
| Tipos de cuantizacion | 4 bits (W4A8 en prefill); hyper-connections a 8 bits; tabla n-gram en int8 en disco |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.malleus` (formato propietario del motor Malleus); tokenizer.json y plantilla Jinja compatibles incluidos |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido de 40 capas con patrón `[lin, lin, lin, full] × 10`. Las capas lineales usan DeltaNet con 16 cabezas QK, 32 cabezas V, dimensión 128 y convolución de tamaño 4. Las capas completas usan atención con 16 cabezas Q, 2 cabezas KV, `head_dim` 256, RoPE parcial de 64 dimensiones, M-RoPE `[11, 11, 10]` y puerta de salida sigmoide. Las capas completas incorporan un indexador QSA (4 cabezas Q + 1 K de 128 dimensiones, bloques de 4 tokens, presupuesto de 2048 tokens) para seleccionar qué tokens atender en contextos largos.

El MoE tiene 256 expertos con top-8, intermedio 512, más un experto compartido de 512 con puerta sigmoide. La dimensión oculta es 2048 y el vocabulario 248320 con `tie_word_embeddings: false`. Incorpora hyper-connections de 4 streams con rango 256 y una capa PLE n-gram (2-gram y 3-gram, 8 cabezas por orden, 16 × 128 = 2048 dimensiones) cuya tabla reside en disco. La cabeza MTP (1 capa con atención, indexador, MoE y hyper-connections) permite decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La conversión a MLS4 solo modifica formato y precisión de pesos; el copyright permanece en los autores originales.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text): acepta imágenes y texto como entrada.
- Procesamiento de contexto largo: nativo a 1 048 576 posiciones, con recuperación verificada de información en posiciones intermedias hasta 253K tokens.
- Decodificación especulativa mediante cabeza MTP: acepta aproximadamente el 46 % de los borradores, aunque a este coste de verificación no supera aún el paso serial.
- Compatibilidad con API OpenAI y Anthropic en el servidor Malleus: `/v1/chat/completions`, `/v1/messages`, `/v1/models`, `/health`.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: la plantilla de chat incluye etiquetas think; una etiqueta think literal escrita por el usuario se divide en tokens ordinarios (única diferencia conocida del tokenizer).

## Casos de uso

- Inferencia local en APU AMD RDNA 3.5: el modelo cabe en 20,8 GB de dispositivo en una Radeon 890M (gfx1150), lo que permite desplegar un MoE de 35B-A3B en hardware integrado sin GPU dedicada, con decodificación a ~23 tok/s.
- Análisis de documentos largos: con contexto nativo de 1M tokens y recuperación verificada a 253K, es adecuado para resumir o extraer información de contratos, informes o bases de código extensas en una sola sesión.
- Procesamiento de imágenes con texto (image-text-to-text): descripción de capturas, extracción de datos de documentos escaneados o respuesta a preguntas sobre imágenes, usando el pipeline multimodal del checkpoint base.
- Servicio de chat compatible con OpenAI/Anthropic: el servidor Malleus expone endpoints compatibles, lo que permite sustituir un backend en la nube por este modelo local sin reescribir clientes.
- Investigación en decodificación especulativa: la cabeza MTP incluida y la verificación bit-exacta (`malleus spec-exact`) permiten experimentar con borradores y verificación sin salir del motor.
- Evaluación de cuantización 4 bits: los gates contra el checkpoint bf16 (top-1 14/20, argmax 722/903) sirven para medir la degradación de una conversión W4A8 en un MoE de este tamaño.
- Procesamiento por lotes de prompts largos: el prefill de 586 tok/s a 8192 tokens y 552-562 tok/s a 128K con los ajustes del indexador permite procesar lotes de documentos largos en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Prefill, prompt de 8192 tokens (gfx1150, chunk 8192) | 586 tok/s |
| Decode serial | ~23 tok/s, plano hasta 256K (20-24 tok/s en toda la profundidad) |
| Prefill a 32K, defaults gfx1150 | 452-476 tok/s |
| Prefill a 32K, con ajustes del indexador | 625-642 tok/s |
| Prefill a 128K, defaults gfx1150 | 331-336 tok/s |
| Prefill a 128K, con ajustes del indexador | 552-562 tok/s |
| Aceptación de borradores MTP | ~46 % |
| Gate top-1 último token vs bf16 | 14/20 |
| Gate argmax todas las posiciones vs bf16 | 722/903 (79,96 %) |
| Gate `--decode` top-1 / argmax | 15/20 / 78,96 % |
| Peor KL vs bf16 | 9,36 |
| Needle test (7K, 32K, 124K, 253K) | 4/4 recuperados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/dispositivo: 20,8 GB de pesos en el dispositivo (4 bits); los mixers de hyper-connections a 8 bits. La tabla n-gram (~20 GB) permanece en disco y se lee por filas.
- Memoria de sesión: ~33 KB por token (~8 GiB a 256K, ~33 GiB a 1M) además de los 20,8 GB de pesos.
- GPU objetivo: APUs AMD RDNA 3.5, gfx1150 (Radeon 890M) y gfx1151. No se documenta soporte para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en APUs RDNA 3.5 con suficiente memoria unificada; no se confirma para GPUs discretas.
- Despliegue: exclusivamente mediante el motor Malleus (`malleus serve`), con API compatible OpenAI y Anthropic en el puerto 8090. Requiere la familia `qwen4` (build `main` posterior al PR #229); v0.1.8 y anteriores no pueden cargarlo.
- Latencia y throughput: prefill 586 tok/s a 8192 tokens; decode ~23 tok/s en gfx1150 con `main` @ efde637.
- Ajustes del indexador para prefill en profundidad: `MALLEUS_IDX_SCORE_TILE=1 MALLEUS_IDX_SELECT=12 MALLEUS_IDX_GROUP=4 MALLEUS_GATHER_Q1=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| duckpage/qwen4-35b-a3b-mls4 | ~35 B | ~3 B | 1 048 576 | Apache-2.0 | MLS4 / Malleus (AMD RDNA 3.5) |
| Qwen/Qwen4-35B-A3B (base) | ~35 B | ~3 B | no disponible | Apache-2.0 | safetensors / ecosistema estándar |
| Qwen3.8-Flash-Next (referencia arquitectónica) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada. La model card indica que el gate obtenido es "de la clase de los otros MoE 35B-A3B a 4 bits", y que se están midiendo variantes calibradas.

## Limitaciones y advertencias

- Degradación por cuantización: el gate contra bf16 da top-1 14/20 y argmax 722/903 (79,96 %) con peor KL 9,36; no es una réplica exacta del checkpoint original.
- Motor único: solo funciona con Malleus (build `main` posterior al PR #229); no es cargable por vLLM, llama.cpp, Ollama ni TGI, y v0.1.8 o anteriores fallan al cargarlo.
- Hardware restringido: orientado a APUs AMD RDNA 3.5 (gfx1150/gfx1151); los ajustes del indexador están validados en gfx1151 y en gfx1150 aún en validación.
- Coste de contexto: ~33 KB por token de sesión (~33 GiB a 1M tokens) además de los pesos, lo que limita el contexto práctico en equipos con memoria unificada modesta.
- Dependencia de disco: la tabla n-gram (~20 GB) se lee desde el fichero; el rendimiento depende del page cache y del almacenamiento.
- Tokenizer: una etiqueta think literal escrita por el usuario se divide en tokens ordinarios, lo que puede alterar el comportamiento esperado en prompts que la incluyan.
- Decodificación especulativa: la cabeza MTP acepta ~46 % de borradores pero no supera al paso serial con el coste de verificación actual.
- Idiomas, sesgos y riesgo de alucinación: no disponible en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial; el copyright del modelo original permanece en los autores de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckpage/qwen4-35b-a3b-mls4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Malleus: https://github.com/duckpage/malleus
- PR #229 de Malleus (soporte familia qwen4): https://github.com/duckpage/malleus/pull/229
- Issue #225 de Malleus (ajustes del indexador): https://github.com/duckpage/malleus/issues/225
- Números y método (MODELS.md): https://github.com/duckpage/malleus/blob/main/MODELS.md
- Dataset de referencia bf16: https://huggingface.co/datasets/duckpage/malleus-golden
