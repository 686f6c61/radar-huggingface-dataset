# mitomtuna/Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE es un paquete de ejecución preparado para el motor NVIDIA FLARE, derivado por cuantización del modelo multimodal meta-models/Muse-Glimmer-1.5-30B-NVFP4. Lo publica el usuario mitomtuna bajo licencia Apache 2.0 y su propósito es servir el modelo base en GPUs Blackwell SM120 (RTX 5090 de 32 GB o RTX PRO 6000 de 96 GB) con un formato nativo que no es compatible con Transformers, vLLM, SGLang ni llama.cpp.

El paquete integra pesos en precisión mixta NVFP4 para el texto y MXFP8/NVFP4 para la visión, junto con un borrador especulativo DFlash-2 (15 tokens de borrador y verificación de ancho 16). Añade una caché KV global en FP8 E4M3 para 13 de las 52 capas y ventana deslizante en BF16 para las 39 restantes, además de un mecanismo de control por petición denominado DUO steering con escala en el rango [0.0, 1.0].

Su relevancia radica en que demuestra cómo exprimir un modelo de 30B multimodal en una GPU de consumo con contexto de hasta 1.048.576 tokens, 8.192 tokens de prefill por bloque y hasta 16 peticiones concurrentes, con decodificación especulativa y cuantización de la caché KV para reducir el consumo de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención global y ventana deslizante (13 capas globales, 39 capas SWA con W=2048) y borrador especulativo DFlash-2 |
| Parámetros totales | No disponible (la etiqueta de parámetros de Hugging Face lee solo el manifiesto raíz, no los pesos reales) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | NVFP4 (texto), MXFP8/NVFP4 (visión), W4A16_NVFP4 (borrador DFlash-2), FP8 E4M3 (KV global), BF16 (KV de ventana deslizante y borrador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FLARE (paquete nativo del motor `flare` de NVIDIA; no compatible con safetensors estándar, GGUF ni otros formatos habituales) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B con atención híbrida: 13 capas de atención global y 39 capas de ventana deslizante de 2.048 tokens. El paquete FLARE mantiene los pesos de texto en NVFP4 y los de visión en MXFP8/NVFP4, con una huella residente en GPU de 18,14 GiB y una asignación fija total de 20,68 GiB. La caché KV global se almacena en FP8 E4M3 (6.656 bytes por token), lo que según el autor ofrece mejor calidad que NVFP4 y entre un 6 % y un 9 % más de velocidad en decodificación de contexto largo sobre SM120.

El paquete incorpora optimizaciones de kernel específicas para SM120: proyecciones fusionadas QKV+Gate en las 52 capas, GEMV NVFP4 con epílogo vectorial STG.E.128, RMSNorm centrada residente en registros con BLOCK_D=8192, normas DUO fusionadas con sobrecoste inferior al 0,2 % cuando la escala de steering es 1.0 y comportamiento idéntico al stock cuando es 0.0, verificación de anillo BF16 sin copia y selección de candidatos de borrador con `shortlist_only=True`. También incluye decodificación especulativa con el borrador DFlash-2 (15 tokens de borrador, verificación de ancho 16) y prefill empaquetado (`terminal_prefill` b4/b8/b16). No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en contexto largo de hasta 1.048.576 tokens.
- Capacidad multimodal de imagen a texto con visión por ventanas, 4 ranuras de imagen en paralelo y prompts multi-imagen en streaming.
- Decodificación especulativa integrada mediante el borrador DFlash-2 para acelerar la generación.
- Control de generación por petición: temperatura (0,0001–2,0), top_p, top_k, min_p, penalizaciones y semilla, con valores por defecto de la model card de Meta (temperatura 1.0, top_p 0.95, top_k 64).
- Control fino del comportamiento mediante DUO steering con escala entre 0.0 y 1.0 por petición.
- Servicio concurrente de hasta 16 peticiones con 124 grafos CUDA capturados.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada con historial extenso: el modelo puede gestionar conversaciones multi-turno de cientos de miles de tokens gracias a su ventana de 1.048.576 tokens y a la caché KV en FP8, que permite mantener un pool de aproximadamente 1,52 millones de tokens en 32 GiB de VRAM.
- Análisis de documentos e imágenes en streaming: con 4 ranuras de imagen en paralelo y prompts multi-imagen, es adecuado para procesar informes, capturas o páginas escaneadas junto con texto largo en una sola petición.
- Asistentes de código con contexto de repositorio completo: la ventana de 1M tokens permite cargar árboles de proyecto y ficheros relevantes sin troceado agresivo, siempre que se despliegue sobre el motor FLARE.
- Procesamiento por lotes de alta concurrencia en una sola GPU: con hasta 8 peticiones concurrentes en RTX 5090 y 16 en RTX PRO 6000, encaja en servicios internos de generación de resúmenes o extracción de información.
- Evaluación de modelos multimodales en contexto largo: útil para investigadores que necesitan medir el comportamiento del modelo con entradas de 128k o más tokens y comparar configuraciones de cuantización de KV.
- Prototipado de agentes con control de estilo: el mecanismo DUO steering permite ajustar el comportamiento por petición sin reentrenar, lo que facilita experimentos de personalización controlada.
- Despliegue en estaciones de trabajo con GPU Blackwell: al requerir solo una RTX 5090 de 32 GB, permite servir un modelo de 30B multimodal en hardware de consumo sin clúster.

## Benchmarks y rendimiento

Medidos según el autor en una RTX PRO 6000 Blackwell Max-Q limitada a 32 GB de VRAM (`--memory-limit 32G --max-concurrency 8`, 31,99 GiB usados, pool KV de 1.515.520 tokens) con `llm-inference-bench v0.9.2` y decodificación sostenida de 30 s a los valores por defecto de Meta.

| Contexto de prefill | Tokens | TTFT | Throughput de prefill | N |
|---|---:|---:|---:|---:|
| 32k | 32.767 | 3,96 s | 8.266 tok/s | 3 |
| 64k | 65.535 | 8,94 s | 7.330 tok/s | 2 |
| 128k | 131.072 | 21,64 s | 6.058 tok/s | 1 |

| Decodificación agregada (tok/s) | C=1 | C=4 | C=8 |
|---|---:|---:|---:|
| Contexto 0 | 96,7 | 348,1 | 665,0 |
| Contexto 64k | 93,3 | 330,9 | 599,2 |
| Contexto 128k | 89,1 | 316,4 | 556,5 |

| GPU / límite | Concurrencia máxima | VRAM usada | Pool KV FP8 |
|---|---:|---:|---:|
| RTX 5090 32 GB (`--memory-limit 31G`) | 8 | ~31,0 GiB | ~1,37M tokens |
| Límite 32 GiB | 8 | 31,99 GiB | 1,52M tokens |
| Límite 55 GiB | 8–16 | ~55,0 GiB | ~5,23M tokens |
| RTX PRO 6000 96 GB | 16 | ~94,0 GiB | ~11,2M tokens |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM mínima estimada: alrededor de 31–32 GiB para el paquete completo con 8 peticiones concurrentes; la asignación fija del motor es de 20,68 GiB y los pesos residentes ocupan 18,14 GiB.
- GPU recomendadas: NVIDIA RTX 5090 de 32 GB (SM120) o RTX PRO 6000 Blackwell de 96 GB. El paquete está etiquetado para SM120 y GB202.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB; en GPUs con menos VRAM no está soportado según la documentación.
- Opciones de despliegue: exclusivamente el motor Rust `flare` de NVIDIA (versión v0.7.6 o superior con soporte de visión por ventanas, construida desde `nvidia/main` más el PR #229). No es cargable con vLLM, SGLang, llama.cpp, Ollama ni Transformers.
- Latencia y throughput: TTFT de 3,96 s a 32k, 8,94 s a 64k y 21,64 s a 128k; decodificación de 96,7 tok/s con una petición y 665,0 tok/s agregados con 8 peticiones en contexto vacío.
- Aviso de firma: el paquete está firmado con la clave `local-development`; para ejecutarlo hay que pasar `--publisher-keys`, `--dangerously-approve-key` y `--dangerously-accept-publisher`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE (este) | 30B (no verificado) | 1.048.576 | FLARE | Apache 2.0 | Hugging Face, motor FLARE |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (base) | 30B | No disponible | NVFP4 (formato base) | Apache 2.0 según el paquete derivado | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | Borrador especulativo | No disponible | NVFP4 | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros proveedores en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Formato propietario: solo funciona con el motor FLARE de NVIDIA; no se puede cargar en Transformers, vLLM, SGLang, llama.cpp ni Ollama.
- Requiere compilar FLARE desde `nvidia/main` con el PR #229 para el diseño de imagen `WINDOWED_PATCH`; versiones anteriores no son compatibles.
- Firmado con la clave `local-development`, lo que obliga a usar indicadores peligrosos (`--dangerously-approve-key`, `--dangerously-accept-publisher`) para ejecutarlo; no es una firma de producción.
- La etiqueta de parámetros de Hugging Face no refleja el tamaño real del modelo, ya que lee un manifiesto de blobs U8; no debe usarse para estimar VRAM.
- Sin datos publicados de benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que no se puede verificar el impacto de la cuantización NVFP4 en la precisión.
- Idiomas soportados no documentados; no hay garantía de cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene revisar las condiciones del modelo base y del motor FLARE.
- El despliegue en RTX 5090 con salida de pantalla puede requerir reducir `--memory-limit` a 30G o dejar que FLARE reserve memoria del driver.

## Enlaces

- Hugging Face: https://huggingface.co/mitomtuna/Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Borrador especulativo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Artefacto de benchmarks: `benchmark_results.json` en el repositorio del modelo
- Motor FLARE: no disponible como enlace directo en la información proporcionada (se cita `nvidia/main` y el PR #229)
