# Honkware/Qwen3-8B-MATE-3b

## Resumen

Qwen3-8B-MATE-3b es una cuantización de 3 bits del modelo denso Qwen3-8B de Alibaba Qwen, publicada por Honkware bajo el método propietario MATE (CPTC-TQIR, cuantización trellis). El objetivo es reducir un modelo de 8.200 millones de parámetros a 4,86 GB de pesos (3,00 bits por peso) manteniendo una calidad cercana al original, de modo que pueda ejecutarse en GPUs de consumo con 6-8 GB de VRAM a una ventana de contexto de 32.768 tokens.

La pieza diferencial no es solo la compresión de pesos, sino el runtime: el ecosistema MATE incluye caché KV rotacional de 4 bits (R4KV), decodificación especulativa automática y kernels nativos para CUDA (Ampere, Ada, Hopper y Blackwell) y CPU x86-64/ARM64, además de un servidor C++20 sin dependencia de Python. El checkpoint se distribuye en formato MATE propietario, no en safetensors ni GGUF, por lo que requiere la librería `mate-llm` o el binario `mate-serve`.

Es relevante para quienes necesitan desplegar un modelo conversacional con modo de razonamiento en hardware modesto, aceptando una degradación medible de perplejidad (+0,438 en wikitext-2 frente a BF16) a cambio de reducir a la mitad el peso de los pesos y a un tercio el de la caché KV. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados con trellis CPTC-TQIR |
| Parametros totales | 8,2 mil millones (denso) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuración de referencia del runtime) |
| Tipos de cuantizacion | 3 bits por peso (3,00 bpw), trellis con profundidad 10; precisión mixta selectiva (lm_head, embeddings y norms en BF16/FP16) |
| Idiomas soportados | inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | MATE (checkpoint propietario de la librería `mate`); no se distribuye en safetensors ni GGUF |
| Tamano de pesos | 4,86 GB (5,04 GB en el desglose de memoria del runtime) |
| Cache KV | R4KV, caché rotacional de 4 bits (1,26 GB a 32K frente a 4,50 GB en FP16) |
| VRAM minima | 6-8 GB a 32K de contexto |
| Modelo base | Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso con modo de razonamiento explícito (etiquetas think) y modo no-thinking conmutables mediante el token `/no_think`. Sobre él, Honkware aplica una cadena de cuantización post-entrenamiento: cuantización trellis CPTC-TQIR con GPTAQ asimétrico secuencial (LDLQ), rotación 2D de Kronecker YAQA sobre la matriz de Hessiana, refinamiento JARQ, plegado Hadamard por cabeza V-O (R2), suavizado AWQ sin pérdida en el MLP y destilación de escalas puramente KL. Los bloques lineales usan transformada 2D-FWHT con B=64 antes del trellis.

No se detalla en la información disponible el volumen ni la composición del dataset de preentrenamiento del modelo base, ni si hubo RLHF o DPO en su alineamiento (Qwen3 sí incorpora etapas de alineamiento, pero la model card de esta cuantización no las describe). La innovación destacable es el runtime: kernels `trellis_gemv_v3` con DP4A y epílogo `svh` sobre Stream-K, sin uso de memoria compartida, decodificación especulativa configurada automáticamente por `mate run`, y backend CPU en Mojo/MAX sin dependencia de `libmax.so`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento explícito en modo thinking (etiquetas think) y modo directo no-thinking.
- Generación de código y tareas de programación (el ejemplo de la model card es un ring buffer lock-free en C++20).
- Tool calling / function calling en modo no-thinking, con parseo nativo de etiquetas tool_call en `mate serve`.
- Razonamiento multi-paso orientado a agentes, apoyado en la ventana de 32K tokens.
- Servido compatible con las APIs de OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`).
- Inferencia en GPU NVIDIA (Ampere, Ada, Hopper, Blackwell) y en CPU x86-64/ARM64.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional autoalojado en una estación de trabajo con GPU de 8 GB: el checkpoint de 4,86 GB más la caché R4KV de 1,26 GB caben a 32K de contexto, permitiendo conversaciones largas sin desbordar VRAM.
- Generación de código en local para equipos con hardware limitado: el modo no-thinking con temperature 0,7 y top-p 0,80 está pensado para chat, código y tool calls, y el servidor expone una API compatible con OpenAI que se integra en editores o pipelines.
- Agentes con tool calling en producción: `mate serve` parsea nativamente las etiquetas tool_call y puede desplegarse como servicio HTTP/SSE con batching (`--max-batch 64`) y paginación de KV (`--max-kv-pages 1024`).
- Procesamiento de documentos largos en inglés o chino: 32K tokens de contexto permiten resumir o extraer información de contratos, informes o hilos de soporte sin trocear en exceso.
- Despliegue en CPU para entornos sin GPU: el backend Mojo/MAX sobre AVX-512 VNNI, AVX2 o NEON permite servir el modelo en servidores x86-64 o ARM64, a costa de menor throughput.
- Evaluación e investigación de técnicas de cuantización: la model card publica perplejidad, KLD y top-1 frente a BF16, lo que facilita estudios comparativos entre las variantes de 2, 3 y 4 bits.
- Prototipado rápido con `mate run`: un solo comando inspecciona GPU/RAM, configura compresión de KV, offload y decodificación especulativa, útil para demos y pruebas de concepto.

## Benchmarks y rendimiento

Calidad medida sobre `wikitext-2-raw-v1:test` con `seq_len=2048` y referencia BF16 con perplejidad 9,570:

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 4b | 4,00 | 5,67 GB | 9,581 (+0,011) | 0,0315 | 93,23% |
| 3b (este modelo) | 3,00 | 4,86 GB | 10,008 (+0,438) | 0,1119 | 87,29% |
| 2b | 2,00 | 4,05 GB | 11,857 (+2,287) | 0,3980 | 76,91% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; solo se ofrecen métricas de fidelidad de cuantización.

## Requisitos de hardware

- VRAM estimada: 6-8 GB a 32K de contexto (5,04 GB de pesos + 1,26 GB de caché KV R4KV). Con caché FP16 serían 9,54 GB.
- GPU recomendadas: NVIDIA Blackwell (sm_120a), Hopper (sm_90), Ada (sm_89) y Ampere (sm_80/sm_86) con kernels CUDA nativos; también funciona en CPU x86-64 y ARM64.
- Cabe en GPUs de consumo de 8 GB (por ejemplo, RTX 3060 Ti, 4060 Ti, 3070) a contexto completo; en GPUs de 6 GB encaja con menos margen.
- Opciones de despliegue: `mate run` (CLI con servidor OpenAI/Anthropic), API Python `FastDecodeRunner`/`load_quantized_model`, y runtime C++20 `mate-serve`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona decodificación especulativa y kernels Stream-K, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-8B-MATE-3b | 8,2B denso | 32K | 3,00 bpw (4,86 GB) | Apache 2.0 | MATE |
| Qwen3-8B-MATE-4b | 8,2B denso | 32K | 4,00 bpw (5,67 GB) | Apache 2.0 | MATE |
| Qwen3-8B-MATE-2b | 8,2B denso | 32K | 2,00 bpw (4,05 GB) | Apache 2.0 | MATE |
| Qwen/Qwen3-8B (BF16) | 8,2B denso | 32K | 16 bits (~16 GB) | Apache 2.0 | safetensors |

La comparación con cuantizaciones de la comunidad en GGUF o AWQ no está disponible en la información proporcionada, ya que no se ofrecen métricas cruzadas con esos formatos.

## Limitaciones y advertencias

- Degradación medible de calidad: +0,438 de perplejidad y 87,29% de top-1 frente a BF16; aceptable para chat, pero puede notarse en tareas de razonamiento o código exigentes.
- Solo inglés y chino documentados; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- En modo thinking debe evitarse la decodificación greedy (temperature 0,0) para prevenir bucles de repetición, según la model card.
- Formato propietario MATE: no es compatible con el ecosistema estándar (llama.cpp, vLLM, Ollama), lo que limita la portabilidad y crea dependencia del runtime de Honkware.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar las condiciones de uso comercial del runtime MATE, que es software separado.
- Sesgos específicos del modelo base no documentados en esta ficha; no disponibles.
- El repositorio tiene pocas descargas (295) y ningún like en el momento de la consulta, lo que sugiere validación comunitaria escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Qwen3-8B-MATE-3b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del runtime MATE: https://github.com/Honkware/mate-llm
- Colección de cuantizaciones MATE: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante de 4 bits: https://huggingface.co/Honkware/Qwen3-8B-MATE-4b
- Variante de 2 bits: https://huggingface.co/Honkware/Qwen3-8B-MATE-2b
