# gxunda/Qwen4-27B-Upcycle-PLE

## Resumen

Qwen4-27B-Upcycle-PLE es un modelo de lenguaje causal de 27.186.876.416 parámetros (27,25B) publicado por el usuario gxunda en Hugging Face. Se trata de un experimento de "upcycling" construido en dos rondas sobre Qwen/Qwen3.8-27B: la primera ronda produjo el backbone de 26,12B (Qwen4-27B-Upcycle-Dev) y la segunda congela ese backbone y le añade 1,13B de parámetros de Per-Layer Embeddings (PLE) basados en hashing de n-gramas, distribuidos en cuatro capas GatedDeltaNet concretas. El resultado es un modelo denso (no MoE) que combina atención lineal GatedDeltaNet con atención completa GQA en una proporción 3:1, hyper-connections de 4 flujos y una cabeza MTP compartida para decodificación especulativa.

La propuesta técnica es poco habitual: en lugar de escalar parámetros en el FFN o en la atención, el autor inyecta embeddings por capa con hashing multi-cabeza de bigramas y trigramas (SplitMix64 con módulos primos), manteniendo el coste en VRAM muy contenido (2,10 GiB en BF16) para que quepa íntegramente en una sola GPU sin offload a CPU. El modelo se destila sobre 40,96M de tokens de razonamiento con etiquetas think, partiendo de una inicialización de identidad bit a bit exacta en el paso 0.

Es relevante ahora porque demuestra una vía de mejora de modelos existentes sin reentrenar el backbone completo, con métricas de validación medidas (reducción de entropía cruzada de 0,042844 nats atribuible al PLE) y un esquema de rollback especulativo sin pérdida que acelera la decodificación 1,660×. La licencia es Apache 2.0, lo que facilita su experimentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `DenseQwen4ExpForCausalLM` (transformer híbrido: 48 capas GatedDeltaNet de atención lineal + 16 capas GQA de atención completa, intercaladas 3:1; hyper-connections de 4 flujos; PLE con hashing de n-gramas; cabeza MTP compartida) |
| Parámetros totales | 27.186.876.416 (27,25B: 26,12B del backbone ronda 1 + 1,13B de PLE en 4 capas) |
| Parámetros activos | No aplica (modelo denso, `num_experts = 0`) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16; el repo ocupa 108,3 GB) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (50,64 GiB en BF16, 14 shards); requiere `trust_remote_code=True` |
| Capas del backbone | 64 (48 GatedDeltaNet + 16 GQA) |
| PLE | `ple_layer_ids = [13, 25, 37, 53]`, `ngram_size = 3`, `heads_per_ngram = 4` (8 cabezas hasheadas por capa), `ngram_vocab_size_base = 250.000`, `ple_embed_dim = 1024`, `ple_conv_kernel_size = 4` |
| Hyper-connections | `hc_count = 4`, `hc_lowrank = 320` en las 64 capas más el mezclador final |
| FFN SwiGLU denso | `intermediate_size = 14.336` (podado con Wanda y LoRA fusionada en la ronda 1) |
| Cabeza MTP | 1 capa `DenseQwen4ExpMTP` compartida, `mtp_intermediate_size = 17.408`, desenrollada para `k = 1..4` |

## Arquitectura y entrenamiento

El backbone procede de Qwen/Qwen3.8-27B, transformado quirúrgicamente en la ronda 1 (poda Wanda del FFN, fusión de LoRA, conversión a arquitectura híbrida con GatedDeltaNet y GQA intercaladas 3:1, e introducción de hyper-connections de 4 flujos con rango bajo 320). En la ronda 2 se congela ese backbone de 26,12B y se añaden 1,13B de parámetros PLE en las capas 13, 25, 37 y 53, todas ellas GatedDeltaNet. El PLE usa hashing multi-cabeza con módulos primos sobre bigramas y trigramas (SplitMix64), con enmascaramiento de `eos_token_id` consciente de segmentos, gating query-key con RMSNorm por flujo `(1 + w)` y convoluciones causales depthwise dilatadas (`kernel_size = 4`, `dilation = 3`).

El entrenamiento del PLE parte de una identidad bit a bit exacta en el paso 0 (`value_proj = 0`, `conv1d = 0`, de modo que `val_ce_ple_on == val_ce_ple_off == 0.654564`) con gradientes desbloqueados en el paso 1, y se destila sobre 40,96M de tokens de razonamiento con etiquetas think usando KL forward con Top-64 más cola de masa en FP32 y el optimizador `HybridMuonAdamW`. Los datasets declarados son OpenThoughts-114k, NuminaMath-CoT y CodeFeedback-Filtered-Instruction. La cabeza MTP compartida se desenrolla para `k = 1..4` y el sistema de caché `DenseQwen4HybridCache` rastrea estados KV, estados recurrentes y convolucionales de GatedDeltaNet, estados de la convolución corta dilatada del PLE (longitud 9) e historial de tokens n-grama del PLE (longitud 2), rebobinando todo en sitio cuando se rechazan tokens borrador.

## Capacidades

- Generación de texto causal con modo de razonamiento explícito mediante etiquetas think.
- Razonamiento matemático y aritmético (evaluado en GSM8K y MATH-500).
- Generación de código, con entrenamiento declarado sobre CodeFeedback-Filtered-Instruction.
- Decodificación especulativa con MTP compartida desenrollada hasta 4 pasos, con rollback sin pérdida de estados híbridos y PLE.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino.
- Capacidades de visión o audio: no disponibles.
- Inferencia con `trust_remote_code=True` y código personalizado (`custom_code`).

## Casos de uso

- Destilación de razonamiento sobre modelos existentes: el patrón de congelar un backbone y añadir PLE de bajo coste en VRAM sirve como plantilla para equipos que quieran mejorar un modelo base sin reentrenarlo completo; el modelo documenta la progresión de entropía cruzada paso a paso como referencia metodológica.
- Servicio de razonamiento matemático en producción: con un 80,0% en GSM8K y 48,0% en MATH-500 sobre 25 problemas con `max_new_tokens=1536`, es adecuado para asistentes de resolución de problemas aritméticos y algebraicos de dificultad media, siempre con validación adicional.
- Decodificación de baja latencia en una sola GPU: la MTP con 2,720 tokens aceptados por paso y 1,660× de aceleración en TPOT (31,06 ms frente a 51,57 ms) lo hace útil en escenarios interactivos donde la latencia por token es crítica y se dispone de una GPU con suficiente VRAM para los 50,64 GiB en BF16.
- Investigación sobre atención lineal híbrida: la mezcla 3:1 de GatedDeltaNet y GQA con hyper-connections permite estudiar el equilibrio entre coste de contexto y calidad, y comparar el comportamiento de las capas lineales frente a las de atención completa.
- Experimentación con embeddings por capa: el PLE con hashing de n-gramas y rollback de estados convolucionales es un banco de pruebas para investigar representaciones léxicas inyectadas por capa sin aumentar el coste de atención.
- Generación de código asistida en pipelines internos: el entrenamiento sobre CodeFeedback-Filtered-Instruction permite su uso como generador de parches y explicaciones de código en inglés o chino, con revisión humana obligatoria.
- Fine-tuning sobre dominio propio: al estar bajo Apache 2.0 y con backbone congelable, es viable adaptar solo el PLE o añadir LoRA sobre las capas de atención para dominios especializados con presupuesto de cómputo reducido.

## Benchmarks y rendimiento

Resultados publicados en `final_eval_report_ple.json` por el autor:

| Categoría | Métrica | Resultado |
|---|---|---|
| Razonamiento (think) | GSM8K, 25 problemas, `max_new_tokens=1536` | 80,0% (76,0% con tope de 768) |
| Razonamiento (think) | MATH-500, 25 problemas, `max_new_tokens=1536` | 48,0% (32,0% con tope de 768) |
| Razonamiento (think) | Precisión combinada 50 problemas a 1536 tokens | 64,0% (88,0% de cierres de think) |
| MTP (`k=1..4`) | Aceptación condicional k=1 / 2 / 3 / 4 | 67,72% / 73,44% / 64,89% / 68,85% |
| MTP (`k=1..4`) | Aceptación acumulada k=1 / 2 / 3 / 4 | 67,72% / 49,74% / 32,28% / 22,22% |
| MTP (`k=1..4`) | Longitud media aceptada / aceleración TPOT | 2,720 tok/paso / 31,06 ms frente a 51,57 ms (1,660×) |

Validación retenida con etiquetas think (231.281 tokens de asistente, ventanas de 128 × 2048):

| Métrica | Valor |
|---|---|
| CE estudiante con PLE activado | 0,611721 |
| CE profesor Qwen3.8-27B sin podar | 0,702417 |
| ΔCE frente al profesor | −0,090696 |
| Ganancia causal directa del PLE (`CE_ple_off − CE_ple_on`) | +0,042844 nats (0,654564 → 0,611721) |
| Dependencia de las 4 hyper-connections (`CE_hc_off − CE_ple_on`) | +0,011497 nats |
| Acuerdo Top-1 / Top-32 con el profesor | 91,00% / 75,07% |
| Coincidencia greedy del rollback especulativo | 94,34% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 50,64 GiB solo de pesos, más caché KV, estados de GatedDeltaNet y estados del PLE; en la práctica requiere GPUs de 80 GB o superiores para contexto apreciable.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; en configuraciones multi-GPU con tensor parallelism.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en BF16; requeriría cuantización a 4-8 bits que no está documentada en la información disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es el soporte confirmado; vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible y la arquitectura personalizada probablemente exija kernels propios.
- Latencia y throughput: TPOT medido de 31,06 ms con MTP frente a 51,57 ms en decodificación autorregresiva (1,660× de aceleración) en el hardware de evaluación del autor, no especificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-27B-Upcycle-PLE | 27,25B (denso) | No disponible | Apache 2.0 | Hugging Face, 142 descargas | Híbrido GatedDeltaNet/GQA con PLE y MTP |
| Qwen/Qwen3.8-27B (profesor) | 27B (denso) | No disponible | No disponible en la información | Hugging Face | Modelo de referencia del que se destila; CE 0,702417 en la validación del autor |
| gxunda/Qwen4-27B-Upcycle-Dev | 26,12B (denso) | No disponible | No disponible en la información | Hugging Face | Ronda 1 del upcycle, backbone congelado en la ronda 2 |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, linaje y licencia.

## Limitaciones y advertencias

- Modelo experimental de un solo autor, con 142 descargas y 1 like en el momento de la consulta; no hay validación independiente de los resultados.
- Las evaluaciones de GSM8K y MATH-500 se hacen sobre solo 25 problemas cada una, lo que produce intervalos de confianza amplios (un problema equivale a 4 puntos porcentuales).
- El contexto máximo no está documentado; no debe asumirse una ventana larga sin verificarla empíricamente.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y previsiblemente será deficiente.
- Riesgo de alucinación inherente a un modelo de 27B destilado; el 88,0% de cierres de think indica que un 12% de las respuestas no completa el razonamiento estructurado.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código remoto antes de ejecutarlo en producción.
- La decodificación especulativa sin pérdida depende de la implementación de `DenseQwen4HybridCache`; otros runtimes no soportarán el rollback de estados híbridos ni del PLE.
- El soporte de tool calling y de agentes no está documentado; no debe asumirse en integraciones de producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que conviene verificar antes de desplegar.
- El PLE añade estados convolucionales e historial de n-gramas que incrementan la complejidad de la caché y el consumo de memoria en contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gxunda/Qwen4-27B-Upcycle-PLE
- Modelo base de la ronda 1: https://huggingface.co/gxunda/Qwen4-27B-Upcycle-Dev
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
