# Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB-GGUF es una cuantización GGUF de precisión mixta del modelo multimodal Muse-Glimmer-1.5-30B de Meta en su variante "Uncensored" (con una ablación de dirección de rechazo de rango 1 ya fusionada en los pesos). El trabajo lo publica el usuario Jakevin, tomando como base el modelo original de Meta y el adaptador no censurado de AtomicChat. El resultado es un transformer denso de 27,85 mil millones de parámetros con capacidad de visión (pipeline image-text-to-text), empaquetado en 19,5 GB para el modelo y 3,85 GB para el proyector multimodal en BF16.

La relevancia de esta ficha radica en que demuestra una metodología de cuantización mixta "consciente de componentes" (Speed-D3) que, según el autor, conserva una fidelidad casi equivalente a BF16 con una pérdida de perplejidad de solo +0,0153 en inglés y +0,0139 en chino, frente a las pérdidas mucho mayores de las cuantizaciones uniformes IQ4_XS o IQ3_S. Además, el repo incluye la receta exacta de 731 reglas y el imatrix multidominio, lo que permite reproducir o auditar la cuantización.

El modelo está orientado a despliegue local con llama.cpp y soporta conversación multimodal (imagen + texto) en inglés y chino bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Muse-Glimmer-1.5-30B): 52 capas, atención mixta 3:1 (sliding_attention con ventana 2048 y RoPE + full_attention NoPE), GQA 32Q/2KV, head_dim=128, hidden=6656, ffn=19968, atención de salida con gating, RMSNorms centrados, vocab=202048, final_logit_softcapping=20.0 |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; la ventana de sliding attention es de 2048 tokens y existen capas de atención completa sin ventana |
| Tipos de cuantizacion | GGUF mixto Speed-D3: iq3_s:1, iq4_xs:3, q4_k:10, q5_k:74, q6_k:14, q8_0:2 por unidad de bloque (104 unidades + embed + head); embed=q5_k, head=q6_k; attn_k/attn_v fijados a q8_0; normas en f32 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27,85B parámetros con una arquitectura híbrida de atención: tres capas de sliding attention (ventana de 2048, con RoPE) por cada capa de atención completa (NoPE), con GQA de 32 cabezas de consulta y 2 de clave/valor. El vocabulario es de 202.048 tokens y se aplica softcapping final de logits a 20.0. El pipeline es image-text-to-text, con un proyector multimodal separado (mmproj) que se distribuye en BF16 sin cuantizar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada. La variante "Uncensored" incorpora una ablación de dirección de rechazo de rango 1 (según la model card, coincidente con la de AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF), ya fusionada en los pesos. La cuantización Speed-D3 se construyó con un imatrix multidominio de 9.577 chunks de AtomicChat más 40 chunks de calibración en chino y 40 en código, estrictamente disjuntos del conjunto de evaluación. La receta exacta consta de 731 reglas ancladas y se cuantizó directamente desde BF16 con 0 fallbacks en modo dry-run.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento multimodal: entrada de imagen + texto (pipeline image-text-to-text) mediante el proyector mmproj en BF16.
- Comprensión visual verificada en la model card: identificación de formas geométricas de color y transcripción de texto en imágenes (prueba con "MUSE 1.5 TEST" y "OK-4279").
- Generación de código (se incluyeron 40 chunks de calibración específicos de código en el imatrix).
- Razonamiento y matemáticas: no hay benchmarks publicados en la información disponible que lo confirmen de forma explícita.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "uncensored": la ablación de dirección de rechazo reduce las negativas; la model card reporta 4/32 respuestas de rechazo en prompts dañinos para la variante de 16 GB (dato de la variante hermana, no de esta).

## Casos de uso

- Asistente multimodal local en estación de trabajo: con 19,5 GB de modelo más 3,85 GB de proyector, se puede ejecutar en una GPU consumer de 24 GB (por ejemplo RTX 4090) o en un Apple M4 Pro de 64 GB, gestionando conversaciones imagen + texto sin depender de la nube.
- Atención al cliente con capturas de pantalla: el modelo puede recibir una imagen (captura de error, ticket, documento) y responder en inglés o chino, aprovechando la ventana de 2048 tokens de las capas de sliding attention para contexto local amplio.
- Extracción de información de documentos escaneados: la capacidad de transcripción de texto en imágenes verificada en la model card lo hace apto para OCR ligero y extracción de campos estructurados en flujos internos.
- Generación de código en pipelines de desarrollo: el imatrix incluyó calibración específica de código, por lo que la cuantización preserva mejor la perplejidad en ese dominio; puede integrarse en asistentes de programación locales con llama.cpp.
- Investigación sobre alineación y seguridad: al ser una variante "uncensored" con ablación de rechazo documentada, sirve como objeto de estudio para medir el efecto de la ablación en la tasa de rechazo y en la calidad general (la model card reporta métricas de refusal gate).
- Evaluación de métodos de cuantización: el repo incluye la receta de 731 reglas y el imatrix, lo que permite reproducir la cuantización Speed-D3 y compararla con cuantizaciones uniformes IQ4_XS o IQ3_S en un entorno controlado.
- Despliegue en servidor con llama-server: la model card indica que el repo está listo para `llama-server -hf`, por lo que puede exponerse como endpoint compatible con la API de llama.cpp en una máquina con suficiente VRAM o RAM unificada.

## Benchmarks y rendimiento

La model card publica una evaluación de perplejidad y KLD sobre conjuntos held-out (WikiText-2 en inglés y un conjunto chino held-out), comparando las cuatro variantes Speed-D3 con cuantizaciones uniformes. La referencia BF16 tiene PPL 7,4212 en inglés y 6,3598 en chino.

| Modelo | Tamano (GB) | EN PPL | EN ΔPPL | EN KLD | EN Top-1 | ZH PPL | ZH ΔPPL | ZH KLD | ZH Top-1 | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SpeedD3-20GB (este repo) | 19,499 | 7,4232 | +0,0153 | 0,00501 | 97,06% | 6,3738 | +0,0139 | 0,00589 | 97,22% | 97,35 | 9,58 |
| SpeedD3-16GB (v3) | 15,199 | 7,5010 | +0,0931 | 0,02312 | 93,69% | 6,4829 | +0,1231 | 0,03151 | 92,63% | 101,15 | 11,35 |
| Uniform-IQ4_XS (baseline) | 15,218 | 7,5561 | +0,1481 | 0,02285 | 94,20% | 6,5186 | +0,1587 | 0,02987 | 93,22% | 105,99 | 12,90 |
| SpeedD3-12GB (v2) | 12,500 | 7,7407 | +0,3328 | 0,06221 | 90,55% | 6,7652 | +0,4054 | 0,08328 | 88,51% | 105,07 | 12,56 |
| Uniform-IQ3_S (baseline) | 12,524 | 7,7435 | +0,3356 | 0,07218 | 89,55% | 6,7812 | +0,4214 | 0,09169 | 87,96% | 104,06 | 11,46 |
| SpeedD3-10GB | 9,800 | 8,4620 | +1,0541 | 0,17249 | 83,90% | 7,5405 | +1,1807 | 0,23348 | 80,75% | 105,56 | 13,08 |
| Uniform-IQ2_M (baseline) | 9,845 | 8,7881 | +1,3802 | 0,22294 | 82,82% | 7,7914 | +1,4316 | 0,29285 | 79,18% | 104,86 | 12,43 |

Mediciones realizadas con llama.cpp commit d01252f en un Apple M4 Pro de 64 GB. Otras verificaciones reportadas: paridad del BF16 uncensored frente al Q8_0 de AtomicChat con KLD medio de 0,000520 ± 0,000145 y coincidencia top-p del 99,804 ± 0,139%; calibración de anclas MLX→GGUF con Pearson LOO de 0,9696; y prueba de visión en vivo superada con el proyector BF16 (identificación de cuadrado rojo, círculo azul, triángulo verde y transcripción de texto). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo GGUF ocupa 19,499 GB (18,160 GiB) y el proyector multimodal 3,853 GB (3,588 GiB); la descarga total es de 23,352 GB (21,748 GiB). Hay que añadir el espacio de la caché KV, que depende de la longitud de contexto y del número de capas descargadas a GPU.
- GPU recomendadas: por tamaño, encaja en una GPU de 24 GB (RTX 4090, RTX 3090, A5000) si se descargan la mayoría de capas; en A100 40/80 GB y H100 80 GB hay margen holgado. En GPUs de 16 GB no cabe el modelo completo más el proyector.
- Cabe en GPU consumer: sí, en RTX 4090/3090 de 24 GB con offload parcial o total según el contexto; también en Apple Silicon con memoria unificada de 32 GB o más (la model card midió en un M4 Pro de 64 GB con `-ngl 30`).
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli con `--jinja` para visión, llama-perplexity para evaluación), y cualquier runtime compatible con GGUF como Ollama o LM Studio. vLLM y TGI no se mencionan en la información disponible para este repo.
- Latencia y throughput estimados: en Apple M4 Pro 64 GB, pp512 = 97,35 tok/s y tg128 = 9,58 tok/s para esta variante de 20 GB. Las variantes más pequeñas alcanzan mayor velocidad de generación (hasta 13,08 tok/s en la de 10 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (EN ΔPPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB (este repo) | 27,85B | No disponible (sliding window 2048 en 3 de cada 4 capas) | +0,0153 | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB | 27,85B | No disponible | +0,0931 | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (AtomicChat) | 27,85B | No disponible | No disponible en esta ficha | Apache 2.0 | GGUF en Hugging Face |
| Uniform-IQ4_XS del mismo modelo base | 27,85B | No disponible | +0,1481 | Apache 2.0 | GGUF (baseline de la tabla) |

No se dispone de datos de modelos alternativos de otros proveedores en la información proporcionada; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La variante "uncensored" aplica una ablación de dirección de rechazo que reduce las negativas de seguridad; la model card reporta 4/32 respuestas de rechazo en prompts dañinos para la variante de 16 GB, lo que implica que el modelo puede producir contenido que otros modelos rechazarían. No es apto para despliegues públicos sin filtros adicionales.
- Solo se declaran inglés y chino como idiomas soportados; el rendimiento en otros idiomas no está verificado.
- La longitud de contexto efectiva no está documentada de forma explícita; las capas de sliding attention tienen ventana de 2048, lo que limita el contexto local en 3 de cada 4 capas.
- La cuantización de 20 GB preserva muy bien la perplejidad, pero el throughput de generación en Apple M4 Pro es de 9,58 tok/s, inferior al de las variantes más pequeñas; en GPUs dedicadas no se reportan cifras.
- El proyector multimodal (mmproj) se distribuye en BF16 sin cuantizar (3,85 GB adicionales), lo que incrementa el requisito de memoria total.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible, por lo que el rendimiento en tareas concretas más allá de perplejidad y KLD no está cuantificado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador uncensored provienen de terceros (Meta y AtomicChat) y conviene verificar sus condiciones originales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB-GGUF
- Colección Speed-D3 Uncensored: https://huggingface.co/collections/Jakevin/muse-glimmer-15-30b-speed-d3-uncensored-6b26d3839e589e882f5e86e1
- Variante SpeedD3-16GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB-GGUF
- Variante SpeedD3-12GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB-GGUF
- Variante SpeedD3-10GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-10GB-GGUF
- Adaptador uncensored original (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en los metadatos; no se proporciona URL directa en la información disponible)
