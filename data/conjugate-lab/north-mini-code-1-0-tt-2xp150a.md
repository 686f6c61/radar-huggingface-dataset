# conjugate-lab/North-Mini-Code-1.0-TT-2xP150a

## Resumen

North-Mini-Code-1.0-TT-2xP150a es un paquete de despliegue y port nativo para hardware Tenstorrent Blackhole (tarjetas P150a, 32 GB de DRAM por tarjeta) del modelo CohereLabs/North-Mini-Code-1.0, desarrollado por conjugate-lab. No contiene pesos nuevos: ofrece el runtime completo de Blackhole, kernels C++ de dispositivo personalizados, presets de vLLM con API compatible OpenAI, tests de verificación y benchmarks para configuraciones TP=1 (una P150a) y TP=2 (dos P150a).

El modelo base es un MoE de arquitectura Cohere2MoeForCausalLM con 30B parámetros totales, 3B activos, 49 capas, 128 expertos con enrutado top-8 y 256K tokens de contexto. Está orientado a generación de código y flujos de agentes, con soporte verificado de tool calling y trazas de razonamiento mediante los parsers `cohere_command4`.

Su relevancia radica en que demuestra inferencia de un MoE de 30B en aceleradores Tenstorrent con cuantización BFP4, decodificación especulativa y caché KV de hasta 551K tokens compartidos, alcanzando 108,1 tok/s en decodificación greedy con TP=2 y 480,5 tok/s agregados en modo DP=2 con lote 8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere2MoeForCausalLM (transformer MoE con atención paralela a MoE; 36 capas SWA con ventana 4096 y 13 capas de atención completa) |
| Parametros totales | 30B |
| Parametros activos | 3B (128 expertos, top-8) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | BFP4 (expertos, con balanceo de bancos DRAM) y BFP8 (referencia); pesos de atención en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TTNN (caché convertida localmente en `generated/ttnn_cache/`); pesos originales de Hugging Face descargados en el primer arranque |

## Arquitectura y entrenamiento

El modelo base emplea bloques con atención y MoE en paralelo, lo que reduce la comunicación colectiva a un único AllReduce BF16 por capa en TP=2 y a cero CCL en TP=1. La proporción de atención 3:1 entre ventana deslizante (W=4096) y atención completa reduce el coste de contexto largo. Esta configuración encaja con la arquitectura de Blackhole P150a, con 32 GB de DRAM por tarjeta.

El port incluye optimizaciones específicas: fusión de decode y prefill MoE en un único lanzamiento `generic_op` por capa para R=1..8 filas, enrutado sigmoide FP32 sin normalizar top-8, SwiGLU estándar, streaming de expertos por banco de DRAM y balanceo `dup_gw=2`. Además, incorpora decodificación especulativa con verificación causal trazada R=4 y ngramas K=3, trazas asíncronas con 512/512 pasos solapados seguros en vLLM y cero compilaciones de kernels tras el warmup. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y código con razonamiento multi-paso (trazas de razonamiento verificadas con el parser `cohere_command4`).
- Tool calling y function calling estructurado, verificado en streaming en vivo sobre la API OpenAI.
- Ejecución como agente mediante vLLM con el plugin `vllm-tt-plugin`.
- Contexto largo de hasta 256K tokens con recuperación exacta de passkey verificada a 4K, 16K, 32K, 64K, 128K y 245K.
- Edición de código acelerada con decodificación especulativa (ngram K=3 y verificación R=4): 134,9 tok/s, 2,62 tok/step.
- Capacidades multilingües: no disponible (idiomas no declarados en el repositorio).
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Edición de código asistida en IDE: con el preset `bfp4-1u-spec` se obtienen 134,9 tok/s en tareas de code-edit gracias a la decodificación especulativa con ngramas K=3 y verificación R=4, lo que reduce la latencia percibida en autocompletado y refactorizaciones sobre archivos largos.
- Agentes de código autónomos: el soporte verificado de tool calling y razonamiento con `cohere_command4`, unido a 256K de contexto, permite mantener estado de repositorios completos y ejecutar bucles de planificación-acción en pipelines de desarrollo.
- Procesamiento de repositorios extensos: la caché KV de 275.409 tokens en `bfp4-1u` (1,05× a 256K) admite analizar ficheros y diffs de gran tamaño en una sola petición sin truncados, con recall de passkey PASS hasta 245K tokens.
- Atención a desarrolladores o asistente técnico multi-turno: el preset `bfp4-4u` ofrece 99,7 tok/s muestreados con 124 ms de TTFT y 333,3 tok/s agregados con lote 4, adecuado para sesiones concurrentes con contexto compartido (551K tokens en pool HMA).
- Servicio de inferencia de alto rendimiento en lote: el preset `dp2-bfp4-4u` con dos instancias TP=1 independientes y enrutador prefix-sticky alcanza 480,5 tok/s agregados con lote 8 y 176 ms de TTFT promedio, útil para backends de generación masiva de código o documentación.
- Despliegue en infraestructura Tenstorrent sin GPUs: el bundle permite servir el modelo íntegramente en Blackhole P150a usando vLLM con backend TTNN, evitando dependencias de CUDA en entornos con aceleradores Tenstorrent.
- Evaluación y portabilidad de modelos MoE: los tests de verificación (PCC de logits 0,9807 en BFP4 y 0,9975 en BFP8 frente a referencia BF16 en CPU) sirven como base para validar futuros ports de modelos MoE en Blackhole.

## Benchmarks y rendimiento

Throughput evaluado en vivo sobre SSE HTTP con API OpenAI (`2× P150a` salvo indicación):

| Preset | Topologia / Precision | B=1 greedy | B=1 muestreado | Code-edit (ngram K=3) | Agregado concurrente |
|---|---|---|---|---|---|
| `bfp4-4u` | TP=2, BFP4 | 108,1 tok/s (178 ms TTFT) | 99,7 tok/s (124 ms TTFT) | — | 333,3 tok/s (B=4) |
| `bfp4-1u` | TP=2, BFP4 | 108,1 tok/s | 99,7 tok/s | — | 1 usuario (256K completo) |
| `bfp4-1u-spec` | TP=2, BFP4 + spec R=4 | 69,9–75,7 tok/s (thinking) | 53,7 tok/s | 134,9 tok/s | 1 usuario |
| `dp2-bfp4-4u` | DP=2 (2× TP=1) | 76,0 tok/s | 68,8 tok/s (94,9 ms TTFT) | — | 480,5 tok/s (B=8) |
| `tp1-bfp4-4u` | TP=1, BFP4 | 76,0 tok/s | 68,8 tok/s | — | ~240 tok/s (B=4) |
| `bfp8-4u` | TP=2, BFP8 | 70,5 tok/s | 66,9 tok/s | — | 212,6 tok/s (B=4) |

Microbenchmarks de dispositivo: 114,0 tok/s (8,77 ms/tok) en TP=2 BFP4, 78,9 tok/s (12,67 ms/tok) en TP=1 BFP4, y 12,52 ms / 18,26 ms por verificación causal R=4.

Prefill y decodificación en contexto profundo (`bfp4-1u`, `2× P150a`, sin reutilización de caché):

| Profundidad | Tokens de prompt | TTFT en frío | Prefill (tok/s) | Decode (tok/s) | Recall passkey |
|---:|---:|---:|---:|---:|:---:|
| 4K | 4.003 | 4,85 s | 824,8 | 66,8 | PASS |
| 16K | 16.183 | 4,25 s | 3.812,1 | 49,1 | PASS |
| 32K | 32.423 | 13,10 s | 2.475,9 | 36,7 | PASS |
| 64K | 65.048 | 44,62 s | 1.457,9 | 24,3 | PASS |
| 128K | 130.153 | 162,71 s | 799,9 | 14,5 | PASS |
| 245K | 243.978 | 540,81 s | 451,1 | 8,5 | PASS |

Precisión frente a referencia BF16 en CPU: BFP8 TP=2 logits PCC 0,9975 en `code_fib` y 0,9984 en `chat_code`; BFP4 con balanceo de bancos logits PCC 0,9807 y 0,9874 con coincidencia exacta en top-1. No se han publicado benchmarks tipo MMLU, HumanEval o GSM8K para el modelo base en la información disponible.

## Requisitos de hardware

- Hardware objetivo exclusivo: Tenstorrent Blackhole P150a, 32 GB de DRAM por tarjeta; configuraciones de 1 tarjeta (TP=1) o 2 tarjetas (TP=2 o DP=2).
- No es compatible con GPUs NVIDIA/AMD: el bundle usa kernels TTNN y `vllm-tt-plugin`, no CUDA.
- DRAM usada observada por tarjeta: 17,06 GB en `bfp4-4u` (16,63 GB libres), 14,57 GB en `bfp4-1u` (18,84 GB libres), 24,68 GB en `dp2-bfp4-4u` y `tp1-bfp4-4u` (9,00 GB libres), ~21 GB en `bfp8-4u`.
- Memoria KV: pool HMA compartido de 551.417 tokens en `bfp4-4u` (4,2× a 128K) y 275.409 tokens en `bfp4-1u` (1,05× a 256K).
- Despliegue: vLLM con plugin Tenstorrent (`vllm-tt-plugin`) y script `scripts/north_serve.py`, que descarga los pesos de Hugging Face en el primer arranque y los cachea como tensores TTNN en `generated/ttnn_cache/` para arranques en frío de ~45 segundos.
- Latencia: TTFT de 124–178 ms con lote 1 en TP=2 BFP4; en contexto profundo el TTFT crece hasta 540,81 s a 245K tokens en frío.
- No cabe en GPU de consumo: requiere hardware Tenstorrent Blackhole.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de otros fabricantes en la información disponible. La única comparación interna es entre configuraciones de precisión y topología:

| Configuracion | Precision | Tarjetas | B=1 greedy | Agregado | DRAM usada/card |
|---|---|---|---|---|---|
| `bfp4-4u` | BFP4 | 2× P150a | 108,1 tok/s | 333,3 tok/s (B=4) | 17,06 GB |
| `dp2-bfp4-4u` | BFP4 | 2× P150a | 76,0 tok/s | 480,5 tok/s (B=8) | 24,68 GB |
| `tp1-bfp4-4u` | BFP4 | 1× P150a | 76,0 tok/s | ~240 tok/s (B=4) | 24,68 GB |
| `bfp8-4u` | BFP8 | 2× P150a | 70,5 tok/s | 212,6 tok/s (B=4) | ~21 GB |

## Limitaciones y advertencias

- Dependencia de hardware propietario: solo funciona en Tenstorrent Blackhole P150a; no hay soporte documentado para GPU ni CPU.
- El repositorio no incluye pesos: el primer arranque requiere descargar CohereLabs/North-Mini-Code-1.0 desde Hugging Face y convertir a TTNN, con una compilación inicial de kernels que ya aparece en el primer TTFT medido (4,85 s a 4K incluye compilación de primera ejecución).
- Cuantización BFP4: la precisión frente a BF16 baja a PCC de logits 0,9807–0,9874, menor que BFP8 (0,9975–0,9984); en tareas sensibles a precisión numérica conviene evaluar el preset BFP8.
- Contexto largo: el throughput de decodificación cae a 8,5 tok/s a 245K tokens y el TTFT en frío supera los 9 minutos, por lo que el uso a máxima ventana exige paciencia o reutilización de prefijo.
- Memoria: en `dp2-bfp4-4u` y `tp1-bfp4-4u` solo quedan 9,00 GB libres por tarjeta, lo que limita el lote concurrente.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingüe.
- Licencia Apache 2.0: permite uso comercial, aunque el modelo base y sus pesos se rigen por su propia licencia en CohereLabs/North-Mini-Code-1.0, que conviene verificar antes de producción.
- Riesgo de alucinación no evaluado en la información disponible (los tests publicados solo cubren paridad numérica y recall de passkey).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/conjugate-lab/North-Mini-Code-1.0-TT-2xP150a
- Modelo base: https://huggingface.co/CohereLabs/North-Mini-Code-1.0
- Script de servicio: `scripts/north_serve.py` (incluido en el repositorio)
- Tests de verificación: `tests/check_golden.py`, `tests/check_phase2.py`, `tests/check_tier123.py`
- Benchmarks: `benchmarks/kv_depth_tp2_bfp4.json`
- Referencia BF16 en CPU: `reference/north_ref.py`
- Kernel MoE fusionado: `models/cohere_north_mini_code/tt/fused_moe.py`
