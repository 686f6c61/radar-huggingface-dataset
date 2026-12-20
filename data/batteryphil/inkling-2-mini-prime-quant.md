# batteryphil/Inkling-2-Mini-PRIME-Quant

## Resumen

Inkling-2-Mini PRIME-Quant es una cuantización agresiva del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer con arquitectura MoE y núcleo "looped" de tres pasadas y 26.4B parámetros totales. El autor, batteryphil, publica tres checkpoints cuantizados (2, 3 y 4 bits) que reducen el peso original de 52.8 GB en BF16 (o 20.16 GB en NVFP4+MXFP8) hasta 8.83–11.97 GB, permitiendo ejecutar el modelo íntegramente en una GPU de consumo de 12 o 16 GB sin offload a CPU.

La propuesta principal es doble: por un lado, un runtime en Triton con soporte para ROCm y CUDA que promete 52–57 tok/s en una Radeon RX 9060 XT de 16 GB; por otro, un servidor compatible con la API de OpenAI con soporte nativo de `tool_calls` y `reasoning_content`, orientado a agentes de código como Pi, Cursor, Cline o Continue. El modelo cuantizado comprime el 99.85% de los parámetros (26.35B de 26.39B) usando formatos de 2.50 bpw y 4.50 bpw con escalas con signo.

Es relevante ahora porque demuestra que un MoE de 26B con contexto de hasta 16K puede residir en VRAM de consumo con calidad medida (KLD de 0.0542 en la variante `loop_top8` y 97.5% de acuerdo Top-1 en Python), algo que el checkpoint oficial no consigue en 16 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con transformer "looped" de 3 pasadas (looped-transformer), núcleo de 12 capas en bucle |
| Parámetros totales | 26.4B (26.39B según la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 16K (16.384 tokens) en GPU de 16 GB; 4K en la variante de 12 GB |
| Tipos de cuantización | 2-bit (2.50 bpw), 3-bit, 4-bit (4.50 bpw); checkpoints `p3_loop12`, `loop_top8`, `maxcomp_v2` |
| Idiomas soportados | inglés y multilingüe |
| Licencia | `bartsch-personal-free-5pct-commercial` (uso personal, académico e investigación gratuito; 5% de beneficios netos o compra fija en uso comercial) |
| Formato de pesos | safetensors (+ puente FastKAN en `.pt` de 7 MB) |

## Arquitectura y entrenamiento

El modelo base es un MoE con un núcleo transformer "looped" que aplica tres pasadas sobre 12 capas, lo que da lugar al nombre `p3_loop12`. La cuantización PRIME-Quant combina formatos de 2 bits (2.50 bits por peso) y 4 bits (4.50 bits por peso) con escalas con signo, comprimiendo el 99.85% de los parámetros. El runtime de decodificación está escrito íntegramente en Triton con un único motor de ejecución basado en grafos HIP/CUDA, y se acompaña de un puente FastKAN opcional de 7 MB (`inkling2_kan_bridge_reasoning.pt`) para razonamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card menciona que el checkpoint oficial upstream se distribuye en NVFP4+MXFP8 (20.16 GB) y que la versión BF16 des-cuantizada ocupa 52.8 GB. El autor reporta métricas de fidelidad de la cuantización: KLD medio de 0.0542 sobre 1.849 tokens en `loop_top8`, PPL de 2.1542 frente a 2.1416 de referencia, y acuerdo Top-1 del 93.35% global, 97.50% en Python y 97.61% en C++.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat propia (`chat_template.jinja`).
- Razonamiento con modo "thinking" (campo `reasoning_content` en la API).
- Generación de código, con rendimiento medido en tareas de Python y C++.
- Tool calling / function calling nativo con `finish_reason: "tool_calls"` y normalización de historial `role: "tool"`.
- Soporte de agentes y razonamiento multi-paso (probado con Pi coding-agent, Cursor, Cline, Continue, Open WebUI).
- Capacidades multilingües (etiqueta `multilingual`; el detalle de idiomas no está disponible).
- Entrada image-text-to-text según los tags del repositorio (pipeline declarado como `text-generation`).
- API compatible con OpenAI: `/v1/models` y `/v1/chat/completions`, con streaming SSE (`stream: true`).

## Casos de uso

- Agente de código en local: el modelo se integra como proveedor OpenAI-compatible en Pi, Cursor, Cline o Continue y ejecuta tool calling nativo con hasta 16K de contexto, útil para escribir o editar ficheros completos en una GPU de 16 GB.
- Asistente de programación en estación de trabajo con GPU de consumo: la variante `loop_top8` (10.87 GB) mantiene 97.5% de acuerdo Top-1 en Python, adecuada para autocompletado y refactorización sin depender de la nube.
- Atención al cliente automatizada: conversaciones multi-turno con contexto de hasta 16K tokens y streaming SSE, desplegable con `--serve` en un servidor local o edge.
- Pipelines de CI/CD con verificación de código: el soporte de `tool_calls` permite invocar linters, tests o herramientas de build desde el propio modelo en un flujo automatizado.
- Prototipado de agentes multi-paso en investigación: la licencia gratuita para investigación y el runtime Triton permiten experimentar con razonamiento encadenado y modo thinking sin coste de licencia.
- Despliegue en hardware AMD: el runtime incluye soporte ROCm (con `TORCH_ROCM_AOTRITON_ENABLE_EXPERIMENTAL=1` automático) y grafos HIP, lo que lo hace apto para estaciones con Radeon RX 9060 XT u otras GPU AMD de 12–16 GB.
- Chat interactivo en terminal: la variante `maxcomp_v2` (8.83 GB, 56.6 tok/s) permite un asistente local en GPU de 12 GB con contexto de 4K para consultas rápidas.

## Benchmarks y rendimiento

| Modelo / checkpoint | Disco y VRAM | Compresión vs BF16 | KLD medio | PPL (ref. 2.1416) | Top-1 (global / Python / C++) | Decode (4K / 16K) |
|---|---|---|---|---|---|---|
| BF16 oficial (híbrido Xeon+GPU) | 52.8 GB (12.1 GB GPU + 40.7 GB RAM) | 1.00× | 0.0000 | 2.1416 | 100% | 2.62 tok/s (offload) |
| NVFP4+MXFP8 oficial | 20.16 GB | 2.62× | no disponible | no disponible | no disponible | OOM en 16 GB |
| `p3_loop12` (16 GB flagship) | 11.97 GB (+7 MB KAN) | 4.41× | SNR MoE 17.18 / 17.72 dB | 1.324 PPL código (vs 1.338 en 2-bit) | 78.12% final / 81.25% raw (proxy SWE de 16 tareas) | 52.1–56.5 tok/s (agentic) |
| `loop_top8` (16 GB v1) | 10.87 GB | 4.86× | 0.0542 | 2.1542 (+0.0059 loss) | 93.35% / 97.50% / 97.61% | 54.22 / 48.60 tok/s |
| `maxcomp_v2` (12 GB) | 8.83 GB | no disponible | no disponible | no disponible | no disponible | 56.6 tok/s |

Las mediciones se realizaron en una AMD Radeon RX 9060 XT de 16 GB (320 GB/s, gfx1200 RDNA4, ROCm 7.2 / PyTorch 2.14). El autor indica que en tool calling agéntico con 3 bits, la decodificación greedy (`--temperature 0.0`) mejora en +6.24 puntos finales y es 6.8 minutos más rápida que `temp=1.0, min_p=0.0`.

## Requisitos de hardware

- VRAM: 8.83 GB (`maxcomp_v2`), 10.87 GB (`loop_top8`) o 11.97 GB (`p3_loop12`), todos con 0 GB de RAM en offload.
- GPU recomendadas: Radeon RX 9060 XT 16 GB (medida de referencia), cualquier GPU AMD ROCm de 12–16 GB, NVIDIA CUDA de 12–16 GB (el runtime Triton es portable).
- Cabe en GPU de consumo: sí, en 12 GB con `maxcomp_v2` (contexto 4K) y en 16 GB con `loop_top8` o `p3_loop12` (contexto hasta 16K).
- Opciones de despliegue: servidor propio `run_inkling2_prime.py --serve` (API OpenAI-compatible con SSE), modo `--interactive` en terminal; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52.1–56.5 tok/s en `p3_loop12` agéntico; 54.22 tok/s a 4K y 48.60 tok/s a 16K en `loop_top8`; 56.6 tok/s en `maxcomp_v2`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini PRIME-Quant `p3_loop12` | 26.4B (MoE) | hasta 16K | personal/académica gratuita, 5% comercial | Hugging Face, 529 descargas | 11.97 GB en disco, 52–56 tok/s en 16 GB |
| Inkling-2-Mini oficial NVFP4+MXFP8 | 26.4B (MoE) | no disponible | no disponible | Hugging Face (upstream) | 20.16 GB, requiere 24–32 GB+ VRAM, OOM en 16 GB |
| Inkling-2-Mini BF16 | 26.4B (MoE) | no disponible | no disponible | Hugging Face (upstream) | 52.8 GB, 2.62 tok/s con offload híbrido |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría (por ejemplo, MoE de ~26B de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- La licencia `bartsch-personal-free-5pct-commercial` exige un 5% de beneficios netos o una compra fija para despliegues comerciales que generen ingresos; no es una licencia permisiva estándar.
- La cuantización a 2 y 3 bits introduce pérdida medible: KLD de 0.0542 y caída de PPL de 2.1416 a 2.1542 en `loop_top8`, y SNR MoE de 17.18/17.72 dB en `p3_loop12`.
- El rendimiento medido (52–57 tok/s) corresponde a una GPU concreta (RX 9060 XT 16 GB); en otras GPU puede variar y no se han publicado cifras para NVIDIA.
- El contexto máximo práctico es de 16K en 16 GB y de 4K en 12 GB; superarlo requiere más VRAM o degradar la variante.
- El autor recomienda greedy (`--temperature 0.0`) para tool calling agéntico con 3 bits; con muestreo amplio el rendimiento cae (+6.24 puntos a favor de greedy).
- El puente FastKAN es opcional y puede desactivarse con `--no-kan-bridge`; su efecto sobre la calidad no está cuantificado en la información disponible.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación multilingüe detallada.
- El repositorio ocupa 40.5 GB en total aunque cada checkpoint individual pesa 8.83–11.97 GB; conviene descargar solo el fichero de la variante elegida con `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/batteryphil/Inkling-2-Mini-PRIME-Quant
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuración de proveedor para Pi: `benchmarks/pi-models-prime-quant.json` (dentro del repositorio)
- Licencia: `LICENSE` (dentro del repositorio)
