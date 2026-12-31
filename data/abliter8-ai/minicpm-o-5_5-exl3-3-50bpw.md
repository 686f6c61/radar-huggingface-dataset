# abliter8-ai/MiniCPM-o-5_5-EXL3-3.50bpw

## Resumen

MiniCPM-o-5_5-EXL3-3.50bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a 3,50 bits por peso (bpw) del backbone de lenguaje de openbmb/MiniCPM-o-5_5, un modelo MoE de tipo Qwen3_5MoeForCausalLM con 40 capas y configuracion 35B-A3B (35.000 millones de parametros totales, 3.000 millones activos). El checkpoint lo empaqueta abliter8-ai y contiene unicamente el submodelo de texto cuantizado, junto con un manifiesto (omni_sidecar_manifest.json) que indexa los tensores multimodales originales (vpm, apm, resampler, audio_projection_layer, tts y token2wav_causal_vocoder), que no se incluyen cuantizados.

El interes practico del checkpoint es que reduce el backbone a 15,28 GiB en disco (4,54 veces menor que en BF16, con 8.158.891.008 parametros reportados por el Hub) y permite ejecutar un MoE de 35B activando solo 3B con division de expertos entre GPU y CPU en tarjetas consumer de 16 GB, como una RTX 5070 Ti. El autor publica mediciones reales de decodificacion (hasta ~147 tok/s en solitario y ~456 tok/s agregados con concurrencia c=4) y recomienda configuraciones concretas de reparto GPU/CPU.

Se trata de un artefacto recien creado (30 de diciembre de 2026), sin descargas ni likes, orientado a despliegue local en ExLlamaV3/TabbyAPI sobre CUDA y en Crucible sobre AMD Strix Halo (gfx1151), con foco en el modo texto del modelo omni-modal original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen3_5MoeForCausalLM, 40 capas), configuracion 35B-A3B |
| Parametros totales | 35.000 millones (configuracion base); 8.158.891.008 en los tensores del checkpoint cuantizado |
| Parametros activos | 3.000 millones (configuracion 35B-A3B) |
| Longitud de contexto | Hasta 16K con KV en Q8 y hasta 32K con KV en Q4 (segun configuracion medida por el autor) |
| Tipos de cuantizacion | EXL3 a 3,50 bpw (pesos); KV cache en Q8 o Q4 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors EXL3 (2 shards: 8,09 GiB + 7,49 GiB) mas quantization_config.json |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de una mezcla de expertos de tipo Qwen3_5MoeForCausalLM con 40 capas y 35B de parametros totales, de los que 3B se activan por token. El checkpoint cuantizado ocupa 15,28 GiB en dos shards de safetensors y emplea EXL3 a 3,50 bpw, lo que supone una reduccion de 4,54 veces respecto al BF16 del modelo base. La integridad se verifica mediante un fichero SHA256SUMS.

No se incluyen en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. La model card tampoco describe innovaciones especificas de la arquitectura base. En el plano de despliegue, el checkpoint incorpora dos mecanismos relevantes: reparto de expertos entre GPU y CPU controlado por EXL3_MOE_CPU_SPLIT, con una arena fijada en memoria (EXL3_MOE_PINNED_ARENA=1) y promote-on-miss de expertos desde CPU, disenado para mantener residente una parte del MoE en VRAM y bajo demanda el resto. El autor tambien menciona el uso de torres nativas HIP para el despliegue omni-modal completo en AMD Strix Halo en otros repositorios de la misma cuenta, no en este.

## Capacidades

- Generacion de texto y conversacion multi-turno sobre el backbone de lenguaje cuantizado.
- Razonamiento y tool-reasoning: el autor indica que ha verificado respuestas limpias en prompts de razonamiento con herramientas.
- Generacion de codigo en Python: verificado en prompts de programacion segun la model card.
- Traduccion: incluida entre los tipos de prompt validados por el autor.
- Capacidades multimodales (vision, audio, TTS y vocoder): los tensores existen en el modelo base, pero este checkpoint no los cuantiza; solo incluye un manifiesto que los indexa. Para uso omni-modal completo hay que recurrir a los repositorios referenciados por el autor.
- Multilingue: el autor cita pruebas de traduccion, pero no se publica la lista de idiomas soportados.
- No se declara tool calling, function calling ni agentes multi-paso de forma explicita en la informacion disponible, aunque el autor menciona haber validado "tool-reasoning".

## Casos de uso

- Asistente conversacional local en GPU de 16 GB: con reparto de 192 expertos en GPU y 64 en CPU y KV en Q8 a 16K de contexto, el modelo mantiene ~136-146 tok/s en decodificacion en una RTX 5070 Ti, suficiente para respuestas interactivas de baja latencia (117-139 ms de TTFT).
- Servicio multi-usuario autocontenido: con la configuracion de 200/56 expertos y KV en Q4 a 32K, el rendimiento agregado con concurrencia c=4 alcanza 456,3 tok/s, adecuado para una pequena flota de usuarios sobre una unica GPU consumer.
- Generacion de codigo en local: el autor reporta respuestas limpias en prompts de Python; la ventana de 32K con KV en Q4 permite trabajar sobre ficheros y contexto de repositorio medios.
- Traduccion automatizada por lotes: validado por el autor en prompts de traduccion; el prefill de hasta 7.332 tok/s a 8K de contexto con 192/64 expertos facilita procesar documentos largos.
- Razonamiento con herramientas en pipelines propios: verificado tool-reasoning en prompts interactivos; puede integrarse en flujos de automatizacion que requieran razonamiento estructurado sin depender de API externa.
- Despliegue en hardware AMD: el checkpoint se declara compatible con Crucible sobre Strix Halo gfx1151, por lo que sirve para prototipos de inferencia local en hardware AMD con el backbone de texto.
- Evaluacion comparativa de cuantizaciones: util para medir perdida de calidad a 3,50 bpw frente al BF16 base y antes de decidir el despliegue produccion.
- Base para experimentos de abliteracion o ajuste: aunque el autor no detalla el proceso de abliter8 en esta card, el nombre del espacio de nombres sugiere modelos derivados sobre el mismo backbone cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de rendimiento de inferencia en RTX 5070 Ti (16 GB, SM120) con ExLlamaV3, EXL3_MOE_PINNED_ARENA=1 y reparto de expertos CPU con promote-on-miss (3 ensayos por longitud de contexto, prefijos unicos por ensayo para prefill en frio):

| Configuracion | VRAM activa | Carga | Prefill en frio (1K / 4K / 8K) | Decodificacion solitaria (tg128) | Decodificacion agregada c=4 |
|---|---:|---:|---:|---:|---:|
| 192 GPU / 64 CPU expertos, KV Q8 (16K) | 13,61 GiB | 10,6 s | 2.320 / 6.819 / 7.332 tok/s | 136,3 - 145,7 tok/s (pico 150,5) | 401,4 tok/s |
| 200 GPU / 56 CPU expertos, KV Q4 (32K) | 14,02 GiB | 10,9 s | 2.594 / 6.865 / 7.242 tok/s | 136,3 - 147,5 tok/s (pico 158,5) | 456,3 tok/s |

Ademas, el autor reporta 98-122 tok/s de decodificacion y 117-139 ms de TTFT en pruebas interactivas de conversacion, traduccion, codigo Python y tool-reasoning.

## Requisitos de hardware

- VRAM estimada: 13,61 GiB activos con 192 expertos en GPU y KV Q8 a 16K; 14,02 GiB con 200 expertos en GPU y KV Q4 a 32K (medidos en RTX 5070 Ti con 16 GB).
- GPU de 24 GB o mas (RTX 3090, RTX 4090, RTX 5090): el checkpoint cabe al 100 % en VRAM con EXL3_MOE_CPU_SPLIT=0, sin offload a CPU, segun la recomendacion del autor.
- Cabe en GPU consumer de 16 GB (RTX 5070 Ti) usando division de expertos GPU/CPU y EXL3_MOE_PINNED_ARENA=1.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI sobre NVIDIA CUDA; Crucible sobre AMD Strix Halo (gfx1151). No se mencionan GGUF, llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: carga de ~10,6-10,9 s; prefill en frio de 2.320-2.594 tok/s a 1K y 7.242-7.332 tok/s a 8K; decodificacion de 136,3-147,5 tok/s en solitario (pico 150,5-158,5) y hasta 456,3 tok/s agregados con c=4.
- Variables de entorno recomendadas por el autor: EXL3_MOE_CPU_SPLIT=64 con KV Q8 (16K) o EXL3_MOE_CPU_SPLIT=56 con KV Q4 (32K), y siempre EXL3_MOE_PINNED_ARENA=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abliter8-ai/MiniCPM-o-5_5-EXL3-3.50bpw | 35B-A3B (8,16B en checkpoint) | 16K (Q8) / 32K (Q4) | EXL3 3,50 bpw | No disponible | Hugging Face (0 descargas) |
| openbmb/MiniCPM-o-5_5 (base) | 35B-A3B | No disponible | BF16 (no disponible detalle) | No disponible | Hugging Face |
| abliter8-ai/MiniCPM-o-5_5-FAF | No disponible | No disponible | No disponible (despliegue omni-modal completo) | No disponible | Hugging Face |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion contrastable con datos es la reduccion de tamano del checkpoint EXL3 a 3,50 bpw (15,28 GiB) frente al BF16 del modelo base (factor 4,54). No hay benchmarks de calidad comparativos publicados.

## Limitaciones y advertencias

- El checkpoint no contiene los tensores multimodales (vpm, apm, resampler, audio_projection_layer, tts, token2wav_causal_vocoder): solo incluye un manifiesto; para vision, audio o voz hay que usar otros repositorios del autor.
- Licencia no disponible: no puede confirmarse el uso comercial, la redistribucion ni las obligaciones de atribucion. Conviene verificar la licencia del modelo base openbmb/MiniCPM-o-5_5 antes de produccion.
- Idiomas no declarados: hay pruebas de traduccion, pero no lista oficial de idiomas soportados.
- Sin benchmarks de calidad publicados: el impacto de la cuantizacion a 3,50 bpw en MMLU, HumanEval o similares no esta medido en la informacion disponible; no se recomienda produccion sin evaluacion propia frente al BF16.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay datos de mitigaciones ni de tasas de error.
- El rendimiento medido se refiere a una RTX 5070 Ti concreta y a configuraciones especificas; en otras GPU o con otros valores de EXL3_MOE_CPU_SPLIT el comportamiento puede variar.
- El nombre del espacio de nombres (abliter8) sugiere posibles modificaciones de comportamiento respecto al modelo base, pero la model card no documenta que cambios se aplicaron; es una incertidumbre relevante para alineacion y seguridad.
- Contexto limitado a 16K con KV en Q8 y 32K con KV en Q4 en las configuraciones probadas; no hay datos de contextos mayores.
- Checkpoint recien publicado (mismo dia de creacion y actualizacion), con 0 descargas y 0 likes: no hay validacion de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/MiniCPM-o-5_5-EXL3-3.50bpw
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio relacionado (despliegue omni-modal): https://huggingface.co/abliter8-ai/MiniCPM-o-5_5-FAF
- Repositorio relacionado (GitHub): https://github.com/abliter8-ai/OpenBMB-omni-faf-live
- Perfil del autor: https://huggingface.co/abliter8-ai
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
