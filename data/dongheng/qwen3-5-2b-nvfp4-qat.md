# dongheng/Qwen3.5-2B-NVFP4-QAT

## Resumen

Qwen3.5-2B-NVFP4-QAT es un checkpoint cuantizado y sometido a entrenamiento consciente de la cuantización (QAT) del modelo multimodal Qwen/Qwen3.5-2B, publicado por el usuario independiente dongheng. El modelo parte de la versión PTQ (post-training quantization) del mismo autor y aplica un ajuste fino supervisado sobre 20 millones de tokens del dataset allenai/tulu-3-sft-mixture, manteniendo fijas todas las escalas de cuantización del checkpoint PTQ original. El objetivo declarado es servir de referencia (baseline) en una comparación experimental entre QAT y QAD (quantization-aware distillation) sobre el mismo presupuesto de entrenamiento.

El interés técnico radica en su esquema de cuantización mixta: las capas MLP y el `lm_head` usan NVFP4 (W4A16) con pesos E2M1 y escalas E4M3 por grupo de 16 pesos, mientras que las proyecciones de atención completa y de atención lineal (Gated DeltaNet) emplean FP8 W8A8 con escalas estáticas. La caché KV de las capas de atención completa se almacena en FP8 E4M3. Todo ello sobre una arquitectura híbrida con atención completa y atención lineal Gated DeltaNet, más una torre de visión que permanece en BF16 congelada.

El modelo tiene 2.782.629.184 parámetros totales y un repositorio de 3,1 GB. Es relevante como caso de estudio de QAT sobre cuantización de cuarta generación (NVFP4) en modelos pequeños multimodales, aunque el propio autor advierte que el entrenamiento degradó notablemente el razonamiento y el seguimiento de instrucciones respecto al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 6 capas de atención completa + 18 capas de atención lineal Gated DeltaNet; torre de visión y cabeza MTP en BF16 |
| Parametros totales | 2.782.629.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, escala E4M3 por 16 pesos, escala FP32 por tensor) en MLP y lm_head; FP8 W8A8 estatico en atencion; KV cache FP8 E4M3; resto BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), compatible con vLLM |
| Parametros cuantizados (desglose) | MLP 906M (NVFP4), lm_head 509M (NVFP4), atencion completa 88M (FP8), atencion lineal 377M (FP8), BF16 no cuantizado 510M + torre de vision/MTP ~390M |
| Hardware de entrenamiento | 2 x L40S 48 GB, 9,6 h |

## Arquitectura y entrenamiento

La arquitectura combina capas de atención completa (6) con capas de atención lineal basada en Gated DeltaNet (18), una elección que reduce el coste computacional del contexto largo frente a un transformer de atención densa. El modelo incluye además una torre de visión y una cabeza MTP (multi-token prediction), ambas en BF16, no cuantizadas y no entrenadas durante el QAT.

El entrenamiento QAT se realizó con ModelOpt 0.48.0 sobre cuantización simulada (fake quantization) en PyTorch, partiendo del checkpoint PTQ. Se entrenaron los 1.88B pesos del modelo de lenguaje (incluida la embedding de tokens, compartida con `lm_head` durante el entrenamiento), con pesos maestros en FP32, autocast en BF16 y estimador straight-through para los gradientes a través de los cuantizadores. Las escalas de cuantización permanecieron fijas. Se usaron 33.908 pares (prompt, respuesta) de tulu-3-sft-mixture con las respuestas propias de Tulu, filtrados a prompts de hasta 1.024 tokens, sumando 20,0M tokens (14,6M de respuesta, media de 429 tokens por respuesta), en 1 época y 216 pasos de optimizador con AdamW (lr 3e-6, warmup lineal del 5%, decaimiento coseno). La pérdida fue entropía cruzada sobre la respuesta y su token de cierre, sin profesor.

Una innovación destacable es la reproducibilidad del esquema: las 302 tensores de escala (151 `weight_scale`, 73 `weight_scale_2`, 78 `input_scale`) son idénticos bit a bit al checkpoint PTQ, y solo cambiaron el 1,5% de los bytes de pesos NVFP4, el 9,1% de los pesos FP8 y el 25,7% de los valores BF16. El formato de chat inserta un bloque de pensamiento vacío (etiquetas think) antes de cada respuesta, replicando el modo sin razonamiento.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión en BF16.
- Razonamiento matemático y científico (evaluado en MATH-500, AIME25 y GPQA-Diamond), aunque con degradación notable tras el QAT.
- Seguimiento de instrucciones (IFEval), también degradado respecto al original.
- Modo de pensamiento (thinking) con etiquetas think, si bien el entrenamiento favoreció respuestas cortas sin razonamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Inferencia eficiente en vLLM con kernels Marlin W4A16 (NVFP4) y CUTLASS FP8 en GPUs sin tensor cores FP4.

## Casos de uso

- Estudio comparativo de técnicas de cuantización: sirve como baseline QAT frente a QAD bajo idéntico presupuesto de entrenamiento (mismos prompts, pasos y optimizador), útil para investigadores que evalúen el impacto de cada método.
- Despliegue de bajo coste en GPUs de consumo: con 3,1 GB de pesos, el modelo cabe en tarjetas de 8-16 GB y permite prototipado local de asistentes multimodales sin infraestructura dedicada.
- Investigación sobre cuantización NVFP4: el esquema mixto NVFP4/FP8 con escalas fijas y verificadas bit a bit facilita reproducir experimentos de cuantización de cuarta generación.
- Procesamiento de imagen y texto en pipelines ligeros: la torre de visión permite tareas de descripción de imágenes o extracción de información visual en entornos con recursos limitados.
- Evaluación de degradación por QAT: útil como caso documentado de cómo el ajuste supervisado sobre respuestas sin razonamiento reduce las puntuaciones en GPQA-Diamond e IFEval.
- Docencia y experimentación con atención híbrida: la combinación de atención completa y Gated DeltaNet permite estudiar el comportamiento de arquitecturas híbridas en modelos pequeños.
- Servicio de inferencia con vLLM: integrable en despliegues que requieran kernels Marlin y CUTLASS FP8, con caché KV en FP8 para reducir memoria.

## Benchmarks y rendimiento

Resultados medidos por el autor con modo thinking, T 1.0, top_p 0.95, top_k 20, presence penalty 1.5, límite de 32.768 tokens (AIME25: 65.536) y diferencias emparejadas por pregunta con IC del 95%.

| Modelo | MATH-500 | AIME25 | GPQA-Diamond | IFEval (prompt strict) |
|---|---|---|---|---|
| BF16 original | 64,0 | 26,9 | 60,5 | 79,7 |
| PTQ start (Qwen3.5-2B-NVFP4-PTQ) | 49,5 | 11,5 | 53,7 | 76,4 |
| QAT (este checkpoint) | No disponible en el extracto | No disponible en el extracto | "muy por debajo del original" (sin cifra) | "muy por debajo del original" (sin cifra) |

El autor indica que las puntuaciones de GPQA-Diamond e IFEval del checkpoint QAT son muy inferiores a las del original, pero el extracto de la model card no incluye las cifras exactas. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB de pesos más overhead de activaciones y caché KV en FP8; en la práctica, viable en GPUs de 8 GB o superiores.
- GPU recomendadas: L40S (usada en las pruebas con vLLM 0.32), A100, H100; también GPUs sin tensor cores FP4, donde vLLM usa Marlin W4A16 y CUTLASS FP8.
- Cabe en GPU de consumo: sí, en tarjetas de 8-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090); no se especifican modelos probados.
- Opciones de despliegue: vLLM 0.32 con `kv_cache_dtype="fp8"`, `attention_backend=TRITON_ATTN` y `language_model_only=True`; transformers (librería declarada). Soporte en llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3.5-2B-NVFP4-QAT (este) | 2,78B | No disponible | NVFP4 + FP8 | Apache 2.0 | Publicado (dic. 2026) |
| Qwen3.5-2B-NVFP4-PTQ | 2,78B | No disponible | NVFP4 + FP8 | Apache 2.0 | Publicado; mejor MATH-500 (49,5) y AIME25 (11,5) que el original en cuantización |
| Qwen3.5-2B-NVFP4-QAD | 2,78B | No disponible | NVFP4 + FP8 | Apache 2.0 | Publicado; comparación directa con este QAT |
| Qwen/Qwen3.5-2B (BF16) | 2,78B | No disponible | BF16 | Apache 2.0 | Original; MATH-500 64,0, AIME25 26,9, GPQA-D 60,5, IFEval 79,7 |

No se dispone de datos de benchmarks del checkpoint QAT en el extracto, por lo que la comparación cuantitativa con QAD y PTQ no puede completarse. Los modelos comparables de otras familias (por ejemplo, alternativas de 2-3B multimodales) no están disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento QAT degradó el comportamiento: el modelo produce respuestas cortas sin razonamiento y sus puntuaciones en GPQA-Diamond e IFEval son muy inferiores a las del BF16 original, según el propio autor.
- Las respuestas del dataset Tulu no contienen razonamiento, lo que explica la pérdida de capacidad de pensamiento largo y el sesgo hacia respuestas breves.
- Riesgo de alucinación: no cuantificado en la informacion disponible, pero previsible en un modelo de 2B ajustado sobre respuestas cortas.
- Sesgos conocidos: no documentados en la informacion proporcionada; el dataset tulu-3-sft-mixture puede introducir sesgos propios de su composición.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-2B enlazada por el autor.
- El checkpoint está pensado como baseline experimental, no como modelo de producción; su uso en tareas que requieran razonamiento o seguimiento estricto de instrucciones no está recomendado por el propio autor.
- La torre de visión y la cabeza MTP no fueron entrenadas; su comportamiento tras el QAT no está validado.
- Solo se probó con vLLM 0.32 en L40S; el soporte en otros motores de inferencia no está confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dongheng/Qwen3.5-2B-NVFP4-QAT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Checkpoint PTQ de partida: https://huggingface.co/dongheng/Qwen3.5-2B-NVFP4-PTQ
- Checkpoint QAD comparado: https://huggingface.co/dongheng/Qwen3.5-2B-NVFP4-QAD
- Especificación de la cuantización: https://github.com/UAACC/qwen3.5-2b-nvfp4-ptq-spec
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
