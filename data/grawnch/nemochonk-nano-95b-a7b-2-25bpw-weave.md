# Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave

## Resumen

NemoChonk-Nano-95B-A7B-2.25bpw-Weave es una cuantizacion de muy bajo peso (2,25 bits por peso en promedio) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, tambien conocido como Mistral 5 Nano. Lo publica el usuario Grawnch bajo el formato propietario Weave WV-v8.0, disenado para comprimir un modelo MoE de 95.000 millones de parametros totales y 7.000 millones activos hasta un tamano de checkpoint de 30,44 GiB, de modo que quepa en GPU de consumo de 32 GB (RTX 5090) o en Apple Silicon de 36-48 GB.

La relevancia de esta ficha radica en que demuestra que un MoE multimodal de 95B puede ejecutarse con 29,16 GiB de VRAM pico sin offload de expertos, combinando QTIP-V2 de 2,2507 bpw para los expertos enrutados, NVFP4 para la espina dorsal hibrida y una torre de vision SWZ8_G32. El autor reporta 135,98 tok/s en decodificacion cruda y 196,31 tok/s con prediccion multi-token (MTP) de profundidad 3 en una RTX PRO 6000 (sm_120a).

El modelo base emplea una arquitectura hibrida con Gated DeltaProduct, Sparse MQA, MoE Shortcut de 512 expertos y residuales anchos (num_residuals=3), con soporte para 12 idiomas y entrada imagen-texto. La licencia es la mistral-5-ecosystem-open-weight-license, que impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaProduct + Sparse MQA + MoE Shortcut (512 expertos, top-10) + residuales anchos (num_residuals=3) + torre de vision |
| Parametros totales | 95B (modelo base) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | No disponible explicitamente; el autor mide con KV Q8 de 8192 tokens |
| Tipos de cuantizacion | QTIP-V2 (V2_IRW8x4_S2, L=16, 2,2507 bpw), NVFP4, SWZ8_G32 (vision), BF16 (embeddings), Q8 (KV cache) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (43 shards) + params.json + tekken.json + wv_manifest.json; runtime custom (wv_runtime) |
| Tamano en disco | 30,44 GiB |
| VRAM pico medida | 29,16 GiB (n_cold_in_ram=0, 8K Q8 KV, MTP profundidad 3) |
| Modalidad | image-text-to-text (multimodal) |
| Aceleracion | CUDA (sm_120a Blackwell), Vulkan, Metal, Apple Silicon |

## Arquitectura y entrenamiento

El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, es un transformer hibrido que combina capas de atencion Sparse MQA con un mecanismo de estado recurrente Gated DeltaProduct (GDP) de rango 3 con transformaciones de Householder. El bloque MoE Shortcut cuenta con 512 expertos y enrutamiento top-10, con 29 bloques MoE, y usa residuales anchos con num_residuals=3. La torre de vision procesa imagenes y las proyecta al espacio de tokens de texto.

La cuantizacion Weave WV-v8.0 aplica una PTQ de paso cero ponderada por Fisher, con seleccion de precision mixta guiada por una validacion ciega de 10 dominios mas 6 dominios OOD. Los expertos enrutados se almacenan en QTIP-V2 con 2,2507 bpw y 0 B de SMEM (SWAR), la espina dorsal (GDP, DSA, FFN compartida y densa, lm_head) en NVFP4 con logits y routers en FP32/BF16 sin perdida, y la torre de vision en SWZ8_G32 (~8,5 bpw) con carga perezosa. Se incluye un drafter MTP nativo de profundidad 3 (mtp_layer_00.safetensors) en QTIP-V2 2,00 bpw, y un drafter especulativo adicional IsoWreath-Parallel (isowreath_par/, requiere wv_runtime >= v1.5.39).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en 12 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi).
- Generacion de codigo en Python, TypeScript, SQL, C++ y Rust, con evaluacion especifica por dominio en la model card.
- Razonamiento matematico y de sentido comun (dominio Math & Reasoning evaluado).
- Capacidades multimodales de imagen a texto: la torre de vision SWZ8_G32 procesa imagenes en turnos con imagen y se libera tras la codificacion.
- Soporte de JSON y tool-call, con un dominio especifico evaluado (JSON / Tool-Call) donde la cuantizacion mejora la perplejidad frente al profesor.
- Prediccion multi-token (MTP) nativa de profundidad 3 para decodificacion especulativa, con acuerdo de cable del 76,81% en MTP de profundidad 1.
- Compatibilidad con runtime custom (wv_runtime) en CUDA Blackwell (sm_120a), Vulkan, Metal y Apple Silicon.
- No se mencionan capacidades de audio, modo thinking explicito ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente multimodal en estacion de trabajo local: con 29,16 GiB de VRAM pico cabe en una RTX 5090 de 32 GB o en Apple Silicon de 36-48 GB, permitiendo conversaciones con imagenes y texto sin depender de la nube.
- Generacion de codigo asistida en IDE: el modelo cubre Python, TypeScript, SQL, C++ y Rust con perdida de perplejidad contenida (+4,52% en Python, +7,65% en C++, +13,98% en Rust), adecuado para autocompletado y refactorizacion local.
- Razonamiento matematico y analisis tecnico: el dominio Math & Reasoning mantiene un +8,32% de perplejidad frente al profesor con Top-5 del 99,34%, util para resolver problemas paso a paso en entornos sin conexion.
- Atencion al cliente multilingue: el soporte de 12 idiomas y la ventana de 8192 tokens con KV Q8 permiten conversaciones multi-turno con historial largo en espanol, frances, aleman, japones, chino, arabe o hindi.
- Generacion de tool calls y JSON estructurado: el dominio JSON / Tool-Call mejora la perplejidad un 10,36% respecto al profesor (Top-1 91,37%), lo que lo hace apto para pipelines de function calling en agentes.
- Analisis de documentos con imagenes: la torre de vision permite extraer informacion de capturas, diagramas o formularios en un flujo image-text-to-text, con carga perezosa que libera VRAM tras la codificacion.
- Despliegue en Apple Silicon para investigacion: el soporte Metal y Apple Silicon de 36-48 GB permite ejecutar el modelo en Mac Studio o MacBook Pro de gama alta para experimentacion sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion extrema: el modelo sirve como referencia reproducible de PTQ Fisher-weighted a 2,25 bpw con metricas KLD, PPL y Top-k por dominio frente al profesor.

## Benchmarks y rendimiento

Evaluacion medida desde los shards safetensors frente a los logits del profesor nativo en 40.920 posiciones retenidas (4 dominios core + 6 dominios OOD):

| Dominio | PPL profesor | PPL WV-v8.0 | KLD (ΔPPL%) | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|
| Python Code | 3,1577 | 3,3005 | 0,0622 (+4,52%) | 88,66% | 98,48% |
| TypeScript / SQL | 1,9850 | 2,1003 | 0,0625 (+5,81%) | 93,82% | 99,58% |
| Math & Reasoning | 2,0880 | 2,2618 | 0,0976 (+8,32%) | 90,76% | 99,34% |
| Multilingual Prose (DE/ES/FR/JA) | 6,2395 | 6,9691 | 0,1069 (+11,69%) | 85,26% | 98,90% |
| Chinese Prose (zh) | 7,6440 | 8,7535 | 0,1194 (+14,52%) | 84,70% | 99,10% |
| WikiText-2 Test | 8,2867 | 9,5156 | 0,1221 (+14,83%) | 83,58% | 98,92% |
| C++ Code | 2,6627 | 2,8664 | 0,1255 (+7,65%) | 90,18% | 98,90% |
| C4 Validation | 10,9274 | 12,4649 | 0,1305 (+14,07%) | 81,97% | 98,92% |
| Rust Code | 2,7574 | 3,1430 | 0,1621 (+13,98%) | 87,39% | 98,41% |
| JSON / Tool-Call | 1,9945 | 1,7878 | 0,3794 (-10,36%) | 91,37% | 97,85% |
| CORE-4 Mean | 4,9431 | 5,4549 | 0,1031 (+10,35%) | 86,24% | 98,92% |
| OOD-6 Mean | 3,3393 | 3,5681 | 0,1593 (+6,85%) | 88,79% | 98,79% |
| ALL-10 Overall Mean | 3,9065 | 4,2284 | 0,1368 (+8,24%) | 87,77% | 98,84% |

Rendimiento medido en RTX PRO 6000 (sm_120a):

| Metrica | Valor |
|---|---|
| Decodificacion B=1 CUDA Graph | 135,98 tok/s |
| Decodificacion con MTP profundidad 3 | 196,31 tok/s (1,44x, 2,60 tok/step) |
| Prefill PF-2048 | 1.698,9 tok/s |
| Prefill PF-8192 | 1.649,4 tok/s |
| Acuerdo MTP profundidad 1 | 76,81% (53/69) |
| Vision VQA smoke check | PASS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM pico de inferencia: 29,16 GiB con n_cold_in_ram=0, KV Q8 de 8192 tokens, estados GDP y MTP de profundidad 3; 27,66 GiB si se usa --embed-in-ram.
- Presupuesto objetivo: <= 29,50 GiB con 0% de offload de expertos.
- GPU recomendadas: RTX PRO 6000 (sm_120a) verificada; RTX 5090 de 32 GB como objetivo de consumo; Apple Silicon de 36-48 GB.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB y en Apple Silicon de 36-48 GB; no cabe en GPUs de 24 GB (existe la variante 1,74bpw-Weave para 24 GB).
- Opciones de despliegue: runtime custom wv_runtime (CUDA sm_120a, Vulkan, Metal); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 135,98 tok/s crudos y 196,31 tok/s con MTP en RTX PRO 6000; prefill de 1.698,9 tok/s (PF-2048) y 1.649,4 tok/s (PF-8192).
- Almacenamiento: 30,44 GiB en disco (43 shards safetensors + JSONs); la torre de vision ocupa 1,65 GiB con carga perezosa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave | 95B totales / 7B activos | No disponible (medido a 8K) | 29,16 GiB VRAM, 135,98-196,31 tok/s en RTX PRO 6000 | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime custom |
| Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave | 95B totales / 7B activos | No disponible | Tier de 24 GB VRAM | mistral-5-ecosystem-open-weight-license | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | Modelo profesor sin cuantizar | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: +8,24% de perplejidad media en ALL-10, con mayor impacto en C4 (+14,07%), WikiText-2 (+14,83%) y chino (+14,52%); solo JSON / Tool-Call mejora (-10,36%).
- Riesgo de alucinacion no cuantificado en la model card; la perdida de fidelidad frente al profesor en dominios de prosa y codigo Rust sugiere mayor riesgo en generacion abierta.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- El formato Weave WV-v8.0 y el runtime wv_runtime son propietarios: no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La aceleracion verificada se limita a Blackwell sm_120a (RTX PRO 6000); el rendimiento en Vulkan, Metal y Apple Silicon no esta cuantificado en la informacion disponible.
- La longitud de contexto no se declara explicitamente; las mediciones usan 8192 tokens con KV Q8, y no hay datos sobre ventanas mayores.
- El modelo es multimodal con torre de vision en carga perezosa; el comportamiento en tareas visuales complejas solo se valida con un smoke check VQA, no con benchmarks completos.
- El repo tiene 54 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es escasa.
- La model card cita un drafter IsoWreath-Parallel que requiere wv_runtime >= v1.5.39; la compatibilidad con versiones anteriores del runtime no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante de 24 GB (1,74bpw): https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave
- Licencia: LICENSE.md en el repositorio de Hugging Face del modelo
