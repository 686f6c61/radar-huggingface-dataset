# 1bit-MONSTER/Qwen4-35B-A3B-UD-Q4_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-loom es un paquete de despliegue para el runtime Loom de AMD, generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF` en cuantizacion UD-Q4_K_XL. No es un modelo entrenado desde cero ni un fine-tune: el autor (1bit-MONSTER) empaqueta los pesos originales de Qwen4-35B-A3B en el formato nativo de Loom (programas `.loom` y una tarjeta `model.json`), optimizado para ejecutarse en hardware AMD Ryzen AI Max+ 395 "Strix Halo" con GPU integrada Radeon 8060S (gfx1151). El interes practico esta en el rendimiento medido frente a llama.cpp sobre el mismo GGUF y el mismo hardware.

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, con capacidades multimodales (image-text-to-text) y soporte de decodificacion especulativa mediante un cabezal MTP (multi-token prediction). El paquete incluye el preset `vision-mtp`, que combina vision, MTP y decodificacion especulativa.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue con cero descargas y cero likes en el momento de la consulta, con un repositorio de 0,0 GB (los pesos se referencian, no se alojan), y con mediciones de rendimiento publicadas pero sin benchmarks de calidad del modelo. Es util como referencia de rendimiento de Loom sobre Strix Halo, no como modelo evaluado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabezal MTP para decodificacion especulativa y torre de vision; empaquetado para runtime Loom |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 73.728 tokens en la configuracion de referencia de llama.cpp (`-c 73728`); el paquete Loom no declara un limite propio |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, unsloth dynamic quant); drafter MTP en Q8_0 (`mtp-Qwen4-35B-A3B-Q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: `Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf` y siguientes), empaquetado como artefacto Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional por token a costa de mantener una huella de memoria completa. Incluye un cabezal de prediccion multi-token (MTP) que se usa como drafter en decodificacion especulativa, y una torre de vision que habilita la modalidad image-text-to-text. El paquete Loom no modifica los pesos: reproduce el GGUF de unsloth y anade los programas de ejecucion para el backend ROCm/HIP de AMD.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni las fases de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La innovacion tecnica documentada en este paquete es de despliegue, no de entrenamiento: ejecucion nativa en gfx1151 con espera activa de completaciones GPU (`completion_spin_ns=4294967295`), decodificacion especulativa con profundidad de borrador 3 y una tasa de aceptacion de tokens borradorados del 69 % medida en el hardware de referencia.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con preset `vision-mtp` que habilita vision junto a MTP.
- Modo de razonamiento opcional, controlable con `chat_template_kwargs: {"enable_thinking": false}`; por defecto el ejemplo de la model card lo desactiva.
- Decodificacion especulativa con cabezal MTP y profundidad de borrador configurable (3 en Loom).
- Servicio concurrente: la model card reporta mediciones con 4 streams en paralelo.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o capacidades de audio.

## Casos de uso

- Inferencia local en estaciones Strix Halo: el paquete esta pensado para ejecutarse en un Ryzen AI Max+ 395 con GPU integrada, sin GPU discreta, sirviendo un modelo de 35B en Q4_K_XL. Es el escenario principal y el unico validado por el autor.
- Prototipado de asistentes multimodales: el preset `vision-mtp` permite enviar imagenes y texto a un endpoint local compatible con OpenAI, util para demos de captioning o respuesta sobre documentos escaneados.
- Procesamiento de documentos largos: con contexto de hasta 73.728 tokens en la configuracion de referencia, el modelo puede ingerir documentos extensos en una sola peticion; el prefill medido de 3.293 a 3.326 tok/s en documentos de 8k a 32k tokens hace viable este flujo en hardware integrado.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF, con margenes medidos de +91 % en decodificacion corta y +193 % a +244 % en prefill.
- Servicio multiusuario ligero: con 4 streams agregados de 193,8 tok/s con drafting activo, puede atender varias sesiones concurrentes en una sola maquina de escritorio.
- Investigacion en decodificacion especulativa: la tasa de aceptacion del 69 % y la configuracion de profundidad de borrador permiten estudiar el equilibrio entre velocidad y calidad del drafter MTP en un entorno controlado.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Ubuntu 24.04, modo de 123 W. Medianas de 3 sesiones. No se publican benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | llama.cpp ROCm | llama.cpp Vulkan | Loom | Margen vs mejor llama.cpp | Techo roofline | Loom % del techo |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 51,4 | 54,0 | 103,1 | +91 % | 149,8 | 69 % |
| Decode tok/s, contexto 2k | — | — | — | — | — | — |
| Decode tok/s, contexto 32k | 42,4 | 45,5 | — | — | 137,8 | — |
| Prefill tok/s, documento 1k | 1.010,4 | 830,2 | — | — | 8.458,5 | — |
| Prefill tok/s, documento 2k | 1.100,8 | 934,8 | 3.326,6 | +202 % | 8.329,1 | 40 % |
| Prefill tok/s, documento 8k | 1.125,8 | 976,5 | 3.293,5 | +193 % | 8.103,8 | 41 % |
| Prefill tok/s, documento 16k | 1.076,1 | 943,0 | — | — | 8.089,4 | — |
| Prefill tok/s, documento 32k | 960,2 | 866,9 | 3.306,0 | +244 % | 8.060,5 | 41 % |
| 4 streams, agregado (sin drafting) | 101,3 | 101,0 | — | — | 190,9 | — |
| 4 streams, agregado (con drafting) | n/a | n/a | 193,8 | — | — | — |
| Tokens borradorados aceptados | — | — | 69 % | n/a | n/a | n/a |

Las celdas con guion no fueron medidas o no se reportan en la model card. La comparacion usa el mismo GGUF, los mismos prompts y configuraciones por defecto de cada motor, sin barrido de ajuste fino.

## Requisitos de hardware

- Hardware validado: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), memoria unificada, modo de 123 W. El autor indica que los runners de AMD DevLab Strix Halo operan a 85 W.
- GPU discreta AMD Radeon AI PRO R9700 (gfx1201, 32 GB): explicitamente no soportada ni medida; las variantes de kernel RDNA4 estan en desarrollo y no validadas a fecha de 3 de diciembre de 2026 segun el autor.
- VRAM estimada: no disponible de forma explicita; al ser un modelo de 35B en Q4_K_XL mas un drafter Q8_0, requiere una huella de memoria sustancial que en Strix Halo se cubre con memoria unificada. No se confirma que quepa en GPUs de consumo con 24 GB o menos.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, descarga con `loom-fetch` y servicio con `loom-serve --preset=vision-mtp`. No se documenta soporte de vLLM, TGI, Ollama ni llama.cpp como motores de este paquete, aunque el GGUF subyacente es compatible con llama.cpp.
- Latencia y throughput: 103,1 tok/s en decodificacion de prompt corto y 3.293 a 3.326 tok/s de prefill en documentos de 8k a 32k tokens, con 4 streams agregados de 193,8 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q4_K_XL-loom | 35B | 3B | hasta 73.728 (config. de referencia) | Apache 2.0 | paquete Loom para Strix Halo | Rendimiento medido solo en gfx1151; sin benchmarks de calidad publicados |
| Qwen4-35B-A3B (GGUF de unsloth) | 35B | 3B | hasta 73.728 (config. de referencia) | Apache 2.0 | GGUF multiplataforma | Mismo modelo; ejecutable en llama.cpp, Ollama y otros motores |
| llama.cpp ROCm (como motor de referencia) | — | — | 73.728 en la prueba | MIT (llama.cpp) | multiplataforma | 51,4 tok/s decode y 1.100,8 tok/s prefill en el mismo hardware |
| llama.cpp Vulkan (como motor de referencia) | — | — | 73.728 en la prueba | MIT (llama.cpp) | multiplataforma | 54,0 tok/s decode y 934,8 tok/s prefill en el mismo hardware |

No se dispone de datos para comparar con otros modelos de la misma categoria (por ejemplo, alternativas MoE de 30B a 40B de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de despliegue, no un modelo evaluado: cero descargas y cero likes en el momento de la consulta, repositorio de 0,0 GB y sin benchmarks de calidad publicados. No debe tratarse como una evaluacion independiente de Qwen4-35B-A3B.
- Hardware muy restringido: solo validado en gfx1151 (Strix Halo). La R9700 (gfx1201) no esta soportada y las variantes RDNA4 estan sin validar.
- Dependencia de versiones concretas: `hrx-loom[hf]==0.3.0` y hrx-system `e2c41a7`; cambios de version pueden alterar el rendimiento o el comportamiento.
- Las mediciones comparativas usan configuraciones por defecto de cada motor y no un barrido de ajuste fino; los margenes frente a llama.cpp pueden variar con otra configuracion.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base en la informacion disponible. Al ser un modelo de 35B en Q4, es esperable cierta perdida de calidad frente a precision completa, pero no se cuantifica.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de los pesos de unsloth, asi como las del runtime Loom.
- El modo de razonamiento esta desactivado en el ejemplo de la model card; su activacion puede cambiar latencia y consumo de tokens sin datos de rendimiento publicados para ese modo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
