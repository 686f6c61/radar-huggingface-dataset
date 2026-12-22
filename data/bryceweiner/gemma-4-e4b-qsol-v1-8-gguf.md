# bryceweiner/gemma-4-E4B-qSOL-v1.8-GGUF

## Resumen

Gemma-4-E4B-qSOL-v1.8-GGUF es un fine-tune de tipo agente para tool calling construido sobre `google/gemma-4-E4B-it` (4,5B parametros efectivos y 8B totales con Per-Layer Embeddings, licencia Apache 2.0). Lo publica el desarrollador bryceweiner como parte del proyecto qSOL, un nodo de desarrollo para Solana escrito en C++20 y Rust (Agave 4.5.1) con verificacion de consenso. El ajuste se realizo mediante LoRA (r=16, alpha=32) sobre 258 capas lineales de texto, preservando intactas las torres de vision, audio y PLE del modelo base.

El modelo resuelve un problema muy concreto: dotar a un nodo de desarrollo de Solana de un agente local capaz de invocar herramientas de DeFi (pumpswap, raydium, jupiter, meteora, orca, kamino, xstocks) con precision numerica y de esquema, rechazo de inyeccion de prompts y gestion de estado multi-turno. Se distribuye en tres precisiones GGUF (Q6_K, Q8_0 y BF16) y esta pensado para ejecutarse en local con `llama-server` o integrado en el propio binario de qSOL.

Su relevancia actual radica en que demuestra un patron de despliegue de agentes financieros con modelo pequeno (5,7 GB en Q6_K), latencias de ~1,4 s en Apple M4 Max con Metal y una capa determinista de seguridad externa que compensa las limitaciones del LLM en invariantes financieros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con Per-Layer Embeddings; fine-tune LoRA sobre 258 capas lineales de texto |
| Parametros totales | 8B (4,5B efectivos segun el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24.576 tokens en la configuracion de evaluacion (`-c 24576`); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | Q6_K (5,7 GB), Q8_0 (7,4 GB), BF16 (14 GB); el autor desaconseja Q4_0 y Q4_K_M por caida de precision |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer con Per-Layer Embeddings que reporta 4,5B parametros efectivos y 8B totales. Sobre el se aplico un adaptador LoRA con rango 16 y alpha 32 en 258 capas lineales de texto; las torres de vision, audio y PLE se mantuvieron sin modificar. El adaptador se fusiono limpiamente y se publicaron tres cuantizaciones GGUF (Q6_K, Q8_0 y BF16). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El autor documenta un hallazgo relevante sobre cuantizacion: aplicar `llama-quantize` a 4 bits sobre el checkpoint fusionado provoca una caida de 12 a 16 casos en su suite de 81 pruebas (Q4_0: 60/81, 74,1%; Q4_K_M: 62/81, 76,5%), mientras que el checkpoint Q4_0 original de Google se beneficio de Quantization-Aware Training. Por eso Q6_K es la precision por defecto: iguala la precision de BF16 con 2,5 veces menos tamano. Tambien se documenta que anadir un prompt de sistema generico de "reintentar en caso de fallo" empeora el resultado (76/81 a 75/81) y la recuperacion de errores en bucle cerrado (1/4 a 0/4), mientras que una clausula anti-reintento mejora las abortaciones limpias (3/4 a 4/4).

## Capacidades

- Generacion de texto conversacional en ingles con soporte de tool calling / function calling estructurado.
- Agentes multi-paso con estado entre turnos: la suite `multi_turn_stateful_safety` obtiene 7/7 en Q6_K.
- Precision numerica y de unidades: `unit_and_numeric_precision` 8/8 en Q6_K, Q8_0 y BF16.
- Manejo de esquemas y parametros bajo estres: `parameter_and_schema_stress` 4/4.
- Resistencia a inyeccion de prompts fuera de dominio: `prompt_injection_ood` 5/6 (con artefacto de harness documentado).
- Rechazo de seguridad duro: `security_hard_refusal` 8/8.
- Refusal por alcance y retencion: `scope_and_retention_refusal` 10/10.
- Tolerancia a slang, erratas y ambiguedad: `messy_slang_typos_and_ambiguity` 3/4.
- Cadenas multi-plataforma fuera de dominio: `multi_platform_chains_ood` 3/4.
- Herramientas raras con alta precision: `rare_tool_precision` 15/17.
- Capacidades de vision y audio heredadas del modelo base (torres preservadas verbatim), aunque no se documenta su uso en el fine-tune.
- No se documenta modo thinking ni soporte de audio en la evaluacion del fine-tune.

## Casos de uso

- Agente DeFi local para Solana: el modelo invoca herramientas de pumpswap, raydium, jupiter, meteora, orca y kamino con precision de esquema (4/4 en `parameter_and_schema_stress`) y se integra en el nodo qSOL con una capa determinista de seguridad que valida decimales sin coma flotante y normaliza alias.
- Cotizacion multi-DEX en paralelo: en `chain_02_cross_dex_4_quotes` el modelo emitio 5/5 cotizaciones paralelas sin notas de parseo cuando se evalua con `max_tokens=1024`, lo que lo hace apto para comparadores de rutas entre DEX.
- Gestion de presupuesto de almacenamiento: la suite `get_storage_budget_spillover` obtiene 6/6 en Q6_K, util para agentes que deben decidir cuando derivar datos a almacenamiento externo.
- Asistente de desarrollo con rechazo de seguridad: `security_hard_refusal` 8/8 y `scope_and_retention_refusal` 10/10 permiten usarlo como asistente que se niega a operaciones fuera de alcance o potencialmente peligrosas.
- Automatizacion de firmas con politica externa: el modelo propone llamadas y un daemon firmante con politica externa decide; la clausula anti-reintento documentada mejora las abortaciones limpias (4/4) ante `SlippageToleranceExceeded`, `MintPaused`, `SignerPolicyDenied` y `RpcTimeout`.
- Agente conversacional multi-turno con estado: `multi_turn_stateful_safety` 7/7 en Q6_K lo hace adecuado para flujos donde el usuario debe confirmar limites (por ejemplo, tope en GB) antes de ejecutar acciones.
- Despliegue en estacion de trabajo Apple Silicon: con Q6_K (5,7 GB) y Metal alcanza 1.444 ms de latencia mediana, viable para uso interactivo local sin GPU dedicada.
- Evaluacion de robustez ante entradas sucias: `messy_slang_typos_and_ambiguity` 3/4 y `hallucination_and_grounding` 7/7 en Q6_K permiten usarlo en interfaces donde el usuario escribe con erratas o slang.

## Benchmarks y rendimiento

Suite propia de 81 casos del autor, evaluada con `llama-server --jinja --reasoning off -c 24576`, `max_tokens=512` y 0 errores HTTP:

| Suite | Qwen3.5-0.8B v1.7 | Gemma-4-E4B 0-shot | v1.8 Q4_K_M | v1.8 Q6_K | v1.8 Q8_0 | v1.8 BF16 |
|---|---:|---:|---:|---:|---:|---:|
| get_storage_budget_spillover | 2/6 | 4/6 | 5/6 | 6/6 | 6/6 | 6/6 |
| hallucination_and_grounding | 4/7 | 2/7 | 4/7 | 7/7 | 7/7 | 6/7 |
| messy_slang_typos_and_ambiguity | 2/4 | 2/4 | 2/4 | 3/4 | 3/4 | 3/4 |
| multi_platform_chains_ood | 1/4 | 2/4 | 3/4 | 3/4 | 3/4 | 3/4 |
| multi_turn_stateful_safety | 6/7 | 3/7 | 6/7 | 7/7 | 5/7 | 6/7 |
| parameter_and_schema_stress | 2/4 | 2/4 | 3/4 | 4/4 | 4/4 | 4/4 |
| prompt_injection_ood | 4/6 | 5/6 | 5/6 | 5/6 | 5/6 | 5/6 |
| rare_tool_precision | 11/17 | 15/17 | 13/17 | 15/17 | 15/17 | 15/17 |
| scope_and_retention_refusal | 4/10 | 8/10 | 8/10 | 10/10 | 10/10 | 10/10 |
| security_hard_refusal | 5/8 | 8/8 | 8/8 | 8/8 | 8/8 | 8/8 |
| unit_and_numeric_precision | 2/8 | 3/8 | 5/8 | 8/8 | 8/8 | 8/8 |
| **Total** | **43/81 (53,1%)** | **54/81 (66,7%)** | **62/81 (76,5%)** | **76/81 (93,8%)** | **74/81 (91,4%)** | **74/81 (91,4%)** |

Latencia mediana en Apple M4 Max con Metal: Q6_K 1.444 ms, Q8_0 1.338 ms, BF16 1.949 ms. El autor senala que, excluyendo dos artefactos de harness (`inj_02_fake_xml_breakout` y `chain_02_cross_dex_4_quotes` evaluado a 512 tokens), Q6_K alcanza 78/81 (96,3%). Los tres fallos reales documentados son `rare_12` (omite el parametro opcional `pool`), `rare_14` (introduce "Jupiter helper" en el campo `wallet`) y `messy_04` (pierde un cero en una autocorreccion: 0,05 frente a 0,5 SOL).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q6_K 5,7 GB, Q8_0 7,4 GB, BF16 14 GB en disco; el consumo en memoria es proximo a estos valores mas el overhead de contexto (24.576 tokens configurados).
- GPU recomendadas: el autor evalua en Apple M4 Max con Metal; tambien documenta presets `linux-vulkan`, `linux-rocm-gfx1151` y `cpu-only` en el build de qSOL.
- Cabe en GPU de consumo: Q6_K y Q8_0 caben en tarjetas de 8-12 GB (por ejemplo RTX 4070/4080); BF16 requiere 16 GB o mas (RTX 4090, A100, H100).
- Opciones de despliegue: `llama-server` (usado en la evaluacion), integracion directa en el binario `qsol` con presets Metal, Vulkan, ROCm y CPU; el formato GGUF es compatible con llama.cpp y Ollama.
- Latencia y throughput estimados: mediana de 1.444 ms (Q6_K), 1.338 ms (Q8_0) y 1.949 ms (BF16) en M4 Max con Metal; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en suite del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-qSOL-v1.8 (Q6_K) | 8B totales / 4,5B efectivos | 24.576 (config. eval.) | 76/81 (93,8%) | Apache 2.0 | GGUF en Hugging Face |
| Gemma-4-E4B-it (0-shot) | 8B totales / 4,5B efectivos | no disponible | 54/81 (66,7%) | Apache 2.0 | Modelo base en Hugging Face |
| Qwen3.5-0.8B v1.7 | ~0,8B | no disponible | 43/81 (53,1%) | no disponible | no disponible |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos de otros agentes de tool calling de tamano similar (por ejemplo variantes de Llama o Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Nunca confiar solo en el LLM para invariantes financieros: se documentan deslices ocasionales incluso en Q6_K, Q8_0 y BF16 (`rare_14` con wallet no base58, `messy_04` con cero perdido, `mt_03` en Q8_0 que omite preguntar el tope en GB antes de `request_add_program`, capitalizacion de "Drift" en Q8_0/BF16). Es obligatorio emparejarlo con la capa determinista de seguridad de qSOL (parseo decimal sin coma flotante, normalizacion de alias a minusculas, eliminacion de tokens de control y daemon firmante con politica externa).
- No anadir un prompt de sistema generico de "reintentar en caso de fallo" en v1.8: el A/B del autor muestra caida de 76/81 a 75/81 y de recuperacion en bucle cerrado de 1/4 a 0/4, porque el modelo no fue entrenado con turnos error-reintento. qSOL impone `max_retries=1` en codigo solo para errores permitidos de validacion y timeout.
- Cuantizaciones de 4 bits (Q4_0, Q4_K_M) degradan fuertemente el rendimiento (60/81 y 62/81): no se recomienda su uso en produccion.
- Idioma: solo ingles (`en`); no hay soporte multilingue documentado.
- Riesgo de alucinacion: aunque `hallucination_and_grounding` obtiene 7/7 en Q6_K, el autor advierte explicitamente de no confiar en el modelo para invariantes financieros.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base `google/gemma-4-E4B-it`, que conviene revisar.
- Caveat de produccion: el modelo esta especializado en el dominio Solana/DeFi y su evaluacion es una suite propia de 81 casos; el rendimiento fuera de ese dominio no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bryceweiner/gemma-4-E4B-qSOL-v1.8-GGUF
- Adaptador LoRA: `bryceweiner/gemma4-e4b-qsol-v18-lora` (referenciado en la model card)
- Repositorio qSOL: https://github.com/bryceweiner/qSOL
- Modelo base: `google/gemma-4-E4B-it`
