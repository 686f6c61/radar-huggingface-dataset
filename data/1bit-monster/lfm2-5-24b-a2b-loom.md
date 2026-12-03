# 1bit-MONSTER/lfm2.5-24b-a2b-loom

## Resumen

LFM2.5-24B-A2B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Liquid AI, distribuido originalmente en formato GGUF por Unsloth. Esta ficha concreta, publicada por el usuario 1bit-MONSTER, no contiene pesos nuevos: es un paquete de despliegue para Loom, el runtime de inferencia de AMD para GPUs ROCm, que empaqueta el checkpoint sin modificar `LFM2.5-24B-A2B-UD-Q4_K_XL.gguf` junto con los programas `.loom` y una tarjeta `model.json` necesarios para servirlo.

El interés del paquete es práctico: permite ejecutar el modelo sobre hardware AMD integrado, en concreto el Ryzen AI Max+ 395 "Strix Halo" con GPU Radeon 8060S, mediante el servidor `loom-serve`, que expone una API compatible con OpenAI. El autor incluye mediciones comparativas frente a llama.cpp ROCm sobre la misma máquina, con ventajas de entre el 5 % y el 68 % según la métrica, lo que lo convierte en una referencia útil para quien quiera desplegar este MoE en equipos de consumo con memoria unificada.

La relevancia es doble: por un lado, documenta el rendimiento real de un MoE de 24B en un APU de consumo; por otro, advierte de que el paquete no ha superado las pruebas de corrección del ecosistema Loom (kernels, golden, comparación token a token con llama.cpp), por lo que su uso en producción exige validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, según el nombre A2B del checkpoint; detalles de capas no disponibles |
| Parametros totales | 24B (según nomenclatura del modelo) |
| Parametros activos | A2B, aproximadamente 2B activos por token (según nomenclatura) |
| Longitud de contexto | 131.072 tokens por petición (configurado en el preset) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultáneas |
| Runtime | hrx-loom 0.3.0 o superior, backend ROCm (amdgpu) |

## Arquitectura y entrenamiento

El checkpoint subyacente es un transformer con mezcla de expertos: el sufijo A2B indica que el modelo activa aproximadamente 2.000 millones de parámetros por token sobre un total de 24.000 millones, lo que reduce el coste computacional por token a costa de mantener una huella de memoria correspondiente al total. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card de este paquete solo documenta el empaquetado para Loom y remite al GGUF original de Unsloth.

La innovación de este repositorio no está en el modelo sino en el runtime: Loom genera kernels específicos para la GPU objetivo (gfx1151 en Strix Halo) y sirve el GGUF con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). El paquete no incluye cabecera MTP ni drafter, por lo que la decodificación especulativa no está disponible. Las mediciones del autor sitúan a Loom entre el 76 % y el 78 % del techo roofline en decodificación y entre el 30 % y el 38 % en prefill, calculado sobre 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento con modo thinking siempre activo (etiquetas think); no existe control de esfuerzo de razonamiento.
- Tool calling en formato OpenAI (`tools` y `tool_calls`), aunque la prueba de bucle agéntico multi-turno no tiene evidencia registrada.
- Procesamiento de prompts largos: hasta 131.072 tokens por petición.
- Concurrencia de hasta 4 peticiones simultáneas con salida máxima de 4.096 tokens.
- Sin entrada de imagen ni de audio: las pruebas de visión no aplican.
- Capacidades multilingües: no disponibles en la información del paquete.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD: el modelo se sirve con `loom-serve` sobre una Radeon 8060S y ofrece una API compatible con OpenAI, de modo que cualquier cliente existente puede apuntar a `127.0.0.1:8080` sin cambios de código.
- Procesamiento de documentos largos en local: con 131.072 tokens de contexto, permite resumir o extraer información de contratos, informes o bases de código completas sin fragmentar el texto, aunque el prefill a 32k ronda los 2.900 tok/s y conviene tenerlo en cuenta para documentos muy extensos.
- Automatización de flujos agénticos con herramientas: el soporte de `tool_calls` permite integrar el modelo en pipelines que consulten APIs internas, ejecuten comandos o consulten bases de datos; requiere validar previamente el bucle multi-turno, ya que la prueba `agent` no tiene evidencia.
- Prototipado y evaluación de modelos MoE en hardware de consumo: el paquete facilita medir el rendimiento real de un MoE de 24B en un APU con memoria unificada, comparando directamente con llama.cpp ROCm sobre la misma máquina.
- Servicio de inferencia para equipos pequeños: con 4 peticiones concurrentes y 216,5 tok/s agregados en decodificación, es adecuado para un grupo reducido de usuarios internos o para demos, no para cargas de producción de alta concurrencia.
- Investigación en runtimes alternativos: sirve como banco de pruebas para comparar Loom frente a llama.cpp en tareas de decodificación y prefill, con métricas reproducibles documentadas por el autor.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD Ryzen AI Max+ 395 con Radeon 8060S, GGUF UD-Q4_K_XL, comparando Loom frente a llama.cpp ROCm en la misma sesión y con los mismos prompts:

| Métrica | llama.cpp | Loom | Margen | Roofline | % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 95,7 | 100,7 | +5 % | 132,2 | 76 % |
| Decode tok/s, contexto 2k | 85,9 | 99,2 | +15 % | 129,2 | 77 % |
| Decode tok/s, contexto 32k | 69,2 | 74,7 | +8 % | 95,8 | 78 % |
| Prefill tok/s, documento 1k | 2.290,6 | 3.015,2 | +32 % | 9.896,2 | 30 % |
| Prefill tok/s, documento 2k | 2.155,7 | 3.284,0 | +52 % | 9.805,4 | 33 % |
| Prefill tok/s, documento 8k | 2.248,0 | 3.406,9 | +52 % | 9.294,1 | 37 % |
| Prefill tok/s, documento 16k | 1.999,9 | 3.277,5 | +64 % | 8.689,9 | 38 % |
| Prefill tok/s, documento 32k | 1.720,5 | 2.897,4 | +68 % | 7.690,0 | 38 % |
| 4 streams, decode agregado | 157,5 | 216,5 | +37 % | 523,2 | 41 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son de rendimiento del runtime, no de capacidad del modelo.

## Requisitos de hardware

- VRAM/memoria: el GGUF UD-Q4_K_XL de un modelo de 24B ocupa aproximadamente 13-15 GB; en Strix Halo se usa memoria unificada, por lo que el pool debe reservarse teniendo en cuenta el contexto (hasta 131k tokens) y los 4 slots concurrentes.
- GPU validadas: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (gfx1151), máquina en la que se tomaron las mediciones. Otras GPU ROCm no están documentadas en el paquete.
- GPU de consumo: el modelo no cabe en GPUs discretas de 8-12 GB; sí en equipos con 32 GB o más de memoria unificada o VRAM, como el APU Strix Halo citado.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; el paquete está pensado para Loom y no para vLLM, TGI, Ollama o llama.cpp, aunque el GGUF subyacente podría usarse en esos runtimes.
- Rendimiento esperado: 100,7 tok/s en decodificación con prompt corto, 74,7 tok/s a 32k de contexto, 216,5 tok/s agregados con 4 streams y hasta 3.406,9 tok/s de prefill en documentos de 8k, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/runtime | Notas |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B (este paquete) | 24B totales, ~2B activos | 131.072 | MIT | GGUF + Loom | Optimizado para ROCm/Strix Halo; sin benchmarks de calidad publicados |
| LFM2.5-24B-A2B (unsloth/LFM2.5-24B-A2B-GGUF) | 24B totales, ~2B activos | no disponible | MIT | GGUF | Checkpoint original sin empaquetar; compatible con llama.cpp y otros runtimes GGUF |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- El paquete no ha superado ninguna de las pruebas de corrección del ecosistema Loom: `kernel_tests`, `golden`, `compare`, `consistency` y `agent` figuran como "sin evidencia". No hay garantía de que la salida coincida con la de llama.cpp ni de que las peticiones concurrentes sean deterministas.
- El modo thinking está siempre activo y no puede desactivarse ni regularse, lo que incrementa los tokens generados y la latencia en tareas simples.
- La decodificación especulativa no está disponible (sin cabecera MTP ni drafter), por lo que no se puede acelerar por esa vía.
- El límite de salida de 4.096 tokens y la concurrencia de 4 peticiones restringen su uso en cargas de producción exigentes.
- No hay información sobre idiomas soportados ni sobre sesgos del modelo; al ser un derivado de un checkpoint de terceros, hereda los sesgos y el riesgo de alucinación del modelo original, no evaluados en este paquete.
- Las mediciones proceden de una única sesión y una única máquina, con argumentos de llama.cpp no registrados y sin barrido de ajustes en ninguno de los dos motores; los márgenes deben tomarse como indicativos.
- Aunque la licencia es MIT, conviene verificar las condiciones del checkpoint base de Liquid AI antes de un uso comercial.
- El paquete está atado a Loom 0.3.0 y a la GPU gfx1151; su portabilidad a otros hardware o versiones del runtime no está documentada.

## Enlaces

- Repositorio del paquete: https://huggingface.co/1bit-MONSTER/lfm2.5-24b-a2b-loom
- Checkpoint base en Unsloth: https://huggingface.co/unsloth/LFM2.5-24B-A2B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
