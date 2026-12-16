# 1bit-MONSTER/lfm3-vl-2b-loom

## Resumen

`1bit-MONSTER/lfm3-vl-2b-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM3-VL-2B-GGUF`, concretamente la cuantización `Q4_K_M`. No es un modelo nuevo ni un fine-tune: es un empaquetado optimizado para el runtime Loom sobre GPU AMD, orientado a hardware AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151).

El interés del paquete es de rendimiento de inferencia, no de capacidades: el autor publica mediciones comparativas frente a llama.cpp ROCm sobre la misma máquina y el mismo GGUF, con mejoras de entre el 17 % y el 64 % en decodificación y preprocesado según el escenario. El modelo subyacente es un modelo de visión-lenguaje de 2B parámetros de LiquidAI, si bien Loom no soporta todavía entrada de imagen, por lo que en este paquete se usa únicamente como modelo de texto.

Es relevante ahora porque documenta una alternativa de serving para GPUs AMD de memoria unificada, un nicho con menos opciones maduras que el ecosistema NVIDIA, y porque incluye cifras de roofline que permiten evaluar cuánto se aprovecha el ancho de banda de memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI LFM3-VL-2B; el paquete Loom no detalla la arquitectura interna) |
| Parametros totales | ~2B (según el nombre del modelo base LFM3-VL-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como `other` en el repositorio) |
| Formato de pesos | GGUF (`LFM3-VL-2B-Q4_K_M.gguf`) empaquetado como `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no incluye información sobre la arquitectura del modelo base ni sobre su proceso de entrenamiento: el autor no documenta número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se indica es que el GGUF se usa sin modificar, y que no existe cabeza MTP en el checkpoint ni drafter disponible para este modelo exacto, de modo que la decodificación especulativa no es aplicable.

La aportación técnica del paquete está en el runtime: kernels generados para `gfx1151` (Strix Halo), API compatible con OpenAI en `/v1/chat/completions`, soporte de tool calling con `tools` y `tool_calls`, modo de razonamiento activado por defecto y desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`, y dos parámetros de configuración relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). Las mediciones publicadas usan esa espera activa.

## Capacidades

- Generación de texto por chat con API estilo OpenAI (`/v1/chat/completions`).
- Modo de razonamiento activado por defecto, desactivable por petición.
- Tool calling / function calling con el esquema `tools` y `tool_calls` de OpenAI.
- Contexto de hasta 128.000 tokens por petición.
- Concurrencia de 4 peticiones simultáneas.
- Límite de salida de 4.096 tokens (preset `max_tokens`).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada o salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Ajuste de esfuerzo de razonamiento: no aplicable.
- Capacidades multilingües: no disponibles en la información del paquete.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con Ryzen AI Max+ 395: el paquete sirve un endpoint compatible con OpenAI en el puerto 8080, con 128k de contexto por petición, suficiente para mantener historiales largos sin truncar.
- Automatización de agentes con tool calling: el soporte de `tools`/`tool_calls` permite bucles multi-turno de llamadas a herramientas, aunque el autor no ha validado el bucle de agente (la puerta `agent` figura sin evidencia).
- Procesamiento de documentos largos de hasta 32k tokens: las mediciones de prefill muestran 5.476 tok/s a 16k y 4.781 tok/s a 32k, lo que hace viable indexar o resumir documentos extensos en local.
- Servicio de chat con varias sesiones simultáneas: con 4 peticiones concurrentes el rendimiento agregado de decodificación alcanza 588 tok/s frente a 358,9 tok/s de llama.cpp, un +64 %, adecuado para equipos pequeños compartiendo una máquina.
- Evaluación y benchmarking de runtimes AMD: las tablas de roofline y las comparativas frente a llama.cpp ROCm permiten medir cuánto del ancho de banda de 228 GB/s se aprovecha (81-84 % en decodificación, 41-45 % en prefill).
- Prototipado de aplicaciones de razonamiento con coste controlado: el modo thinking se activa por defecto y se desactiva por petición, lo que permite alternar entre respuestas rápidas y respuestas razonadas sin cambiar de modelo.
- Integración en pipelines internos con cliente HTTP: al exponer una API compatible con OpenAI, cualquier SDK existente puede apuntar a `http://127.0.0.1:8080/v1` sin adaptadores.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Puppy 26.04, mismo GGUF, misma sesión y mismos prompts. Loom con espera activa; llama.cpp ROCm con valores por defecto. Mediana de 1 sesión.

| Metrica | llama.cpp | Loom | Margen | Roofline | % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 143,6 | 168,5 | +17 % | 208,9 | 81 % |
| Decode tok/s, contexto 2k | 121,4 | 166,1 | +37 % | 203,8 | 82 % |
| Decode tok/s, contexto 32k | 101,0 | 129,1 | +28 % | 153,3 | 84 % |
| Prefill tok/s, documento 1k | 4.930,5 | 6.501,4 | +32 % | 14.757,5 | 44 % |
| Prefill tok/s, documento 2k | 5.102,4 | 6.550,0 | +28 % | 14.636,3 | 45 % |
| Prefill tok/s, documento 8k | 4.635,2 | 5.943,4 | +28 % | 13.949,0 | 43 % |
| Prefill tok/s, documento 16k | 3.950,3 | 5.476,3 | +39 % | 13.127,1 | 42 % |
| Prefill tok/s, documento 32k | 3.521,0 | 4.781,7 | +36 % | 11.743,2 | 41 % |
| 4 streams, decode agregado tok/s | 358,9 | 588,0 | +64 % | 820,1 | 72 % |
| Decodificación especulativa | n/a | n/a | n/a | n/a | n/a |

Roofline calculado para 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el GGUF Q4_K_M de un modelo de 2B ocupa del orden de 1,5 GB de pesos, más overhead de contexto KV para hasta 128k tokens.
- GPU objetivo: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (Strix Halo, gfx1151), con memoria unificada; el paquete está generado específicamente para ese target.
- Compatibilidad con GPUs NVIDIA o consumer discretas: no disponible; el paquete está orientado a AMD Loom.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:1bit-MONSTER/lfm3-vl-2b-loom:chat --output=LFM3-1.7B-Base` y `loom-serve --model=LFM3-1.7B-Base '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Throughput medido: 168,5 tok/s en decodificación con prompt corto, 129,1 tok/s a 32k de contexto, 588 tok/s agregados con 4 streams.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/lfm3-vl-2b-loom | ~2B | 128.000 | 168,5 tok/s decode (Strix Halo, Q4_K_M) | lfm1.0 | 81 descargas, 0 likes |
| LiquidAI/LFM3-VL-2B-GGUF | ~2B | no disponible | referencia del paquete; no publicado aquí | lfm1.0 | modelo base oficial |
| llama.cpp ROCm sobre el mismo GGUF | ~2B | 32k medidos | 143,6 tok/s decode, 4.930 tok/s prefill 1k | según el GGUF | runtime ampliamente usado |

La comparación relevante no es entre modelos sino entre runtimes sobre el mismo checkpoint: Loom supera a llama.cpp ROCm entre un 17 % y un 64 % en las filas medidas, con la salvedad de que llama.cpp se ejecutó con valores por defecto y sin barrido de ajuste.

## Limitaciones y advertencias

- Licencia `lfm1.0` (etiquetada como `other`): es necesario revisar los términos de LiquidAI antes de cualquier uso comercial; el paquete no aclara si el empaquetado Loom añade restricciones.
- Sin entrada de imagen en Loom: aunque el modelo upstream es de visión-lenguaje, este paquete no puede procesar imágenes.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare`, `consistency` y `agent` figuran como "no evidence", de modo que no hay validación publicada frente a la referencia de llama.cpp.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter para este modelo.
- Muestreo sin determinar (`?`): el comportamiento de parámetros de sampling no está documentado.
- Mediciones con una sola sesión (mediana de 1) y con espera activa de GPU, que consume CPU mientras hay trabajo en vuelo; los resultados pueden no trasladarse a configuraciones distintas.
- Hardware muy específico: las cifras solo aplican a Ryzen AI Max+ 395 con Radeon 8060S; no hay datos para otras GPUs.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados: no documentados.
- El ejemplo de petición del autor usa el identificador `LiquidAI/LFM3-1.7B-Base`, que no coincide con el nombre del paquete ni con el modelo base declarado; conviene verificar el campo `model` antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/lfm3-vl-2b-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
