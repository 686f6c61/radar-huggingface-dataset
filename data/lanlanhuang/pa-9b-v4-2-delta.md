# LanLanHuang/PA-9B-v4.2-Delta

## Resumen

PA-9B-v4.2-Delta es un paquete de pesos delta (adaptadores LoRA más cabezales de decisión latentes) publicado por LanLanHuang sobre el checkpoint base AmphionLive/AmphionLive-1.0-9B, un modelo híbrido de voz full-duplex de 9B parámetros. El modelo resuelve un problema concreto en agentes de voz: la gestión en tiempo real de turnos de conversación, interrupciones y ejecución concurrente de tareas mientras el usuario habla, mediante cabezales de decisión que no consumen tokens y una infraestructura de caché KV en streaming.

Técnicamente, el backbone de texto es Qwen3.5-9B en configuración híbrida (8 capas de atención completa y 24 capas GatedDeltaNet), acoplado a un codificador de voz causal estricto de 80 ms (nvidia/nemotron-3.5-asr-streaming-0.6b). El bundle añade 248 módulos LoRA de rango 64, seis cabezales de acción (WAIT/HOLD/PREPARE/COMMIT/SUPERSEDE/CANCEL), un puntero de slots anclado al modelo de 9B y un YieldHead independiente.

Es relevante ahora porque propone mecanismos de control de transacciones (T0/T1/T2) y decodificación full-duplex no bloqueante (streaming KV cache, Ring/Rolling KV Cache, fork CoW) que son difíciles de encontrar en modelos de voz abiertos. No obstante, el autor advierte explícitamente que se trata de un checkpoint de investigación y prototipado entrenado sobre un dataset sintético pequeño de 2.880 episodios, no escalado a corpus reales de usuarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + SSM: Qwen3.5-9B (8 capas Full-Attention + 24 capas GatedDeltaNet) con codificador de voz causal de 80 ms |
| Parámetros totales | 9B (modelo base AmphionLive-1.0-9B); bundle delta de ~350-450 MB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (referencia); no se documentan otras cuantizaciones |
| Idiomas soportados | Chino mandarín (zh), inglés (en) y code-switching zh/en |
| Licencia | Apache-2.0 (los pesos base NO se redistribuyen) |
| Formato de pesos | safetensors (adapter_lora.safetensors), PyTorch (.pt para cabezales) |

## Arquitectura y entrenamiento

El modelo es un adaptador delta sobre AmphionLive-1.0-9B, cuyo backbone de texto es XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (Qwen3.5-9B híbrido: 8 capas de atención completa y 24 capas GatedDeltaNet). El codificador de voz es nvidia/nemotron-3.5-asr-streaming-0.6b con `att_context_size=[56, 0]`, estrictamente causal a 80 ms (12,5 Hz). El bundle contiene 248 módulos lineales LoRA con r=64 y alpha=32, seis cabezales de decisión de 0 tokens (acción de 6 vías, puntero de slots contrastivo anclado al 9B, YieldHead independiente y una ventana de audio causal de 3 capas con 48 KiB de KV rodante), más un módulo UserChannelFusion.

El entrenamiento se realizó con GRPO en línea (grupo ganador G1, "Online Dr. GRPO") sobre un dataset sintético bilingüe de 2.880 episodios. La infraestructura de inferencia en streaming incluye prefill de prefijo troceado con marcador `[TASKS]` (81,2 ms), Attention-Sink con Ring/Rolling KV Cache (1,38-2,82 ms), fork híbrido CoW fila 0 a fila 1 (73% de copia ahorrada), verificación Echo-Clean en fila 1 (80,9 ms) e inyección incremental de KV. El control de transacciones T0/T1/T2 permite ejecución multi-intención concurrente y gestión de interrupciones.

## Capacidades

- Generación de voz a voz (speech-to-speech) full-duplex con latencia de marco de 80 ms.
- Agente de voz con gestión de turnos: los cabezales de decisión permiten WAIT, HOLD, PREPARE, COMMIT, SUPERSEDE y CANCEL sin consumir tokens de texto.
- Tool calling y ejecución multi-intención concurrente mediante tablas de tareas activas (`[TASKS]`).
- Gestión de interrupciones (talkover) con verificación Echo-Clean y rescate de hasta 5 slots.
- Streaming KV cache no bloqueante con batch b=2 y fork CoW.
- Multilingüe limitado a chino mandarín, inglés y code-switching entre ambos.
- Razonamiento y capacidades de texto heredadas del backbone Qwen3.5-9B (no evaluadas específicamente en esta ficha).
- No se documentan capacidades de visión ni de audio de salida distinto a voz.

## Casos de uso

- Atención al cliente telefónica full-duplex: el modelo permite que el usuario interrumpa mientras el agente habla y recupere el hilo mediante el control de transacciones T0/T1/T2 y el YieldHead, gestionando turnos sin cortar la respuesta en curso.
- Agentes de voz con ejecución concurrente de tareas: con la tabla `[TASKS]` y los cabezales de acción, un asistente puede iniciar una búsqueda, preparar una respuesta y confirmarla mientras el usuario sigue hablando, sin bloquear el canal de audio.
- Centros de contacto con code-switching zh/en: en escenarios bilingües asiáticos, el modelo alterna entre chino e inglés en una misma conversación con codificador de voz causal de 80 ms.
- Prototipado de investigación en interacción full-duplex: el bundle y los benchmarks crudos en `benchmarks/*.json` permiten reproducir experimentos de Ring/Rolling KV Cache, fork CoW e inyección incremental de KV sobre A100.
- Evaluación de mecanismos de decisión latente: los cabezales de 0 tokens (puntero de slots contrastivo, YieldHead) sirven para estudiar cómo separar la decisión de acción de la generación de texto en agentes de voz.
- Integración en pipelines de voz en tiempo real: el servidor WebSocket de 80 ms (`pa9b.live_server`) permite conectar el modelo a sistemas de telefonía o asistentes embebidos para pruebas de latencia y throughput.
- Generación de respuestas con tool calling en asistentes de voz: el modelo puede invocar herramientas declaradas en la tabla de tareas y decidir cuándo confirmar o cancelar una acción según la intención detectada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona logs crudos en `benchmarks/*.json` (v4_2_m1, v4_2_m2, v4_2_m4_*, v4_2_streaming_kv_bench, v4_2_base_retention) y métricas de infraestructura (p50 = 68 ms por marco de 80 ms, prefill de 81,2 ms, verificación Echo-Clean de 80,9 ms), pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: 19,4 GiB en bf16 sobre una NVIDIA A100-SXM4-80GB (dato del autor).
- GPU recomendadas: NVIDIA A100-SXM4-80GB para la configuración de referencia; no se documentan pruebas en H100, RTX 4090 ni otras.
- Cabe en GPU consumer: no disponible (19,4 GiB en bf16 supera la VRAM de la mayoría de GPUs consumer; no se documentan cuantizaciones alternativas).
- Opciones de despliegue: servidor WebSocket propio (`pa9b.live_server`) y script de inferencia offline (`pa9b_infer_wav.py`) del repositorio CrazyNB/amphion-duplex-pa; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 = 68 ms por marco de 80 ms en A100; prefill de prefijo troceado 81,2 ms; Ring/Rolling KV Cache 1,38-2,82 ms; verificación Echo-Clean 80,9 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PA-9B-v4.2-Delta | 9B (base) + delta ~350-450 MB | No disponible | Sí (cabezales de decisión, streaming KV) | Apache-2.0 (base no redistribuida) | Hugging Face + GitHub |
| AmphionLive-1.0-9B | 9B | No disponible | Sí (checkpoint base) | No disponible en la información | Hugging Face |
| Qwen3.5-9B | 9B | No disponible | No (texto) | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad; el contexto y los benchmarks de las alternativas no están documentados en el material disponible.

## Limitaciones y advertencias

- Checkpoint de investigación y prototipado: entrenado sobre 2.880 episodios sintéticos, no escalado a corpus reales de usuarios; el autor lo declara explícitamente.
- Riesgo de alucinación y generalización limitada fuera de los dominios cubiertos por el dataset sintético.
- Idiomas restringidos a chino mandarín, inglés y code-switching zh/en; no hay soporte documentado para castellano ni otras lenguas.
- Los pesos base no se redistribuyen: es obligatorio descargar AmphionLive-1.0-9B, MiMo-V2.6-Distill-Qwen-9B y nemotron-3.5-asr-streaming-0.6b desde sus repositorios originales, con las licencias que cada uno imponga.
- La licencia Apache-2.0 del bundle no exime de cumplir las licencias de los modelos base y del codificador de voz.
- Requiere 19,4 GiB de VRAM en bf16; no se documentan cuantizaciones para reducir el consumo.
- Dependencia de infraestructura específica (fork CoW, Ring/Rolling KV Cache, servidor WebSocket propio) que no está integrada en frameworks estándar como vLLM o llama.cpp.
- El número de descargas (0) y likes (1) indica un modelo muy reciente y sin validación comunitaria amplia.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/LanLanHuang/PA-9B-v4.2-Delta
- Modelo base AmphionLive-1.0-9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Backbone de texto MiMo-V2.6-Distill-Qwen-9B: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Codificador de voz nemotron-3.5-asr-streaming-0.6b: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Repositorio de código e infraestructura: https://github.com/CrazyNB/amphion-duplex-pa
- Dataset de evaluación showcase: https://huggingface.co/datasets/LanLanHuang/PA-9B-Duplex-Showcase
- Repositorio upstream AmphionLive: https://github.com/AmphionTeam/AmphionLive
