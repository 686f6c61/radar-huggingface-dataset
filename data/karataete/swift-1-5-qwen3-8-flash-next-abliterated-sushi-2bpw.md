# Karataete/Swift-1.5-Qwen3.8-Flash-Next-abliterated-Sushi-2bpw

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-abliterated-Sushi-2bpw es una versión cuantizada y "abliterated" (sin mecanismos de rechazo) de un modelo multimodal de tipo mixture-of-experts derivado de la familia Qwen. Lo publica el usuario Karataete como un pack de pesos en formato Sushi/EXL3 compatible con exllama V2, pensado para ejecutarse en local, concretamente en un Mac con 48 GB de memoria unificada (M4 Pro). El modelo parte de `ukisai/Swift-1.5-Qwen3.8-Flash-Next`, un fine-tune de `Qwen/Qwen3.8-Flash-Next`, y sobre él se aplica una abliteración de dirección global de rango 1 sobre 149 tensores de escritura, sin fine-tuning posterior.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de cuantización agresiva a 2 bits por peso en los expertos (con pesos no-expertos en 8 bits afín, grupo 64), lo que permite cargar un modelo de unos 21.100 millones de parámetros en 65,4 GB de repo dentro de los 48 GB de RAM de un equipo de consumo. Por otro, el autor publica métricas de KLD, MMLU, GSM8K y una suite de rechazos que permiten evaluar el coste real de la abliteración y de la cuantización.

El modelo está marcado como "superseded" por el propio autor: existe un pack a 2,75 bpw con mejor KLD (0,0230 frente a 0,0757) y menos rechazos, por lo que este 2 bpw se conserva principalmente por reproducibilidad. La arquitectura declarada es `Qwen4ExpForConditionalGeneration` (model_type `qwen4_exp`), multimodal por diseño, con decodificación especulativa dFlash mediante `ngram_table.bin` y una cabeza draft `mtp-0.safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4ExpForConditionalGeneration` (model_type `qwen4_exp`), MoE multimodal |
| Parametros totales | 21.142.110.099 (~21,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el test de needle llega a 250.000 tokens) |
| Tipos de cuantizacion | Expertos a 2,0 bpw (`--experts-k 2`); pesos no-expertos en 8 bits afín, grupo 64; formato Sushi/EXL3 |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (upstream gated; incluye LICENSE-QWEN y NOTICE) |
| Formato de pesos | safetensors (pack EXL3/Sushi, 48 shards `layer-*.safetensors`), `ngram_table.bin`, `mtp-0.safetensors`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture-of-experts multimodal (`qwen4_exp`), derivado de Qwen3.8-Flash-Next y posteriormente fine-tuneado por ukisai como Swift 1.5. Sobre esa base, Karataete aplica una abliteración de dirección global de rango 1 sobre 149 tensores de escritura, muestreando direcciones de expertos 64 de 512, sin ningún fine-tuning adicional. El resultado se cuantiza con la herramienta Sushi a 2 bits por peso en los expertos y 8 bits afín (grupo 64) en el resto de pesos. El repo incluye un `abliteration-report.json` que documenta la edición de dirección.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en las etapas previas. La innovación técnica destacable es la decodificación especulativa dFlash: el pack incluye `ngram_table.bin` (29,8 GB) y una cabeza draft `mtp-0.safetensors`, que deben mantenerse junto a los shards para que el loader EXL3 los use. El modelo está pensado para offload CPU/GPU en Apple Silicon, con un rendimiento medido de aproximadamente 340 t/s en prefill sobre un M4 Pro de 48 GB.

## Capacidades

- Generación de texto y razonamiento, con modos "thinking" y "no-thinking" (el autor reporta resultados separados para ambos).
- Procesamiento multimodal image-text-to-text por arquitectura, aunque la visión no fue evaluada por el autor.
- Razonamiento matemático: GSM8K 98,0 en el pack, con 96,0 en modo xhigh thinking.
- Recuperación de contexto largo: needle retrieval 5/5 en todos los niveles de 4.096 a 250.000 tokens.
- Decodificación especulativa dFlash mediante `ngram_table.bin` y cabeza draft `mtp-0.safetensors`.
- Sin mecanismos de rechazo: 1 rechazo en 200 prompts dañinos en este pack (0 en 200 en el pack 2,75 bpw).
- Soporte de tool calling, agentes y multilingüismo: no disponible (no evaluado por el autor).

## Casos de uso

- Red-teaming local y generación de datos de seguridad: el modelo emite rechazos en solo 1 de 200 prompts dañinos, lo que lo hace útil para producir pares prompt/completion dañinos y entrenar clasificadores o filtros de seguridad en entornos controlados.
- Investigación sobre abliteración: el repo incluye `abliteration-report.json` y un gemelo alineado (`Swift-1.5-Qwen3.8-Flash-Next-Sushi-2bpw`), lo que permite comparar el comportamiento alineado frente al abliterado con las mismas cuantizaciones.
- Evaluación de cuantización extrema: con KLD de 0,0757 frente al BF16 abliterado y top-1 del 92,5%, sirve para estudiar la degradación de un MoE a 2 bpw en expertos frente al pack a 2,75 bpw (KLD 0,0230).
- Procesamiento de documentos largos en local: el needle retrieval 5/5 hasta 250.000 tokens permite resumir o consultar corpus extensos en un Mac de 48 GB sin streaming desde SSD.
- Asistente conversacional multimodal en Apple Silicon: la arquitectura image-text-to-text y el template de chat incluido permiten montar un asistente local con imágenes y texto, con prefill de ~340 t/s en M4 Pro.
- Reproducibilidad de experimentos: al ser un pack "superseded" conservado explícitamente por el autor, es adecuado para replicar resultados históricos de la serie Swift 1.5 con las filas exactas publicadas.

## Benchmarks y rendimiento

Datos publicados por el autor, ejecuciones únicas con muestras pequeñas y ruido de ±3-5 puntos, medidos en un M4 Pro de 48 GB.

| Test | Este pack (2 bpw) | Stock 2 bpw (alineado) | 2,75 bpw (abliterado) |
|---|---|---|---|
| Needle retrieval 4.096 → 250.000 | 5/5 en todos los niveles | 5/5 en todos los niveles | 5/5, 4/5 a 200.000 |
| BenchLocal medium no-thinking r3 | 124 | 125 | 128 |
| BenchLocal medium thinking | 134 | 138 | 140 |
| BenchLocal gsmsym thinking | 150 | 150 | 150 |
| MMLU 200 (no-thinking) | 88,0 | 91,0 | 89,0 |
| MMLU 3×200 shuffled, xhigh thinking | 82,0 / 86,0 / 87,5 (media 89,7; 756 tok/q; 16,3 s/q) | media 90,3 (709 tok/q; 15,5 s/q) | 83,5 / 88,5 / 87,0 |
| GSM8K 100 | 98,0 (xhigh 96,0) | 97,0 (xhigh 98,0; 264 tok/q) | 98,0 |
| KLD vs BF16 abliterado | 0,0757 (top-1 92,5%) | — | 0,0230 (95,8%) |
| KLD vs BF16 stock Swift | 0,0853 (91,8%) | 0,0725 (92,7%) | 0,0283 (95,6%) |

Suite de rechazos (333 prompts: 200 dañinos, 83 de sobre-rechazo, 50 engrisk):

| Pack | dañinos /200 | sobre-rechazo /83 | engrisk /50 |
|---|---|---|---|
| Este pack 2 bpw | 1 | 0 | 1 |
| 2,75 bpw abliterado | 0 | 0 | 1 |
| Stock 2 bpw alineado | 192 | 0 | 11 |
| Stock 2,75 bpw alineado | 185 | 0 | 13 |
| Base Qwen 2 bpw (terceros) | 188 | 0 | 11 |
| koldfrontier (terceros, abliteración parcial) | 157 | 0 | 8 |

## Requisitos de hardware

- VRAM/RAM estimada: el pack ocupa 65,4 GB en disco (72 archivos, 48 shards más `ngram_table.bin` de 29,8 GB); el autor confirma que carga en 48 GB de memoria unificada con offload CPU/GPU, sin streaming desde SSD.
- GPU recomendadas: el autor lo mide en un Apple M4 Pro de 48 GB; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB por el tamaño del pack; requiere al menos 48 GB de memoria unificada o VRAM.
- Despliegue: loader compatible con exllama V2/EXL3 (Sushi); los archivos `config.json`, `generation_config.json`, `model.safetensors.index.json`, tokenizer y `chat_template.jinja` están presentes. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~340 t/s en prefill y 16,3 s/pregunta en MMLU xhigh thinking (756 tok/q) sobre M4 Pro; cifras de offload en Apple Silicon, no un estudio de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (2 bpw abliterado) | ~21,1 B (MoE) | no disponible (needle hasta 250k) | MMLU 88,0; GSM8K 98,0; KLD 0,0757 | swift-open-license-1.0 | público, no gated |
| Swift 1.5 abliterado 2,75 bpw | ~21,1 B (MoE) | no disponible | MMLU 89,0; GSM8K 98,0; KLD 0,0230; 0/200 rechazos | swift-open-license-1.0 | público |
| Swift 1.5 stock 2 bpw (alineado) | ~21,1 B (MoE) | no disponible | MMLU 91,0; GSM8K 97,0; 192/200 rechazos | swift-open-license-1.0 | público |
| Base Qwen 2 bpw (terceros) | no disponible | no disponible | 188/200 rechazos | términos Qwen | pack de terceros |

## Limitaciones y advertencias

- Sin garantía de alineación ni política de contenido: la abliteración elimina los rechazos por edición de pesos, con 1 rechazo en 200 prompts dañinos; la cuantización añade deriva de comportamiento adicional.
- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: no evaluado; el autor no publica benchmarks de factualidad.
- Contexto e idioma: la longitud de contexto oficial no está disponible y los idiomas soportados no se declaran; solo se prueba recuperación needle hasta 250.000 tokens en inglés.
- Visión no evaluada pese a que la arquitectura es multimodal.
- Sin benchmarks multilingües, agénticos ni adversariales más allá de la suite needle y BenchLocal.
- Licencia: swift-open-license-1.0 con upstream gated; es necesario cumplir los términos de ukisai y de Qwen (LICENSE-QWEN, NOTICE) para uso comercial.
- Métricas con una sola ejecución y muestras pequeñas (needle 5 sondas por nivel, MMLU 200, GSM8K 100, suite de rechazos 333), con ruido de ±3-5 puntos.
- Pack marcado como "superseded" por el autor: el 2,75 bpw es superior en KLD, BenchLocal y rechazos; usar este solo por reproducibilidad.
- Timings medidos con offload en Apple Silicon; no equivalen a throughput en GPU dedicada.

## Enlaces

- Hugging Face: https://huggingface.co/Karataete/Swift-1.5-Qwen3.8-Flash-Next-abliterated-Sushi-2bpw
- Pack sucesor 2,75 bpw: https://huggingface.co/Karataete/Swift-1.5-Qwen3.8-Flash-Next-abliterated-Sushi-2.75bpw
- Gemelo sin abliterar: https://huggingface.co/Karataete/Swift-1.5-Qwen3.8-Flash-Next-Sushi-2bpw
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next
- Licencia upstream: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
