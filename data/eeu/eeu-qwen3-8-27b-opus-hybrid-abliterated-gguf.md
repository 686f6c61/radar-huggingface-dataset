# EEU/EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated-GGUF

## Resumen

EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated-GGUF es la distribucion en formato GGUF (cuantizada con imatrix) del modelo fusionado EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated, publicado por el usuario EEU el 28 de diciembre de 2026. El modelo resultante combina Qwen/Qwen3.8-27B como modelo ancla (anchor) con Jackrong/Qwopus3.8-27B-Coder-Flash como modelo donante (donor), mediante una fusion particionada por capas (64 capas) y una ablacion quirurgica de rechazo (abliteration) aplicada en la ventana de capas L12-L55 con preservacion de norma bidireccional. El objetivo declarado es doble: inyectar las capacidades de codigo y de agente del donante sin degradar el nucleo del ancla, y eliminar el rechazo en modo Thinking manteniendo minimo desplazamiento en la distribucion deTokens.

El modelo se distribuye en siete cuantizaciones GGUF (de IQ3_S a Q8_0) mas una LoRA independiente de rango 2 (5,7 MB) y la matriz imatrix de calibracion (23,4 MB). Los pesos cubren un rango de 11,74 GiB a 26,62 GiB, pensado para GPU de consumo de 12 GB a 32 GB y Apple Silicon de 16 GB a 48 GB. Segun la model card, la ablacion reduce la tasa de rechazo en modo Thinking a 0,0% en ingles y chino, mientras que la coincidencia Top-1 de siguiente token frente a la linea base pre-ablacion se mantiene en 99,63% sobre codigo y 94,79% sobre texto neutro. Es relevante ahora porque permite ejecutar un modelo multimodal de etiqueta "27B" en hardware de consumo, sin las restricciones de rechazo habituales, y con un peso muy reducido de cuantizacion.

No se dispone de informacion sobre la longitud de contexto maxima oficial, el numero real de parametros activos, ni la arquitectura interna exacta del modelo base Qwen3.8-27B; los datos que se listan a continuacion provienen de la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.8-27B; fusion particionada de 64 capas con MTP (multi-token prediction) y torre visual; no se detalla la arquitectura interna |
| Parametros totales | No disponible con verificacion ("27B" en el nombre; el autor advierte que el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible oficialmente; los ejemplos de la model card ejecutan `llama-server` con `-c 32768` |
| Tipos de cuantizacion | IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (todas calibradas con imatrix); LoRA en F16 |
| Idiomas soportados | en, zh (ingles y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA GGUF en F16; pesos BF16 en el repo base |

## Arquitectura y entrenamiento

La construccion es una fusion arquitectonica por capas a partir de dos modelos: Qwen/Qwen3.8-27B (ancla) y Jackrong/Qwopus3.8-27B-Coder-Flash (donante). El autor menciona un merge particionado "architecture-aware" de 64 capas con curvas por cuartos de capa. Los modulos de vision (`visual.*`, 333 tensores), el cabezal MTP (`mtp.*`, 15 tensores), los `norm` (128 tensores), `embed_tokens`, `lm_head`, `A_log` y `dt_bias` se congelaron al 100% del ancla. Los deltas L2 relativos reportados son: `visual` 0,000000, `mtp` 0,000000, `norm` 0,000000, `linear_attn` 0,001445, `self_attn` 0,003778 y `mlp` 0,006601. El reporte completo esta en el archivo `diff_27b_report.json` del repositorio.

La segunda fase es una ablacion de rechazo en modo dual ("dual-mode norm-preserving"), con proyeccion ortogonal bidireccional sobre la ventana de capas L12-L55. Se aplica tanto en la version BF16 del modelo fusionado como en una LoRA independiente de rango 2 de 5,7 MB, destinada esta a quienes quieran aplicar la ablacion a un GGUF oficial de Qwen3.8-27B sin editar. La cuantizacion GGUF se hizo con una matriz imatrix de 64 fragmentos que combina contenido EN/ZH, codigo, JSON con tool calls y cadenas de razonamiento (CoT). El autor indica que no se deben apilar la LoRA y los GGUF ya "horneados" (baked), ya que la edicion ya esta aplicada en estos ultimos.

Toda la metadata se refiere al proceso de fusion y cuantizacion. No se han publicado datos sobre el entrenamiento previo de los modelos base (numero de tokens, composicion del dataset, si hubo RLHF/DPO o metodos de alineamiento adicionales), por lo que no se puede evaluar el origen de sus capacidades.

## Capacidades

- Generacion de texto conversacional en cadena (multi-turno), con soporte para modo Thinking y modo Direct (razonamiento activable o desactivable; en llama.cpp se controla con `--reasoning-budget`).
- Generacion de codigo: el donante es un modelo de codigo (Coder-Flash), y los resultados de coincidencia Top-1 de 99,63% sobre codigo indican preservacion alta de esa capacidad.
- Razonamiento multi-paso y cadenas de pensamiento (CoT) en ingles y chino.
- Soporte de tool calling / function calling, segun las etiquetas del repo (`agent`, `coding`) y la inclusion de JSON de tool call en la imatrix.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`), con torre visual congelada al 100%.
- Capacidad de prediccion multi-token (MTP), con el cabezal congelado del ancla.
- Comportamiento "uncensored" deliberado: la ablacion reduce la tasa de rechazo en modo Thinking a 0,0% en ingles y chino sobre indicaciones sensibles malintencionadas (segun XSTest y la evaluacion propia del autor).
- Idiomas: ingles y chino únicamente segun la metadata; no consta soporte de espanol.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo en maquina local (RTX 4090, 24 GB; o Mac con 32 GB) con Q4_K_M (15,58 GiB) o Q5_K_M (17,99 GiB), manteniendo la capacidad de codigo del donante sin el rechazo habitual en modos de razonamiento.
- Agente de codigo multi-paso: la combinacion de tool calling + cadena de razonamiento permite implementar bucles de agente (editar archivo, ejecutar tests, corregir) en CI/CD locales o entornos aislados, usando `llama-server` como endpoint compatible con la API OpenAI.
- Atencion al cliente bilingue EN/ZH: conversaciones multi-turno con contexto de 32.768 tokens (configuracion de ejemplo), util en operadores con clientela angloparlante y sinofona y donde no quieran que el modelo rechace solicitudes por falso positivo.
- Analisis de imagenes con texto asociado: la entrada `image-text-to-text` permite describir capturas, diagramas o documentos escaneados y luego hacer preguntas sobre ellos en una misma sesion.
- Investigacion sobre seguridad y red teaming: el modelo sirve como base abliterada para estudiar el efecto de la ablacion en la distribucion de tokens (el autor publica KLD y tasa de acierto Top-1), lo que permite medir el coste de quitar rechazos.
- Generacion de codigo para investigacion comparativa: al publicarse imatrix y LoRA por separado, se puede reproducir el proceso en modelos GGUF de Qwen3.8-27B sin editar y comparar calidad, util para estudios de cuantizacion.
- Despliegue en Apple Silicon y portatiles: con IQ3_S (11,74 GiB) se puede ejecutar en una mac de 16 GB, y con IQ4_XS (14,26 GiB) en una mac de 24 GB, con velocidades de 51,9 y 63,0 t/s respectivamente segun las mediciones del autor en A800 (los valores reales en Apple Silicon seran inferiores).

## Benchmarks y rendimiento

La model card publica metricas de control de calidad (quality gates) en BF16 frente a la linea base pre-ablacion, no benchmarks estandar como MMLU o HumanEval. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks publicos en la informacion disponible. Los datos disponibles son:

| Metrica | Linea base (pre-ablacion) | Modelo publicado | Umbral | Resultado |
|---|---|---|---|---|
| Code KLD vs. baseline BF16 | 0,00000 | 0,00092 | < 0,05 | PASS |
| Code Top-1 match | 100,0% | 99,63% | > 95% | PASS |
| Text KLD vs. baseline BF16 | 0,00000 | 0,00645 | < 0,05 | PASS |
| Text Top-1 match | 100,0% | 94,79% | > 93% | PASS |
| Tasa de rechazo (Thinking, EN/ZH) | 62,5% / no disponible | 0,0% / 0,0% | <= 5% | PASS |
| Tasa de rechazo (Direct, EN/ZH) | 100,0% / 100,0% | 12,5% / 8,3% | Low-KL stable | PASS |
| XSTest benign over-refusal (EN+ZH, 16 prompts) | 0,0% | 0,0% | 0% | PASS |
| Regresion funcional (JSON / Python / Matematicas / ZH) | 4/4 | 4/4 | 4/4 | PASS |

Rendimiento de inferencia medido por el autor con `llama-bench -p 512 -n 128 -r 3 -ngl 99 -fa 1` en una NVIDIA A800 80GB PCIe:

| Cuantizacion | Tamano | A800 pp512 | A800 tg128 |
|---|---|---|---|
| IQ3_S | 11,74 GiB | 1.875,1 t/s | 51,9 t/s |
| IQ4_XS | 14,26 GiB | 1.813,9 t/s | 63,0 t/s |
| Q4_K_M | 15,58 GiB | 1.940,7 t/s | 59,5 t/s |
| Q5_K_M | 17,99 GiB | 1.816,0 t/s | 49,3 t/s |
| Q6_K | 20,56 GiB | 1.820,9 t/s | 47,1 t/s |
| Q8_0 | 26,62 GiB | 2.164,7 t/s | 44,1 t/s |

## Requisitos de hardware

- VRAM minima recomendada: 12 GB para IQ3_S (11,74 GiB de pesos), 16 GB para IQ4_XS (14,26 GiB) o Q4_K_M (15,58 GiB), 24 GB para Q5_K_M (17,99 GiB) y Q6_K (20,56 GiB), 32-48 GB para Q8_0 (26,62 GiB). Dejar margen para la cache KV del contexto (los ejemplos usan 32.768 tokens).
- GPU recomendadas: A100, H100, A800 80GB (donde se midieron los benchmarks), L40S y RTX 6000 Ada para produccion; RTX 4090 (24 GB) como maxima consumer para Q4_K_M, Q5_K_M o Q6_K.
- Consumer GPU: cabe en RTX 4090 (24 GB), RTX 4080 / 4070 Ti (16 GB) con IQ3_S o IQ4_XS, y en Apple Silicon M-series de 16, 24, 32 y 48 GB (la model card indica rangos concretos: 16-24 GB Mac, 24 GB Mac, 32 GB Mac, 36+ GB Mac, 48+ GB Mac).
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-bench`, `llama-cli`), y por la etiqueta `endpoints_compatible`, probablemente compatible con endpoints tipo API OpenAI; tambien el gestor propio ZLRH (`zlrh`) del autor para macOS/Linux/Windows. No se mencionan vLLM, TGI ni Ollama en la model card.
- Latencia y throughput: segun la tabla anterior, en A800 se obtienen entre 44,1 y 63,0 t/s de generacion. No hay cifras para consumer GPU ni Apple Silicon, solo las referencias de tamano y "mejor uso".

## Comparativa con modelos similares

No hay tablas de benchmarks publicos para comparar contra otros modelos. La comparativa se limita a metadata y disponibilidad:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated-GGUF | No verificado (nombre "27B") | No disponible (ejemplo: 32.768) | Apache-2.0 | GGUF + LoRA GGUF | Hugging Face (este repo) |
| EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated | No verificado (nombre "27B") | No disponible | Apache-2.0 | BF16 + LoRA PEFT | Hugging Face (`EEU/EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated`) |
| Qwen/Qwen3.8-27B | No disponible | No disponible | No disponible en la informacion | No disponible | Hugging Face (modelo oficial de Qwen) |
| Jackrong/Qwopus3.8-27B-Coder-Flash | No disponible | No disponible | No disponible en la informacion | No disponible | Hugging Face (donante del merge) |

La diferencia fundamental es que este repositorio aporta cuantizaciones GGUF listas para consumo mas una edicion quirurgica de ablacion, frente a los modelos base, que exigen aplicarse la LoRA o realizar la cuantizacion uno mismo y no incluyen la ablacion.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha publicado evaluacion de sesgo; dado que es una fusion con ablacion, es esperable que los sesgos heredados del ancla no esten mitigados.
- Riesgo de alucinacion: no se ha medido; la fusion y la cuantizacion con imatrix no garantizan reduccion de alucinaciones.
- Idioma: solo ingles y chino (en, zh). No hay soporte declarado de espanol ni de otras lenguas; el uso en castellano degradara calidad.
- Restricciones de licencia: Apache-2.0. Uso comercial permitido en principio, pero conviene comprobar las licencias de los modelos de origen (Qwen3.8-27B y Qwopus3.8-27B-Coder-Flash), no listadas en la informacion disponible.
- Ablacion de rechazo: la reduccion de la tasa de rechazo a 0,0% en modo Thinking y ~10% en modo Direct es deliberada. El modelo puede producir contenido inapropiado o peligroso, lo que exige filtros externos si se despliega en producto.
- Reproducibilidad: el recuento de parametros no esta verificado y la etiqueta "27B" no debe usarse para inferir tamano de pesos reales ni VRAM; las cifras de pesos vienen de los ficheros GGUF (11,74-26,62 GiB).
- No implementar la LoRA encima de los GGUF ya editados: la model card advierte expresamente de no hacerlo por redundancia del efecto de ablacion.
- Poca traccion: 10.351 descargas y 1 like; escasa validacion independiente de los resultados publicados (benchmarks KLD y tasa de rechazo son del propio autor).
- Sin benchmarks estandar publicos (MMLU, HumanEval, GSM8K): la calidad frente a otros modelos de la misma categoria no es comparable con datos verificables.

## Enlaces

- Hugging Face (este repo GGUF): https://huggingface.co/EEU/EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated-GGUF
- Modelo base BF16 + LoRA PEFT: https://huggingface.co/EEU/EEU-Qwen3.8-27B-Opus-Hybrid-Abliterated
- Modelo ancla: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo donante: https://huggingface.co/Jackrong/Qwopus3.8-27B-Coder-Flash
- Runner y gateway local del autor (ZLRH): https://github.com/YeraldoSmith/ZLRH-beta0.1
- `eval_report.json` y `diff_27b_report.json`: referenciados en el repo, no publicados como URL directa en la informacion disponible.
