# Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF

## Resumen

Qwen4-35B-A3B-SpeedD3-GGUF es una cuantización mixta en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Jakevin. Se trata de una variante optimizada para ancho de banda de memoria que combina la receta de precisión Speed-D3 en el backbone denso con compresión Q1_0 (1,125 bits por peso) sobre la tabla PLE de n-gramas de 20B parámetros. El resultado ocupa 19,52 GB para el modelo principal más 902,8 MB para el proyector de visión en BF16.

La relevancia de esta ficha radica en su enfoque de ingeniería: el autor demuestra que la tabla PLE, que en Q8_0 ocupa 21,76 GB pese a leer solo 16 filas por token, puede comprimirse a 2,88 GB en Q1_0 sin pérdida catastrófica de conocimiento (PPL 7,8069 frente a 7,2608 del Q8_0 de referencia). Además, el repositorio incluye utilidades de inferencia como un solver adaptativo de tres engranajes, bloqueo de chino tradicional y decodificación especulativa mediante la cabeza MTP nativa.

El modelo base es un MoE de Qwen con 56.376.690.560 parámetros totales según los metadatos del Hub, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35B parámetros totales y 3B activos; esta discrepancia no está aclarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con backbone denso DeltaNet, Hyper-Connections, QSA y Shared Expert; cabeza MTP NextN nativa |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); la nomenclatura del modelo indica 35B |
| Parametros activos | aproximadamente 3B (según el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa -c 8192) |
| Tipos de cuantizacion | GGUF mixto: q2_k/q3_k/q4_k en expertos enrutados, q4_k en DeltaNet y shared experts, q5_k en atención QSA, q6_k en output.weight, Q8_0 en hc_* y ssm_beta_alpha, Q1_0 en per_layer_token_embd; proyector de visión en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards principales) y mmproj-BF16.gguf para visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con componentes densos destacados: capas DeltaNet, Hyper-Connections, atención QSA y Shared Expert. Según la model card, los expertos MoE enrutados representan solo aproximadamente el 14,5% del tráfico de memoria por token en decodificación, mientras que el backbone denso (DeltaNet, Hyper-Connections, LM Head, QSA, Shared Expert) consume más del 80%. La tabla PLE (per_layer_token_embd.weight) de n-gramas de 20B parámetros lee solo 16 filas por token.

La receta Speed-D3 asignada por el autor reparte precisiones según sensibilidad: q2_k/q3_k/q4_k en expertos enrutados, q4_k en DeltaNet y shared experts, q5_k en atención QSA, q6_k en output.weight, y Q8_0 en hiperconexiones sensibles (hc_*) y ssm_beta_alpha. La tabla PLE se comprime a Q1_0 (blck=128, escala mean(|x|), 1,125 bpw), que según el autor preserva mejor las estadísticas de magnitud que Q2_0 (blck=64, escala amax) con la mitad de huella. Se conserva la cabeza MTP NextN (blk.40) para decodificación especulativa con un solo modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card no detalla el proceso de cuantización más allá de las reglas de tipos de tensor incluidas en speed_d3_tensor_types.txt.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj-BF16.gguf.
- Razonamiento con modo think (etiquetas think) y cadena de pensamiento concisa.
- Resolución de preguntas de opción múltiple mediante el solver adaptativo de tres engranajes (--auto-gear), con permutación cíclica de opciones y escalado condicional a CoT.
- Decodificación especulativa mediante la cabeza MTP NextN nativa (--spec-type draft-mtp).
- Soporte de tool calling y function calling, según el launcher npx qwen4-gguf que menciona compatibilidad con OpenAI API.
- Bloqueo de chino tradicional (--tw-lock) con 0,00% de fuga a simplificado según el autor.
- Compatibilidad con endpoints OpenAI (endpoints_compatible en los tags del Hub).

## Casos de uso

- Despliegue en equipos con menos de 16 GB de VRAM o memoria unificada: el modelo principal de 19,52 GB puede ejecutarse con llama.cpp y offload parcial, y el autor reporta mejoras de precisión en MMLU-570 de 75,09% a 81,23% mediante el solver de tres engranajes en configuraciones de menos de 16 GB.
- Inferencia local en Apple Silicon: el autor midió 587,26 tok/s en pp512 y 48,23 tok/s en tg128 en un Apple M4 Pro con llama.cpp b12973, lo que lo hace viable para asistentes interactivos en portátiles.
- Servicio de API compatible con OpenAI: el launcher npx qwen4-gguf expone un endpoint en http://127.0.0.1:8081/v1 y una interfaz web de control, adecuado para prototipos de aplicaciones conversacionales.
- Evaluación académica de cuantización extrema: la combinación Q1_0 en PLE y Speed-D3 en backbone sirve como caso de estudio reproducible para investigar degradación de conocimiento en cuantizaciones de 1 bit.
- Aplicaciones multilingües inglés-chino: el modelo soporta ambos idiomas y el bloqueo de chino tradicional permite generar texto en variante tradicional sin fuga a simplificado, útil para mercados de Taiwán o Hong Kong.
- Procesamiento de imagen y texto: con el proyector BF16 incluido, puede emplearse en tareas de descripción de imágenes o preguntas visuales en entornos con recursos limitados.
- Decodificación especulativa en producción: la cabeza MTP nativa permite acelerar la generación con un solo modelo, alcanzando 55,83 tok/s con 86,1% de aceptación según el autor.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M4 Pro con llama.cpp b12973 sobre WikiText-2 (chunks 0-19, -c 512) frente a la referencia Q8_0 (PPL 7,2608):

| Metrica | Valor |
|---|---|
| Tamano del modelo principal (00001+00002) | 19,52 GB (19.516.116.224 bytes) |
| Shard PLE (00002, Q1_0) | 2,88 GB (2.880.064.704 bytes) |
| PPL (WT-2, 20 chunks) | 7,8069 |
| KL medio frente a Q8_0 | 0,2433 |
| Same Top-1 | 82,43% |
| llama-bench pp512 / tg128 | 587,26 / 48,23 tok/s |
| llama-server decodificacion (sin MTP, 4 prompts) | 48,50 tok/s |
| llama-server decodificacion (--spec-type draft-mtp --spec-draft-n-max 1) | 55,83 tok/s (86,1% aceptacion) |

Resultados de MMLU-570 reportados por el autor con el solver de tres engranajes:

| Configuracion | MMLU-570 | Hard-8 STEM |
|---|---|---|
| GGUF v2 base (<16 GB) | 75,09% | 57,5% |
| + permutacion 4-way sin generacion | 81,23% | no disponible |
| + escalado a CoT/think en 6,3% de items | 88,95% | 93,8% |
| MLX v2 base (<16 GB) | 78,60% | 62,5% |
| MLX v2 + solver | 87,02% | 92,5% |

Throughput con MTP de multiples pasos y gating por confianza (--spec-draft-n-max 5 --spec-draft-p-min 0.70 -fa on): 62,0 tok/s en Original y 62,1 tok/s en Uncensored, hasta 76,0 tok/s en modo think, según el autor.

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) en la información disponible más allá de los datos anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,52 GB para el modelo principal más 0,90 GB del proyector de visión; en total unos 20,4 GB en BF16 para el proyector y pesos cuantizados.
- GPU recomendadas: no se especifican en la model card; el autor midió en Apple M4 Pro (memoria unificada). Por tamaño, encaja en GPUs con 24 GB o más (RTX 4090, RTX 3090) con offload parcial, y en A100/H100 con margen amplio.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con offload parcial; en GPUs de 16 GB requiere offload a RAM o CPU, y el autor reporta configuraciones de menos de 16 GB con precisión degradada pero funcional.
- Opciones de despliegue: llama.cpp b12973 o posterior (qwen4exp), llama-server con --mmproj para visión, y el launcher npx qwen4-gguf (Node.js >= 18, sin dependencias Python) para macOS Apple Silicon, Windows y Linux.
- Latencia y throughput estimados: en Apple M4 Pro, 587,26 tok/s en pp512, 48,23 tok/s en tg128 sin MTP, 55,83 tok/s con MTP nativo, y hasta 62,0 tok/s con MTP de multiples pasos y gating por confianza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-GGUF (esta ficha) | 56,4B totales (metadatos), ~3B activos | no disponible | PPL 7,8069 en WT-2; MMLU-570 88,95% con solver | Apache-2.0 | GGUF, 19,52 GB + 0,90 GB proyector |
| Qwen/Qwen4-35B-A3B (original) | ~35B totales, ~3B activos | no disponible | PPL 7,2608 en WT-2 (referencia Q8_0) | Apache-2.0 | Pesos originales en Hugging Face |
| MLX v2 (<16 GB) | no disponible | no disponible | MMLU-570 87,02% con solver; 78,60% base | no disponible | MLX, mencionado por el autor |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q1_0 en la tabla PLE introduce degradación medible: PPL sube de 7,2608 a 7,8069 y el KL medio frente a Q8_0 es 0,2433, con un Same Top-1 de 82,43%.
- El modelo solo soporta inglés y chino según los tags; no hay evidencia de capacidades en castellano.
- La discrepancia entre los 56,4B parámetros de los metadatos y la nomenclatura "35B" no está aclarada y puede afectar a estimaciones de memoria.
- Los benchmarks de MMLU-570 y Hard-8 STEM reportados por el autor dependen del solver de tres engranajes y de configuraciones específicas; no son comparables directamente con evaluaciones estándar sin ese pipeline.
- Requiere llama.cpp b12973 o posterior (qwen4exp); versiones anteriores pueden no cargar correctamente los tensores Q1_0 o la cabeza MTP.
- El proyector de visión añade 902,8 MB en BF16 y no está cuantizado, lo que incrementa la huella total.
- Riesgo de alucinación no cuantificado en la información disponible; el modo think y el escalado a CoT pueden aumentar la latencia en consultas inciertas.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base Qwen4-35B-A3B deben verificarse por separado.
- El bloqueo de chino tradicional (--tw-lock) es una utilidad externa del repositorio, no una capacidad nativa del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete npm del launcher: https://www.npmjs.com/package/qwen4-gguf
- Repositorio llama.cpp (requerido, b12973 o posterior): no disponible en la información proporcionada
