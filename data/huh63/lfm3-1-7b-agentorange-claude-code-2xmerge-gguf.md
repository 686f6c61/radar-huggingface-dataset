# hUh63/LFM3-1.7B-AgentOrange-Claude-Code-2xMerge-GGUF

## Resumen

LFM3-1.7B-AgentOrange-Claude-Code-2xMerge-GGUF es un repositorio de cuantizaciones GGUF publicadas por el usuario hUh63 a partir de los pesos del merge `xtools-at/LFM3-1.7B-AgentOrange-Claude-Code-2xMerge`, que a su vez deriva del modelo base LiquidAI LFM3-1.7B. No es un modelo nuevo ni un fine-tuning: es una regeneración completa de todas las precisiones (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M y Q2_K) con mediciones de perplejidad por dominio para cada archivo.

El modelo base tiene 1.728.801.600 parámetros y emplea una arquitectura híbrida LFM3 de 24 capas con capas de convolución corta y atención alternando entre `full_attention` y `sliding_attention`, con embeddings de vocabulario de 128.000 tokens atados a la capa de salida. Es un modelo conversacional y de razonamiento con soporte de etiquetas think, pensado para ejecución local con llama.cpp.

La relevancia práctica está en la tabla de recetas de cuantización: el autor demuestra con datos propios que el mejor archivo no es el de mayor tamaño, sino Q5_K_M (geo 10,3185 frente a 10,3912 de BF16), y documenta que aplicar imatrix a Q4/Q5 degrada el resultado mientras que en Q3/Q2 es imprescindible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 híbrida: 24 capas con `conv` (shortconv), `full_attention` y `sliding_attention` intercaladas; hidden 2048; vocab 128000; `tie_word_embeddings=true` |
| Parametros totales | 1.728.801.600 (~1,73 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información del repositorio; los ejemplos de uso emplean `-c 4096` |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (todos GGUF) |
| Idiomas soportados | en (inglés), zh (chino) |
| Licencia | lfm-open-license (licencia "other" en el Hub; enlace a la licencia de LiquidAI LFM3-1.7B) |
| Formato de pesos | GGUF para llama.cpp; pesos originales en safetensors no incluidos en este repositorio |
| Tamaño del repositorio | 11,5 GB |
| Modelo base | xtools-at/LFM3-1.7B-AgentOrange-Claude-Code-2xMerge |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura corresponde al diseño LFM3 de LiquidAI: un transformer híbrido con capas de convolución corta (`shortconv.conv`) combinadas con capas de atención completa y de atención deslizante, 24 capas, dimensión oculta de 2048 y vocabulario de 128.000 tokens. Los embeddings de entrada (`token_embd`) están atados a la proyección de salida, de modo que no existe una matriz `output.weight` independiente; en la práctica, `--token-embedding-type` controla la precisión de ambas y `--output-tensor-type` no tiene efecto. Los tensores relevantes siguen el mapeo automático de llama.cpp para LFM3 (`in_proj`, `out_proj`, `shortconv.conv`, `ffn_gate`, `ffn_up`, `ffn_down`).

Este repositorio no ejecuta entrenamiento alguno: solo cuantiza los pesos ya existentes. Los pesos provienen de la cadena `LiquidAI LFM3-1.7B` → `xtools-at/LFM3-1.7B-Claude-Opus-Reasoning-Distilled-GGUF` → merge `LFM3-1.7B-AgentOrange-Claude-Code-2xMerge`, para el que no se documentan número de tokens de entrenamiento, composición del dataset ni proceso de RLHF/DPO. El autor sí documenta experimentos descartados sobre los mismos pesos: un SFT de razonamiento GSM8K-CoT degradó la precisión de 79,0 % a 59,0 % en 200 preguntas, y un RFT de trayectorias propias quedó en 75,5 % con p = 0,28; por eso no publica versiones "entrenadas".

La aportación técnica del repositorio es la metodología de cuantización con receta por archivo: Q6_K con imatrix, Q5_K_M y Q4_K_M con embeddings y proyecciones de convolución en 8 bits pero sin imatrix, y Q3_K_M/Q2_K con imatrix más las mismas elevaciones a 8 bits. Se mide que en Q3_K_M el cómputo de perplejidad baja de 12,5868 (plain) a 11,0126 con imatrix (−12,5 %), y en Q2_K de 26,6538 a 15,5621 (−41,6 %), mientras que en Q5_K_M añadir imatrix empeora el resultado (10,3986 frente a 10,3185).

## Capacidades

- Generación de texto conversacional en inglés y chino, con plantilla ChatML.
- Modo de razonamiento explícito: el modelo emite por defecto bloques delimitados por etiquetas think (template con `enable_thinking=true`), que llama.cpp separa en el campo `reasoning_content`.
- Razonamiento paso a paso y resolución de problemas de tipo CoT, con temperatura y muestreo estándar de llama.cpp.
- Tool calling / function calling: no disponible explícitamente en la documentación del repositorio; el pipeline del Hub figura como no disponible.
- Capacidades de agente y razonamiento multi-paso: derivadas del merge "AgentOrange" y de la instrucción de uso con `--jinja -cnv`, pero no hay evaluación documentada de uso agéntico.
- Capacidades multilingües limitadas a inglés y chino; no se declaran otros idiomas.
- Visión, audio o modalidades adicionales: no disponibles.

## Casos de uso

- Asistente local de código con modo de razonamiento: la etiqueta think permite exponer el proceso intermedio y, gracias a los 1,27 GB de Q4_K_M, cabe en un portátil con 8 GB de RAM usando llama.cpp y `--jinja -cnv`.
- Atención al cliente en contexto mixto inglés-chino: el modelo cubre ambos idiomas, de modo que una misma instancia gestiona conversaciones de soporte bilingües; conviene evitar Q2_K y Q3_K_M, donde `zh_web` empeora de 37,4 a 59,9 y 39,8 respectivamente.
- Despliegue en borde y prototipado rápido: Q3_K_M (1,12 GB) y Q2_K (0,97 GB) permiten ejecutar el modelo en máquinas con poca memoria, con la advertencia de que Q2_K sube la perplejidad un 46 % sobre BF16 y solo debe usarse en pruebas no críticas.
- Evaluación de calidad de cuantizaciones: la tabla de perplejidad por dominio (en_prose, zh_web, textbook, code, chat) sirve como referencia reproducible para comparar builds de llama.cpp y backends distintos sobre un mismo modelo.
- Generación de documentación técnica y resúmenes: el dominio `textbook` mantiene una perplejidad de 7,34 en Q5_K_M frente a 7,35 en BF16, por lo que es la opción indicada cuando se escriben textos largos y se busca fidelidad a la cuantización sin pérdida.
- Punto de partida para cuantizaciones propias: BF16 (3,47 GB) y Q8_0 (1,85 GB) actúan como fuente para generar nuevas precisiones o recalcular imatrix, ya que el repo documenta los comandos exactos de `llama-quantize` e `llama-imatrix`.
- Demostración de pipelines de razonamiento en investigación: el modelo expone el bloque think por defecto, lo que facilita extraer y analizar cadenas de razonamiento en experimentos de evaluación sin modificar el model card upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Lo único medido son perplejidades de cuantización con `llama-perplexity -c 2048 -b 2048 -ub 512 --chunks 100` sobre 5 dominios × 100 ventanas de 2048 tokens (1.024.000 tokens en total):

| Archivo | Tamaño | bpw | en_prose | zh_web | textbook | code | chat | geo | Δ vs BF16 |
|---|---|---|---|---|---|---|---|---|---|
| BF16 | 3,47 GB | 16,04 | 20,0521 | 37,4273 | 7,3486 | 3,9542 | 5,5555 | 10,3912 | base |
| Q8_0 | 1,85 GB | 8,54 | 20,0561 | 37,4503 | 7,3539 | 3,9549 | 5,5478 | 10,3919 | +0,01 % |
| Q6_K | 1,43 GB | 6,61 | 19,7020 | 37,1543 | 7,3375 | 3,9518 | 5,5402 | 10,3295 | −0,59 % |
| Q5_K_M | 1,40 GB | 6,50 | 19,6692 | 37,2722 | 7,3425 | 3,9453 | 5,5078 | 10,3185 | −0,70 % |
| Q4_K_M | 1,27 GB | 5,89 | 20,4916 | 36,4458 | 7,5478 | 4,0161 | 5,6035 | 10,4872 | +0,92 % |
| Q3_K_M | 1,12 GB | 5,17 | 20,5260 | 39,8212 | 7,9388 | 4,0867 | 5,7006 | 10,8616 | +4,53 % |
| Q2_K | 0,97 GB | 4,51 | 30,2859 | 59,9456 | 10,9734 | 5,1028 | 7,9533 | 15,1893 | +46,17 % |

Comparativa interna de recetas (40 ventanas) para Q3_K_M y Q2_K, perplejidad geo:

| Tipo | plain | +emb8 | +emb8+io8 | +emb8+io8+imatrix |
|---|---|---|---|---|
| Q3_K_M | 12,5868 | 12,5318 | 11,8192 | 11,0126 (−12,5 %) |
| Q2_K | 26,6538 | 26,6600 | — | 15,5621 (−41,6 %) |

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): BF16 ≈ 3,5 GB, Q8_0 ≈ 1,9 GB, Q6_K ≈ 1,45 GB, Q5_K_M ≈ 1,4 GB, Q4_K_M ≈ 1,3 GB, Q3_K_M ≈ 1,15 GB, Q2_K ≈ 1 GB. Añadir ~0,5–1 GB para el contexto KV con `-c 4096` y la caché de llama.cpp.
- GPU recomendadas: cualquier GPU con ≥ 8 GB de VRAM para cuantizaciones de Q4 en adelante; las mediciones se realizaron en NVIDIA L40 con `-ngl 99` (todos los capados en GPU), de modo que una A100 o H100 ejecutan el BF16 holgadamente.
- Consumer GPU: cabe en RTX 4090 (24 GB) en todos los formatos, en RTX 4070/3080 (10–12 GB) con Q5_K_M o Q4_K_M y contexto moderado, y en equipos sin GPU mediante CPU (Q4_K_M o inferiores, con rendimiento reducido).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con `--jinja` para procesar la plantilla), derivados como Ollama y LM Studio si importan el GGUF, y servidores compatibles con el formato GGUF. No se documentan configuraciones para vLLM gráficos ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Las únicas referencias son el comando `llama-cli -m ...Q5_K_M.gguf --jinja -c 4096 -ngl 99 -cnv` y que los tests se hicieron con build CUDA b5037 (commit 40b141b1); el propio autor advierte de que otros builds o backends pueden variar ligeramente las métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| hUh63/LFM3-1.7B-AgentOrange-Claude-Code-2xMerge-GGUF | 1,73 B | no disponible (uso con -c 4096) | en, zh | lfm-open-license | GGUF (7 cuantizaciones) | Cuantización de un merge con perplejidad por dominio y recetas documentadas |
| xtools-at/LFM3-1.7B-AgentOrange-Claude-Code-2xMerge | 1,73 B | no disponible | en, zh | lfm-open-license (derivada) | safetensors (upstream) | Modelo base del repositorio; misma arquitectura híbrida LFM3 |
| LiquidAI LFM3-1.7B | 1,73 B | no disponible | en, zh | lfm-open-license | safetensors / GGUF (upstream) | Modelo original sin merge ni distillation de razonamiento |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32.768 tokens | en, zh y otros | Apache 2.0 | safetensors, GGUF | Alternativa generalista comparable en tamaño; no híbrida conv/attention |

La comparación de rendimiento frente a esas alternativas no está disponible: el repositorio solo publica perplejidades internas entre cuantizaciones del mismo modelo, no una evaluación frente a modelos de otros autores.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tuning: el repositorio solo cuantiza pesos existentes. Cualquier defecto del merge upstream se hereda intacto.
- El autor probó dos entrenamientos (SFT GSM8K-CoT y RFT de trayectorias propias) y ambos degradaron el rendimiento; no hay versiones mejoradas publicadas.
- Riesgo de alucinación estándar en un modelo de 1,73 B con razonamiento explícito; no hay evaluación de fidelidad de las cadenas think.
- Sesgos y cobertura lingüística: solo inglés y chino; el chino se degrada de forma notable en Q3_K_M (37,4 → 39,8) y especialmente en Q2_K (37,4 → 59,9). Para chino se recomienda Q4_K_M o superior.
- Q2_K no debe usarse como versión de producción: la perplejidad geo sube un 46,17 % sobre BF16 y el dominio de código pasa de 3,95 a 5,10.
- La licencia es `lfm-open-license`, no una licencia permisiva estándar; el propio repositorio indica verificar los términos upstream antes de uso comercial.
- Los benchmarks de perplejidad se midieron en una sola plataforma (NVIDIA L40, llama.cpp CUDA build b5037, commit 40b141b1) y pueden variar con otros backends.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación de la comunidad sobre los archivos publicados y el tamaño declarado del repo (11,5 GB) incluye las siete cuantizaciones más el material de calibración.
- El pipeline del Hub figura como no disponible (campo nulo), así que no se asume compatibilidad automática con inferencia remota.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hUh63/LFM3-1.7B-AgentOrange-Claude-Code-2xMerge-GGUF
- Modelo base del merge: https://huggingface.co/xtools-at/LFM3-1.7B-AgentOrange-Claude-Code-2xMerge
- Repositorio GGUF upstream citado en la model card: https://huggingface.co/xtools-at/LFM3-1.7B-Claude-Opus-Reasoning-Distilled-GGUF
- Modelo original LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
