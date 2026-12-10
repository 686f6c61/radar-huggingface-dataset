# beamster/Qwen4-35B-A3B-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-4bpw es una cuantizacion del modelo Qwen/Qwen4-35B-A3B realizada por el usuario beamster, orientada especificamente a la inferencia en Apple Silicon mediante el motor Sushi. Se trata de un modelo de arquitectura MoE (mixture of experts) con 40 capas y 256 expertos enrutados por capa, cuantizado con la tecnica STQ (trellis quantization) a 4.0 bits por peso en los expertos enrutados y 6.0 bpw en el tronco denso y el lm_head, preservando la torre de vision y los routers en BF16/F32.

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4 de Alibaba, con 30.887.619.987 parametros totales segun los safetensors del repositorio (aunque la nomenclatura comercial indica 35B, lo que sugiere que el conteo real de parametros difiere del nombre). La cuantizacion reduce el peso residente en GPU a 18.41 GiB, permitiendo ejecutar un modelo de esta escala en equipos Apple Silicon de gama alta con 128 GB de memoria unificada, incluyendo contexto completo de 1M tokens.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar modelos MoE de gran escala en hardware de consumo Apple, con decodificacion especulativa mediante MTP (multi-token prediction) y soporte opcional de razonamiento en bucle (looped reasoning), manteniendo una calidad cercana al modelo BF16 de referencia con una divergencia KL media de 0.049943 en el fixture 8cat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con 40 capas y 256 expertos enrutados por capa, mas capa MTP con QSA+MoE |
| Parametros totales | 30.887.619.987 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | STQ PAIR1 K4.0 (expertos enrutados), STQ SPEC1 K6.0 (tronco denso y lm_head), STQ PAIR1 K3.0 (expertos MTP), 8-bit affine (embed_tokens, HC, GDN gates, PLE, MTP denso), BF16/F32 (vision tower, routers, norms) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas, cada una con 256 expertos enrutados, lo que configura una arquitectura de mezcla de expertos de grano fino. La cuantizacion STQ emplea trellis quantization con alineacion KL de extremo a extremo para los expertos enrutados (4.0 bpw) y el tronco denso (6.0 bpw), mientras que las proyecciones de embeddings, gates GDN, proyecciones PLE y el MTP denso se mantienen en 8 bits con group_size de 64 o 128. La torre de vision, los routers y las normas se preservan sin cuantizar en BF16 o F32.

Una innovacion destacable es la inclusion de una capa MTP (multi-token prediction) con QSA+MoE, cuantizada a 3.0 bpw, que actua como draft layer para decodificacion especulativa. Ademas, el paquete incorpora opcionalmente el modelo Looped-Qwen4-35B-A3B (v2.2, recurrencia pura sin LoRAs, 22.8 MiB) bajo el directorio loop/, con tres pasadas entrenadas y valores por defecto de LoopCD (omega=0.04, ref=prev), desactivado salvo que se active el flag --loop. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B es un modelo de lenguaje de gran escala con capacidad de razonamiento multi-paso.
- Codigo y matematicas: heredadas del modelo base, aunque no se proporcionan benchmarks especificos en la informacion disponible.
- Vision: incluye torre de vision preservada en BF16 (576.1 MiB), lo que indica soporte de entrada multimodal de imagenes.
- Tool calling / function calling: no confirmado explicitamente en la model card, aunque es una capacidad habitual en la familia Qwen4; no disponible como dato verificado.
- Razonamiento en bucle (looped reasoning): opcional mediante el flag --loop, con profundidades configurables (d=2 por defecto, d=3 para maxima profundidad) y parametros LoopCD ajustables.
- Decodificacion especulativa: capa MTP integrada que acelera la generacion (hasta 211.6 tok/s en contexto de 8k).
- Contexto largo: ventana de 1.048.576 tokens con kv-quant=8.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta disenado para ejecutarse en equipos Mac con chip M-series y 128 GB de memoria unificada, permitiendo disponer de un MoE de 30.9B parametros en local sin GPU dedicada. El peso residente en GPU es de 18.41 GiB y el bill total con contexto de 1M tokens es de 38.23 GiB.
- Procesamiento de documentos largos: con 1M tokens de contexto, el modelo puede ingerir libros completos, bases de codigo o expedientes extensos en una sola pasada, usando el modo kv-quant=8 para gestionar la memoria de la cache KV.
- Asistentes de codigo en local: la capa MTP y la decodificacion especulativa permiten alcanzar 204.7-211.6 tok/s en contextos de 4k-8k, adecuado para autocompletado y generacion de codigo interactiva en el propio portatil del desarrollador.
- Analisis de imagenes con contexto largo: la torre de vision preservada en BF16 permite tareas de comprension visual combinadas con documentos extensos, como analisis de graficos dentro de informes de multiples paginas.
- Razonamiento profundo con looped reasoning: activando --loop con profundidad d=3 y omega=0.10 se obtiene el maximo rendimiento en tareas de razonamiento (segun la model card, "ties #1 u4/ent"), util para problemas matematicos o logicos complejos que requieren pasadas recurrentes.
- Despliegue en pipelines de investigacion: al ser un paquete MLX con licencia Apache 2.0, puede integrarse en flujos de experimentacion con modelos MoE cuantizados, comparando calidad (KLD) y throughput frente al BF16 de referencia.
- Prototipado de agentes con contexto masivo: la combinacion de 1M de contexto, vision y decodificacion rapida permite construir agentes que mantengan historiales largos de interaccion y documentos de referencia sin truncamiento.

## Benchmarks y rendimiento

La model card proporciona datos de calidad (KLD frente a referencia BF16) y throughput en Apple Silicon M5 Max de 128 GB:

| Fixture | Mean KLD (to-EOS) | Top-1 agreement |
|---|---:|---:|
| 8cat (16x512) | 0.049943 | 93.68% |
| code8-prose8 (16x512) | 0.035642 (0.036890 full) | 94.34% |

| Contexto | Prefill (tok/s) | TTFT | Decode (tok/s, MTP) |
|---|---:|---:|---:|
| 4k | 4.677 | 0.91 s | 204.7 |
| 8k | 4.386 | 1.01 s | 211.6 |
| 16k | 3.958 | 2.14 s | 177.6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18.41 GiB de pesos residentes en GPU; 21.30 GiB de bill del modelo incluyendo arenas y margenes; 38.23 GiB total con contexto completo de 1M tokens (kv-quant=8, mtp=on, vision=on).
- Almacenamiento en disco: 56.82 GiB (18.67 GiB de pesos + 38.15 GiB de shards BF16 de la tabla n-gram PLE, solo en SSD).
- GPU recomendadas: Apple Silicon M5 Max con 128 GB de memoria unificada (configuracion de referencia de los benchmarks). No se proporcionan datos para GPUs NVIDIA (A100, H100, RTX 4090); el formato MLX es especifico de Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con memoria unificada suficiente (128 GB en la configuracion probada). No hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: motor Sushi (sushi serve, sushi bench, sushi kld compare, sushi memory-bill). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: TTFT de 0.91-2.14 s segun contexto; decodificacion de 177.6-211.6 tok/s con MTP activado; prefill de 3.958-4.677 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-4bpw | 30.887.619.987 | 1M | STQ 4.0/6.0 bpw + 8-bit affine | apache-2.0 | Apple Silicon (MLX/Sushi) |
| Qwen/Qwen4-35B-A3B (BF16) | 30.887.619.987 | no disponible | BF16 | apache-2.0 | GPU dedicada |
| Looped-Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de benchmarks estandar para establecer una comparativa cuantitativa con alternativas de la misma categoria. La comparativa se limita al modelo base BF16 y al modelo Looped incluido como componente opcional.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: KLD media de 0.049943 en 8cat y 0.035642 en code8-prose8, con acuerdos top-1 del 93.68% y 94.34% respectivamente. No es equivalente al modelo BF16 en tareas sensibles a la precision.
- El modelo esta disenado y probado exclusivamente para Apple Silicon con el motor Sushi; no hay evidencia de funcionamiento en otras plataformas o runtimes.
- La tabla n-gram PLE (38.15 GiB) reside solo en SSD y requiere mmap/sharded pread; el rendimiento dependera de la velocidad del almacenamiento.
- El razonamiento en bucle esta desactivado por defecto; activarlo cambia el comportamiento respecto al modelo stock (T=1) y puede afectar a la coherencia si no se ajustan los parametros LoopCD.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion especifico, idiomas soportados ni restricciones adicionales de la licencia Apache 2.0 mas alla de las estandar.
- El conteo real de parametros (30.887.619.987) difiere de la nomenclatura comercial "35B"; conviene verificar la configuracion exacta antes de dimensionar el hardware.
- No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K) que permitan validar capacidades de razonamiento, codigo o matematicas frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo Looped: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Repositorio Sushi: https://github.com/beamivalice/sushi
