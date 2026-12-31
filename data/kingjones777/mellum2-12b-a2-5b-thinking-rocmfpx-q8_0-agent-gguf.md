# kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen
Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-AGENT-GGUF es una cuantización de 8 bits en formato GGUF del modelo JetBrains/Mellum2-12B-A2.5B-Thinking, publicada por el usuario kingjones777. El modelo base es un transformer de tipo MoE (mezcla de expertos) con 12.149.923.072 parámetros totales y aproximadamente 2.5B parámetros activos, orientado a generación de código y completado de código, con modo de razonamiento mediante etiquetas think.

La particularidad de esta publicación no es el modelo en sí, sino el formato: usa tipos de tensor ROCmFPX (Q8_0_ROCMFPX_AGENT, ftype 115) diseñados para GPUs AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo) y requiere un fork específico de llama.cpp que incluye tanto la arquitectura Mellum (no fusionada en upstream, PR #23966) como los tipos ROCmFP4/ROCmFPX. El archivo ocupa 11,88 GiB con 8,39 bits por peso.

Es relevante para desarrolladores que despliegan modelos MoE de código en hardware AMD de consumo o integrado, donde las opciones de cuantización nativas de llama.cpp estándar no cubren esta arquitectura. El autor reporta 74,41 tok/s de decodificación en un Ryzen AI MAX+ 395 con ROCm 7.2.4, y advierte que llama.cpp estándar no carga el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), arquitectura Mellum |
| Parametros totales | 12.149.923.072 |
| Parametros activos | Aproximadamente 2.5B (según el nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX_AGENT (ftype 115), 8,39 bpw; existen variantes ROCmFP4 (ftype 102, 4,59 bpw) y Q8_0_ROCMFPX (ftype 111, 8,27 bpw) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), tipos de tensor ROCmFPX/ROCmFP4 |

## Arquitectura y entrenamiento
El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) denominada Mellum, desarrollada por JetBrains. Con 12.149.923.072 parámetros totales y una fracción activa de aproximadamente 2.5B por token, sigue el patrón habitual de MoE disperso: routers en FP32 seleccionan expertos por token, mientras el resto de pesos se almacenan cuantizados. La model card de esta cuantización no documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esa información correspondería a la model card del modelo base JetBrains/Mellum2-12B-A2.5B-Thinking, no disponible en la información proporcionada.

La innovación técnica destacable de esta publicación es la cuantización ROCmFPX: un esquema de 8 bits con tipos de tensor propios (Q8_0_ROCMFPX y Q8_0_ROCMFPX_AGENT) que el autor mantiene en un fork de llama.cpp (kingjones30/ROCmFPX). En el archivo, los expertos, la atención, la cabeza de salida y el embedding de entrada se almacenan en Q8_0 (8,5 bpw, 7,11 GB) o en ROCmFPX de 8 bits (8,25 bpw, 5,62 GB), mientras que routers, normas y escalas permanecen en FP32 (18 MB). La variante AGENT conserva más tensores en Q8_0 verdadero en lugar del tipo empaquetado de 8 bits; según el autor, esto mejora la aceptación de borradores MTP en modelos con cabeza MTP, pero Mellum2 no tiene cabeza MTP, por lo que la diferencia entre las dos builds de 8 bits es marginal. La cuantización se generó desde un GGUF BF16 de 24.311.969.856 bytes verificado byte a byte contra el blob original.

## Capacidades
- Generación de texto y completado de código, con el modelo base orientado a tareas de programación (tags code y code-completion).
- Modo de razonamiento mediante etiquetas think, que el modelo usa antes de emitir la respuesta; el autor recomienda un presupuesto de al menos 1024 tokens para que el contenido final no quede vacío.
- Conversación multi-turno en formato conversacional (tag conversational).
- Capacidades multilingües limitadas al inglés según los metadatos de idioma.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso; el autor indica explícitamente que no se realizó evaluación de tool calling.
- No se documentan capacidades de visión, audio ni otras modalidades.
- No dispone de cabeza MTP (multi-token prediction) según la model card.

## Casos de uso
- Autocompletado de código en IDE local: el modelo está etiquetado para code-completion y su variante MoE de 2.5B activos permite completar fragmentos de código con latencia baja en un Ryzen AI MAX+ 395, integrándose en extensiones de editor mediante el servidor llama-server del fork ROCmFPX.
- Asistente de programación en estación de trabajo AMD: con 11,88 GiB de pesos y 74,41 tok/s de decodificación en gfx1151, es viable mantener el modelo cargado de forma permanente en una máquina con 128 GB de memoria unificada para consultas interactivas de código.
- Razonamiento paso a paso sobre problemas técnicos: el modo think permite resolver tareas de depuración o explicación de código antes de responder, siempre que se configure un presupuesto de generación suficiente (el autor cita 1024 tokens como mínimo para evitar respuestas vacías).
- Evaluación de cuantizaciones en hardware AMD: el repositorio incluye tres variantes comparables medidas en la misma máquina y binario, lo que sirve para estudiar el compromiso entre bpw y velocidad (4,59 bpw a 104,99 tok/s frente a 8,39 bpw a 74,41 tok/s).
- Generación de documentación técnica en inglés: el modelo solo soporta inglés, por lo que encaja en pipelines que redactan comentarios, docstrings y documentación en ese idioma a partir de código fuente.
- Prototipado de pipelines de código en entornos sin GPU NVIDIA: al estar optimizado para ROCm y gfx1151, cubre escenarios donde no hay acceso a CUDA y se necesita un GGUF de 8 bits de alta fidelidad para pruebas de calidad frente a la versión de 4 bits.

## Benchmarks y rendimiento
El autor no publica benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Sí publica mediciones de rendimiento de decodificación en un Ryzen AI MAX+ 395 (gfx1151, ROCm 7.2.4), mediana de 3 ejecuciones con warm-up descartado:

| Variante | ftype | Tamano | bpw | Decodificacion (mediana) | Rango |
|---|---|---|---|---|---|
| 4-bit COHERENT | 102 | 6,49 GiB | 4,59 | 104,99 tok/s | 104,96 – 105,73 |
| 8-bit AGENT | 115 | 11,88 GiB | 8,39 | 74,41 tok/s | 74,36 – 74,42 |
| 8-bit plain | 111 | 11,70 GiB | 8,27 | 75,72 tok/s | 75,72 – 75,73 |

Comprobaciones de corrección realizadas por el autor con presupuesto de 1024 tokens: 17×23 devuelve 391, la capital de Japón devuelve Tokyo y los días de 2024 devuelven 366. El autor advierte que no se ejecutó perplejidad, ni comparación de calidad A/B contra el modelo fuente, ni pruebas de contexto largo, ni evaluación de tool calling.

## Requisitos de hardware
- VRAM/memoria estimada: 11,88 GiB para el archivo de pesos en Q8_0 AGENT; hay que sumar el espacio de caché KV, que no está cuantificado en los datos disponibles.
- GPU objetivo: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo), con memoria unificada. No se documenta compatibilidad con GPUs NVIDIA ni con otras arquitecturas AMD.
- Cabe en hardware de consumo integrado con memoria unificada suficiente (el autor lo ejecuta en un Ryzen AI MAX+ 395); no se indica si cabe en GPUs de consumo con 12 o 16 GB de VRAM dedicada.
- Despliegue: requiere el fork kingjones30/ROCmFPX de llama.cpp compilado con -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON, y el binario llama-server. llama.cpp estándar falla con "invalid ggml type 103". No es compatible con vLLM, TGI, Ollama ni otras herramientas que no incluyan los tipos ROCmFPX y la arquitectura Mellum.
- Rendimiento: 74,41 tok/s de decodificación (mediana) en Ryzen AI MAX+ 395 con ROCm 7.2.4. No se reporta latencia de prefill ni throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2-12B-A2.5B-Thinking ROCmFPX Q8_0 AGENT (esta ficha) | 12,15B totales, ~2.5B activos | No disponible | 74,41 tok/s en gfx1151 | Apache 2.0 | GGUF solo para fork ROCmFPX |
| Mellum2-12B-A2.5B-Thinking ROCmFP4 | 12,15B totales, ~2.5B activos | No disponible | 104,99 tok/s en gfx1151 | Apache 2.0 | GGUF solo para fork ROCmFPX |
| Mellum2-12B-A2.5B-Thinking (base, BF16) | 12,15B totales, ~2.5B activos | No disponible | No disponible en la información proporcionada | Apache 2.0 | Pesos del modelo base en Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de contexto para comparar con modelos de otras familias; la única comparación documentada es entre las tres variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias
- Requiere un fork no oficial de llama.cpp; llama.cpp estándar no carga el archivo y la arquitectura Mellum no está fusionada en upstream (PR #23966 pendiente).
- Los tipos de tensor ROCmFPX no son reconocidos por Hugging Face, por lo que la etiqueta del repositorio puede mostrar un tamaño o bpw distinto del real.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación no evaluado: el autor no realizó pruebas de perplejidad ni comparación de calidad contra el modelo fuente.
- El modo think consume presupuesto de generación; con presupuestos pequeños el modelo puede devolver contenido vacío tras razonar.
- No se evaluó tool calling, contexto largo ni comportamiento en producción; las comprobaciones publicadas se limitan a tres preguntas de hechos memorizados.
- La variante AGENT es ligeramente más lenta que la variante plain de 8 bits (74,41 frente a 75,72 tok/s) y, al no existir cabeza MTP en Mellum2, la ventaja de precisión de AGENT no se traduce en mejor rendimiento.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; el crédito del modelo corresponde a sus autores originales (JetBrains).
- Dependencia de una build específica para gfx1151; no hay garantía de funcionamiento en otras GPUs AMD ni en CUDA.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-AGENT-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking
- Variante 4-bit: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFP4-GGUF
- Variante 8-bit plain: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-GGUF
- Fork de llama.cpp con soporte ROCmFPX y Mellum: https://github.com/kingjones30/ROCmFPX
- Repositorio ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- PR de llama.cpp para la arquitectura Mellum: https://github.com/ggml-org/llama.cpp/pull/23966
