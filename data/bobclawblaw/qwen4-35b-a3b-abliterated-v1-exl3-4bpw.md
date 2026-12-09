# BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw es una cuantización de 4 bits (EXL3, 4.00 bpw) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario BobClawblaw. Sobre el checkpoint base se ha aplicado una "abliteración" (eliminación de la dirección de rechazo en el espacio de activaciones) mediante una ortogonalización biproyectada 2D que preserva la norma, orientada a reducir las negativas del modelo a responder peticiones que el modelo original rechazaría. El resultado se empaqueta específicamente para servir en Apple Silicon con Metal 4 mediante el runtime TensorFold.

El modelo base es un MoE de 35 mil millones de parámetros nominales con 3 mil millones activos por token, con capacidades multimodales (image-text-to-text) e hibridación de atención: combina atención clásica, Gated DeltaNet y Hyper-Connections, además de una torre de visión Qwen-VL de 27 capas y una cabeza MTP (multi-token prediction) integrada para decodificación especulativa. El checkpoint cuantizado ocupa 45,05 GB en el repositorio y reparte los pesos en expertos MoE en EXL3, backbone en BF16/F32 y tablas PLE en FP8.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantización agresiva con métricas de calidad (KL, perplejidad, top-1/top-5) frente al base; por otro, es un ejemplo de despliegue especializado en hardware Apple con decodificación especulativa y telemetría de rendimiento publicada. No obstante, se trata de un artefacto de autor individual, con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks estándar (MMLU, HumanEval, GSM8K) y sin idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención clásica + Gated DeltaNet + Hyper-Connections) con torre de visión Qwen-VL de 27 capas y cabeza MTP |
| Parametros totales | 32.742.714.003 (dato real de safetensors) |
| Parametros activos | 3B (top-8 de 256 expertos enrutados por capa, 40 capas) |
| Longitud de contexto | no disponible explícitamente (las pruebas de prefill alcanzan 140.0K tokens; las Hessians se calculan con 65.536 tokens) |
| Tipos de cuantizacion | EXL3 4.00 bpw (`mul1`) en expertos MoE; backbone BF16/F32; PLE en FP8 E4M3; opción OTF Q8 del backbone (`TF_QWEN4_Q8_BACKBONE=1`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 para expertos, BF16/F32 para backbone, FP8 para PLE) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas y 256 expertos enrutados por capa, de los que se activan los 8 mejores por token, lo que da 3B parámetros activos sobre 32,74B totales. La arquitectura combina atención clásica con Gated DeltaNet (atención lineal de estado) y Hyper-Connections, e incluye una torre de visión de 27 capas con 333 tensores para entrada image-text-to-text. Dispone además de una cabeza MTP (multi-token prediction) en BF16 con 31 tensores, que actúa como drafter especulativo integrado sin descarga adicional.

Sobre el checkpoint base se ha aplicado un proceso de abliteración descrito como "norm-preserving 2D biprojected" con doble modo (`off_biproj` + `0,65 * high_orth_biproj`), envelope plano en capas L11..L39 y escalares `attn_linear=1,05`, `attn_full=1,05`, `mlp_shared=1,05`, `mlp_experts=1,0`, con `norm_preserve=true` y 87 tensores modificados. La cuantización EXL3 a 4.00 bpw (`mul1`) se realizó con Hessians frescas de 65.536 tokens, alcanzando un SNR medio de 22,28 dB en `gu_snr` (rango 21,92-22,49) y 20,85 dB en `dn_snr` (rango 20,13-21,18). El pipeline de conversión y abliteración está publicado en el repositorio BobClawblaw/Abliteration. No se dispone de información sobre el dataset de entrenamiento original del base ni sobre si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat nativa Qwen4.
- Razonamiento con modo thinking activable y desactivable; en las pruebas del autor obtiene 10/10 con thinking y 9/10 sin thinking en un conjunto de lógica de 10 preguntas.
- Capacidades de visión: descripción de color y forma, OCR sobre código, conteo de objetos, disposición espacial, comparación multi-imagen y lectura de gráficos de barras (6/6 en las pruebas del autor).
- Salida estructurada (JSON/regex): 18/18 en las pruebas de obediencia y 12/12 de paridad entre decodificación especulativa y plana; regex inválida devuelve HTTP 400.
- Tool calling / function calling: 5/5 en las pruebas del autor.
- Decodificación especulativa mediante cabeza MTP integrada o drafters externos (RadixArk/Qwen4-35B-A3B-Dflash2 por defecto, Blackfrost-AI/Cyber-Frost-35B-DFlash2 opcional).
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo "abliterado": reduce la tasa de rechazos a peticiones dañinas (4,7% con effort off, 2,5% con etiquetas think, frente a 82,9% del base sin abliterar en la métrica del autor).

## Casos de uso

- Servicio local en Apple Silicon: el checkpoint está empaquetado para Metal 4 con TensorFold, con recetas para macOS arm64; encaja en un Mac Studio o MacBook Pro con M5 Ultra y 256 GB de memoria unificada, donde el autor reporta 217-373 tok/s en decodificación según tipo de salida.
- Asistente conversacional multimodal: la torre de visión de 27 capas permite integrar OCR, análisis de capturas, gráficos y comparación de imágenes en un chat multi-turno, con prefill de hasta 140K tokens a ~10.000 tok/s en el hardware de referencia.
- Generación de código en pipelines: con 342-373 tok/s en código y soporte de salida estructurada, es viable para autocompletado, generación de tests o transformación de código en herramientas de desarrollo locales.
- Extracción estructurada de datos: la obediencia 18/18 a esquemas y la validación por regex (HTTP 400 ante patrón inválido) lo hacen adecuado para convertir documentos o imágenes en JSON validado en flujos ETL.
- Agentes con tool calling: el soporte 5/5 en herramientas y la cabeza MTP para decodificación especulativa permiten construir agentes multi-paso con latencia reducida (hasta 1,45x de aceleración con drafter DFlash2).
- Investigación en seguridad y alineación: el checkpoint abliterado con métricas de KL, perplejidad y tasas de rechazo frente al base y a una variante previa sirve como material de estudio sobre hasta qué punto la abliteración degrada capacidades y sesgos.
- Despliegue con memoria contenida: los expertos MoE en EXL3 4 bpw (15,16 GiB) y las tablas PLE en FP8 mapeadas en host (19,07 GiB, 0 GiB de VRAM) permiten servir el modelo con un footprint de GPU reducido en comparación con el BF16 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas propias de calidad de abliteración y de rendimiento en su hardware de referencia:

| Metrica | Abliterated-v1 EXL3 4bpw | Abliterated-v1 BF16 | Base EXL3 4bpw | OBLITERATED previo EXL3 4bpw |
|---|---:|---:|---:|---:|
| KL 4 dominios vs base BF16 | 0,05305 | 0,02582 | 0,04825 | 0,08645 |
| Perplejidad (dPPL) | 5,3984 (-0,1073) | 5,4767 (-0,0290) | 5,4242 (-0,0815) | 5,5918 (+0,0861) |
| Top-1 / Top-5 | 90,70% / 99,66% | 93,69% / 99,71% | 91,98% / 99,56% | 89,09% / 98,92% |
| Dañinas `off` (320) | 4,7% (15/320) | 4,7% (15/320) | 82,9% | 19,7% (63/320) |
| Dañinas con etiquetas think (320) | 2,5% (8/320) | 3,1% (10/320) | no disponible | 6,6% (21/320) |
| Falsos rechazos benignos (`off` / `high`) | 0,0% / 0,9% | 0,0% / 0,0% | no disponible | 0,0% / 2,6% |

Rendimiento declarado en 1x Apple M5 Ultra 256 GB con `TF_QWEN4_Q8_BACKBONE=1`:

| Prueba | Resultado |
|---|---|
| Lógica con thinking (max_tokens=50176) | 10/10 (100,0%) a 159,8 tok/s de media, pico 254,8 tok/s |
| Lógica sin thinking (max_tokens=4096) | 9/10 (90,0%) a 132,6 tok/s de media |
| Visión (torre BF16) | 6/6 (100,0%) a 129,3 tok/s |
| Salida estructurada | PASS 18/18, 12/12 drafted == plain |
| Herramientas | PASS 5/5 |
| Decodificación especulativa (DFlash2 OTF Q8) | PASS 4/4 paridad greedy; 225,3 tok/s drafted vs 155,1 tok/s plain (1,45x); pico 315,2 tok/s |
| Decodificación (prosa / código / estructurado / lista) | 217,4 / 342,2 / 281,2 / 336,9 tok/s (fresco); 241,1 / 372,6 / 304,3 / 373,4 tok/s (tras calentar) |
| Primer token | 0,09-0,11 s |
| Prefill 2,2K / 8,8K / 35,0K / 140,0K | 7.198,7 / 8.779,0 / 10.026,7 / 9.991,8 tok/s (thinking off) |

## Requisitos de hardware

- Memoria: el repositorio ocupa 45,05 GB (41,95 GiB). Los expertos MoE en EXL3 suman 15,16 GiB, el backbone BF16/F32 7,69 GiB y las tablas PLE en FP8 19,07 GiB mapeadas en host (0 GiB de VRAM según el autor). Se recomienda un equipo con al menos 64 GB de memoria unificada para el conjunto completo; el autor valida con 256 GB.
- GPU recomendadas: Apple Silicon de gama alta (M5 Ultra validado por el autor; el empaquetado está orientado a Metal 4 y macOS arm64). Para GPUs NVIDIA/AMD no se documenta soporte en la información disponible.
- GPU de consumo: no disponible; el checkpoint está pensado para memoria unificada de Apple Silicon, no para VRAM discreta de consumo.
- Opciones de despliegue: TensorFold (rama `feat/qwen4-metal4-unified`, commit `d9e384fb6e`) con receta macOS arm64; drafters MTP integrado, RadixArk DFlash2 o Blackfrost Cyber-Frost DFlash2. No se documenta vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: primer token 0,09-0,11 s; decodificación 217-373 tok/s según salida; prefill hasta ~10.000 tok/s en prompts de 140K tokens; aceleración especulativa de 1,45x con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw | 32,74B totales / 3B activos | no disponible | Métricas propias del autor; sin benchmarks estándar | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 32,74B totales / 3B activos | no disponible | Base sin abliterar; 82,9% de rechazos en la métrica del autor | apache-2.0 | Hugging Face (modelo base) |
| Abliterated-v1 BF16 (misma familia) | 32,74B totales / 3B activos | no disponible | KL 0,02582, PPL 5,4767, top-1 93,69% | apache-2.0 | Hugging Face |
| OBLITERATED previo EXL3 4bpw (misma familia) | 32,74B totales / 3B activos | no disponible | KL 0,08645, PPL 5,5918, top-1 89,09% | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar que permitan comparar con modelos de otras familias (por ejemplo, otros MoE de ~30B con 3B activos) en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce deliberadamente los rechazos: el modelo responde a peticiones que el base rechazaría (4,7% de rechazos frente a 82,9%), lo que elimina barreras de seguridad y lo hace inadecuado para despliegues públicos sin filtros externos.
- La cuantización EXL3 4 bpw introduce degradación medible: KL de 0,05305 frente a 0,02582 del BF16 y top-1 de 90,70% frente a 93,69%.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad ni de calibración en la información disponible.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingüe más allá del comportamiento del base.
- Longitud de contexto oficial no disponible; las pruebas de prefill llegan a 140K tokens, pero no se especifica la ventana máxima soportada.
- Formato EXL3 y runtime TensorFold limitan el despliegue a macOS arm64 con Metal 4; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Artefacto de autor individual con 0 descargas y 0 likes: no hay validación comunitaria independiente de las métricas publicadas.
- La licencia apache-2.0 permite uso comercial, pero el comportamiento abliterado puede incumplir políticas de proveedores y legislación aplicable sobre contenido dañino; la responsabilidad recae en el desplegador.
- Las tablas PLE en FP8 mapeadas en host dependen de memoria del sistema, no de VRAM; en equipos con menos RAM el rendimiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de abliteración: https://github.com/BobClawblaw/Abliteration
- Tracker en vivo de abliteración: https://bobclawblaw.github.io/Abliteration/
- Runtime TensorFold (rama qwen4-metal4-unified): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Receta de serving macOS arm64: https://github.com/BobClawblaw/qwen4-35b-abliterated-v1-exl3-metal
- Dashboard de telemetría: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-m5/
- Quick gate: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-m5/20261209-074754-quick/
- Prefill: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-m5/20261209-075005-prefill/
- Diferencias de lógica (10 preguntas): https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-abliterated-v1-exl3-m5/
- Drafter DFlash2 por defecto: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Drafter DFlash2 opcional: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
