# kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-GGUF

## Resumen

Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-GGUF es una cuantizacion de 8 bits en formato GGUF del modelo JetBrains/Mellum2-12B-A2.5B-Instruct, publicada por el usuario kingjones777. Se trata de un modelo de arquitectura Mixture of Experts (MoE) orientado a generacion de codigo y code completion, con 12.149.923.072 parametros totales segun los metadatos del Hub, de los cuales solo una fraccion (2.500 millones, segun el sufijo A2.5B del nombre) se activa por token.

La relevancia de esta publicacion concreta no esta en el modelo base, sino en el formato: emplea tipos tensoriales ROCmFPX (ftype 111, `Q8_0_ROCMFPX`) disenados para GPUs AMD gfx1151, es decir, el Ryzen AI MAX+ 395 (Strix Halo). El archivo ocupa 11,70 GiB con 8,27 bits por peso de media y alcanza 72,76 tokens por segundo en decodificacion sobre esa plataforma, segun mediciones del propio autor.

Es importante senalar que esta cuantizacion no es cargable con llama.cpp estandar: requiere tanto el soporte de la arquitectura `mellum` (no fusionada en upstream, PR #23966) como los tipos ROCmFP4 de la bifurcacion ROCmFPX. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), arquitectura `mellum` |
| Parametros totales | 12.149.923.072 (12,15 B) |
| Parametros activos | 2,5 B (segun el sufijo A2.5B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (ftype 111), 8,27 bpw; variantes ROCmFP4 4-bit y Q8_0_ROCMFPX_AGENT (ftype 115) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, requiere bifurcacion ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 12,15 mil millones de parametros totales y aproximadamente 2,5 mil millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. La model card de esta cuantizacion no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion corresponderia a la model card de JetBrains/Mellum2-12B-A2.5B-Instruct, no incluida en la informacion disponible.

La innovacion tecnica destacable de esta publicacion es el formato de cuantizacion. La precision se distribuye de forma diferenciada: expertos y atencion en ROCmFPX de 8 bits (8,25 bpw, 12,06 GB), cabeza de salida y embedding de entrada en Q8_0 (8,5 bpw, 0,48 GB), y routers, normas y escalas en FP32 (32 bpw, 18 MB). El autor indica que la fuente fue un GGUF BF16 de 24.311.968.416 bytes, verificado byte a byte contra el blob original. Se documenta tambien que el modelo no dispone de cabeza MTP (multi-token prediction), por lo que la variante AGENT no obtiene ventajas de precision en decodificacion especulativa como si ocurre en otros modelos.

## Capacidades

- Generacion de texto y code completion, con enfasis en codigo segun las etiquetas del repositorio (`code`, `code-completion`).
- Razonamiento con modo de pensamiento: la model card menciona etiquetas think y advierte que un presupuesto de tokens demasiado bajo puede consumirse integramente dentro del bloque de razonamiento, devolviendo contenido vacio.
- Conversacion multi-turno (etiqueta `conversational`).
- Capacidades multilingues limitadas al ingles.
- Soporte de tool calling y function calling: no evaluado en esta cuantizacion, aunque la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints estandar.
- Capacidades de agente: no verificadas; no hay evaluacion publicada.
- Vision y audio: no disponibles.

## Casos de uso

- Autocompletado de codigo en IDE: el modelo esta etiquetado como `code-completion` y su naturaleza MoE con 2,5 B activos permite latencias bajas en hardware de gama consumer, adecuado para sugerencias inline en editores.
- Asistente de programacion en local sobre Strix Halo: con 11,70 GiB de peso y 72,76 tok/s en Ryzen AI MAX+ 395, es viable ejecutar el modelo en una maquina sin GPU dedicada, util para entornos de desarrollo con requisitos de privacidad.
- Generacion de codigo en pipelines de integracion: la compatibilidad con `llama-server` permite exponer el modelo como endpoint HTTP compatible con la API de OpenAI, integrarlo en herramientas de revision o generacion de tests.
- Razonamiento asistido con presupuesto de tokens controlado: el modo de pensamiento es util para tareas de depuracion o explicacion de codigo, siempre que se configure un limite de tokens suficiente para no truncar el bloque de razonamiento.
- Evaluacion de cuantizaciones en hardware AMD: este repositorio sirve como referencia practica para comparar ROCmFPX 8-bit frente a ROCmFP4 4-bit (104,99 tok/s) en la misma maquina y binario.
- Prototipado de agentes conversacionales en ingles: la etiqueta `conversational` y el soporte de contexto multi-turno lo hacen apto para pruebas de asistentes tecnicos, aunque el tool calling no esta evaluado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta comprobaciones de hechos memorizados y metricas de velocidad de decodificacion:

| Prueba | Resultado |
|---|---|
| 17 x 23 | 391 (correcto) |
| Capital de Japon | Tokyo (correcto) |
| Dias de 2024 | 366 (correcto) |

| Variante | ftype | Tamano | bpw | Decodificacion (mediana) |
|---|---|---|---|---|
| 4-bit COHERENT | 102 | 6,49 GiB | 4,59 | 104,99 tok/s |
| 8-bit AGENT | 115 | 11,88 GiB | 8,39 | 74,93 tok/s |
| 8-bit plain (este) | 111 | 11,70 GiB | 8,27 | 72,76 tok/s |

Mediciones realizadas en un Ryzen AI MAX+ 395 (gfx1151, ROCm 7.2.4), mediana de 3 ejecuciones, calentamiento descartado. El autor advierte explicitamente que no se ha medido perplejidad, ni comparacion de calidad A/B frente a la fuente, ni contexto largo, ni evaluacion de tool calling.

## Requisitos de hardware

- VRAM estimada: 11,70 GiB para el archivo de pesos; con overhead de contexto y KV cache, se recomienda al menos 16 GB de memoria unificada o VRAM.
- GPU objetivo: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). No hay datos de rendimiento en GPUs NVIDIA ni en otras arquitecturas AMD.
- Cabe en GPU consumer: si, en equipos con memoria unificada de 16 GB o mas, como el Ryzen AI MAX+ 395; no hay datos para RTX 4090 u otras consumer con 24 GB.
- Opciones de despliegue: exclusivamente llama.cpp con la bifurcacion kingjones30/ROCmFPX (rama `main`), compilada con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. El binario `llama-server` se ha verificado con 0 errores de compilacion el 2026-08-27.
- Latencia y throughput: 72,76 tok/s de decodificacion (mediana) en Ryzen AI MAX+ 395 con ROCm 7.2.4.
- llama.cpp estandar no carga el archivo: devuelve `invalid ggml type 103`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mellum2-12B-A2.5B-Instruct ROCmFPX Q8_0 (este) | 12,15 B totales / 2,5 B activos | no disponible | Apache 2.0 | GGUF para ROCmFPX, gfx1151 |
| Mellum2-12B-A2.5B-Instruct (base JetBrains) | 12,15 B totales / 2,5 B activos | no disponible | Apache 2.0 | Hugging Face, formato original |
| Mellum2-12B-A2.5B-Instruct ROCmFP4 4-bit | 12,15 B totales / 2,5 B activos | no disponible | Apache 2.0 | GGUF ROCmFP4, 6,49 GiB, 104,99 tok/s |
| Mellum2-12B-A2.5B-Instruct ROCmFPX Q8_0 AGENT | 12,15 B totales / 2,5 B activos | no disponible | Apache 2.0 | GGUF ROCmFPX, 11,88 GiB, 74,93 tok/s |

No se dispone de datos de benchmarks comparativos frente a modelos de otros autores; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Dependencia de una bifurcacion no oficial de llama.cpp: sin kingjones30/ROCmFPX el modelo no carga. La arquitectura `mellum` tampoco esta fusionada en upstream (PR #23966 pendiente).
- Hardware muy especifico: solo hay mediciones y soporte confirmado para gfx1151 (Ryzen AI MAX+ 395). El rendimiento en otras GPUs AMD o NVIDIA es desconocido.
- Sin evaluacion de calidad: no hay perplejidad ni comparacion A/B frente al modelo fuente; las comprobaciones publicadas son de hechos memorizados, necesarias pero no suficientes.
- Sin pruebas de contexto largo ni de tool calling: no se recomienda su uso en produccion para agentes o tareas con ventanas extensas sin validacion previa.
- Solo ingles: el modelo no soporta castellano ni otros idiomas de forma fiable.
- Riesgo de alucinacion: no cuantificado; el modo de pensamiento puede consumir el presupuesto de tokens y devolver contenido vacio si este es insuficiente.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el credito del modelo corresponde a sus autores originales (JetBrains) y la licencia del modelo base se hereda.
- El etiquetado de precision de Hugging Face puede mostrar un valor distinto al real (8,27 bpw), ya que la plataforma no reconoce los tipos tensoriales ROCmFPX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct
- Variante 4-bit: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFP4-GGUF
- Variante 8-bit AGENT: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-AGENT-GGUF
- Bifurcacion llama.cpp con soporte ROCmFPX y mellum: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- PR de arquitectura mellum en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/23966
