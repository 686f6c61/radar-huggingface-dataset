# Arrosam/Looped-Qwen4-35B-A3B-oQ6e-mtp-max-context

## Resumen

Looped-Qwen4-35B-A3B-oQ6e-mtp-max-context es un checkpoint MLX publicado por el usuario Arrosam que combina tres modificaciones sobre el modelo base Qwen/Qwen4-35B-A3B: una cuantizacion mixta de 6 bits (oQ6e), un adaptador de bucle de profundidad recurrente (T=3) que expande el backbone de 40 a 72 capas efectivas, y un esquema de compresion de cache KV llamado WHT-INT4 con ventana caliente en FP16. El objetivo es habilitar contextos de hasta 1.048.576 tokens en Apple Silicon sin agotar la memoria unificada de un Mac de 64 GB.

El modelo esta disenado especificamente para el runtime oMLX y requiere `trust_remote_code` activado, ya que el repositorio incluye codigo propio (`looped_qwen4_model.py`) con kernels Metal para el empaquetado y desempaquetado disperso de la cache KV cuantizada. La arquitectura subyacente es un transformer MoE con atencion lineal GDN (Gated DeltaNet) y atencion dispersa QSA, mas una tabla n-gram de 20B parametros (PLE) que puede residir en SSD.

Es relevante porque demuestra una via practica para servir contextos de un millon de tokens en hardware de consumo Apple, con benchmarks medidos de velocidad de decodificacion (43,8-49,3 tok/s con MTP) y recuperacion exacta en pruebas needle-in-a-haystack sobre la zona fria de la cache. La licencia es Apache 2.0 y el repo ocupa 48,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal GDN + atencion dispersa QSA, bucle de profundidad recurrente T=3 y MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo base, no verificado en la informacion disponible) |
| Longitud de contexto | Hasta 1.048.576 tokens (max_context_window configurado a 1048576) |
| Tipos de cuantizacion | oQ6e mixta: 6,665 bpw en backbone, 6,859 bpw total; cache KV en WHT-INT4 (4 bits simetrico) con ventana caliente FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El backbone es un transformer MoE con dos mecanismos de atencion combinados: 54 capas de atencion lineal GDN (Gated DeltaNet) y 18 ranuras de atencion completa dispersa QSA. El adaptador de bucle recurrente T=3, tomado de sliderforthewin/Looped-Qwen4-35B-A3B (variante `mlx/default_t3` con `delta_rms_match`), aplica recurrencia sobre las capas L12..L27, lo que expande el modelo de 40 a 72 capas efectivas sin incrementar el numero de parametros. Se preserva el mecanismo Lightning MTP del checkpoint base, que aporta una aceleracion de decodificacion del 67-77% con paridad exacta en modo greedy.

La innovacion principal es la compresion de la cache KV de las ranuras QSA. Los vectores frios (D=256) se rotan con una transformada de Walsh-Hadamard de Rademacher fija para dispersar outliers de canal y se cuantizan a INT4 simetrico (132 B por vector: 128 B empaquetados en uint8 mas 4 B de escala fp32), usando kernels Metal de tipo simdgroup-butterfly para el empaquetado y de recogida dispersa para el desempaquetado. La ventana caliente (64 tokens sink mas 4096 tokens recientes) permanece en FP16 sin comprimir, y el indexador QSA de 128 dimensiones se mantiene en FP16 exacto para no perder precision en la seleccion de bloques. Los bloques comprimidos se integran de forma nativa en la cache de prefijos en SSD de oMLX. No se dispone de informacion sobre el dataset de entrenamiento ni sobre fases de RLHF o DPO en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text (pipeline declarado), con vision integrada en el checkpoint base.
- Razonamiento multi-paso y modo thinking, con parser de razonamiento `qwen_3_5` configurado en oMLX.
- Contexto largo extremo: hasta 1M tokens con cache KV comprimida.
- Multi-token prediction (MTP) para acelerar la decodificacion.
- Recuperacion exacta en contextos largos: 4/4 needles verbatim en pruebas a 36K con las agujas fuera de la ventana caliente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto se puede cargar un arbol de codigo extenso y hacer preguntas cruzadas entre ficheros sin trocear, aprovechando la ventana caliente FP16 para las partes mas consultadas.
- Procesamiento de expedientes legales o contractuales: ingestar cientos de paginas en una sola sesion y mantener recall verbatim sobre clausulas situadas en la zona fria de la cache, gracias a la cuantizacion WHT-INT4 con recuperacion exacta verificada.
- Asistencia sobre documentacion tecnica extensa: manuales de miles de paginas con recuperacion de fragmentos concretos, apoyandose en la cache de prefijos en SSD para reanudar sesiones con 1,41 s de TTFT tras recarga.
- Investigacion con corpus academicos: resumir y comparar decenas de papers en una unica ventana, usando el indexador QSA en FP16 para seleccion precisa de bloques relevantes.
- Desarrollo local en Mac: servir el modelo en oMLX con 29,1 GB de RAM activa en un Mac de 64 GB, adecuado para prototipado offline sin GPU dedicada.
- Transcripcion y analisis de imagenes con texto largo: al ser image-text-to-text, permite describir diagramas o capturas dentro de un contexto documental amplio.
- Evaluacion de recuperacion en contextos largos: banco de pruebas para needle-in-a-haystack y tareas de long-context, con metricas reproducibles de velocidad y memoria.

## Benchmarks y rendimiento

Resultados medidos en Apple Silicon con oMLX, `qwen4_ple_ssd_offload: true`, `activation_fp16_enabled: true` y `mtp_enabled: true`:

| Metrica | Valor |
|---|---|
| Carga del modelo | 12,1 s, 29,10 GB de RAM activa |
| Velocidad de decodificacion con MTP | 43,8-49,3 tok/s (frente a ~25 tok/s sin MTP) |
| Paridad greedy con MTP | 100% bit-exacta |
| Prefill en frio a 36K | 639,6 tok/s |
| Needle-in-a-haystack a 36K (4 agujas fuera de la ventana caliente) | 4/4 recall verbatim exacto |
| Restauracion de cache de prefijos SSD a 36K tras recarga completa | 1,41 s TTFT, 4/4 recall exacto |
| Kernel Metal WHT-INT4 gather-unpack a 64K | 0,297 ms frente a 0,807 ms en FP16 (2,72x mas rapido) |
| Error maximo del kernel frente a referencia FP32 | 0,000e+00 |
| Similitud coseno con 50x outliers de canal | 0,9963 (frente a 0,9799 en INT4 simple) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM: 29,1-30,8 GB de pesos con SSD N-gram Offload activado; 48,7 GB si la tabla n-gram PLE de 17,9 GB permanece en memoria.
- Cache KV a 1M tokens: ~14,1 GiB con WHT-INT4 y ventana caliente de 4K, frente a ~40,7 GiB en FP16.
- RAM total a 1M de contexto: ~43,2 GB con offload, lo que permite ejecutarlo en un Mac de 64 GB; sin offload requiere ~69,8 GB y provoca OOM en 64 GB.
- Hardware objetivo: Apple Silicon exclusivamente (kernels Metal y libreria MLX); no hay soporte para GPU NVIDIA en la informacion disponible.
- Despliegue: oMLX (runtime especifico), con `trust_remote_code: true` obligatorio. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 48,7 GB de repo; los bloques de prefijo QSA en SSD ocupan 55,43 MiB por bloque de 4K tokens (frente a 162,86 MiB sin compresion).
- Latencia: TTFT de 1,41 s en restauracion de cache a 36K; prefill de 639,6 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-oQ6e-mtp-max-context | 56,8B totales (3B activos, segun nombre) | 1.048.576 | oQ6e + WHT-INT4 KV | Apache 2.0 | MLX / oMLX en Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos, segun nombre) | no disponible | original | Apache 2.0 | Multiples runtimes |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | mismo backbone | no disponible | oQ6e 6 bits | Apache 2.0 | MLX |
| sliderforthewin/Looped-Qwen4-35B-A3B | mismo backbone con bucle T=3 | no disponible | original | no disponible | MLX |

La ventaja diferencial frente a los checkpoints intermedios es la combinacion de bucle T=3, MTP y compresion KV WHT-INT4 con integracion en la cache de prefijos SSD de oMLX, que reduce el footprint de cache a 1M tokens en un 65,9% respecto a FP16.

## Limitaciones y advertencias

- Requiere `trust_remote_code: true`: el repositorio incluye codigo Python y kernels Metal propios que se ejecutan al cargar el modelo.
- Exclusivo de Apple Silicon y del runtime oMLX; no es portable a otras plataformas sin reimplementar los kernels.
- El bucle T=3 modifica el comportamiento del modelo base; puede degradar tareas que no se beneficien de la profundidad recurrente.
- La cuantizacion WHT-INT4 introduce perdida en la zona fria de la cache; la ventana caliente de 4K tokens mitiga el efecto, pero prompts de sistema muy largos pueden sufrir perdida de precision.
- Riesgo de alucinacion inherente al modelo base, no caracterizado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; sin garantias de rendimiento multilingue.
- La tabla n-gram PLE de 20B parametros en SSD introduce latencia de lectura si el almacenamiento es lento; se recomienda SSD NVMe.
- Licencia Apache 2.0 permite uso comercial, pero el codigo personalizado del autor no incluye garantias explicitas.
- Sin soporte documentado de tool calling ni function calling.
- Comunidad practicamente inexistente: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de los benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/Arrosam/Looped-Qwen4-35B-A3B-oQ6e-mtp-max-context
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint cuantizado de partida: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Adaptador de bucle: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Runtime oMLX: https://github.com/jundot/omlx
- Herramienta de cuantizacion oQ: https://git (enlace incompleto en la model card)
