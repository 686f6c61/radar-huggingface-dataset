# Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-Strata

## Resumen

Qwen4-35B-A3B-CyberSec-Agent-v1-Strata es un ajuste fino especializado en ciberseguridad ofensiva (pentesting, red-team, uso de herramientas) construido sobre el modelo base `dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4`, a su vez derivado de `Qwen/Qwen4-35B-A3B`. Lo desarrolla el usuario Birdlex y se distribuye en el formato binario nativo `.strata v1.2`, pensado exclusivamente para el motor de inferencia Strata. La arquitectura es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, con capacidades multimodales de entrada imagen-texto y una ventana de contexto que el autor situa en el entorno del millon de tokens para despliegues concretos.

El ajuste fino se realizo con LoRA en BF16 puro y entrenamiento 100% on-policy, modificando unicamente 250 capas densas de atencion (`linear_attn` / `self_attn`) y las capas `shared_expert`. Los 10.240 expertos enrutados, routers, normas, tablas PLE, la cabeza MTP y el codificador de vision permanecen identicos al modelo upstream, lo que permite trasplantar el delta de fine-tuning sobre la compresion Scale-QAT de Strata sin reentrenar los expertos.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo sin censura orientado a tareas de seguridad, un formato de pesos propietario no compatible con los runners habituales (vLLM, llama.cpp, Ollama, LM Studio, SGLang) y un esquema de cuantizacion por capas con sidecars separados para PLE, vision y decodificacion especulativa MTP. Es, por tanto, un artefacto de nicho que exige el runtime Strata y un hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con atencion densa hibrida (`linear_attn` / `self_attn`), expertos enrutados, tablas PLE, cabeza MTP y codificador de vision |
| Parametros totales | 20.480.395.008 (~20,5B reales en safetensors; el autor denomina al modelo "35B-A3B") |
| Parametros activos | ~3B (segun denominacion del autor) |
| Longitud de contexto | Hasta 1M tokens en despliegues SGLang citados por el autor; valor nativo no confirmado |
| Tipos de cuantizacion | `.strata` Balanced-v3 (trunk denso S8_K, expertos 4,85 bpw), `.strata` Ultra (S8_K, expertos 6,21 bpw), NVFP4 (expertos), MLX 4,841 bpw, GGUF Q4_K_M |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, multilingual |
| Licencia | dealignai-community-v0.3 (licencia "other", no estandar OSI) |
| Formato de pesos | `.strata v1.2` (nativo Strata); variantes hermanas en NVFP4, MLX y GGUF |

## Arquitectura y entrenamiento

El modelo parte de un backbone MoE de Qwen4 con 35B parametros totales y 3B activos, del que solo se han ajustado 250 capas densas de atencion y las capas `shared_expert` mediante LoRA en BF16 puro con entrenamiento on-policy. El resto de componentes (10.240 expertos enrutados, routers, normas, tablas PLE, cabeza MTP y encoder de vision) se mantiene bit-identico al modelo `Qwen/Qwen4-35B-A3B` original. Esta decision de diseno permite que el delta de fine-tuning se trasplante directamente sobre la compresion Scale-QAT del motor Strata, preservando la calibracion `v3_antiloop_langdrift_wsp_qat` que compensa bucles de generacion y deriva de idioma.

La innovacion tecnica principal es el empaquetado en `.strata v1.2`: el trunk denso se codifica con transformada FWHT-128 y superbloques S8_K de 8 bits, mientras que los expertos enrutados usan compresion Scale-QAT por experto con precision variable segun el pack (4,85 bpw en Balanced-v3, 6,21 bpw en Ultra). La variante Ultra reporta un SQNR mediano de 44,66 dB y un 97,6% de coincidencia top-1 con el modelo upstream. Se incluyen sidecars separados para la tabla PLE (Q4 o Q8_0), el encoder de vision y la cabeza MTP de decodificacion especulativa. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), segun los tags `reasoning` y `uncensored`.
- Capacidades de ciberseguridad ofensiva: pentesting, red-team y tareas de seguridad derivadas del ajuste especializado.
- Uso de herramientas y agentes multi-paso (tags `agent`, `tool-use`, `strix`).
- Entrada multimodal imagen-texto mediante el codificador de vision incluido como sidecar opcional.
- Decodificacion especulativa mediante cabeza MTP (`--mtp ... --spec 2`).
- Soporte multilingue declarado en ocho idiomas (en, zh, ja, ko, de, fr, es y multilingue).
- Capacidad de contexto largo (hasta 1M tokens en configuraciones SGLang citadas).

## Casos de uso

- Auditorias de seguridad automatizadas: el modelo puede ejecutar flujos de reconocimiento y explotacion guiados por herramientas, aprovechando su entrenamiento especifico en pentesting y su soporte de tool calling para encadenar comandos y analizar resultados.
- Red-team de aplicaciones y APIs: con el modo agente y contexto largo, puede mantener el estado de un ejercicio ofensivo multi-fase y correlacionar hallazgos entre peticiones.
- Analisis de trafico y logs de seguridad: la ventana de contexto extendida permite ingerir grandes volumenes de registros y razonar sobre ellos en una sola pasada, sin truncar evidencia.
- Generacion de informes de vulnerabilidades: a partir de la salida de escaneres y pruebas manuales, el modelo redacta hallazgos estructurados con contexto tecnico.
- Asistente de formacion en seguridad ofensiva: en entornos controlados, sirve como tutor para explicar tecnicas de explotacion y contramedidas, con la salvedad de su naturaleza sin censura.
- Procesamiento de capturas y diagramas: gracias al encoder de vision, puede interpretar imagenes de interfaces, topologias de red o capturas de pantalla durante un ejercicio.
- Investigacion de modelos sin censura: util para estudiar el comportamiento de modelos alineados frente a no alineados en tareas sensibles, siempre en marcos legales y eticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas de fidelidad de cuantizacion: SQNR mediano de 44,66 dB y 97,6% de coincidencia top-1 con el modelo upstream para el pack Ultra, y `max_abs_diff = 0.0` en los expertos de la variante NVFP4.

## Requisitos de hardware

- VRAM estimada: el pack Balanced-v3 ocupa 24,87 GB y el Ultra 28,08 GB; sumando sidecars PLE (11,52 GB en Q4 o 21,76 GB en Q8_0), vision (0,89 GB) y MTP (0,38 GB) el total supera los 37 GB en la configuracion mas ligera.
- GPU recomendadas: RTX 3090 / 4090 y RX 7900 para Balanced-v3; RTX 5090, Radeon R9700, DGX Spark y equipos con 48 GB o mas de memoria unificada para Ultra; la variante NVFP4 apunta a DGX Spark GB10 (128 GB UMA), RTX PRO 6000 96 GB, B200 o 2x RTX 5090.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con el pack Balanced-v3 y PLE en Q4, siempre que se disponga de RAM de sistema suficiente para los sidecars.
- Opciones de despliegue: exclusivamente el motor Strata (`strata-q4-lite` sobre CUDA, HIP o SYCL, y conversion Strata Metal en macOS). No es compatible con SGLang, vLLM, llama.cpp, LM Studio, Ollama ni mlx-lm; para esos runtimes existen los repositorios hermanos NVFP4, MLX-4bit y GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-CyberSec-Agent-v1-Strata | ~20,5B reales (35B-A3B nominal) | Hasta 1M (SGLang citado) | `.strata`, solo Strata | dealignai-community-v0.3 | Hugging Face |
| Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4 | 35B-A3B | Hasta 1M (SGLang) | NVFP4, SGLang / Marlin | dealignai-community-v0.3 | Hugging Face |
| Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit | 35B-A3B | No disponible | MLX 4,841 bpw, mlx-lm | dealignai-community-v0.3 | Hugging Face |
| Qwen4-35B-A3B-CyberSec-Agent-v1-GGUF | 35B-A3B | No disponible | GGUF Q4_K_M, llama.cpp | dealignai-community-v0.3 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Formato propietario: `.strata` solo se lee con el motor Strata; no funciona en vLLM, llama.cpp, Ollama, LM Studio, SGLang ni mlx-lm.
- Modelo sin censura: el ajuste elimina los filtros de alineacion del modelo base, lo que eleva el riesgo de generar contenido ofensivo o instrucciones peligrosas si se usa sin salvaguardas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el dominio de ciberseguridad es especialmente propenso a errores plausibles.
- Licencia no estandar: `dealignai-community-v0.3` es una licencia "other"; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de idioma: aunque se declaran ocho idiomas, el entrenamiento especializado probablemente concentra el rendimiento en ingles; el resto de idiomas no esta evaluado.
- Dependencia de sidecars: sin la tabla PLE y, en su caso, el encoder de vision, el modelo no funciona correctamente; el despliegue exige gestionar varios archivos y verificar sus checksums SHA-256.
- Repositorio sin adopcion: cero descargas y cero likes en el momento de la ficha, sin validacion independiente por parte de la comunidad.
- Uso legal: las capacidades de pentesting y red-team deben emplearse solo con autorizacion expresa y en el marco legal aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-Strata
- Modelo base: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Variante NVFP4: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4
- Variante MLX-4bit: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit
- Variante GGUF: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-GGUF
- Motor de inferencia Strata: https://github.com/Niko1221/Strata
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
