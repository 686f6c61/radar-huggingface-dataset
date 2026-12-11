# inferRouter/Qwen4-35B-A3B-NVFP4-CS-v1

## Resumen

Qwen4-35B-A3B-NVFP4-CS-v1 es un checkpoint afinado para checo del modelo Qwen4-35B-A3B, publicado por inferRouter. Se trata de una mezcla offline (merge) de un checkpoint base cuantizado en NVFP4 (ProCreations/Qwen4-35B-A3B-NVFP4) con el adaptador EuroGEC-QSA aplicado a 40 proyecciones de atención QSA en BF16. El resultado se distribuye como checkpoint independiente que carga en vLLM sin necesidad de LoRA en tiempo de ejecución.

El modelo está pensado para inferencia de alta concurrencia (perfil C32) en una única GPU consumer de 32 GB, la NVIDIA RTX 5090, combinando expertos enrutados en NVFP4 W4A4, caché KV en NVFP4, indexador QSA en FP8 y una tabla PLE n-gram en BF16 descargada a CPU. Con 39.858.509.680 parámetros totales en safetensors y un repositorio de 67,4 GB, es un modelo MoE de gran tamaño que solo resulta viable en hardware consumer gracias a esta combinación de cuantización agresiva y offloading selectivo.

Su relevancia actual reside en que demuestra un flujo de trabajo reproducible para servir un MoE de ~40B parámetros en una sola RTX 5090 con contexto de hasta 65.536 tokens, manteniendo 689.766 tokens de capacidad KV con la caché de prefijo desactivada. La model card documenta de forma exhaustiva las ablaciones entre distintas rondas de entrenamiento (SFT, DPO, merge), lo que lo convierte en un caso de estudio útil para quienes despliegan modelos grandes en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atención QSA e indexador FP8 |
| Parametros totales | 39.858.509.680 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de servicio con `--max-model-len 65536`) |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados, caché KV NVFP4, indexador QSA FP8, tabla PLE n-gram BF16 en CPU; pesos empaquetados en 8-bit |
| Idiomas soportados | checo (cs), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería vLLM) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con atención QSA y diez tensores `index_qk_proj`. Sobre el checkpoint base ProCreations/Qwen4-35B-A3B-NVFP4 (revisión `2cc86ab`) se aplicó un merge offline a escala 0,4× del adaptador EuroGEC-QSA sobre 40 proyecciones de atención en BF16 (`q_proj`, `k_proj`, `v_proj`, `o_proj`). El merge deja intactos los expertos enrutados en NVFP4, los diez tensores `index_qk_proj` y `lm_head`. La tabla PLE n-gram empaquetada con offloading a CPU conserva los tensores BF16 del donante original (Qwen/Qwen4-35B-A3B, revisión `849378c8db0d4537b7c6731738147378729d8920`).

La model card documenta ablaciones entre rondas: el merge offline de EuroGEC-QSA obtuvo 523/584 en la suite de regresión combinada, frente a 507/584 de un SFT de 250 proyecciones (R28) y 500/584 de un DPO dirigido (R29). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO más allá de la mención a la ronda R29 de DPO dirigido. Como innovaciones técnicas destacables figuran la cuantización NVFP4 W4A4 en expertos, la caché KV en NVFP4, el indexador QSA en FP8 y el offloading a CPU de la tabla PLE.

## Capacidades

- Generación de texto en checo e inglés, con afinado específico para checo.
- Conversación multi-turno y diálogo en checo (evaluado en conjuntos ciegos de diálogos checos).
- Extracción estructurada de información guiada por `json_schema` en vivo (con `additionalProperties: false`).
- Razonamiento y tareas de tipo BBH (incluido en la suite de regresión combinada).
- Recuperación en contexto largo (18/18 en la prueba de retrieval de contexto largo).
- Clasificación y despacho de intenciones en checo (prueba de "Czech dispatch", 24-25/36).
- Detección pasiva de script mediante procesador de logits en Python (microbenchmark de CPU, ~0,235 ms en p95).
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Atención al cliente en checo: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens, lo que permite mantener historiales largos y documentación de referencia en la misma ventana. El perfil `off` está recomendado por el autor para chat cotidiano en checo.
- Extracción estructurada a escala: con `json_schema` en vivo y concurrencia C32 alcanza 97/144 extracciones exactas y 144/144 salidas estructuralmente válidas, adecuado para pipelines de parsing de documentos o formularios en checo.
- Procesamiento por lotes de alto rendimiento: 73,0 respuestas correctas por minuto en extracción por lotes a C32 (frente a 33,2 de Qwen3.8-27B), útil para tareas de anotación o enriquecimiento masivo de datos.
- Recuperación aumentada (RAG) en checo: la prueba de retrieval en contexto largo (18/18) y la capacidad KV de 689.766 tokens con caché de prefijo desactivada lo hacen apto para bases documentales extensas.
- Despliegue en hardware consumer: al caber en una sola RTX 5090 de 32 GB, sirve para prototipado y entornos de desarrollo sin infraestructura de centro de datos.
- Clasificación y enrutamiento de consultas: la prueba de despacho en checo (24-25/36) sugiere uso en sistemas de triaje o enrutamiento de tickets hacia colas especializadas.
- Evaluación comparativa de técnicas de compresión: sirve como referencia reproducible para estudiar el impacto de NVFP4, merge de adaptadores y offloading en calidad y throughput.

## Benchmarks y rendimiento

Resultados publicados en la model card (vLLM `0.1.dev26393+gf247de72b`, muestreo con `temperature=1.0`, `top_p=0.95`, `top_k=20`, `presence_penalty=0.5`):

| Benchmark / metrica | CS-v1 | Qwen3.8-27B | Notas |
|---|---:|---:|---|
| Diálogos checos no vistos (`off`, /64) | 34/64 | 22/64 | Evaluación ciega sin system prompt adicional |
| Diálogos checos originales (`off`, /62) | 22/62 | 19/62 | Ambos checkpoints en `off` |
| Extracción por lotes (C32, `high`) | 73,0 correctas/min | 33,2 correctas/min | 1.396 vs. 938 tok/s de salida; p95 hasta primer texto visible 15,3 vs. 32,8 s |
| Extracción con `json_schema` en vivo (C32, /144) | 97/144 | — | 65/144 sin guiado; 144/144 válidas estructuralmente; 810 tok/s de salida |
| Despacho en checo (/36) | 24-25/36 | 26/36 | La base ProCreations sin merge obtuvo 11/36 |
| Retrieval en contexto largo (/18) | 18/18 | — | La base ProCreations sin merge obtuvo 16/18 |
| Regresión combinada (OOD + CERMAT + BBH, /584) | 523/584 | — | Puntuación agregada de la ejecución CS-v1 |
| Capacidad KV, C32 con caché de prefijo desactivada | 689.766 tokens | — | Coincide con el perfil de referencia ProCreations |
| Throughput sintético C32 a 500 W / 450 W | 954,7 / 935,1 tok/s | — | Comparativa de potencia R22; una ejecución EuroGEC a 500 W promedió 947,5 tok/s |
| p95 ITL sintético C32 a 500 W / 450 W | 15,86-16,23 / 15,77-16,17 ms | — | `8192 + FULL_AND_PIECEWISE` |

Con caché de prefijo activada, el preflight del checkpoint empaquetado midió 510.938 tokens KV y reutilizó 14.784 de 16.279 tokens en la prueba de prefijo repetido. En la comparativa R25 previa (30 prompts de diálogo checo congelados, sin la instrucción R22), CS-v1 en `high` obtuvo 5/30 y Qwen3.8-27B en `medium` 11/30; los resultados en `off` de la tabla usan conjuntos y ajustes distintos.

## Requisitos de hardware

- VRAM: el checkpoint está diseñado para una única RTX 5090 de 32 GB con expertos NVFP4 W4A4, caché KV NVFP4 e indexador FP8; la tabla PLE n-gram BF16 se descarga a CPU.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) como plataforma de referencia; no se documentan otras GPU en la información disponible.
- Cabe en GPU consumer: sí, en RTX 5090; no se confirma viabilidad en GPU de menor VRAM.
- Despliegue: vLLM (build `qwen4` probado, imagen padre `vllm/vllm-openai@sha256:5db74326...`), con `--tensor-parallel-size 1`, `--max-model-len 65536`, `--max-num-seqs 32`, `--max-num-batched-tokens 8192`, `--kv-cache-dtype nvfp4`, `--attention-config '{"indexer_kv_dtype":"fp8"}'`, `--enable-chunked-prefill` y `--no-enable-prefix-caching`, además de `VLLM_USE_RUST_FRONTEND=1` y `--compilation-config '{"cudagraph_mode":"FULL_AND_PIECEWISE"}'`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 954,7 tok/s a 500 W y 935,1 tok/s a 450 W en carga sintética C32; p95 ITL de 15,86-16,23 ms a 500 W y 15,77-16,17 ms a 450 W; 810 tok/s de salida en extracción con `json_schema` a C32. El procesador de logits en Python para detección de script reduce el throughput C32 de 948 a 816 tok/s y la capacidad KV de 689.766 a 617.676 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-CS-v1 | 39,86B (MoE) | 65.536 | 523/584 regresión combinada; 34/64 diálogos checos | no disponible | Hugging Face (86 descargas) |
| Qwen3.8-27B | no disponible | no disponible | 22/64 diálogos checos; 33,2 correctas/min en extracción C32 | no disponible | no disponible |
| ProCreations/Qwen4-35B-A3B-NVFP4 (base sin merge) | no disponible | no disponible | 11/36 despacho checo; 16/18 retrieval | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; los resultados de diálogo (34/64 y 22/62) indican una tasa de acierto moderada en checo.
- Limitaciones de idioma: solo checo e inglés; el rendimiento en otros idiomas no está evaluado.
- Contexto: la ventana configurada es de 65.536 tokens; la capacidad KV efectiva depende del perfil (689.766 tokens con caché de prefijo desactivada, 510.938 con caché activada).
- Licencia: no disponible, por lo que el uso comercial no puede confirmarse sin consultar al autor.
- Dependencia de hardware y software muy específicos: requiere vLLM con build `qwen4`, `--trust-remote-code` y configuración NVFP4/FP8; no se documentan alternativas de despliegue.
- El autor recomienda `off` para chat cotidiano y `json_schema` en vivo para extracción estructurada a C32; usar `high` degrada la fidelidad en diálogo (16/62 frente a 29/62 en la prueba original de 62 prompts).
- La detección pasiva de script mediante procesador de logits en Python reduce throughput y capacidad KV de forma medible.
- Checkpoint con muy baja adopción (86 descargas, 0 likes) y sin resultados de benchmarks estándar tipo MMLU o HumanEval en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inferRouter/Qwen4-35B-A3B-NVFP4-CS-v1
- Modelo base: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- Donante BF16 fijado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Artículo de benchmarks: https://inferrouter.com/blog/benchmarky-qwen4-35b-a3b-rtx-5090
- Sitio de InferRouter: https://inferrouter.com/
