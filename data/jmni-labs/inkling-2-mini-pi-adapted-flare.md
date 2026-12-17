# JMNI-Labs/Inkling-2-Mini-pi-adapted-FLARE

## Resumen

Inkling-2-Mini-pi-adapted-FLARE es un paquete de inferencia preparado por JMNI-Labs para servir el modelo multimodal `thinkingmachines/Inkling-2-Mini` con un LoRA de agente de codigo (`harness-hub/Inkling-2-Mini-pi-adapted`, r=32, alpha=64, scale=2.0) ya fusionado en los pesos, y un drafter de difusion por bloques de 5 capas (`incoai/Inkling-2-Mini-DFlash2`) que genera 7 tokens de borrador por ronda. El paquete esta optimizado para ejecutarse en una unica NVIDIA RTX 5090 (GB202, SM120, 32 GiB de VRAM) mediante el runtime Flare de NVIDIA (hyperflare-inference).

El modelo base es un transformer con arquitectura MoE y mecanismo de bucle (looped-transformer), con soporte de entrada imagen-texto. El paquete FLARE preserva la precision del checkpoint original (BF16 en `lm_head`, MXFP8 en las capas L20-23 y expertos NVFP4), usa cache KV en formato NVFP4 `4o6k` y decodificacion especulativa con DFlash2. El peso descargado ronda los 20 GB, con 18,6 GiB de pesos en memoria y 21,02 GiB cargados, y soporta hasta 1M de tokens de contexto.

Su relevancia actual radica en que demuestra un despliegue de alta concurrencia (C=16) y contexto extremo (hasta 917.504 tokens KV) sobre hardware de consumo (una sola RTX 5090), con throughput agregado de hasta 1.590 tok/s a contexto cero, lo que lo hace atractivo para agentes de codigo y pipelines de razonamiento de larga duracion en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped-transformer) y atencion relativa 4D-TMA; multimodal imagen-texto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (917.504 tokens KV en cache NVFP4 `4o6k`) |
| Tipos de cuantizacion | BF16 (`lm_head`), MXFP8 (capas L20-23 y `--online-mxfp8`), NVFP4 (expertos y cache KV `4o6k`), cuantizacion NVFP4 del drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete Flare (pesos cuantizados mixtos BF16/MXFP8/NVFP4); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` emplea una arquitectura MoE con mecanismo de bucle (looped-transformer), segun las etiquetas del repositorio. El paquete FLARE anade sobre el checkpoint original un LoRA de agente de codigo fusionado (`harness-hub/Inkling-2-Mini-pi-adapted`, r=32, alpha=64, scale=2.0, 96 proyecciones de atencion fusionadas, 1.148 tensores sin tocar), con un delta relativo L2 maximo de 0,002017 y medio de 0,001525. El detalle completo de la fusion esta en `pi_merge_receipt.json`.

La innovacion tecnica principal es el stack de inferencia: kernel `b12x.moe.situ_moe` con escalas CSF inline sin perdida, atencion relativa 4D-TMA para SM120, decodificacion QKV con Tensor-Core Split-K, `VecResidualMixKernel`, commit de verificacion por lotes y poda de cubins. La decodificacion especulativa usa el drafter DFlash2 de IncoAI (5 capas de difusion por bloques, 7 tokens de borrador por ronda, con cuantizacion NVFP4 del drafter). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (streaming reasoning verificado en la suite de pruebas).
- Generacion de codigo y tareas de agente de codigo (LoRA pi-adapted fusionado).
- Matematicas: 30/30 en MATH20/HARD10 y 190/200 (95,0%) en GSM8K emparejado.
- Vision: entrada imagen-texto, hasta 4 imagenes simultaneas en la configuracion C16.
- Tool calling / function calling: verificado en la suite Flare Server & Vision.
- Razonamiento multi-paso y agentes: soporte de prefijos reutilizables y contexto de hasta 1M tokens.
- Capacidad multilingue: no disponible (idiomas no declarados).
- Recuperacion de aguja en pajar (Needle-in-a-Haystack) hasta 766K tokens, 21/21 PASS.
- Aislamiento entre sesiones concurrentes: 8/8 PASS a C=8, sin fugas.

## Casos de uso

- Agentes de codigo locales: el LoRA pi-adapted esta disenado para tareas de agente de programacion; con 505 tok/s medianos en modo Coding Peak (C=1) y soporte de tool calling, puede ejecutar bucles de edicion y verificacion de codigo en una estacion de trabajo con una RTX 5090.
- Analisis de repositorios de gran tamano: con 1M de contexto y 917.504 tokens KV, el modelo puede ingerir repositorios completos o documentacion extensa y responder preguntas con recuperacion exacta verificada hasta 766K tokens.
- Atencion al cliente automatizada multisesion: el servidor Flare soporta `max_concurrency=16` con 8/8 PASS en aislamiento de sesiones a C=8, lo que permite atender conversaciones concurrentes sin fugas de contexto entre clientes.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y la reutilizacion de prefijos permiten integrar el modelo como paso de revision o generacion de parches con baja latencia de prefill (TTFT de 0,50 s a 8K y 1,51 s a 32K).
- Razonamiento matematico y verificacion: con 95% en GSM8K y 100% en MATH20/HARD10 en modo greedy, es adecuado para tareas de resolucion de problemas con verificacion exacta en entornos educativos o de auditoria.
- Procesamiento de documentos con imagenes: la pipeline image-text-to-text con hasta 4 imagenes permite extraer informacion de capturas, diagramas o formularios combinados con texto largo.
- Asistentes de investigacion con contexto largo: la recuperacion exacta hasta 766K tokens lo hace util para resumir y consultar corpus extensos sin recuperacion externa.

## Benchmarks y rendimiento

Rendimiento medido en una RTX 5090 (32 GiB, SM120) con LIL Bench v0.8.0, `temperature=1`, `duration=20s`, `max_tokens=2048`, 917.504 tokens KV via `nvfp4_4o6k`.

Throughput agregado de decodificacion (tok/s):

| Contexto \ Concurrencia | C=1 | C=4 | C=8 | C=16 |
|---|---:|---:|---:|---:|
| 0 | 258,6 | 678,7 | 1.068,4 | 1.590,0 |
| 8k | 267,9 | 669,1 | 1.061,5 | 1.507,3 |
| 32k | 252,7 | 639,9 | 994,2 | 1.385,4 |

Coding Peak (`--coding-peak`, 5/5 ejecuciones C=1): mediana 505,2 tok/s, media 504,9, maximo 530,4, minimo 481,9, 0 ejecuciones CJK.

Prefill (Scout Requests):

| Contexto | Tokens | TTFT (s) | Prefill cliente (tok/s) |
|---|---:|---:|---:|
| 8k | 8.191 | 0,50 | 16.298 (abbench warm 23.400) |
| 32k | 32.291 | 1,51 | 21.436 (abbench warm 22.916) |
| 64k | 64.433 | 3,16 | 20.418 |

Calidad:

| Prueba | Resultado | Notas |
|---|---|---|
| GSM8K emparejado (200 items, t=0,0, C=16, seed=42) | 190/200 (95,0%) | +1,5 pp vs control FP8 KV (187/200); 2.033,8 tok/s agregados |
| MATH20 / HARD10 | 30/30 (100%) | Verificacion exacta greedy |
| Needle-in-a-Haystack (8K-766K, profundidades 10/50/90%) | 21/21 PASS | Recuperacion exacta hasta 766K |
| Aislamiento cross-talk (C=8) | 8/8 PASS | 0 fugas |
| Suite Flare Server & Vision | 5/5 PASS | Concurrencia, streaming reasoning, reutilizacion de prefijo, tool use, vision |
| LIL Bench 0.8.0 Loop & Error Guard | 0 bucles / 0 errores / 0 CJK | 12 celdas sostenidas + 5 Coding Peak |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM: 18,6 GiB de pesos en disco/memoria, 21,02 GiB cargados, 9,77 GiB para 917.504 tokens KV (7.168 paginas, 63 slots de snapshot compartidos). Total operativo alrededor de 31 GiB en la configuracion C16.
- GPU recomendada: 1x NVIDIA RTX 5090 (GB202, SM120, 32 GiB) es el objetivo declarado; no se documenta soporte en otras GPU.
- No cabe en GPU de consumo de gama inferior (24 GiB o menos) segun los requisitos de memoria indicados.
- Despliegue: runtime Flare (`flare run JMNI-Labs/Inkling-2-Mini-pi-adapted-FLARE --revision gb202-tp1 --host 0.0.0.0 --port 8000`), con verificacion de firma del publicador JMNI-Labs. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: cold start de 5,35 s; TTFT de 0,50 s a 8K, 1,51 s a 32K y 3,16 s a 64K; decodificacion de 258,6 tok/s a C=1 y 1.590 tok/s a C=16 en contexto cero.
- Capacidad configurada: `token_capacity=128`, `graph_budget=64`, chunk de prefill de 8.192, 4 imagenes, `max_concurrency=16`.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. El paquete solo reporta comparaciones internas (control FP8 KV: 187/200 vs 190/200 en GSM8K). No se indican alternativas comparables con parametros, contexto o licencia verificables.

## Limitaciones y advertencias

- El despliegue esta atado a hardware NVIDIA GB202/SM120 (RTX 5090); no se documenta compatibilidad con otras arquitecturas GPU.
- El runtime Flare requiere verificacion de firma del publicador JMNI-Labs; en scripts no interactivos es necesario pasar `--dangerously-accept-publisher` y `--dangerously-approve-key`, lo que implica confiar en la clave publicada.
- Los benchmarks de calidad publicados son limitados (GSM8K, MATH20/HARD10, Needle-in-a-Haystack) y no incluyen evaluaciones academicas estandar como MMLU o HumanEval.
- Los idiomas soportados no estan declarados; no hay garantia de rendimiento multilingue fuera del ingles.
- El modelo base es un looped-transformer con decodificacion especulativa; los resultados de "0 bucles" se refieren a la guarda del benchmark LIL, no a una garantia absoluta en produccion.
- El LoRA fusionado modifica 96 proyecciones de atencion; el efecto sobre capacidades fuera del dominio de agente de codigo no esta cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero el paquete depende de componentes de terceros (Inkling-2-Mini, DFlash2 de IncoAI) cuyas condiciones deben verificarse por separado.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El repo tiene 12 descargas y 0 likes; es un artefacto reciente (creado en diciembre de 2026) sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Inkling-2-Mini-pi-adapted-FLARE
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador LoRA fusionado: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime Flare (hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
