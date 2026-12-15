# aliasocracy/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Flare-GB10-TP2

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Flare-GB10-TP2 es un núcleo de ejecución precompilado y firmado del runtime Flare de NVIDIA, publicado por el usuario aliasocracy, que empaqueta los pesos cuantizados EXL3 a 2,92 bits por peso (bpw) del modelo multimodal DeepSeek-V4.1-Flash-1214. No es un modelo entrenado desde cero, sino una exportación de inferencia optimizada para dos nodos NVIDIA DGX Spark (GB10, arquitectura SM121, 128 GB de memoria unificada cada uno) conectados mediante ConnectX-7 RoCEv2 en configuración tensor-parallel 2.

El paquete combina los pesos EXL3 (`mul1`, sin expertos a 2,0 bpw) de Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw con las tablas Engram sin cuantizar en FP8 (188,8 GiB) y cinco tensores de metadatos MTP del modelo original deepseek-ai/DeepSeek-V4.1-Flash-1214. Su relevancia radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en hardware de escritorio de gama alta (DGX Spark) con una fidelidad de razonamiento alta (GPQA Diamond del 90,40 % con ventana de 32K tokens) y una ventana de contexto de hasta 1.048.576 tokens.

La arquitectura subyacente es un transformer MoE con atención MLA, capas DSpark MTP y tablas Engram, con soporte de visión multimodal. El núcleo solo es cargable mediante el runtime Flare; no funciona con Transformers, vLLM, SGLang, ExLlamaV3 ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, capas DSpark MTP y tablas Engram; multimodal (visión) |
| Parametros totales | No disponible (pesos cuantizados a 2,92 bpw; 103,4 GiB por rango) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (máximo configurado en el núcleo Flare) |
| Tipos de cuantizacion | EXL3 `mul1` a 2,92 bpw (expertos MoE a 3,0 y 2,5 bpw, MLA/dense a 5,0 bpw, indexers y `lm_head` a 6,0 bpw, MTP a 4,0 bpw, visión en BF16 sin cuantizar, Engram en FP8) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | `safetensors` dentro de un núcleo de runtime Flare precompilado y firmado (`model.safetensors`, `weights/`, `deployments/`, `publisher.json`) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de mezcla de expertos (MoE) con atención MLA (multi-head latent attention), capas DSpark MTP (multi-token prediction) y tablas Engram. La exportación Flare preserva 32 capas MoE a 3,0 bpw, 8 capas MoE intermedias a 2,5 bpw, expertos densos y MLA compartidos a 5,0 bpw, indexers dispersos y `lm_head` a 6,0 bpw, 3 capas DSpark MTP a 4,0 bpw y la torre de visión en BF16 sin cuantizar. Las tablas Engram se mantienen en FP8 sin cuantizar (188,8 GiB) y se incluyen dentro del núcleo, de modo que no hace falta configurar shards Engram por separado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La cuantización EXL3 v3 a 2,92 bpw de Mia-AiLab reporta una divergencia KL de 0,00985 nats y un 97,14 % de acuerdo Top-1 frente al modelo original en 123 conversaciones de 4K tokens (128.774 tokens de asistente evaluados). El núcleo Flare está compilado de forma nativa y autotuneado para SM121 (GB10) con kernels half-bit EXL3 `mul1` de primera generación; esta exportación inicial omite `--row-shard-prefill`, `--row-shard-attention`, `--vocabulary-parallel-sampling` y cabezas draft/Markov cuantizadas.

## Capacidades

- Generación de texto y razonamiento de alto nivel (GPQA Diamond del 90,40 % con 32K tokens de presupuesto).
- Razonamiento paso a paso con trazas largas (se recomienda `max_tokens >= 32768` en tareas difíciles de matemáticas y ciencia).
- Capacidades multimodales de imagen-texto (pipeline `image-text-to-text`, torre de visión en BF16).
- Soporte multilingüe limitado a inglés y chino.
- Inferencia con hasta 8 peticiones concurrentes y 1.048.576 tokens de contexto máximo.
- Decodificación especulativa mediante capas DSpark MTP (3 capas MTP a 4,0 bpw).
- Memoria de contexto extendida mediante tablas Engram con caché respaldada en disco (caché de filas Engram de 1 GiB por defecto).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Razonamiento científico y matemático de alta dificultad: el modelo alcanza un 90,40 % en GPQA Diamond cuando se le da un presupuesto de 32K tokens, por lo que es adecuado para resolver problemas de física, química y biología de nivel de posgrado en entornos de investigación con hardware DGX Spark.
- Análisis de documentos extensos con contexto de un millón de tokens: la ventana de 1.048.576 tokens permite procesar libros completos, bases de código o expedientes legales en una sola pasada sin troceado, usando la caché KV FP8 de 3,1 GiB (3.742.720 tokens).
- Procesamiento multimodal de imágenes y texto: el pipeline `image-text-to-text` con torre de visión en BF16 permite describir imágenes, extraer información de capturas o documentos escaneados y responder preguntas sobre ellos.
- Asistencia en chino e inglés: el soporte nativo de ambos idiomas lo hace útil para equipos bilingües que necesitan traducción, resumen o generación de contenido en inglés y chino.
- Despliegue en clústeres de escritorio de gama alta: al ejecutarse en 2× DGX Spark con ConnectX-7 RoCEv2 y tensor-parallel 2, permite servir un modelo MoE grande en infraestructura de laboratorio sin depender de GPU de centro de datos.
- Evaluación de fidelidad de cuantización: con una divergencia KL de 0,00985 nats frente al modelo original, sirve como referencia para estudiar el impacto de cuantizaciones EXL3 de bajo bit en modelos MoE multimodales.
- Generación de texto con latencia moderada en concurrencia: con 39,5 tok/s en decodificación C1 y 126,4 tok/s agregados en C8, es viable para asistentes interactivos con varios usuarios simultáneos.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado | Notas |
|---|---|---|---|
| GPQA Diamond (198 preguntas) | `max_tokens=16384`, C=8 | 85,86 % (170/198) | 16/198 truncadas (8,08 %); 93,41 % sobre respuestas completadas |
| GPQA Diamond (198 preguntas) | `max_tokens=32768` solo en truncadas | 90,40 % (179/198) combinado | 3/198 (1,52 %) siguen truncadas; 0 errores |
| Divergencia KL vs original | 123 conversaciones de 4K | 0,00985 nats | 97,14 % de acuerdo Top-1 |
| Decodificación C1 | 2× GB10 Flare | 39,5 tok/s mediana | — |
| Decodificación C4 agregada | 2× GB10 Flare | 90,9 tok/s | — |
| Decodificación C8 agregada | 2× GB10 Flare | 126,4 tok/s | — |
| Prefill sin caché | Prompts de 1,5K–15K | 2,5–3,9K tok/s | — |

No se han ejecutado AIME, SWE-bench ni suites completas de visión multi-imagen sobre este núcleo exportado. La evaluación de GPQA Diamond es de una sola semilla (`seed=42+idx`) a temperatura 1,0, con variación estimada de ±1–2 puntos porcentuales entre semillas.

## Requisitos de hardware

- VRAM/memoria: 103,4 GiB de pesos por rango; 109,2–109,4 GiB cargados antes de la caché KV. Se requiere 2× NVIDIA DGX Spark / GB10 (128 GB de memoria unificada cada uno, 121,62 GiB utilizables con `--memory-limit -4G`).
- GPU recomendadas: exclusivamente 2× NVIDIA DGX Spark / GB10 (SM121) en tensor-parallel 2 sobre ConnectX-7 RoCEv2. No está soportado en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no; el núcleo requiere el hardware GB10 y el runtime Flare.
- Opciones de despliegue: únicamente el runtime Flare de NVIDIA (núcleo precompilado y firmado). No es cargable con Transformers, vLLM, SGLang, ExLlamaV3 ni llama.cpp.
- Caché KV: 3,1 GiB de caché KV FP8 MLA = 3.742.720 tokens (29.240 páginas, 885 slots de snapshot compartido) para hasta 8 peticiones concurrentes.
- Almacenamiento: la caché del núcleo Flare debe ubicarse en NVMe interno (no en SSD USB) para que las lecturas Engram respaldadas en disco queden detrás del cómputo GPU; se observó un 0,07 % de espera Engram expuesta sobre 965K tokens generados.
- Throughput: 39,5 tok/s C1, 90,9 tok/s C4, 126,4 tok/s C8, prefill de 2,5–3,9K tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Flare-GB10-TP2 | No disponible (2,92 bpw, 103,4 GiB/rango) | 1.048.576 | GPQA Diamond 90,40 % | MIT | Núcleo Flare para 2× GB10 |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | No disponible (2,92 bpw) | No disponible | KL 0,00985 nats vs original | No disponible | Pesos EXL3 estándar |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | Modelo de referencia | No disponible | Pesos originales |
| Builds TrellisMX 2,35 bpw (~70 % expertos a 2,0 bpw) | No disponible (2,35 bpw) | ~10M tokens KV | Menor fidelidad, ~20 % menos bytes por token | No disponible | No disponible |

## Limitaciones y advertencias

- El núcleo solo funciona con el runtime Flare de NVIDIA sobre 2× DGX Spark / GB10; no es portable a otros frameworks ni a GPU de centro de datos.
- La cuantización a 2,92 bpw introduce pérdida de fidelidad frente al modelo original (KL de 0,00985 nats, 97,14 % de acuerdo Top-1), aunque se evitan expertos a 2,0 bpw.
- En tareas de razonamiento difícil, un `max_tokens` de 16K trunca un 8,08 % de las preguntas de GPQA Diamond; se recomienda `max_tokens >= 32768` o omitir el límite.
- La evaluación de GPQA Diamond es de una sola semilla y con ±1–2 puntos de variación entre semillas; no hay benchmarks de AIME, SWE-bench ni visión multi-imagen.
- El soporte de idiomas se limita a inglés y chino; no se documenta cobertura de otros idiomas.
- Esta exportación inicial omite optimizaciones (`--row-shard-prefill`, `--row-shard-attention`, `--vocabulary-parallel-sampling`, cabezas draft/Markov cuantizadas) y usa kernels SM121 half-bit EXL3 `mul1` de primera generación sin ajustar, por lo que el rendimiento es inferior al que se espera en revisiones futuras.
- La caché Engram respaldada en disco debe residir en NVMe interno; usar SSD USB degrada la latencia.
- La licencia MIT del núcleo no exime de verificar las condiciones de los modelos base (deepseek-ai/DeepSeek-V4.1-Flash-1214 y Mia-AiLab) para uso comercial.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo es de razonamiento extenso y puede requerir presupuestos de tokens amplios para no truncar trazas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aliasocracy/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Flare-GB10-TP2
- Modelo base cuantizado: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Flare de NVIDIA: https://github.com/NVIDIA/hyperflare-inference
