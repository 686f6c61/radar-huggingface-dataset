# Atlas3D/Qwen3.8-27B-atlas-14g-ingine

## Resumen

Qwen3.8-27B-atlas-14g-ingine es una cuantización elástica del modelo Qwen/Qwen3.8-27B publicada por Atlas3D bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un checkpoint comprimido de 13,7 GB diseñado específicamente para el runtime propietario `atlas-ingine`, con el objetivo declarado de encajar en GPUs de 16 GB a 24 GB de VRAM manteniendo contextos de 8K o superiores. El checkpoint conserva solo los pesos de texto: los tensores de visión y de predicción multi-token (MTP) han sido eliminados del índice de pesos, aunque el `config.json` heredado del checkpoint upstream de NVIDIA siga declarándolos.

La relevancia de esta ficha es doble. Por un lado, documenta un esquema de cuantización mixta poco habitual (NVFP4, FP8 y un formato propietario llamado ATLAS3 asignados por capas) que no es consumible por `transformers`, `vLLM` ni `llama.cpp` estándar. Por otro, el autor publica un marco de verificación explícito con condiciones binarias de falsación, lo que permite auditar qué afirmaciones están respaldadas por mediciones y cuáles no. La práctica totalidad de las métricas de rendimiento declaradas proceden de una única GPU (RTX PRO 6000 Blackwell, `sm_120a`) y de una ventana de contexto de 4K, no de los 16-24 GB ni de los 8K-262K que el modelo dice targetizar.

El número de parámetros declarado en el nombre (27B) no coincide con los 19.360.669.184 parámetros reales de los safetensors, y la model card no aclara esa discrepancia. Cualquier evaluación de despliegue debe partir de los datos verificables del repositorio, no de la etiqueta comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B); sin visión ni MTP en los pesos publicados |
| Parametros totales | 19.360.669.184 (según safetensors); la etiqueta del nombre indica 27B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K configurado en Quick Start (`--max-ctx 8192`); rango declarado 8K-262K, sin medición por encima de 4K |
| Tipos de cuantizacion | Mixta por capas: NVFP4 (embeddings, lm_head, MLPs de frontera 0-3 y 60-63, atención core 4-59), FP8 (atención de frontera 0-3 y 60-63), ATLAS3 (MLPs core 4-59) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards, 13.689.792.172 bytes) + `hf_quant_config.json` + `atlas_elastic_manifest.json`; requiere runtime `atlas-ingine` |
| Tamano del repo | 13,7 GB |
| Descargas | 279 |
| Fecha de creacion | 2026-11-27 |
| Ultima actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer denso de la familia Qwen3.8. Sobre él, Atlas3D aplica una cuantización elástica con asignación de precisión por capas: los MLPs de las cuatro primeras y cuatro últimas capas (0-3 y 60-63) y la atención de las capas centrales (4-59) se almacenan en NVFP4; la atención de frontera (0-3 y 60-63) en FP8; y los MLPs centrales (4-59) en el formato propietario ATLAS3. Los embeddings y la cabeza de salida (`lm_head`) también van en NVFP4. El índice de pesos contiene 2.030 claves y excluye explícitamente cualquier tensor `visual`, `vision` o `mtp`, por lo que el checkpoint es estrictamente de texto.

No hay información sobre el dataset de entrenamiento, el número de tokens, ni sobre fases de RLHF o DPO: al ser una cuantización, esas decisiones corresponden al modelo base Qwen3.8-27B y no se documentan en este repositorio. La innovación técnica reseñable es el propio esquema de cuantización mixta y el manifiesto de integridad (`atlas_elastic_manifest.json` con SHA-256 por shard), que permite verificar la correspondencia entre los pesos descargados y las especificaciones del runtime. La model card reconoce que los cargadores estándar de `transformers` y `modelopt` no pueden consumir los tensores ATLAS3: solo `atlas-ingine` lee `hf_quant_config.json` y el manifiesto elástico.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.8-27B.
- Razonamiento y matemáticas: capacidades propias del modelo base, no verificadas de forma independiente en este checkpoint.
- Generación de código: no se han publicado evaluaciones específicas sobre esta cuantización.
- Tool calling y function calling: presumiblemente soportados por herencia del base, sin evidencia en el repositorio.
- Razonamiento multi-paso y uso como agente: no evaluado en este checkpoint.
- Capacidades multilingües: no disponibles; el autor no documenta idiomas.
- Visión: no soportada. Los tensores `visual`/`vision` han sido eliminados de los pesos, aunque `config.json` conserve `vision_config` y `language_model_only: false`.
- Predicción multi-token (MTP): no incluida en los pesos (`mtp_num_hidden_layers: 1` en config pero cero tensores `mtp`).
- Modo thinking: no documentado para este checkpoint.
- Audio/speech: no soportado de forma nativa; la model card menciona emparejamientos con `YuE2-3B` y `Qwen3-TTS` en el ecosistema Omni, pero sin evidencia medida sobre `atlas-14g`.

## Casos de uso

- Despliegue en GPUs de consumo de gama alta con 16-24 GB: el objetivo declarado del checkpoint es servir el modelo en tarjetas como RTX 4090 o RTX PRO con `--max-ctx 8192`, aunque el autor reconoce que esa combinación está sin medir. Adecuado para prototipos y entornos de desarrollo con una sola GPU.
- Generación de texto en local con requisitos de privacidad: al ejecutarse con `atlas-ingine` sobre hardware propio, permite procesar prompts sensibles sin salida a la nube, siempre que se acepte la dependencia del runtime propietario.
- Chat multi-turno con contexto medio (hasta 8K): útil para asistentes conversacionales con historial largo, aunque la estabilidad numérica más allá de 4K no está evidenciada.
- Investigación en cuantización: el repositorio es un caso de estudio de asignación mixta de precisión por capas (NVFP4/FP8/ATLAS3) con manifiesto de integridad verificable, útil para grupos que investiguen compresión de modelos.
- Evaluación de paridad de cuantización: el harness de paridad teacher-forced (139 tokens de prompt, 32 posiciones) sirve como plantilla para comparar checkpoints cuantizados contra el modelo de referencia NVFP4 de NVIDIA.
- Pipelines de texto sin visión: cualquier flujo que solo necesite texto (clasificación, resumen, extracción) puede beneficiarse del menor footprint en disco (13,7 GB) frente al checkpoint completo, a costa de renunciar a los cargadores estándar.
- Servicio determinista: la model card reporta repetición determinista en `ingine-serve` (28,2-28,7 tok/s, `cached_tokens=34`), lo que puede interesar en entornos donde la reproducibilidad bit a bit sea requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta métricas de paridad y rendimiento de runtime en una única configuración:

| Metrica | Valor reportado | Condiciones |
|---|---|---|
| VRAM pico | 12,64 GiB | RTX PRO 6000 Blackwell, `sm_120a`, BF16, 4K contexto |
| KLD media | 0,1323 | Teacher-forced vs `nvidia/Qwen3.8-27B-NVFP4`, 139 tokens, 32 posiciones |
| KLD p99 | 1,4008 | Misma prueba |
| KLD maxima | 1,6069 | Misma prueba |
| Similitud coseno | 0,9724 | Misma prueba |
| Top-1 agreement | 26/32 | Misma prueba |
| Prefill | 43,09 tok/s | Misma configuración |
| Decode | 30,01 tok/s | Misma configuración |
| Repeat determinista | 28,2-28,7 tok/s | `ingine-serve`, `cached_tokens=34` |

Advertencia del propio autor: la paridad se mide contra un checkpoint ya cuantizado de NVIDIA, no contra el BF16 original, y no hay líneas base de vLLM ni llama.cpp. Las cifras de 16-24 GB de VRAM y contextos de 8K-262K figuran como `untested`.

## Requisitos de hardware

- VRAM estimada: 12,64 GiB pico medida en RTX PRO 6000 Blackwell a 4K de contexto; el objetivo declarado es 16-24 GB, pero esa franja no está medida.
- GPU recomendadas: RTX PRO 6000 Blackwell (`sm_120a`) es la única con mediciones publicadas. El manifiesto lista arquitecturas CUDA `86`, `89`, `120a` y `sm_70` (V100), sin evidencia de funcionamiento en ellas.
- GPU de consumo: el checkpoint está pensado para GPUs de 16-24 GB, lo que incluye potencialmente RTX 4090 (24 GB) y RTX 4080 (16 GB), pero el autor no aporta mediciones en ninguna de ellas.
- Opciones de despliegue: exclusivamente `atlas-ingine` (`ingine-serve`). No compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers` estándar, porque los tensores ATLAS3 no son legibles por esos cargadores.
- Latencia y throughput: 43,09 tok/s de prefill y 30,01 tok/s de decode en la configuración medida; sin datos para otras GPUs ni para contextos superiores a 4K.
- Almacenamiento: 13,7 GB de repo, con 4 shards que suman 12,75 GiB; verificar con `sha256sum -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Atlas3D/Qwen3.8-27B-atlas-14g-ingine | 19,36B (etiqueta 27B) | 8K configurado, 4K medido | Apache 2.0 | `atlas-ingine` únicamente | Cuantización mixta NVFP4/FP8/ATLAS3, solo texto |
| Qwen/Qwen3.8-27B (base) | 27B (según nombre) | No disponible en esta información | No disponible en esta información | `transformers`, vLLM, etc. | Modelo original sin cuantizar |
| nvidia/Qwen3.8-27B-NVFP4 | No disponible | No disponible | No disponible | `modelopt`/TensorRT-LLM | Checkpoint NVFP4 usado como referencia de paridad por Atlas3D |

No se dispone de datos suficientes para comparar rendimiento de tareas con alternativas de la misma categoría. La comparación con el base y con el checkpoint NVFP4 de NVIDIA se limita a lo declarado en la model card.

## Limitaciones y advertencias

- Dependencia total de `atlas-ingine`: los tensores ATLAS3 no se cargan con `transformers`, `modelopt`, vLLM ni llama.cpp. Migrar a otro runtime exige recuantizar desde el modelo base.
- Incoherencia de metadatos: `config.json` conserva `quantization_config` de `modelopt` sin entradas ATLAS3, `vision_config`, `language_model_only: false` y `mtp_num_hidden_layers: 1`, pese a que los pesos no contienen visión ni MTP. Un cargador estándar fallará o cargará mal el modelo.
- Paridad estrecha: la comparación se limita a 139 tokens de prompt y 32 posiciones, contra un checkpoint ya cuantizado (NVFP4 de NVIDIA), no contra BF16. No hay benchmarks de tareas, evaluaciones de contexto largo, logs crudos ni SHAs de commit de `atlas-ingine`.
- VRAM no verificada en el rango objetivo: no hay mediciones en 16-24 GB, ni en V100 (`sm_70`), ni en contextos de 8K-262K, ni en servicio concurrente.
- Confusión de hardware en la tabla de la familia Elastic Pack: mezcla `sm_120a` con `sm_70`, lo que invalida comparaciones directas entre variantes.
- Delta disco-VRAM sin explicar: el pico de 12,64 GiB es inferior al total en disco de 12,75 GiB sin desglose de contabilidad de memoria en el repositorio.
- Retención Omni no medida en este checkpoint: la cifra del 98,90% (Confirm-160, `MiniMax-H3`) procede de otro ecosistema y no está evidenciada sobre `atlas-14g`.
- Sesgos y alucinación: no documentados por el autor; heredados del modelo base Qwen3.8-27B, sin evaluación específica en esta cuantización.
- Idiomas: no declarados; no se puede asumir cobertura multilingüe sin verificación.
- Uso comercial: la licencia Apache 2.0 lo permite en principio, pero la dependencia de un runtime propietario y la falta de benchmarks de calidad impiden garantizar idoneidad en producción.
- Ausencia de visión y audio: cualquier caso de uso multimodal requiere otro checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-14g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint de referencia de paridad: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Runtime: https://github.com/Atlas3DSS/atlas-ingine (referenciado en la model card como `Atlas3DSS/atlas-ingine`, fichero `qwen38_manifest.cpp`)
- Checkpoint Omni emparejado: https://huggingface.co/Atlas3D/Qwen3.8-27B-Omni-Platos-Keys
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
