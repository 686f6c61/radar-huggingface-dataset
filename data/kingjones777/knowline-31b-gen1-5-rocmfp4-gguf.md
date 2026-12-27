# kingjones777/KnowLine-31B-Gen1.5-ROCmFP4-GGUF

## Resumen

KnowLine-31B-Gen1.5-ROCmFP4-GGUF es una cuantización de 4 bits del modelo multimodal PelaAI/KnowLine-31B-Gen1.5, de la familia Gemma 4 31B Instruct, publicada por el usuario kingjones777. El repositorio ofrece pesos en formato GGUF preparados específicamente para GPU AMD con arquitectura Strix Halo (gfx1151), como el Ryzen AI MAX+ 395 con 128 GB de memoria unificada.

La cuantización emplea un formato propietario denominado ROCmFP4 (`Q4_0_ROCMFP4_COHERENT`, ftype 102) que almacena los pesos a 4,5 bits por peso con dos escalas por cada 32 pesos, logrando un peso medio de 4,60 bits por parámetro y un tamaño de 16,82 GiB para el archivo principal. Se acompaña de un proyector de visión en BF16 y un drafter MTP (multi-token prediction) para decodificación especulativa.

El interés de esta ficha radica en que demuestra una vía de despliegue de un modelo multimodal de 31B en hardware de consumo AMD de gama alta, aunque con restricciones importantes: requiere un build de llama.cpp que implemente los tipos de tensor ROCmFP4 y no es compatible con llama.cpp estándar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4 31B Instruct), con proyector de visión BF16 y drafter MTP |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (entrenado para al menos 32k; probado hasta 28.225 tokens de prompt) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso) en capas feed-forward y atención; Q6_K en embeddings de entrada (6,56 bits/peso); FP32 en normas y escalas; proyector de visión BF16/FP32; drafter Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (el drafter mantiene los términos de uso de Gemma) |
| Formato de pesos | GGUF (archivo principal de 17.651.000.192 bytes), más `mmproj-BF16.gguf` y `mtp-gemma-4-31B-it-Q8_0.gguf` |

## Arquitectura y entrenamiento

El modelo base es PelaAI/KnowLine-31B-Gen1.5, derivado de la familia Gemma 4 31B Instruct. La arquitectura es un transformer multimodal con codificador visual y proyector, entrenado por el autor original con datos no especificados en la información disponible (no se detalla número de tokens, composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento).

La innovación principal de esta ficha reside en el pipeline de cuantización: conversión desde los safetensors originales a BF16 con `convert_hf_to_gguf.py`, seguida de cuantización con `llama-quantize` usando una matriz de importancia (`imatrix.gguf`) y el tipo propietario `Q4_0_ROCMFP4_COHERENT` con 16 hilos. Se fija `--token-embedding-type q6_K` porque el modelo tiene `tie_word_embeddings = true` y no existe tensor `output.weight`. El formato ROCmFP4 está diseñado para GPUs AMD y emplea dos escalas por cada 32 pesos, consiguiendo 4,5 bits por peso en las capas principales.

## Capacidades

- Generación de texto conversacional multilingüe (idiomas concretos no disponibles).
- Razonamiento y respuesta a preguntas; el modelo emplea canales de razonamiento internos (las respuestas pueden aparecer en el canal de razonamiento, denominado "etiquetas think" en la model card).
- Comprensión de imágenes: pipeline `image-text-to-text` con proyector visual BF16; requiere cargar `mmproj-BF16.gguf` y `--fa off`.
- Tool calling / function calling: verificado con el servidor llama-server; suite de 7/8 en modo requerido y 7/8 en modo automático.
- Decodificación especulativa con drafter MTP: aceptación media de 3,68 tokens por borrador en la carga de prueba; no compatible con entradas de imagen ni con contextos largos en este stack.
- Generación de código (se midió decodificación sobre prompts de código, 11,65 tok/s).

## Casos de uso

- Atención al cliente automatizada: con 32.768 tokens de contexto, el modelo puede mantener conversaciones multi-turno largas; su modo conversacional y tool calling permiten integrar consultas a APIs externas (por ejemplo, `get_weather` con parámetros estructurados).
- Asistente multimodal en escritorio para usuarios de AMD Strix Halo: al caber en 128 GB de memoria unificada, el modelo puede ejecutarse localmente para describir imágenes, extraer texto de capturas y responder preguntas sobre documentos visuales sin conexión.
- Generación de código asistida: se midió decodificación de 11,65 tok/s sobre prompts de código en hardware Strix Halo; es utilizable en entornos locales de desarrollo con latencia interactiva aceptable.
- Agentes con tool calling: la tasa de acierto en la suite de herramientas (7/8 requerido y 7/8 automático) permite construir flujos de varios pasos donde el modelo decide invocar funciones con argumentos JSON válidos.
- Investigación sobre cuantización en AMD: el repositorio sirve como caso de estudio reproducible del formato ROCmFP4 y del pipeline `imatrix` + `llama-quantize`, con métricas de perplejidad y decode publicadas.
- Evaluación comparativa de precisión: con perplejidad medida de 93,27 frente a 89,99 de Q8_0 (ratio 1,0364), los investigadores pueden usar estos datos para estudiar la degradación de modelos 4 bits en hardware con memoria unificada.
- Procesamiento de documentos extensos sin drafter: con `-c 32768`, prefill de 193–264 tok/s y decode de 9,5–10,8 tok/s permiten resumir o analizar prompts de hasta 28.225 tokens.

## Benchmarks y rendimiento

Perplejidad sobre `holdout.txt` (74.993 bytes, hash sha256 `167d6b72...9647f8`), `n_ctx=4096`, `--chunks 5`:

| Archivo | PPL | Ratio vs Q8_0 |
|---|---:|---:|
| Q8_0 de referencia | 89,9893 | 1,000 |
| COHERENT (este archivo) | 93,2653 | 1,0364 |

Decodificación con drafter MTP (prompts cortos, `-c 4096`):

| Tokens de prompt | Decode tok/s | Borradores aceptados | Longitud media aceptada |
|---:|---:|---:|---:|
| 2111 | 24,61 | 56/78 (0,718) | 3,5 |
| 26 | 32,04 | 11/13 (0,846) | 3,75 |

Prefill y decode sin drafter (`-c 32768`, medias de 2 ejecuciones):

| Prompt | Prefill tok/s | Decode tok/s |
|---|---:|---:|
| p1k (1600 tok) | 264,5 | 10,8 |
| p8k (14064 tok) | 230,4 | 10,2 |
| p16k (28225 tok) | 193,1 | 9,5 |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 17,64 GB para el archivo principal de texto; 1,2 GB adicionales para el proyector de visión BF16; 0,5 GB para el drafter Q8_0. El repositorio completo ocupa 19,4 GB.
- GPU objetivo declarada: AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada.
- Compatibilidad: requiere un build de llama.cpp que implemente los tipos de tensor `Q4_0_ROCMFP4_*`. No carga en llama.cpp estándar, Ollama ni LM Studio.
- Opciones de despliegue: `llama-server` y `llama-quantize` con soporte ROCmFP4; comando recomendado con `--spec-type draft-mtp --model-draft mtp-gemma-4-31B-it-Q8_0.gguf --spec-draft-ngl 999 --spec-draft-n-max 5 -ngl 999 -c 4096 -fa on -fit off --jinja --parallel 1`.
- Para visión: pasar `--mmproj mmproj-BF16.gguf` y `-fa off`; MTP y entrada de imagen no pueden usarse simultáneamente.
- Rendimiento medido en Strix Halo: 24,6–32,0 tok/s con drafter en prompts cortos; 9,5–10,8 tok/s sin drafter en contextos de 1k a 28k tokens; prefill de 193–264 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---:|---:|---|---|---|
| KnowLine-31B-Gen1.5 ROCmFP4 (este) | 30,7B | 32.768 | ROCmFP4 4,5 bits + Q6_K embeddings | Apache-2.0 | AMD Strix Halo (gfx1151) |
| PelaAI/KnowLine-31B-Gen1.5 (base) | 30,7B | no disponible (al menos 32k en la práctica) | Safetensors (BF16/FP16) | Apache-2.0 | GPU genéricas |
| Q8_0 del mismo modelo (referencia de perplejidad) | 30,7B | 32.768 | Q8_0 (~8,6 bits/peso) | Apache-2.0 | llama.cpp estándar |
| Gemma 4 31B Instruct (familia base) | 31,27B | no disponible | Múltiples | Términos de Gemma | GPU genéricas y AMD |

La ventaja diferencial de este archivo es el tamaño reducido (17,6 GB frente a ~33 GB en Q8_0) con una pérdida de calidad del 3,64 % en perplejidad, a costa de requerir hardware AMD compatible con ROCmFP4.

## Limitaciones y advertencias

- Requiere un build modificado de llama.cpp con soporte ROCmFP4; los binarios estándar, Ollama y LM Studio no pueden cargar estos pesos.
- El drafter MTP falla con contextos largos (≈1k–16k tokens): el servidor aborta con `MTP boundary missing` o fallo de batch especulativo. Para contextos largos debe usarse el modo sin drafter.
- El drafter MTP y la entrada de imagen son mutuamente excluyentes en este stack.
- La restauración de caché de prompt con MTP se omite (`spec-boundary-mismatch`) y un prompt cacheado largo junto con MTP aborta el servidor.
- En las pruebas, las respuestas de texto aparecían en el canal de razonamiento (contenido visible vacío).
- La cuantización introduce degradación medible: perplejidad 3,64 % superior a Q8_0.
- Riesgo de alucinación estándar en modelos de 31B cuantizados a 4 bits; no hay datos de benchmarks de razonamiento que permitan cuantificar el impacto.
- Como en cualquier modelo cuantizado agresivamente, las tareas sensibles a precisión numérica (matemáticas, código complejo) pueden degradarse más que la perplejidad indica.
- La model card no declara los idiomas soportados; la calidad multilingüe debe validarse empíricamente.
- La licencia del modelo base es Apache-2.0, pero el drafter (Gemma 4 31B Instruct Q8_0) queda sujeto a los términos de uso de Gemma, con posibles restricciones adicionales para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/KnowLine-31B-Gen1.5-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/PelaAI/KnowLine-31B-Gen1.5
