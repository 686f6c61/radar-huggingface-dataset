# berturion/swift15-27b-iq3r-s-v4-mtp

## Resumen

Swift15-27B IQ3R-S-V4 + MTP es un contenedor de cuantización del modelo UkisAI Swift-1.5-Qwen3.8-27b, un derivado de Qwen3.8-27B optimizado para reducir el número de tokens de razonamiento (thinking tokens) manteniendo la calidad. Lo publica el usuario berturion en Hugging Face como un único fichero `.rad` de 11,53 GiB (frente a los 51,7 GiB en bf16) destinado al motor de inferencia radiance, orientado a GPUs AMD RDNA4 (gfx1201) bajo ROCm.

El contenedor incorpora tres piezas clave: el tronco del transformer cuantizado con la receta IQR-V4 (rotación Hadamard no normalizada + GPTQ con códigos trellis tail-biting, ~3,16 bits por peso), la torre de visión mantenida en bf16 (0,86 GiB, 27 bloques) y la cabeza MTP nativa del checkpoint como draft head de decodificación especulativa, cuantizada a 2 bits y ajustada con GPTQ contra un Gram registrado del propio contenedor.

Es relevante porque combina en un solo artefacto de 11,53 GiB razonamiento token-eficiente, visión, tool calling y decodificación especulativa verificada, todo servible en una única tarjeta RDNA4 de 32 GB con contexto de 128K por secuencia y hasta tres secuencias concurrentes. El modelo base entrena con 262.144 tokens de contexto y se sirve a 128K por secuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, arch `qwen35` en radiance) con torre de visión de 27 bloques y cabeza MTP nativa de profundidad 3 |
| Parametros totales | 27B (no se desglosa el conteo exacto en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens entrenados; servido a 128K por secuencia (160K tambien cabe segun la model card) |
| Tipos de cuantizacion | Tronco IQ3R-S-V4 (~3,16 bits/peso, trellis tail-biting 2^16 estados, anchos mixtos por banda de capas); activaciones int8 rotadas (w8a8, fwht128); lm_head en forma vhead (3/4/5/6 bits, media 4,0); embeddings en u2 con LUT trellis (`iqr-tcq-L12-k2`); draft head MTP a 2 bits GPTQ |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (enlace en el repo del modelo base) |
| Formato de pesos | Contenedor `.rad` (radiance), fichero `swift15-27b-iq3r-s-v4-mtp-gptq.rad` de 11,53 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.8 con 27B parametros, extendido por UkisAI con un proceso de eficiencia de razonamiento que reduce un 58,5 % los thinking tokens medios frente al Qwen3.8-27B original con solo +0,35 % en GPQA-Diamond. Incorpora una torre de visión de 27 bloques que procesa partes `image_url` en los mensajes de chat, y una cabeza MTP (multi-token prediction) nativa de profundidad 3 que actua como draft head para decodificacion especulativa.

La cuantizacion aplicada por berturion usa la receta IQR-V4 de radiance: cada capa lineal del tronco se rota con una transformada de Hadamard no normalizada y se ajusta con GPTQ en orden de actividad contra matrices de Hessian; cada columna se codifica con un trellis tail-biting de 2^16 estados y anchos mixtos por banda de capas, resultando en ~3,16 bits por peso. Las activaciones de atencion (q, k, v, gate, o) se sirven en int8 rotado con escala bf16 por fila y bloques de 128 en K (w8a8, fwht128). El draft head MTP se cuantiza a 2 bits con GPTQ (damp 0,01) contra un Gram registrado en un solo paso desde el propio contenedor (1.554 documentos, ~3,0M tokens, k=5120), y cada draft se verifica contra el modelo objetivo. No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking token-eficiente (hereda la optimizacion de Swift 1.5 sobre Qwen3.8-27B).
- Razonamiento visual: procesa imagenes via partes `image_url` en mensajes de chat gracias a la torre de vision de 27 bloques en bf16.
- Tool calling y function calling: el servidor expone la API de OpenAI (`/v1/chat/completions`, `/v1/completions`) con soporte de tool calls.
- Decodificacion especulativa con la cabeza MTP nativa (profundidad 3, ventana adaptativa 1..3), con aceptacion de drafts del 0,60 global y 0,77/0,75/0,77 por posicion.
- Razonamiento multi-paso y agentes: validado con tres agentes largos concurrentes (codigo, prueba matematica, prosa) sin prefijo compartido.
- Contexto largo: 128K tokens por secuencia servidos, con pool KV en int8 (34,27 KiB por token, layout hibrido 17/48/48).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento eficiente en produccion: el modelo reduce a menos de la mitad los tokens de razonamiento (4.968 frente a 10.988 en la prueba de la model card), lo que abarata coste y latencia en tareas de chain-of-thought sin sacrificar precision.
- Agentes de codigo de larga duracion: con 128K de contexto por secuencia y tool calling, puede mantener sesiones de refactorizacion o depuracion multi-archivo; la prueba de tres agentes concurrentes alcanzo 193,4 tok/s agregados.
- Analisis de documentos e imagenes combinados: la torre de vision en bf16 permite extraer informacion de capturas, diagramas o PDFs renderizados dentro del mismo flujo de chat.
- Atencion al cliente con contexto largo: la ventana de 128K y el pool KV en int8 (13,5 GiB para 3 x 128K) permiten conversaciones multi-turno con historial extenso y base de conocimiento inyectada.
- Despliegue en hardware AMD consumer/prosumer: el contenedor de 11,53 GiB cabe en una unica Radeon AI PRO R9700 (32 GB) con `tp: 1`, lo que habilita inferencia local de un modelo de 27B con vision y contexto largo.
- Generacion de pruebas y verificacion formal: la prueba de agentes incluyo un flujo de prueba matematica, adecuado para asistentes de demostracion o generacion de tests.
- Servicio compatible con OpenAI: puede sustituir a endpoints comerciales en pipelines existentes sin cambiar el cliente, gracias a la API compatible y al soporte de tool calls e imagenes.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Tokens de razonamiento (4 prompts, temp 0, max_tokens 16000) | 4.968 vs 10.988 del base Qwen3.8-27B | ratio 2,21x, muestra n=4 |
| Reduccion de thinking tokens (upstream) | -58,5 % con +0,35 % en GPQA-Diamond | tabla del modelo base |
| Aceptacion de drafts (global) | 0,60 por token | contadores del motor |
| Aceptacion de drafts por posicion | 0,77 / 0,75 / 0,77 | profundidad 3 |
| KL medio (receta equivalente sobre Qwen3.8-27B) | 0,0224 con 94,75 % de acuerdo top-1 | referencia de la familia de recetas, no de este contenedor |
| Throughput agregado (3 secuencias, R9700) | 193,4 tok/s sobre 33.977 tokens | 176 s de makespan |
| Throughput single-stream | ~106 tok/s | misma tarjeta |
| Pico de VRAM | 20,88 GiB de 31,86 GiB | 3 x 128K, KV int8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 11,53 GiB de pesos; pico medido de 20,88 GiB con 3 secuencias a 128K y KV int8; con `max-model-len: 160000` el pool reserva 16,6 GiB (0,35 GiB de margen).
- GPU recomendada: una Radeon AI PRO R9700 (32 GB, RDNA4, `gfx1201`) a `tp: 1`; cualquier tarjeta RDNA4 de 32 GB deberia servir.
- Consumer GPU: si, en GPUs AMD RDNA4 con al menos 32 GB; no se documenta soporte para GPUs NVIDIA ni para tarjetas de menos VRAM.
- Despliegue: exclusivamente mediante el motor radiance 2.3.0 o superior (no compatible con vLLM, llama.cpp, Ollama ni TGI, al usar el formato `.rad`).
- Configuracion de referencia: `tp: 1`, `max-num-seqs: 3`, `max-model-len: 128000`, `kv-cache-dtype: i8`, `num-speculative-tokens: auto`, `draft-window: adaptive`.
- Latencia y throughput: ~106 tok/s single-stream y 193,4 tok/s agregados con 3 secuencias en R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| berturion/swift15-27b-iq3r-s-v4-mtp | 27B | 262K entrenados / 128K servidos | IQ3R-S-V4 (~3,16 bits) + w8a8 + MTP | swift-open-license-1.0 | Hugging Face, solo radiance |
| ukisai/Swift-1.5-Qwen3.8-27b (base) | 27B | 262K | bf16 | swift-open-license-1.0 | Hugging Face |
| Qwen/Qwen3.8-27B (upstream) | 27B | 262K | bf16 y otras | no disponible en la informacion | Hugging Face |

La comparativa con otros modelos de 27B fuera de la familia Qwen3.8 no esta disponible en la informacion proporcionada. Frente al base, este contenedor reduce el peso de 51,7 GiB a 11,53 GiB y anade decodificacion especulativa, a costa de requerir el motor radiance y hardware AMD RDNA4.

## Limitaciones y advertencias

- La calidad no se ha medido como divergencia KL contra el checkpoint bf16 de este modelo; la referencia KL de 0,0224 corresponde a la receta aplicada al Qwen3.8-27B base, no a este contenedor.
- La medicion de eficiencia de razonamiento usa solo n=4 prompts; indica direccion, no significancia estadistica.
- Requiere hardware AMD RDNA4 (gfx1201) y el motor radiance 2.3.0+; no es portable a otros runtimes ni a GPUs NVIDIA sin reconversion.
- El contexto servido es de 128K aunque el modelo entrena a 262K; usar 160K deja solo 0,35 GiB de margen en la R9700.
- La licencia swift-open-license-1.0 es "other": hay que revisar el texto enlazado antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base Qwen3.8-27B y el ajuste de UkisAI.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue mas alla del base.
- El draft head a 2 bits limita la aceptacion especulativa a ~0,75 en profundidad 3; cada draft se verifica, por lo que no afecta a la correccion pero si al speedup maximo.
- El pool KV mantiene su reparto entre recargas en caliente; un cambio de `max-model-len` solo surte efecto completo tras reiniciar el servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berturion/swift15-27b-iq3r-s-v4-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Qwen3.8-27B upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
