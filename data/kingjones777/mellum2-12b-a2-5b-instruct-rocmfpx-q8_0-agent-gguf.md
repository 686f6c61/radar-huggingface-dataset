# kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen

Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-AGENT-GGUF es una cuantizacion GGUF de 8 bits del modelo instruido JetBrains/Mellum2-12B-A2.5B-Instruct, publicada por el usuario kingjones777. El modelo base es un transformer de mezcla de expertos (MoE) con 12.149.923.072 parametros totales y aproximadamente 2.500 millones de parametros activos por token, orientado a generacion de codigo, autocompletado de codigo y conversacion en ingles.

Lo relevante de esta variante no es el modelo en si, sino el formato de cuantizacion: emplea los tipos ROCmFPX (ftype 115, `Q8_0_ROCMFPX_AGENT`) disenados para GPU AMD con arquitectura gfx1151 (Ryzen AI MAX+ 395 / Strix Halo), derivados de un GGUF BF16 de 24.311.968.416 bytes verificado byte a byte contra el fichero original. El archivo pesa 11.88 GiB (12.754.956.960 bytes) con 8,39 bits por peso, y en el equipo de referencia (Ryzen AI MAX+ 395 con ROCm 7.2.4) rinde una mediana de 74,93 tok/s en decodificacion.

Requiere un fork especifico de llama.cpp porque ni la arquitectura `mellum` (PR #23966, no fusionada en upstream) ni los tipos de tensor ROCmFPX existen en el llama.cpp estandar. La cuantizacion es despreciable en terminos de calidad verificada: no hay mediciones de perplejidad, evaluacion de A/B contra el modelo origen ni pruebas de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `mellum`, no disponible en detalle en la informacion proporcionada) |
| Parametros totales | 12.149.923.072 (GGUF BF16 de origen: 24.311.968.416 bytes) |
| Parametros activos | ~2.5B (segun el nombre del modelo base, A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 8-bit ROCmFPX: `Q8_0` (8,5 bits por peso) + `ROCmFPX` 8-bit (8,25 bits por peso) + FP32 para routers, norms y scales; ftype `Q8_0_ROCMFPX_AGENT` (115) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (compatible solo con llama.cpp con soporte `mellum` + tipos ROCmFPX) |

Precision detallada del archivo:

| Parte del modelo | Tipo | Bits por peso | Tamano |
|---|---|---|---|
| Expertos, atencion, output head, input embedding | Q8_0 | 8,5 | 7,11 GB |
| Expertos, atencion | ROCmFPX 8-bit | 8,25 | 5,62 GB |
| Routers, norms y scales | FP32 | 32 | 18 MB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 12.149.923.072 parametros totales y aproximadamente 2.500 millones de parametros activos por token, segun la denominacion A2.5B del modelo base JetBrains/Mellum2-12B-A2.5B-Instruct. La model card no incluye datos sobre arquitectura interna, numero de capas, dimensiones de atencion, numero de expertos, tokens de entrenamiento, composicion del dataset ni metodologia de alineacion (RLHF/DPO). El modelo tiene un head de prediccion multi-token (MTP) ausente, lo que segun el autor reduce la ventaja de las variantes AGENT frente a las variantes 8-bit simples.

La innovacion tecnica de esta publicacion reside en la cuantizacion: los tipos de tensor ROCmFPX (Q8_0_ROCMFPX y Q8_0_ROCMFPX_AGENT) existian solo en el fork `charlie12345/ROCmFPX` y el autor ha mantenido un fork propio (`kingjones30/ROCmFPX`) que combina la arquitectura `mellum` con dichos tipos. El proceso parte de un GGUF BF16 verificado byte a byte respecto al blob original, lo que garantiza la trazabilidad del origen. Las mediciones del autor sobre un mismo equipo (Ryzen AI MAX+ 395, gfx1151, ROCm 7.2.4, mediana de 3 ejecuciones con warm-up descartado) reportan 104,99 tok/s para la variante 4-bit (6,49 GiB), 74,93 tok/s para la 8-bit AGENT (11,88 GiB) y 72,76 tok/s para la 8-bit simple (11,70 GiB). La variante AGENT mantiene mas tensores en Q8_0 autentico en lugar del tipo empaquetado, lo que en modelos con head MTP mejora la aceptacion de borradores en +6,2% (medido en Qwen3.8-27B), pero en Mellum2 no hay MTP head por lo que la diferencia entre ambas variantes 8-bit es marginal.

## Capacidades

- Generacion de texto y conversacion en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Generacion y autocompletado de codigo, segun las etiquetas del repositorio (`code`, `code-completion`).
- Razonamiento aritmetico basico verificable: 17 x 23 -> 391, comprobado por el autor.
- Conocimiento factual basico: capital de Japon -> Tokio; dias en 2024 -> 366.
- Modo de razonamiento con etiquetas think: la model card advierte que un presupuesto de tokens pequeno provoca que el modelo consuma todo el presupuesto dentro de las etiquetas think y devuelva `content` vacio; el autor usa un presupuesto de 1024 tokens para las comprobaciones.
- Soporte de tool calling y function calling: no evaluado por el autor (explicitamente indicado como no medido).
- Soporte de agentes y razonamiento multi-paso: declarado solo por la etiqueta `AGENT` del nombre del archivo y del ftype, sin evaluacion.
- Capacidades multilingues: limitadas al ingles.
- Vision, audio: no disponibles.
- Etiqueta `endpoints_compatible` en los metadatos del Hub.

## Casos de uso

- Despliegue local en Ryzen AI MAX+ 395 / Strix Halo: es el caso de uso principal; el modelo esta cuantizado especificamente para gfx1151 con tipos ROCmFPX y alcanza 74,93 tok/s con 11,88 GiB de peso, encajando en el presupuesto de memoria unificada de este SoC APU.
- Autocompletado de codigo en el editor: el modelo base esta orientado a `code-completion` y esta variante de 8 bits ofrece una cabeza de precision mayor que la 4-bit (104,99 tok/s) para proyectos donde importa mas la fidelidad que la velocidad de decodificacion.
- Asistente de programacion offline con privacidad: al ejecutarse con llama-server en una APU y no requerir GPU NVIDIA, permite mantener el codigo en local sin salida a servicios externos.
- Servidor de generacion de texto mediante HTTP: la compilacion del fork genera `llama-server`, que expone un endpoint compatible con la API de OpenAI, aprovechable para integrar en una aplicacion de chat con el formato conversacional del modelo.
- Evaluacion comparativa de cuantizaciones: el repositorio forma parte de una familia de tres variantes (4-bit, 8-bit AGENT, 8-bit simple) medidas en el mismo binario y equipo, lo que sirve como banco de pruebas para estudiar el compromiso precision/latencia en ROCmFPX.
- Prototipado de flujos de razonamiento con modo think en local, siempre que se configure un presupuesto de al menos 1024 tokens para evitar respuestas vacias.
- Extraccion de texto y resumen de documentacion tecnica en ingles, aprovechando la ventana disponible (no publicada) con el modelo servido por llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas mediciones reproducibles que documenta el autor son de velocidad de decodificacion y comprobaciones de hechos memorizados:

| Medicion | Resultado | Equipo |
|---|---|---|
| Decodificacion (8-bit AGENT) | 74,93 tok/s (mediana, rango 74,93 - 74,97) | Ryzen AI MAX+ 395, gfx1151, ROCm 7.2.4 |
| Decodificacion (8-bit simple) | 72,76 tok/s (mediana, rango 72,61 - 72,79) | idem |
| Decodificacion (4-bit COHERENT, referencia) | 104,99 tok/s (mediana, rango 104,96 - 105,73) | idem |
| 17 x 23 | 391 (correcto) | presupuesto 1024 tokens |
| Capital de Japon | Tokio (correcto) | presupuesto 1024 tokens |
| Dias en 2024 | 366 (correcto) | presupuesto 1024 tokens |

El autor declara explicitamente no haber medido: perplejidad, comparacion A/B de calidad frente al modelo origen, contexto largo y evaluacion de tool calling.

## Requisitos de hardware

- VRAM/memoria: 11,88 GiB de pesos (12.754.956.960 bytes); con KV cache y overhead de llama-server hay que presupuestar memoria adicional no cuantificada en la informacion disponible.
- GPU objetivo: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). Requiere ROCm 7.2.4 (version usada en las mediciones) y CMake con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`.
- Compilacion: `git clone https://github.com/kingjones30/ROCmFPX.git`, build con `-DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release`, objetivos `llama-server` y `llama-quantize`; el autor verifica clon limpio con 0 errores el 2026-08-27.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable segun la informacion disponible; el runtime documentado es exclusivamente ROCm/HIP y el upstream llama.cpp no carga estos tipos (`invalid ggml type 103`).
- Opciones de despliegue: solo llama.cpp con el soporte `mellum` + ROCmFPX del fork citado. vLLM, Ollama, TGI y LM Studio no estan mencionados como compatibles.
- Latencia y throughput: 74,93 tok/s de decodificacion en Ryzen AI MAX+ 395, con ventana de rango muy estrecha (74,93 - 74,97). No se publican mediciones de prefill ni de latencia extremo a extremo.
- No cabe en GPU consumer NVIDIA por el formato de cuantizacion propietario, aunque el tamano de 11,88 GiB si cabria en tarjetas de 16 GB o 24 GB de VRAM si existiera una conversion compatible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2-12B-A2.5B-Instruct ROCmFPX Q8_0 AGENT (este) | 12,15B totales / ~2,5B activos | no disponible | 74,93 tok/s en gfx1151; sin benchmarks de calidad | Apache 2.0 | GGUF solo con llama.cpp fork ROCmFPX |
| Mellum2-12B-A2.5B-Instruct ROCmFP4-GGUF (4-bit COHERENT) | 12,15B totales / ~2,5B activos | no disponible | 104,99 tok/s en gfx1151 (6,49 GiB) | Apache 2.0 | GGUF solo con llama.cpp fork ROCmFPX |
| Mellum2-12B-A2.5B-Instruct ROCmFPX Q8_0-GGUF (8-bit simple) | 12,15B totales / ~2,5B activos | no disponible | 72,76 tok/s en gfx1151 (11,70 GiB) | Apache 2.0 | GGUF solo con llama.cpp fork ROCmFPX |
| JetBrains/Mellum2-12B-A2.5B-Instruct (origen) | 12,15B totales / ~2,5B activos | no disponible | no disponible | Apache 2.0 | pesos completos en el Hub |

No hay datos de benchmarks que permitan comparar calidad frente a otras familias; la unica comparacion documentada es de velocidad dentro de la propia familia de cuantizaciones ROCmFPX.

## Limitaciones y advertencias

- Requiere un runtime no estandar: ni la arquitectura `mellum` (PR #23966, no fusionada) ni los tipos de tensor ROCmFPX (111 y 115) existen en llama.cpp upstream. Con el llama.cpp de distribucion el archivo falla con `invalid ggml type 103`.
- Las instrucciones "Use this model" autogeneradas por Hugging Face en la pagina del repositorio no son validas para este archivo.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion no cuantificado: las unicas comprobaciones son hechos memorizados (17 x 23, capital de Japon, dias en 2024), insuficientes para garantizar fidelidad del modelo cuantizado.
- Sin medicion de perplejidad ni comparacion A/B frente al BF16 de origen: la degradacion real por cuantizacion es desconocida.
- Sin pruebas de contexto largo ni de tool calling, pese a que la etiqueta del ftype sea `AGENT`.
- El modo think consume el presupuesto de salida: con un limite bajo de tokens el modelo puede devolver `content` vacio.
- La etiqueta AGENT no aporta mejoras medibles en este modelo porque Mellum2 carece de head MTP; las variantes AGENT y simple 8-bit son practicamente equivalentes.
- Hardware: solo validado en AMD gfx1151 con ROCm 7.2.4; el soporte en otras GPU AMD o en ROCm 7.2.5+ no esta documentado.
- Repositorio con muy baja actividad (144 descargas, 0 likes) y autor individual, no el equipo de JetBrains: el mantenimiento y la continuidad de los ficheros no estan garantizados.
- La licencia Apache 2.0 se hereda del modelo base; hay que verificar las condiciones del modelo origen en JetBrains/Mellum2-12B-A2.5B-Instruct antes de uso comercial.
- La model card declara explicitamente que no se han medido perplejidad, calidad frente a la fuente, contexto largo ni tool calling.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-AGENT-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct
- Variante 4-bit COHERENT: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFP4-GGUF
- Variante 8-bit plain: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-GGUF
- Fork de llama.cpp con ROCmFPX y `mellum`: https://github.com/kingjones30/ROCmFPX
- Fork original ROCmFPX: https://github.com/charlie12345/ROCmFPX
- PR de la arquitectura Mellum en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/23966
