# dsif2012/Qwen4-35B-A3B-Heretic-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-Heretic-oQ6e-mtp es una compilación cuantizada a 6 bits del checkpoint synthetic0x/Qwen4-35B-A3B-Heretic, que a su vez es una ablación de rechazo (refusal ablation) del modelo oficial Qwen/Qwen4-35B-A3B. La publica el usuario dsif2012 y está orientada exclusivamente a inferencia en Apple Silicon mediante la librería MLX y el cuantizador oMLX v0.8.5. El modelo conserva la arquitectura MoE del original (35B parámetros nominales, 3B activos) y añade una cabeza MTP (multi-token prediction) para habilitar decodificación especulativa en chips de Apple.

El interés de esta ficha radica en dos particularidades. Por un lado, elimina el comportamiento de rechazo del modelo base, de modo que responde a peticiones que el original declina; el autor advierte explícitamente de la responsabilidad de quien lo despliega. Por otro, es una de las pocas builds MLX documentadas que reincorpora la cabeza MTP, ausente en el checkpoint fuente, lo que mejora el rendimiento de decodificación entre un 20 % y un 25 % según las mediciones del autor.

El repositorio ocupa 48,5 GB en disco, requiere unos 47 GB de memoria durante el servicio con la tabla n-gram residente y está pensado para equipos con 96 GB de RAM o más. La licencia declarada es Apache 2.0, heredada del modelo Qwen original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP |
| Parámetros totales | 56.823.261.843 (56,8B almacenados) |
| Parámetros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits (oQ6e, group size 64); media de ≈6,83 bits/peso; tabla n-gram a 4 bits o más; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), shard adicional `model-mtp.safetensors` para la cabeza MTP |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B original: un transformer con mezcla de expertos que activa aproximadamente 3B parámetros por token sobre un total de 56,8B almacenados. Incluye una torre de visión en BF16 (el pipeline declarado es image-text-to-text) y una tabla n-gram (PLE) integrada en los pesos, que oQ mantiene a 4 bits o más. La cabeza MTP, compuesta por 76 tensores (510 MB), se injertó desde la build Uncensored-oQ4e-mtp del mismo autor, ya que el checkpoint fuente no incluía tensores MTP pese a lo que indicaba su model card.

El proceso de cuantización empleó oMLX v0.8.5 con `quantize_oq_streaming`, nivel 6, variante oQe (enhanced), group size 64 y `trust_remote_code=True`. La calibración se hizo con una imatrix oQe de 1024 muestras × 512 tokens del conjunto `oqe_code_multilingual`, seguida de refinamiento por error de salida sobre las 40 capas. Antes de cuantizar se corrigieron los ficheros `config.json`, `generation_config.json` y `processor_config.json`, que el checkpoint fuente había guardado con campos renombrados por una versión dev de transformers; se sustituyeron por las versiones oficiales byte a byte. El autor indica que la cabeza MTP opera a precisión oQ4e (mayoritariamente 4 bits, parte en 8 bits) y que su precisión solo afecta a la velocidad de borrador, no a la salida final, ya que cada token propuesto se verifica con el modelo principal. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno sobre la base del Qwen4-35B-A3B original.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión conservada en BF16.
- Generación de código y matemáticas, apoyada por el conjunto de calibración `oqe_code_multilingual`.
- Decodificación especulativa mediante cabeza MTP, con aceleración de decodificación de 122 a 151 tok/s en el hardware de referencia.
- Comportamiento sin rechazo (ablación Heretic): responde a peticiones que el modelo original declina.
- Soporte multilingüe: no disponible en detalle; la calibración sugiere cobertura de código y varios idiomas.
- Tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.

## Casos de uso

- Evaluación de seguridad y alineación en investigación: el modelo permite estudiar cómo se comporta un Qwen4 sin capa de rechazo en escenarios controlados, comparando respuestas con el checkpoint original para medir el efecto de la ablación.
- Generación de código en local sobre Apple Silicon: con 3B parámetros activos y decodificación a 151 tok/s en un M5 Max, es viable para autocompletado y generación de funciones en un IDE sin depender de la nube.
- Procesamiento de documentos con imagen y texto: la torre de visión permite extraer información de capturas, diagramas o formularios combinándolos con instrucciones textuales en un mismo prompt.
- Prototipado de asistentes conversacionales sin filtros editoriales: útil para guiones, ficción o simulación de personajes donde el rechazo del modelo base resulta un obstáculo, siempre con revisión humana posterior.
- Inferencia privada en estación de trabajo: al ejecutarse íntegramente en local con MLX, los datos no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Investigación sobre cuantización y decodificación especulativa: la build documenta el efecto de MTP y de la precisión en la aceptación de borradores, y sirve como referencia para comparar oQ3e, oQ4e, oQ5e y oQ6e en el mismo pipeline.
- Análisis de texto largo en local: aunque la longitud de contexto no está documentada, el modelo admite contextos extensos con coste adicional de KV cache, adecuado para resumir o clasificar corpus privados.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad de decodificación en un Mac Studio M5 Max de 128 GB con oMLX y kernels nativos, una petición a la vez, contextos cortos, thinking desactivado y mediana sobre 3 prompts × 2 ejecuciones. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

| Build | Disco | Memoria en servicio | Decodificación MTP off → on | Mac sugerido |
|---|---:|---:|---:|---|
| Uncensored-oQ3e-mtp | 30,9 GB | ≈30 GB (est.) | 143 → 160 tok/s | 48 GB+ |
| Uncensored-oQ4e-mtp | 35,2 GB | 34 GB (medido) | 139 → 175 tok/s | 64 GB+ |
| Uncensored-oQ5e-mtp | 41,9 GB | ≈41 GB (est.) | 129 → 156 tok/s | 64 GB+ |
| Heretic-oQ4e-mtp | 35,2 GB | ≈34 GB (est.) | 134 → 174 tok/s | 64 GB+ |
| Heretic-oQ6e-mtp | 48,5 GB | 47 GB (medido) | 122 → 151 tok/s | 96 GB+ |

Las cinco builds superaron una comprobación interna de 9 tareas (9/9, 0 rechazos). El autor señala que con MTP la aceptación del borrador cae al reducir la precisión, por lo que oQ3e resulta más lento que oQ4e con MTP activado.

## Requisitos de hardware

- Memoria: unos 47 GB de footprint del proceso oMLX con la tabla n-gram residente en contexto corto; los contextos largos requieren más para la KV cache.
- Equipo recomendado: Mac con 96 GB de RAM o más, asumiendo el límite por defecto de macOS de aproximadamente el 75 % de la RAM para GPU (96 GB → ~72 GB utilizables).
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en Mac de 48 o 64 GB sin recurrir a builds menores (oQ3e u oQ4e).
- Despliegue: exclusivamente MLX mediante oMLX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Aviso del autor: si el guardián de memoria de oMLX se configura por debajo de lo que necesita la build, la tabla n-gram se mueve a SSD y la decodificación se ralentiza unas 2,5 veces; conviene dejar varios GB de margen.
- Latencia y throughput: 122 tok/s sin MTP y 151 tok/s con MTP en el hardware de referencia; el límite de memoria puede elevarse con `sudo sysctl iogpu.wired_limit_mb=...` bajo responsabilidad del usuario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-oQ6e-mtp (este) | 56,8B totales / 3B activos | no disponible | 6 bits oQe, MLX | Apache 2.0 | Hugging Face, 456 descargas |
| Qwen4-35B-A3B-Heretic-oQ4e-mtp | 56,8B totales / 3B activos | no disponible | 4 bits oQe, MLX | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 56,8B totales / 3B activos | no disponible | 4 bits oQe, MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B nominales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparación se limita a las builds del mismo autor y al modelo base, ya que no se dispone de datos de benchmarks frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- El modelo tiene eliminado el comportamiento de rechazo: responderá a peticiones que el original declina. El autor responsabiliza al usuario del cumplimiento legal y de la licencia Qwen, y desaconseja desplegarlo ante usuarios finales sin salvaguardas propias.
- Riesgo elevado de contenido dañino, sesgado o inapropiado en producción; requiere filtros y moderación externos.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la ausencia de benchmarks publicados que permitan calibrar su fiabilidad.
- Longitud de contexto e idiomas soportados no documentados; no se deben asumir cifras del modelo base sin verificación.
- Compatibilidad limitada a MLX y Apple Silicon; no hay rutas de despliegue documentadas para CUDA, vLLM o llama.cpp.
- La cabeza MTP está a precisión oQ4e y fue injertada manualmente; el autor advierte que oMLX no soporta de forma nativa la combinación MTP para `qwen4_moe`, lo que introduce riesgo de mantenimiento.
- El consumo de memoria (47 GB) deja poco margen en equipos de 64 GB; configuraciones por debajo del umbral degradan el rendimiento drásticamente.
- Solo 1 like y 456 descargas en el momento de la consulta: comunidad pequeña, sin validación externa independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ6e-mtp
- Modelo base (ablación Heretic): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build Uncensored-oQ3e-mtp: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ3e-mtp
- Build Uncensored-oQ4e-mtp: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Build Uncensored-oQ5e-mtp: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Build Heretic-oQ4e-mtp: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ4e-mtp
