# batteryphil/Inkling-2-Mini-PRIME-Quant

## Resumen
Inkling-2-Mini-PRIME-Quant es una cuantización agresiva del modelo Inkling-2-Mini de Thinking Machines, un transformer con arquitectura MoE de 3 pasadas en bucle (looped) y 26,4 mil millones de parámetros. El autor, batteryphil, redistribuye el modelo en formatos de 2, 3 y 4 bits con un runtime propio en Triton que permite ejecutar el modelo completo en una única GPU de consumo de 12 o 16 GB, sin descarga a CPU.

La relevancia de esta ficha radica en que el checkpoint original de Thinking Machines se distribuye en NVFP4+MXFP8 (20,16 GB) y recomienda 32 GB o más de VRAM, mientras que PRIME-Quant comprime el 99,85 % de los parámetros (26,35B de 26,39B) a 2,50 y 4,50 bits por peso, reduciendo el peso en disco a 11,97 GB (variante `p3_loop12`), 10,87 GB (`loop_top8`) u 8,83 GB (`maxcomp_v2`). Incluye servidor compatible con la API de OpenAI, soporte nativo de `tool_calls` y un puente FastKAN opcional de 7 MB para razonamiento.

La licencia es propietaria (`bartsch-personal-free-5pct-commercial`): uso personal, académico e investigación gratuito, con un 5 % de los beneficios netos o un pago único para despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de 3 pasadas (looped-transformer), con puente FastKAN opcional |
| Parametros totales | 26,39B (26,4B según el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 16K tokens en GPU de 16 GB; 4K en GPU de 12 GB |
| Tipos de cuantizacion | 2-bit (2,50 bpw), 3-bit (p3), 4-bit (4,50 bpw); formatos con escala con signo |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | `bartsch-personal-free-5pct-commercial` (gratuita para uso personal, académico e investigación; 5 % de beneficios netos o pago único para uso comercial) |
| Formato de pesos | safetensors (checkpoints por variante) + `inkling2_kan_bridge_reasoning.pt` (7 MB) |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Libreria | transformers (>= 5.24.0), runtime propio en Triton |
| Tamano del repo | 40,5 GB (incluye todas las variantes) |
| Pipeline | text-generation |
| Backends | NVIDIA CUDA y AMD ROCm (HIP/CUDA-graph) |

## Arquitectura y entrenamiento
El modelo base es un transformer de tipo Mixture-of-Experts con un núcleo en bucle de 12 capas que se ejecuta en 3 pasadas, lo que el autor denomina "3-Pass Looped MoE". La cuantización PRIME-Quant aplica formatos de 2 bits (2,50 bpw) y 4 bits (4,50 bpw) con escalas con signo sobre el 99,85 % de los parámetros, manteniendo el resto en mayor precisión. El runtime de decodificación es un kernel fusionado en Triton con ejecución mediante grafos HIP/CUDA, lo que permite mantener el modelo 100 % residente en VRAM.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento en el modelo base. El puente FastKAN (`inkling2_kan_bridge_reasoning.pt`, 7 MB) es un componente opcional añadido por el cuantizador para mejorar el razonamiento; se puede desactivar con `--no-kan-bridge`.

## Capacidades
- Generación de texto conversacional en inglés y multilingüe.
- Razonamiento multi-paso mediante el modo de razonamiento expuesto como `reasoning_content` en la API.
- Generación de código, con énfasis declarado en Python y C++ (97,5 % y 97,61 % de acuerdo Top-1 en la variante `loop_top8`).
- Soporte nativo de `tool_calls` y `function calling` en el servidor compatible con OpenAI incluido.
- Uso como agente de programación (integraciones verificadas con Pi, Cursor, Cline, Open WebUI y Continue).
- Entrada image-text-to-text según los tags del repositorio (capacidad de visión declarada, sin detalles adicionales).
- Servidor HTTP con `/v1/models` y `/v1/chat/completions`, tanto en JSON estándar como en SSE con `stream: true`.
- Ejecución en GPU de consumo de 12 o 16 GB sin offload a CPU.

## Casos de uso
- Agente de programación local: el modelo expone `tool_calls` nativos y un servidor compatible con OpenAI, por lo que puede conectarse a Cursor, Cline o Pi como proveedor local en una GPU de 16 GB, con `maxTokens: 16384` para evitar truncar escrituras de ficheros grandes.
- Asistencia de código en CI/CD: la variante `loop_top8` alcanza un 97,5 % de acuerdo Top-1 en Python, lo que la hace adecuada para tareas de autocompletado, revisión y generación de tests en pipelines internos sin depender de APIs externas.
- Chat multi-turno con contexto largo: con `--max-cache-len 16384` en 16 GB de VRAM, el modelo mantiene conversaciones de hasta 16K tokens, suficiente para sesiones de depuración o análisis de documentos técnicos.
- Despliegue en estaciones de trabajo con GPU AMD: el runtime incluye soporte ROCm con grafos HIP y activa automáticamente `TORCH_ROCM_AOTRITON_ENABLE_EXPERIMENTAL=1`, lo que permite usar el modelo en equipos RDNA4 como la RX 9060 XT de 16 GB.
- Prototipado académico e investigación: la licencia permite uso gratuito en investigación, y las tres variantes (2, 3 y 4 bits) permiten estudiar el impacto de la cuantización en calidad (KLD de 0,0542 en `loop_top8`) sin necesidad de hardware de datacenter.
- Razonamiento con puente KAN: el puente FastKAN de 7 MB se puede activar o desactivar para comparar el rendimiento del modelo con y sin el componente de razonamiento añadido.
- Servidor local para herramientas de chat: el endpoint `/v1/chat/completions` con SSE permite integrar el modelo en Open WebUI o Continue como alternativa local a APIs comerciales.

## Benchmarks y rendimiento
Datos medidos por el autor en una AMD Radeon RX 9060 XT (16 GB GDDR6, 320 GB/s, gfx1200 RDNA4, ROCm 7.2, PyTorch 2.14):

| Variante | Disco / VRAM | Compresión vs BF16 | KLD medio (1.849 toks) | PPL (ref = 2,1416) | Top-1 (global / Python / C++) | Decode (4K / 16K) |
|---|---|---|---|---|---|---|
| BF16 sin cuantizar (híbrido Xeon + GPU) | 52,8 GB (12,1 GB GPU + 40,7 GB RAM) | 1,00x | 0,0000 | 2,1416 | 100 % | 2,62 tok/s (offload) |
| NVFP4+MXFP8 oficial | 20,16 GB | 2,62x | no disponible | no disponible | no disponible | OOM en 16 GB |
| `p3_loop12` (v3, 16 GB) | 11,97 GB (+7 MB KAN) | 4,41x | SNR MoE 17,18 / 17,72 dB | 1,324 (código) | 84,38 % (135/160, proxy SWE de 16 tareas, 0 TO) | 82,8 tok/s (Part 1) / 52,1–56,5 (base) |
| `loop_top8` (v1, 16 GB) | 10,87 GB | 4,86x | 0,0542 | 2,1542 (+0,0059 loss) | 93,35 % / 97,50 % / 97,61 % | no disponible |
| `maxcomp_v2` (12 GB) | 8,83 GB | no disponible | no disponible | no disponible | no disponible | 56,6 tok/s |

Nota del autor: en la variante `p3_loop12` de 3 bits, la decodificación greedy (`--temperature 0.0`) supera en +6,24 puntos finales a `temp=1.0, min_p=0.0` y es 6,8 minutos más rápida en tareas agénticas de tool calling.

## Requisitos de hardware
- VRAM para inferencia: 8,83 GB (`maxcomp_v2`, 2 bits), 10,87 GB (`loop_top8`) o 11,97 GB (`p3_loop12`, 3 bits), más el puente FastKAN de 7 MB si se activa.
- GPU recomendadas: cualquier GPU con 12 GB o más; el autor ha medido en AMD Radeon RX 9060 XT de 16 GB (RDNA4, ROCm 7.2). El runtime también funciona en NVIDIA CUDA.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB (variante `maxcomp_v2`, contexto de 4K) y de 16 GB (variantes `loop_top8` y `p3_loop12`, contexto de hasta 16K).
- Opciones de despliegue: runtime propio `run_inkling2_prime.py` con modo `--interactive` y `--serve` (API compatible con OpenAI), sobre transformers >= 5.24.0 y Triton. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52–57 tok/s en decodificación base y hasta 82,8 tok/s en la pila rápida de `p3_loop12`, medidos en RX 9060 XT de 16 GB; 56,6 tok/s en `maxcomp_v2`; 2,62 tok/s en BF16 con offload híbrido.
- El checkpoint oficial NVFP4+MXFP8 produce OOM en 16 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PRIME-Quant (`p3_loop12`) | 26,39B (MoE, 3 pasadas) | 16K en 16 GB | PPL código 1,324; 84,38 % proxy SWE; 52–57 tok/s | `bartsch-personal-free-5pct-commercial` | Hugging Face, 560 descargas, 4 likes |
| Inkling-2-Mini oficial (NVFP4+MXFP8) | 26,39B | no disponible | no disponible (OOM en 16 GB) | no disponible | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| Inkling-2-Mini oficial BF16 | 26,39B | no disponible | PPL 2,1416; 2,62 tok/s con offload | no disponible | Requiere 64 GB+ |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (MoE con bucle y cuantización sub-4-bit para GPU de consumo).

## Limitaciones y advertencias
- Licencia propietaria: el uso comercial que genere beneficios requiere un 5 % de los beneficios netos o un pago único; no es una licencia open source estándar.
- Riesgo de alucinación inherente a modelos de lenguaje; el autor no reporta evaluaciones de veracidad ni de seguridad.
- La cuantización a 2 y 3 bits introduce degradación medible: KLD de 0,0542 y aumento de perplejidad de +0,0059 en `loop_top8`; en `p3_loop12` el SNR MoE baja a 17,18 / 17,72 dB.
- El contexto máximo depende de la VRAM: 16K en 16 GB, pero solo 4K en la variante de 12 GB.
- El soporte multilingüe está declarado en los tags, pero no se aportan evaluaciones por idioma; el énfasis del autor está en inglés y código.
- Los benchmarks son mediciones del propio cuantizador en una única GPU AMD; no hay validación independiente ni comparación con el modelo oficial en las mismas condiciones.
- El puente FastKAN es un componente añadido por el cuantizador, no forma parte del modelo base; su efecto sobre la calidad no está cuantificado en la información disponible.
- El repositorio ocupa 40,5 GB porque incluye todas las variantes; la descarga selectiva con `--include` es necesaria para evitar bajar checkpoints no deseados.
- La variante `p3_loop12` requiere transformers >= 5.24.0 y un runtime propio en Triton; no es compatible con pilas de inferencia estándar como vLLM o llama.cpp según la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/batteryphil/Inkling-2-Mini-PRIME-Quant
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuración de proveedor para Pi: `benchmarks/pi-models-prime-quant.json` (dentro del repositorio)
- Licencia: `LICENSE` (dentro del repositorio)
