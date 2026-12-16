# 1bit-MONSTER/qwen3.5-27b-loom

## Resumen
`1bit-MONSTER/qwen3.5-27b-loom` es un paquete de despliegue para el runtime AMD Loom (`.loom` programs más una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Qwen3.5-27B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.5-27B-GGUF`, sin modificar los pesos. Lo publica el usuario 1bit-MONSTER y se generó con el flujo `loom-skills` sobre una máquina AMD Ryzen AI Max+ 395 "Strix Halo" (iGPU Radeon 8060S, gfx1151). No es un modelo nuevo ni un fine-tune: es una distribución optimizada para ejecutar Qwen3.5-27B en GPUs AMD integradas con el servidor `loom-serve`.

El valor diferencial está en el rendimiento y en las funciones de servicio. Frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina, Loom reporta +17 % en decodificación con prompt corto (26,4 vs 22,6 tok/s), +13 % a 2k de contexto y +57–65 % en prefill (488–498 vs ~300 tok/s). Añade decodificación especulativa DFlash (profundidad 3, activada por defecto con el drafter `Anbeeld/Qwen3.5-27B-DFlash-GGUF`), API compatible con OpenAI, tool calling, modo de razonamiento opcional y 262.144 tokens de contexto por petición con 4 peticiones concurrentes.

Es relevante ahora porque demuestra que un modelo de 27B en cuantización Q4_K_XL puede servir con latencias competitivas en hardware AMD Strix Halo sin GPU dedicada, algo hasta hace poco limitado a llama.cpp y con peor throughput de prefill. La licencia del paquete es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-27B; el paquete no detalla la arquitectura interna) |
| Parametros totales | 27B (según denominación del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (Unsloth Dynamic Q4_K_XL) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento
El paquete no entrena ni modifica el modelo: distribuye el checkpoint `Qwen3.5-27B-UD-Q4_K_XL.gguf` de Unsloth tal cual, junto con los programas `.loom` y la tarjeta `model.json` que describen cómo ejecutarlo en Loom. La arquitectura subyacente es la de Qwen3.5-27B (transformer denso de 27B parámetros), pero la model card no aporta detalles sobre número de capas, atención, datos de entrenamiento, tokens vistos ni si hubo RLHF/DPO; esos datos corresponden al modelo base y no están en la información disponible.

La innovación técnica está en el runtime, no en los pesos. Loom ejecuta el GGUF con un pool de memoria de respaldo fijo (`--pool_backing=fixed`), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y decodificación especulativa DFlash de profundidad 3 con un drafter separado. Según la metodología declarada, las mediciones comparan Loom con llama.cpp ROCm usando los mismos prompts, la misma máquina y la misma sesión, sin barrido de ajuste en ninguno de los dos motores; en las filas de un solo flujo Loom usa drafting y llama.cpp no, por lo que la comparación de decodificación no es homogénea en ese aspecto.

## Capacidades
- Generación de texto y razonamiento: modo thinking activado por defecto, desactivable con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling / function calling con formato OpenAI (`tools` y `tool_calls`).
- API compatible con OpenAI en `/v1/chat/completions`.
- Decodificación especulativa DFlash (profundidad 3) activada por defecto con el drafter `Anbeeld/Qwen3.5-27B-DFlash-GGUF`.
- Concurrencia de 4 peticiones simultáneas.
- Contexto de 262.144 tokens por petición y límite de salida de 4.096 tokens (preset `max_tokens`).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Estrategia de muestreo: no determinada en la documentación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Asistente de código en estación de trabajo AMD Strix Halo: servir Qwen3.5-27B en Q4_K_XL con `loom-serve` y tool calling para integrarlo en un IDE o CLI de agente, aprovechando los 262k tokens de contexto para incluir varios ficheros del repositorio en una sola petición.
- Procesamiento de documentos largos: el prefill de 418–498 tok/s hasta 32k tokens permite resumir o extraer información de contratos, informes o expedientes de decenas de miles de tokens en una sola pasada, sin trocear el documento.
- Atención al cliente multi-turno: 4 peticiones concurrentes y 262k de contexto permiten mantener conversaciones largas con historial extenso y base de conocimiento inyectada, con modo thinking desactivado para reducir latencia.
- Agentes con razonamiento multi-paso: el modo thinking activado por defecto más tool calling encaja en bucles de planificación y ejecución de herramientas donde se necesita razonamiento explícito antes de invocar funciones.
- Evaluación y benchmarking de runtimes AMD: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm en gfx1151, con métricas de decode, prefill y 4 streams ya publicadas.
- Despliegue local sin GPU dedicada: en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, el modelo Q4_K_XL cabe en la iGPU y ofrece 26,4 tok/s de decodificación en prompt corto, suficiente para uso interactivo individual.
- Servicio de inferencia compatible con OpenAI para prototipos: al exponer `/v1/chat/completions`, se puede apuntar cualquier cliente OpenAI existente al endpoint local sin adaptar el código.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04, el 3 de diciembre de 2026, comparando Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts:

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 22,6 | 26,4 | +17 % | 13,5 | 196 % |
| Decode tok/s, contexto 2k | 21,1 | 23,9 | +13 % | 13,4 | 178 % |
| Decode tok/s, contexto 32k | 19,6 | 19,8 | +1 % | 12,0 | 165 % |
| Prefill tok/s, documento 1k | 311,9 | 488,6 | +57 % | 895,7 | 55 % |
| Prefill tok/s, documento 2k | 302,5 | 498,1 | +65 % | 892,1 | 56 % |
| Prefill tok/s, documento 8k | 304,6 | 494,3 | +62 % | 871,2 | 57 % |
| Prefill tok/s, documento 16k | 293,5 | 467,9 | +59 % | 844,7 | 55 % |
| Prefill tok/s, documento 32k | 265,3 | 418,6 | +58 % | 796,4 | 53 % |
| 4 streams, decode agregado tok/s | 38,2 | 45,8 | +20 % | 53,8 | 85 % |
| Tokens aceptados por el drafter | no medido | no medido | n/a | n/a | n/a |

Notas de metodología relevantes: valores mediana de 1 sesión (4 streams también mediana de 1); Loom cronometrado por el cliente y llama.cpp por su servidor; los argumentos del servidor llama.cpp ROCm no se registraron; el roofline se estima con 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W; los porcentajes superiores al 100 % se marcan como mediciones por encima del techo modelado. No hay datos de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/memoria: no se publica cifra exacta; el modelo es un GGUF Q4_K_XL de 27B, lo que típicamente requiere del orden de 16–18 GB de memoria, aunque no está confirmado en la documentación.
- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y memoria unificada; es la única máquina con mediciones publicadas.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; Loom está orientado a AMD y el paquete se generó para Strix Halo.
- Cabe en GPU de consumo: sí, en iGPU AMD Strix Halo; no hay datos para GPUs NVIDIA de consumo.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para materializar el paquete y `loom-serve` para servir. En hosts con memlock de 8 MiB hay que lanzar `loom-serve` con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o subir `ulimit -l`.
- Latencia y throughput: 26,4 tok/s de decode en prompt corto, 23,9 a 2k, 19,8 a 32k; prefill 418–498 tok/s; 45,8 tok/s agregados con 4 streams (sin drafting).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Strix Halo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen3.5-27b-loom` (Qwen3.5-27B Q4_K_XL en Loom) | 27B | 262.144 | 26,4 tok/s decode, 488,6 tok/s prefill | Apache-2.0 | Paquete Loom en Hugging Face |
| `unsloth/Qwen3.5-27B-GGUF` en llama.cpp ROCm | 27B | no disponible | 22,6 tok/s decode, 311,9 tok/s prefill | Apache-2.0 | GGUF en Hugging Face |
| `Anbeeld/Qwen3.5-27B-DFlash-GGUF` (drafter) | no disponible | no disponible | no aplica (es el drafter) | no disponible | GGUF en Hugging Face |

La comparación directa es entre motores de inferencia sobre el mismo checkpoint, no entre modelos distintos. No hay datos de otros modelos de 27B en la información proporcionada.

## Limitaciones y advertencias
- No es un modelo nuevo: cualquier limitación de Qwen3.5-27B (sesgos, alucinaciones, calidad por idioma) se hereda sin cambios.
- La entrada de imagen no está soportada por Loom aunque el modelo upstream sí la tenga; no se puede usar como modelo multimodal en este paquete.
- Las mediciones son de una sola sesión por métrica (mediana de 1) y sin barrido de ajuste en ninguno de los dos motores; la comparación de decode no es homogénea porque Loom usa drafting y llama.cpp no.
- El margen de +1 % en decode a 32k está dentro del ruido declarado de ±3 %, por lo que debe considerarse empate.
- Los porcentajes de decode por encima del 100 % del roofline indican que el modelo de techo está subestimado; no deben leerse como rendimiento absoluto garantizado.
- Los argumentos del servidor llama.cpp ROCm no se registraron, lo que impide reproducir exactamente la línea base.
- El paquete está atado a Loom 0.3.0 y a AMD gfx1151; no hay evidencia de funcionamiento en otras GPUs.
- La licencia Apache-2.0 cubre el paquete, pero conviene verificar la licencia del checkpoint base y del drafter antes de uso comercial.
- El límite de salida del preset es de 4.096 tokens; respuestas más largas requieren ajustar la configuración.
- El repositorio tiene 75 descargas y 0 likes, sin pipeline declarado ni idiomas listados: es un paquete reciente y poco validado por la comunidad.

## Enlaces
- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-27b-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-27B-GGUF
- Drafter DFlash: https://huggingface.co/Anbeeld/Qwen3.5-27B-DFlash-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
