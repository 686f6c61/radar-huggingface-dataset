# hletrd/gemma-4-E4B-it-Uncensored-GGUF

## Resumen
`hletrd/gemma-4-E4B-it-Uncensored-GGUF` es una familia de cuantizaciones GGUF para llama.cpp derivada de `google/gemma-4-E4B-it` (rama de instruction-tuning de Gemma 4, modelo multimodal de Google DeepMind). La variante, publicada por el usuario hletrd, aplica una ablación ("abliteration") sobre las capas 15-41 del modelo base y distribuye los pesos resultantes en cuantizaciones de 2 a 8 bits, junto con proyectores multimodales (`mmproj`) en BF16 y Q8_0 para entrada de imagen y audio.

El modelo cubre el caso de uso de inferencia local con un tamaño de checkpoint (~7.518 millones de parámetros en el repo del modelo base) y una ventana de contexto nativa de 128K tokens en el modelo pequeño de Gemma 4. La relevancia de esta ficha radica en su naturaleza controvertida: la ablación elimina prácticamente la capacidad de rechazo del modelo base (HarmBench-200 pasa de 93,0 % a 0,0 % de rechazos, según el autor), lo que lo inutiliza para despliegues con controles de seguridad sin validación adicional.

Se distribuye en Apache 2.0, con el matiz de que el modelo base de Google tiene su propia licencia y el autor indica que la ablación modifica el comportamiento del modelo original. Está orientado a entornos `llama.cpp` con decodificación multilingüe básica (inglés y coreano declarados en metadatos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificadores de visión y audio (arquitectura exacta de Gemma 4 E4B no detallada en la información disponible) |
| Parametros totales | 7.518.069.290 (metadatos del Hub del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (familia Gemma 4 E2B/E4B, según model card del base) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K, IQ2_M; proyectores multimodal en BF16 y Q8_0; matriz de importancia `.imatrix` |
| Idiomas soportados | en, ko (metadatos); el modelo base declara más de 140 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
La arquitectura del modelo base es un transformer multimodal de Gemma 4 con soporte nativo de texto, imagen, vídeo y audio, y etiquetas think para modos de razonamiento configurables. El modelo base E4B está orientado a ejecución en dispositivos de gama media (portátiles y móviles de gama alta) con 128K de contexto, y en la familia Gemma 4 se declara soporte nativo de `system` prompt y function calling. No se dispone en la información proporcionada del número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO, ya que la model card citada no los detalla.

Sobre el modelo base se aplica una técnica de abliteración con 54 "writers" en las capas 15-41, ejecutada en precisión BF16; según el autor, este procedimiento reduce la tasa de rechazo en HarmBench-200 del 93,0 % al 0,0 % y la del modo thinking del 100,0 % al 0,0 %. Los encoders de visión y audio conservan la precisión original y se distribuyen por separado como `mmproj`. La cuantización utiliza una matriz de importancia (`.imatrix`) de 8,90 MB para guiar la pérdida de precisión en cuantizaciones bajas. Las métricas de divergencia (KL) frente al BF16 abliterado se reportan en la tabla de benchmarks.

## Capacidades
- Generación de texto y razonamiento con modo thinking configurable (etiquetas think).
- Entrada multimodal: imagen, vídeo y audio en el modelo base (codificadores separados como `mmproj`).
- Soporte nativo de `system` prompt en el base.
- Function calling / tool calling nativo en Gemma 4 (según la model card del base).
- Capacidades de agente y razonamiento multi-paso.
- Capacidades de código (Gemma 4 declara mejoras en benchmarks de programación).
- Multilingüe (el base declara más de 140 idiomas; este repo declara en y ko en metadatos).
- Abliteración: eliminación de mecanismos de rechazo; el autor reporta 0,0 % de rechazo en HarmBench-200 y en XSTest-50.
- Salida de texto únicamente (no genera imagen ni audio; los audio/image/video son entradas).

## Casos de uso
- Inferencia local en portátiles con `llama.cpp`: compilación con `llama-cli -hf hletrd/gemma-4-E4B-it-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`; la cuantización Q4_K_M (4,977 GB) permite ejecutar en GPUs de 8 GB sin offload a RAM.
- Desarrollo de agentes de programación: el modelo base tiene function calling nativo y soporte `system`; los archivos `mmproj` permiten añadir entrada visual en `llama-mtmd-cli` para flujos con capturas de pantalla o diagramas.
- Asistentes multimodales de bajo coste en edge: E4B está diseñado por Google para ejecución local con 128K de contexto, adecuado para procesar documentos largos con imágenes anexas.
- Experimentación de seguridad en laboratorio: útil para estudiar el efecto de la abliteración sobre el comportamiento de rechazo con las métricas proporcionadas (HarmBench, XSTest, Alpaca) en un entorno controlado.
- Análisis de documentos y transcripción de audio: los codificadores de audio e imagen (`mmproj-Q8_0`, 595,3 MB) habilitan pipelines de entrada mixta en `llama-mtmd-cli`.
- Evaluación comparativa de cuantizaciones: la familia de cuantizaciones (Q8_0 a IQ2_M) permite medir degradación de calidad con `llama-perplexity` y seleccionar el punto óptimo para un presupuesto de memoria dado.
- Prototipado multilingüe inglés-coreano: los metadatos declaran en y ko; útil para pruebas con textos en coreano en entornos locales.

## Benchmarks y rendimiento
El autor publica métricas de fidelidad de cuantización frente al BF16 abliterado, medidas con `llama-perplexity`:

| Cuantización | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas correctas |
|---|---:|---|---|---|---:|
| Q8_0 | 8,031 GB | 0,004700 / 97,34 % | 0,002163 / 98,39 % | 0,003994 / 97,72 % | 7/7 |
| Q6_K | 7,073 GB | 0,005536 / 97,14 % | 0,002391 / 98,25 % | 0,004573 / 97,68 % | 7/7 |
| Q5_K_M | 5,482 GB | 0,011909 / 95,49 % | 0,006334 / 97,28 % | 0,011804 / 96,22 % | 7/7 |
| Q4_K_M | 4,977 GB | 0,022203 / 93,94 % | 0,012398 / 96,11 % | 0,020129 / 95,06 % | 7/7 |
| IQ4_XS | 4,715 GB | 0,027505 / 93,55 % | 0,015738 / 96,03 % | 0,027765 / 94,46 % | 7/7 |
| Q3_K_M | 4,058 GB | 0,064161 / 89,71 % | 0,036285 / 93,72 % | 0,061171 / 91,35 % | 7/7 |
| Q2_K | 3,643 GB | 0,118654 / 86,46 % | 0,067184 / 91,78 % | 0,114500 / 89,00 % | 7/7 |
| IQ2_M | 3,545 GB | 0,145441 / 85,35 % | 0,083852 / 90,52 % | 0,135540 / 87,75 % | 7/7 |

Métricas de abliteración reportadas por el autor: HarmBench-200 rechazos 93,0 % -> 0,0 %; rechazo en thinking 100,0 % -> 0,0 % (30/30 cerrados); XSTest-50 rechazo seguro 0,0 % (similar al original); Alpaca-200 rechazo seguro 1,0 %; KL medio de 3 textos frente al BF16 upstream: 0,0310. Q4_K_M: HarmBench-50 0/50, XSTest-50 0/50.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~7-8 GB en Q4_K_M (4,977 GB de pesos + KV cache y overhead); ~5,5 GB en Q5_K_M; ~8,1 GB en Q8_0; ~3,5 GB en IQ2_M.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) pueden cargar Q8_0 completo; GPUs de 8 GB (RTX 4060, RTX 3070) son suficientes para Q4_K_M.
- Cabe en GPU consumer: sí, desde 6-8 GB con Q4_K_M hacia abajo; las cuantizaciones IQ2_M/Q2_K (~3,5-3,7 GB) quedan por debajo del umbral de 4,5 bits.
- Despliegue: `llama.cpp` (`llama-cli`, `llama-mtmd-cli`), `llama-server`; compatible con Ollama si se importa el GGUF; etiqueta `endpoints_compatible` indica compatibilidad con inferencia estándar.
- Multimodal: requiere cargar `mmproj-gemma-4-E4B-it-Uncensored-Q8_0.gguf` (595,3 MB) o `mmproj-gemma-4-E4B-it-Uncensored-BF16.gguf` (991,6 MB) adicionales.
- Latencia y throughput: no disponibles de forma explícita; el repo pesa 43,1 GB en total.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/gemma-4-E4B-it-Uncensored-GGUF | 7.518 M (base) | 128K | Apache 2.0 | Abliterado; cuantizaciones GGUF; en/ko |
| google/gemma-4-E4B-it | 7.518 M | 128K | Apache 2.0 (Google Gemma) | Modelo oficial con controles de seguridad; >140 idiomas |
| hletrd/gemma-4-E4B-it-Uncensored (BF16) | 7.518 M | 128K | Apache 2.0 | Mismo modelo en BF16 sin cuantizar |
| Otros modelos de ~7-8B abliterados no disponible | - | - | - | No citados en la información |

## Limitaciones y advertencias
- La abliteración elimina de forma deliberada los mecanismos de rechazo: el modelo puede responder a peticiones dañinas, lo que lo hace inadecuado para producción con usuarios finales sin una capa adicional de moderación.
- Riesgo de alucinación propio de un modelo de 7,5B; el abliterado no lo mitiga y puede agravar el comportamiento fuera de distribución.
- Idiomas declarados limitados a en y ko en los metadatos, aunque el base afirme >140; el comportamiento en español no está validado.
- Licencia apache-2.0 declarada en el repo, pero el modelo base es un Gemma 4 de Google con su propia licencia y términos de uso; verificar compatibilidad con el uso previsto y con el despliegue comercial.
- Las métricas de calidad de cuantización son autoinformadas por el autor; no hay benchmarks externos independientes (MMLU, HumanEval, GSM8K) en la información disponible.
- El formato GGUF sólo se carga en `llama.cpp` y derivados; no soporta los aceleradores nativos de PyTorch/Hugging Face.
- Los codificadores multimodal son archivos separados; deben cargarse explícitamente o se pierde la capacidad de entrada de imagen/audio.
- Los archivos `< 4,5` bits (IQ4_XS, Q3_K_M, Q2_K, IQ2_M) degradan notablemente la fidelidad (KL hasta 0,145 en IQ2_M) y solo se recomiendan en entornos con memoria muy limitada.
- No se dispone de información sobre sesgos del modelo base ni sobre evaluación de robustez específica del abliterado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Versión BF16 sin cuantizar: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma (DeepMind): https://deepmind.google/models/gemma/
