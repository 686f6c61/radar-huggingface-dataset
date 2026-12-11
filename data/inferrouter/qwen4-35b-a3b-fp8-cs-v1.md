# inferRouter/Qwen4-35B-A3B-FP8-CS-v1

## Resumen

Qwen4-35B-A3B-FP8-CS-v1 es un checkpoint derivado de Qwen4-35B-A3B, el modelo de mezcla de expertos (MoE) de Qwen, publicado por InferRouter. Se trata de una fusión (merge) del checkpoint oficial FP8 de Qwen con el adaptador EuroGEC-QSA de RheinIndustries, orientada a mejorar el rendimiento en checo. El resultado se distribuye en formato FP8, listo para servirse con vLLM, y conserva la licencia Apache 2.0 del modelo original.

El modelo mantiene la arquitectura MoE de Qwen4 con 35B de parámetros totales y aproximadamente 3B activos por token (de ahí el sufijo A3B), lo que permite un equilibrio entre capacidad y coste de inferencia. El checkpoint completo ocupa 60,2 GB repartidos en 33 shards de safetensors y fue verificado en una única GPU RTX PRO 6000 Blackwell de 96 GB con una ventana de contexto máxima de 65.536 tokens.

Su relevancia es doble: por un lado, demuestra un flujo de trabajo de fusión selectiva de pesos (solo se transfirieron 40 proyecciones QSA en BF16 desde el adaptador checo) manteniendo intactos los pesos FP8 de expertos, el indexador QSA, `lm_head` y la tabla PLE; por otro, ofrece un paquete reproducible con manifiesto de integridad (SHA-256 por shard) pensado para despliegue en producción con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención QSA |
| Parametros totales | 56.823.261.843 (~56,8B según safetensors) |
| Parametros activos | ~3B (sufijo A3B; valor exacto no disponible) |
| Longitud de contexto | 65.536 tokens (máximo verificado en el ejemplo de servicio) |
| Tipos de cuantizacion | FP8 (este repo); NVFP4, AWQ y BF16 en repos hermanos |
| Idiomas soportados | Checo (cs) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 60,2 GB); librería vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con atención QSA (Qwen Sparse Attention, según la nomenclatura del autor) e incluye pesos MTP (multi-token prediction) de la revisión fijada de Qwen. El checkpoint base es el FP8 oficial de Qwen4-35B-A3B, que ya almacena las 40 proyecciones QSA objetivo (`q_proj`, `k_proj`, `v_proj`, `o_proj`) en BF16. Sobre esa base, InferRouter transfirió los valores exactos de esas 40 proyecciones desde la fusión offline 0,4× del adaptador EuroGEC-QSA de RheinIndustries, la misma empleada en su variante NVFP4 CS-v1. El resto de tensores (pesos FP8 de expertos, indexador QSA, `lm_head`, tabla PLE en FP8 y demás) conservan los valores upstream.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La innovación técnica destacable de este paquete es la fusión selectiva de un subconjunto de tensores para especializar el modelo en checo sin degradar el resto de capacidades, junto con un manifiesto de construcción (`BUILD_MANIFEST.json`) que registra revisiones upstream, los 40 cambios de tensor y digests SHA-256 por shard. El ejemplo de servicio emplea caché KV en NVFP4, indexador QSA en FP8, tabla PLE en RAM de host y decodificación estándar.

## Capacidades

- Generación de texto en checo e inglés, con especialización declarada en checo mediante la fusión EuroGEC-QSA.
- Razonamiento con modo de esfuerzo configurable (`none`, `minimal`, `medium`, `max`) mediante el parser de razonamiento `qwen4`.
- Predicción multi-token (MTP) incluida en los pesos, aunque no evaluada en la verificación R30.
- Soporte de decodificación con caché KV en NVFP4 e indexador QSA en FP8 para reducir huella de memoria.
- Capacidad multimodal/vision: los pesos de visión no están incluidos en el ejemplo de servicio (`--language-model-only`); el autor indica que visión y MTP quedan fuera de la evaluación R30.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.

## Casos de uso

- Servicio de texto en checo con vLLM: el checkpoint está empaquetado específicamente para `vllm serve` con parámetros probados (TP=1, contexto 65.536, 32 secuencias máximas), lo que permite desplegarlo en una sola GPU de 96 GB sin ajustes adicionales.
- Generación de mensajes de servicio en checo: en la verificación R30 el modelo produjo el mensaje de servicio checo solicitado, lo que lo hace adecuado para respuestas automatizadas en atención al cliente en ese idioma.
- Razonamiento aritmético y lógico sencillo: la verificación R30 confirma que devolvió el resultado aritmético correcto y seleccionó la hora correcta entre dos explícitas, útil para asistentes de cálculo o extracción de datos.
- Despliegue en infraestructura con memoria limitada: gracias a FP8, caché KV NVFP4 y tabla PLE en RAM de host, el modelo ocupa 35,67 GiB de pesos en GPU, lo que permite servir contexto largo en hardware de gama profesional.
- Sustitución de modelos densos de mayor coste: al activar ~3B parámetros por token, es adecuado para cargas de generación de texto de alto volumen donde el coste por token es crítico.
- Reproducibilidad y auditoría de pesos: el manifiesto con SHA-256 por shard y las revisiones fijadas permiten verificar builds en pipelines de cumplimiento o auditoría de modelos.
- Experimentación con fusión de adaptadores: sirve como referencia para equipos que quieran replicar la técnica de transferencia selectiva de proyecciones QSA a un checkpoint FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la verificación R30: pesos de texto en GPU de 35,67 GiB, 6.735.462 tokens de caché KV reportados por el motor vLLM, y cuatro peticiones en streaming completadas correctamente (selección de hora, aritmética y mensaje de servicio en checo). El autor indica explícitamente que throughput, calidad amplia en checo, visión y MTP quedan fuera de esta evaluación.

## Requisitos de hardware

- VRAM estimada: 35,67 GiB de pesos de texto en GPU según la verificación R30; el checkpoint completo en disco ocupa 60,2 GB.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell de 96 GB (configuración verificada, TP=1, contexto 65.536).
- Cabe en GPU de consumo: no confirmado; el ejemplo probado usa una GPU profesional de 96 GB, y no se documenta funcionamiento en RTX 4090 u otras consumer.
- Despliegue: vLLM build Qwen4 `0.1.dev26393+gf247de72b` (imagen `vllm/vllm-openai` con digest fijado), con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8` y `--engram-config '{"cpu_offload":true}'`.
- Latencia y throughput: no disponibles; la verificación R30 solo cubre arranque de texto y streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-CS-v1 | ~56,8B totales / ~3B activos | 65.536 | FP8 safetensors | Apache 2.0 | Fusión checa, verificada en vLLM |
| Qwen/Qwen4-35B-A3B-FP8 | ~56,8B totales / ~3B activos | no disponible | FP8 safetensors | Apache 2.0 | Base oficial sin especialización checa |
| inferRouter/Qwen4-35B-A3B-NVFP4-CS-v1 | ~56,8B totales / ~3B activos | no disponible | NVFP4 | Apache 2.0 | Misma fusión checa en NVFP4 |
| inferRouter/Qwen4-35B-A3B-BF16-CS-v1 | ~56,8B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | Misma fusión checa en BF16 |

## Limitaciones y advertencias

- Evaluación muy limitada: la verificación R30 solo cubre arranque de texto y streaming con cuatro peticiones; no hay datos de throughput, calidad amplia en checo, visión ni MTP.
- El modelo añadió una interpretación no solicitada al pedirle copiar un código literal, lo que indica riesgo de alucinación o de extrapolación en tareas de copia exacta.
- Idiomas declarados limitados a checo e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Los pesos de visión no se incluyen en el ejemplo de servicio (`--language-model-only`); las capacidades multimodales no están verificadas en este paquete.
- Requiere una build específica de vLLM (Qwen4) y parámetros de atención no estándar (caché KV NVFP4, indexador FP8), lo que complica la portabilidad a otros motores de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y del adaptador EuroGEC-QSA por si imponen condiciones adicionales.
- La fusión se limita a 40 proyecciones QSA; no hay garantía de que la especialización checa se extienda a otras capas o capacidades.
- Modelo con muy pocas descargas (52) y sin likes en el momento de la consulta: ecosistema de validación externa aún inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/inferRouter/Qwen4-35B-A3B-FP8-CS-v1
- Variante NVFP4: https://huggingface.co/inferRouter/Qwen4-35B-A3B-NVFP4-CS-v1
- Variante AWQ: https://huggingface.co/inferRouter/Qwen4-35B-A3B-AWQ-CS-v1
- Variante BF16: https://huggingface.co/inferRouter/Qwen4-35B-A3B-BF16-CS-v1
- Modelo base Qwen FP8 (revisión fijada): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/96ea0a8503cae69ab63ba4710bce595e50d2998e
- Adaptador EuroGEC-QSA (revisión fijada): https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA/tree/a0701cc293c37a8ef9df51a8253b0cd0001ef351
- Release de pesos: https://huggingface.co/inferRouter/Qwen4-35B-A3B-FP8-CS-v1/tree/4212963e9e139ca0454c801a6f947000f1745808
- InferRouter: https://inferrouter.com/
- Historial de benchmarks: https://inferrouter.com/blog/benchmarky-qwen4-35b-a3b-rtx-5090
