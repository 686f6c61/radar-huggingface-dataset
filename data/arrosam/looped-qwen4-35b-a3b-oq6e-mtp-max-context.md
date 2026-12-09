# Arrosam/Looped-Qwen4-35B-A3B-oQ6e-mtp-max-context

## Resumen

Looped-Qwen4-35B-A3B-oQ6e-mtp-max-context es un checkpoint cuantizado para MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario Arrosam. Combina tres modificaciones sobre el modelo base: un adaptador de profundidad recurrente (looping con T=3) que expande las 40 capas originales a 72 capas efectivas, la preservacion de Lightning Multi-Token Prediction (MTP) del checkpoint oQ6e de mlx-community, y un esquema de cache KV comprimido en INT4 mediante Walsh-Hadamard Transform (WHT) que permite alcanzar contextos de hasta 1.048.576 tokens en Apple Silicon.

El modelo esta disenado especificamente para oMLX sobre chips Apple (M1 Ultra en las mediciones publicadas) y no requiere parches en la aplicacion oMLX. Su propuesta principal es reducir drasticamente el consumo de memoria del cache KV en contextos largos: de aproximadamente 40,7 GiB a 14,1 GiB en 1M de tokens, lo que permite ejecutar contexto de un millon de tokens en un Mac de 64 GB. El repositorio ocupa 48,7 GB y los pesos reales suman 56.823.261.843 parametros segun safetensors.

El checkpoint es multimodal (pipeline image-text-to-text), hereda la licencia Apache 2.0 del modelo base y esta cuantizado a 6 bits en el backbone (6,665 bpw) con 6,859 bpw total. Es relevante para desarrolladores que quieran probar tecnicas de contexto largo, cuantizacion agresiva del KV cache y decodificacion especulativa en hardware de consumo Apple, aunque su naturaleza experimental y la dependencia de codigo remoto limitan su uso en produccion convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal GDN y atencion full dispersa QSA; adaptador de bucle recurrente (T=3) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con cache KV comprimido; ventana caliente FP16 de 64 sink + 4.096 tokens recientes |
| Tipos de cuantizacion | oQ6e (6 bits mixto, 6,665 bpw backbone / 6,859 bpw total); KV cold en WHT-INT4 simetrico; ventana caliente e indexador QSA en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con atencion hibrida: 54 capas de atencion lineal GDN (Gated DeltaNet) y 18 capas de atencion full dispersa QSA (Query Sparse Attention), sobre un backbone original de 40 capas. El adaptador de bucle recurrente (`T=3`, capas `L12..27`, variante `v4` con `delta_rms_match`) reutiliza bloques de capas para expandir el backbone a 72 capas efectivas, manteniendo el numero de parametros pero incrementando la profundidad computacional. El checkpoint incluye ademas capacidad de vision y una tabla PLE (n-gram) de 20B parametros y 17,9 GB que puede residir en SSD.

La innovacion tecnica principal es la compresion del cache KV cold de las capas QSA: los vectores de dimension 256 se rotan con una transformada de Walsh-Hadamard de Rademacher fija para dispersar outliers por canal y se cuantizan a INT4 simetrico (132 bytes por vector: 128 B empaquetados uint8 + 4 B de escala fp32). La decodificacion especulativa Lightning MTP se preserva con paridad greedy bit-exacta y una aceleracion de decodificacion del 67-77%. El autor no documenta el volumen de tokens de entrenamiento ni la composicion del dataset del adaptador de bucle; el modelo base Qwen4-35B-A3B se distribuye preentrenado y el trabajo de Arrosam es de cuantizacion, fusion y adaptacion, no de entrenamiento desde cero.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Decodificacion especulativa con Multi-Token Prediction (MTP): 1,95-2,09 tokens por ciclo en las mediciones publicadas.
- Capacidad de contexto largo verificada con needle-in-a-haystack al 100% de recall verbatim en zonas frias (fuera de la ventana caliente FP16) a 20K y 36K tokens.
- Cache de prefijo persistente en SSD con restauracion comprimida (bloques QSA un 66% mas pequenos).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: el modelo permite cargar hasta 1M de tokens en un Mac de 64 GB gracias a la compresion WHT-INT4 del cache KV, lo que habilita resumir o consultar libros completos, expedientes o bases de codigo sin fragmentacion.
- Investigacion sobre cuantizacion de KV cache: sirve como banco de pruebas reproducible para evaluar el impacto de WHT-INT4 frente a FP16 en tareas de recuperacion exacta a larga distancia, con metricas publicadas de recall verbatim.
- Desarrollo y depuracion de tecnicas de decodificacion especulativa: al preservar MTP con paridad greedy bit-exacta, es util para validar implementaciones de decodificacion multi-token en MLX.
- Prototipado de asistentes conversacionales con memoria larga: la ventana caliente FP16 de 4.096 tokens recientes mas 64 sink garantiza que el prompt de sistema y los turnos recientes no sufran perdida por cuantizacion.
- Evaluacion de atencion dispersa en produccion: las capas QSA con indexador de 128 dimensiones en FP16 permiten medir el equilibrio entre velocidad de prefill (628-640 tok/s a 20K-36K) y calidad de recuperacion.
- Experimentacion con modelos multimodales cuantizados en Apple Silicon: el pipeline image-text-to-text permite probar tareas de vision-lenguaje en hardware de consumo sin GPU dedicada.
- Benchmarking de cache de prefijo en SSD: la integracion con el SSD prefix cache de oMLX (restauracion de 20K tokens en 1,35 s de TTFT) es adecuada para estudiar latencias de arranque en frio en sistemas con memoria limitada.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en Apple Silicon con oMLX (`qwen4_ple_ssd_offload: true`, `activation_fp16_enabled: true`, `mtp_enabled: true`):

| Metrica | Resultado |
|---|---|
| Carga del modelo | 12,1-12,8 s; 28,94 GB de RAM activa |
| Decodificacion contexto corto (M1 Ultra) | 52,6 tok/s wall-clock; 54,6 tok/s MTP (33,4 ms/ciclo a 1,95 tok/ciclo) |
| Decodificacion contexto 20K | 49,0 tok/s wall-clock; 50,2 tok/s MTP (38,8 ms/ciclo a 2,09 tok/ciclo) |
| Prefill frio 20K-36K | 628-640 tok/s |
| Needle-in-a-haystack 20K y 36K (zona fria) | 100% recall verbatim exacto |
| Restauracion de prefijo SSD 20K | 1,35 s TTFT, 100% recall |
| Restauracion de prefijo SSD 36K | 1,41 s TTFT, 4/4 recall exacto |
| Aceleracion MTP frente a sin MTP | 67-77% (hasta 65-75+ tok/s en codigo/texto) |
| Prefill disperso WHT a 32K | 2,48x mas rapido que unpack + FP16 nativo |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 28,94 GB de RAM activa con SSD N-gram Offload activado; aproximadamente 43,2 GB para contexto de 1M completo; 48,7 GB si la tabla n-gram de 17,9 GB reside en memoria.
- GPU recomendadas: Apple Silicon; las mediciones se realizaron en un M1 Ultra. El modelo esta disenado para oMLX y no para CUDA.
- Cabe en consumer hardware Apple: si, en Mac de 64 GB con SSD N-gram Offload; sin el, el contexto de 1M provoca OOM en 64 GB.
- Opciones de despliegue: oMLX (unico runtime soportado, con `trust_remote_code: true` obligatorio); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52,6 tok/s en decodificacion corta y 49,0 tok/s a 20K en M1 Ultra; TTFT de 1,35-1,41 s restaurando prefijo SSD de 20K-36K; prefill de 628-640 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-oQ6e-mtp-max-context | 56,8B totales / 3B activos | 1M | oQ6e + WHT-INT4 KV | Apache 2.0 | MLX / oMLX |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | FP16/BF16 | Apache 2.0 | Multiples |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 35B-A3B | no disponible | oQ6e 6 bits + MTP | Apache 2.0 | MLX |
| sliderforthewin/Looped-Qwen4-35B-A3B | 35B-A3B (72 capas efectivas) | no disponible | FP16 | Apache 2.0 | MLX |

La comparativa se limita a los checkpoints de la cadena de derivacion porque no se dispone de datos de rendimiento de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere `trust_remote_code: true`: el repositorio incluye codigo Python ejecutable (`looped_qwen4_model.py` y el tokenizer/procesador de Qwen4), lo que implica riesgo de seguridad si no se audita.
- Dependencia exclusiva de oMLX y Apple Silicon: no hay soporte documentado para CUDA, vLLM, llama.cpp ni otros runtimes.
- Modelo experimental: el adaptador de bucle y la compresion WHT-INT4 no cuentan con evaluacion academica publicada; los benchmarks son del autor y en un unico hardware (M1 Ultra).
- La cuantizacion INT4 del cache cold puede degradar tareas que dependan de recuperacion exacta fuera de la ventana caliente, aunque el autor reporta 100% de recall en sus pruebas de needle-in-a-haystack.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; no se puede confirmar cobertura multilingue.
- Sin datos publicados de tool calling, agentes ni modo thinking; no asumir su disponibilidad en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion independiente desaconseja desplegarlo en produccion sin validacion propia.
- El rendimiento depende fuertemente de la configuracion de oMLX (SSD offload, activation fp16, MTP); sin ella, el consumo de memoria y la velocidad empeoran sustancialmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Arrosam/Looped-Qwen4-35B-A3B-oQ6e-mtp-max-context
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint oQ6e con MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Adaptador de bucle: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Runtime oMLX: https://github.com/jundot/omlx
