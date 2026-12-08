# loom-fun-staging/unsloth-Qwen3.8-Flash-Next-loom

## Resumen

Qwen3.8-Flash-Next es un modelo multimodal de tipo image-text-to-text empaquetado por el usuario `loom-fun-staging` como un paquete `.loom` para el runtime Loom sobre hardware AMD. El paquete no contiene pesos nuevos: envuelve el checkpoint GGUF sin modificar `unsloth/Qwen3.8-Flash-Next-GGUF`, en concreto la cuantizacion `UD-Q4_K_XL` (cuatro fragmentos). El artefacto lo genera el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), el unico hardware objetivo del paquete.

La relevancia del repositorio es de infraestructura mas que de modelado: demuestra el despliegue de un modelo grande con vision, decodificacion especulativa MTP y contexto de 262.144 tokens sobre una APU AMD con memoria unificada, sirviendo una API compatible con OpenAI. El paquete ocupa 0.0 GB en el repositorio (los pesos se descargan aparte) y declara licencia MIT.

Las cifras de rendimiento publicadas en la model card son mayoritariamente roofline (techos teoricos de hardware), no mediciones reales: la tabla comparativa frente a llama.cpp aparece con guiones en todas las celdas de medicion. El paquete necesita aproximadamente 118 GB de memoria, por lo que queda fuera del alcance de GPUs de 32 GB como la Radeon AI PRO R9700.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE), segun la metodologia de la model card; detalles de capas y atencion no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE segun la model card, pero no se publica el numero de expertos ni los parametros activos) |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (unsloth dynamic quant, 4 fragmentos); proyector de vision `mmproj-BF16.gguf` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base `unsloth/Qwen3.8-Flash-Next-GGUF`), empaquetado como programa `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |
| Memoria requerida | ~118 GB (memoria unificada de la APU) |
| Runtime | Loom (`hrx-loom[hf]==0.3.0`), API compatible con OpenAI |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo base: no hay numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otra fase de alineamiento. Lo que si se describe es la arquitectura de inferencia del paquete. El modelo es un transformer multimodal con mezcla de expertos (la metodologia del roofline asume que las cuatro secuencias concurrentes enrutan a los mismos expertos, cota superior del rendimiento agregado) y acepta entrada de imagen mediante un proyector BF16 independiente (`mmproj-BF16.gguf`).

La innovacion tecnica del paquete es la decodificacion especulativa basada en MTP (multi-token prediction) con profundidad 3, activada por defecto y con el propio checkpoint como drafter. Las tasas de aceptacion medidas en la sesion de referencia son del 68 % en decodificacion de contexto corto, 62 % a 2k tokens y 51 % a 32k tokens. El roofline se calcula con 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W, aplicando la formula de verificacion por pasada con aceptacion y profundidad 3. El servidor usa espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Control de esfuerzo de razonamiento con `reasoning_effort` en cuatro niveles: low, medium, high y xhigh (valor por defecto xhigh).
- Entrada de imagenes en formato OpenAI `image_url`, con proyector de vision BF16; pipeline image-text-to-text.
- Tool calling y function calling en formato OpenAI (`tools` y `tool_calls`).
- Decodificacion especulativa MTP con profundidad 3 activada por defecto.
- Contexto de 262.144 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Cuatro peticiones concurrentes con API compatible con OpenAI (`/v1/chat/completions`).
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- Sin soporte de audio ni de salida de audio.

## Casos de uso

- Analisis de documentos largos con imagenes: el contexto de 262.144 tokens permite procesar informes, contratos o expedientes completos junto con sus figuras y tablas en una sola peticion, sin troceado.
- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con capturas de pantalla o fotos de producto adjuntas, manteniendo el historial dentro de la ventana de contexto y sirviendo la API de OpenAI que ya consumen la mayoria de frameworks de agentes.
- Agentes con tool calling: la integracion de `tools` y `tool_calls` en formato OpenAI permite conectarlo a orquestadores existentes para tareas de recuperacion de informacion, consulta de APIs internas o automatizacion de flujos.
- Razonamiento con esfuerzo configurable: en tareas de clasificacion o extraccion se puede bajar `reasoning_effort` a low para reducir latencia; en analisis complejo, subir a xhigh para maximizar la calidad del razonamiento.
- Procesamiento por lotes en local sobre hardware AMD: con cuatro peticiones concurrentes y memoria unificada de la APU, es viable montar un nodo de inferencia sin GPU discreta para cargas moderadas de prototipado y evaluacion.
- Investigacion de decodificacion especulativa: el paquete expone la configuracion MTP y las tasas de aceptacion por longitud de contexto, lo que lo hace util como banco de pruebas para estudiar el equilibrio entre velocidad y aceptacion del drafter.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integracion en productos comerciales, sujeta a la licencia del checkpoint base.

## Benchmarks y rendimiento

La model card publica una tabla comparativa frente a llama.cpp ROCm en la que todas las celdas de medicion real (llama.cpp, Loom y margen) aparecen como no medidas. Solo se rellenan las columnas de roofline, que son techos teoricos, no resultados:

| Metrica | Roofline (techo teorico) | Medicion real |
|---|---|---|
| Decodificacion, prompt corto | 64,9 tok/s | no medida |
| Decodificacion, contexto 2k | 61,0 tok/s | no medida |
| Decodificacion, contexto 32k | 53,5 tok/s | no medida |
| Prefill, documento 1k | 3.584,9 tok/s | no medida |
| Prefill, documento 2k | 3.541,7 tok/s | no medida |
| Prefill, documento 8k | 3.452,9 tok/s | no medida |
| Prefill, documento 16k | 3.449,5 tok/s | no medida |
| Prefill, documento 32k | 3.442,9 tok/s | no medida |
| 4 flujos, decodificacion agregada | 143,4 tok/s | no medida |
| Tokens especulativos aceptados | n/a | 68 % / 62 % / 51 % (corto / 2k / 32k) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras de roofline se calcularon con 228 GB/s y 44 TFLOP/s sostenidos a 85 W en Strix Halo, y el techo de cuatro flujos asume que las cuatro secuencias enrutan a los mismos expertos.

## Requisitos de hardware

- Memoria: aproximadamente 118 GB para el paquete `vision-mtp` completo, segun la propia model card.
- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; es el unico hardware medido y soportado por el paquete.
- GPU discreta: la Radeon AI PRO R9700 (gfx1201, 32 GB) queda explicitamente fuera del alcance porque el paquete no cabe en 32 GB.
- GPU de consumo: no cabe en ninguna GPU de consumo actual; el requisito de memoria supera con holgura los 24 GB de una RTX 4090 o los 32 GB de una R9700.
- Despliegue: runtime Loom mediante `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar el paquete y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Alternativa de despliegue: el mismo GGUF puede servirse con llama.cpp ROCm, aunque la model card no registra los argumentos del servidor ni los resultados de esa configuracion.
- Latencia y throughput: no hay mediciones reales publicadas; solo techos roofline (64,9 tok/s de decodificacion en contexto corto, 3.584,9 tok/s de prefill a 1k y 143,4 tok/s agregados con cuatro flujos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (este paquete) | no disponible (MoE) | 262.144 | Si | MIT | Paquete Loom para Strix Halo; sin mediciones reales publicadas |
| Checkpoint base `unsloth/Qwen3.8-Flash-Next-GGUF` | no disponible | no disponible en la informacion | Si (incluye proyector) | no disponible en la informacion | Mismo modelo sin empaquetar; sirve como drafter MTP |
| llama.cpp ROCm sobre el mismo GGUF | no disponible | configurable | Si | MIT (herramienta) | Motor alternativo; la comparativa de rendimiento no llego a medirse |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de la misma categoria por parametros, contexto o calidad. Los unicos elementos comparables son el checkpoint base y el motor llama.cpp, ambos sin cifras de rendimiento registradas.

## Limitaciones y advertencias

- Todas las cifras de rendimiento publicadas son roofline, no mediciones reales; no deben usarse para dimensionar un despliegue en produccion.
- La comparativa frente a llama.cpp esta vacia: no se registro ningun valor medido de ninguno de los dos motores.
- El paquete esta atado a un hardware concreto (Ryzen AI Max+ 395, gfx1151) y a una version concreta del runtime (`hrx-loom==0.3.0`); no es portable a otras GPUs.
- El requisito de ~118 GB de memoria excluye GPUs discretas de 32 GB y todo el segmento de consumo.
- El repositorio tiene 62 descargas y 0 likes, y la fecha de creacion es de diciembre de 2026: es un artefacto reciente y sin validacion de la comunidad.
- El estado de correccion es incompleto: la puerta `kernel_tests` no se volvio a ejecutar en este paquete (el ultimo pase fue sobre un paquete previo), por lo que la verificacion de los kernels generados no esta confirmada para esta version.
- No se documentan sesgos, composicion del dataset de entrenamiento ni evaluaciones de calidad del modelo base; el riesgo de alucinacion es el propio de un modelo generativo sin datos de evaluacion publicados.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue.
- La licencia MIT del paquete no sustituye a la licencia del checkpoint base, que no se detalla en la informacion disponible; conviene verificar las condiciones del modelo original antes de un uso comercial.
- El modo thinking esta activado por defecto con `reasoning_effort` en xhigh, lo que incrementa el consumo de tokens de salida si no se ajusta.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-fun-staging/unsloth-Qwen3.8-Flash-Next-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
