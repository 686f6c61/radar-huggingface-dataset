# Akkermansia/cellgemma-e4b-gguf

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional desarrollado por Google DeepMind, diseñado para predecir la expresión génica diferencial tras una perturbación experimental (fármacos de molécula pequeña o knockdown con CRISPR). El modelo base `google/cellgemma-e4b` toma como entrada un prompt estructurado con la línea base de expresión génica de una célula y devuelve una lista ordenada de genes diferencialmente expresados en formato `+GENE` / `-GENE`. Esta ficha describe la conversión a GGUF publicada por el usuario Akkermansia, que permite ejecutar el modelo en `llama.cpp` con cuantizaciones de 8 y 4 bits.

El modelo base cuenta con 7.730.531.626 parámetros (aproximadamente 7,7 mil millones) y extiende el vocabulario de Gemma 4 con 20.256 símbolos de genes codificantes de proteínas humanas, alcanzando un vocabulario total de 282.000 tokens. Es un modelo no conversacional: no está pensado para diálogo general, sino para una tarea predictiva concreta dentro de pipelines de transcriptómica de célula única.

La relevancia de esta conversión GGUF reside en que hace accesible el modelo en hardware de consumo mediante `llama.cpp`, con variantes que van desde 14,4 GB en BF16 hasta 5,1 GB en Q4_K_M, e incorpora correcciones técnicas específicas (tokenizador de genes y reescalado de activaciones) que resuelven problemas de paridad con Hugging Face y desbordamientos en GPU Turing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Gemma 4 (con Per-Layer Embeddings, PLE) |
| Parametros totales | 7.730.531.626 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8.192 tokens (configuración de ejemplo en `llama-server`); contexto máximo oficial no disponible |
| Tipos de cuantizacion | BF16 (sin pérdida), Q8_0, Q4_K_M |
| Idiomas soportados | no disponible (modelo especializado en biología, no conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only derivado de Gemma 4, con una particularidad arquitectónica relevante: incorpora Per-Layer Embeddings (PLE) con una tabla de 282.000 tokens que se puede mantener en RAM del host (`-ot "per_layer_token_embd.*=CPU"`) para ahorrar VRAM. El vocabulario se extiende con 20.256 símbolos de genes humanos, lo que obliga a un tratamiento especial del tokenizador. La arquitectura incluye RMSNorm de escala invariante (`post_ffw_norm`, `post_norm`) inmediatamente después de las proyecciones MLP y PLE, detalle clave para las correcciones de cuantización.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo se evaluó con decodificación greedy (`temperature=0.0`) y también con `temperature=0.7`, generando hasta 512 tokens por prompt (hasta 256 DEGs por prompt) y usando un `ExpressionDecoder` específico por dataset para reconstruir expresión continua y log-fold change.

La conversión GGUF incorpora dos correcciones técnicas destacables: (1) el parcheo de los 20.256 tokens de genes añadidos a `token_type = USER_DEFINED` (4) en lugar de `NORMAL` (1), logrando paridad exacta token a token con `AutoTokenizer` de Hugging Face; y (2) un reescalado por potencia de 2 absorbido en RMSNorm para las variantes Q8_0 y Q4_K_M, que evita desbordamientos `fp16` (NaN → token `<pad>` 0) en kernels `ggml-cuda` sobre GPU Turing (`sm_75`) y similares, con una pérdida prácticamente nula (r residual 0,992, solapamiento Top-20 de 1,00/1,00 frente a BF16 sin escalar).

## Capacidades

- Predicción de genes diferencialmente expresados (DEGs) tras una perturbación, en formato de lista ordenada `+GENE` / `-GENE`.
- Procesamiento de perturbaciones con fármacos de molécula pequeña (p. ej. Panobinostat, Vorinostat, Trametinib, Sirolimus, Dexametasona).
- Procesamiento de knockdown con CRISPR simple y combinacional (p. ej. MYC, TP53, EGFR, BCL2, CEBPE+KLF1).
- Reconstrucción de expresión continua y log-fold change (LFC) cuando se combina con los checkpoints `ExpressionDecoder` específicos por dataset.
- Tokenización nativa de símbolos de genes humanos (20.256 tokens añadidos).
- No soporta tool calling ni function calling según la información disponible.
- No es un modelo conversacional ni de agentes multi-paso.
- Capacidades multilingües: no disponibles (modelo de dominio específico).

## Casos de uso

- Cribado virtual de fármacos: dado el perfil basal de expresión de una línea celular, el modelo predice qué genes se sobreexpresan o reprimen tras aplicar un compuesto, permitiendo priorizar candidatos antes de validación experimental en laboratorio.
- Análisis de experimentos CRISPR: para un knockdown simple o combinacional, el modelo genera la firma transcriptómica esperada, útil para comparar con resultados reales de scRNA-seq y detectar desviaciones.
- Reconstrucción de perfiles de expresión completos: emparejando el GGUF con los `ExpressionDecoder` del modelo base, se obtienen valores continuos de expresión y LFC, no solo la lista discreta de DEGs, lo que permite análisis cuantitativos posteriores.
- Validación de pipelines bioinformáticos: al ejecutarse en `llama.cpp` con cuantización Q8_0 o Q4_K_M, sirve como referencia rápida y de bajo coste para contrastar herramientas de análisis diferencial en entornos con GPU de consumo.
- Docencia e investigación en biología computacional: el despliegue en hardware asequible (5-14 GB) permite a grupos sin clústeres de alto rendimiento experimentar con modelos de transcriptómica.
- Generación de hipótesis mecanísticas: la lista ordenada de genes up/down puede alimentar análisis de enriquecimiento funcional (GO, KEGG) para inferir vías afectadas por una perturbación.
- Prototipado de pipelines de descubrimiento: integración vía API `/completion` de `llama-server` en flujos automatizados de evaluación de perturbaciones a gran escala.

## Benchmarks y rendimiento

La model card de la conversión GGUF proporciona métricas de fidelidad de cuantización (no benchmarks de tareas estándar como MMLU o HumanEval, que no están disponibles). Evaluación sobre 10 perturbaciones diversas (5 fármacos en 5 células control `tahoe`; 4 knockdowns simples y 1 dual en 5 células control `k562`), decodificación greedy, 512 tokens generados por prompt:

| Variante | Tamano | Tokens `<pad>`/NaN | Residual r (media ± std) | Total LFC r | Solapamiento Top-20 Up/Down | Jaccard 256 DEG Up/Down |
|---|---|---|---|---|---|---|
| BF16 (referencia sin escalar) | 14,4 GB | 0 | 1,0000 ± 0,000 | 1,0000 | 1,00 / 1,00 | 1,00 / 1,00 |
| BF16 escalado (verificación) | 14,4 GB | 0 | 0,9919 ± 0,022 | 0,9979 | 1,00 / 1,00 | 0,97 / 0,97 |
| Q8_0 | 7,7 GB | 0 | 0,7701 ± 0,168 | 0,9371 | 0,89 / 0,83 | 0,58 / 0,70 |
| Q4_K_M | 5,1 GB | 0 | 0,6632 ± 0,258 | 0,9203 | 0,71 / 0,69 | 0,51 / 0,58 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14,4 GB para BF16; ~7,7 GB para Q8_0; ~5,1 GB para Q4_K_M (tamaños de fichero; la VRAM real depende de contexto y offload).
- GPU recomendadas: H100, A100 o RTX 4090 para BF16; RTX 3090/4090 o superiores para Q8_0; GPUs de 8 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, Q4_K_M en tarjetas de 8 GB y Q8_0 en tarjetas de 12-16 GB.
- Opción de ahorro de VRAM: mantener la tabla PLE de 282.000 tokens en RAM del host con `-ot "per_layer_token_embd.*=CPU"`.
- Despliegue: `llama.cpp` (`llama-server`), con soporte de Flash Attention (`--flash-attn on`) y offload de capas (`-ngl 99`).
- Ajuste crítico: `repeat_penalty = 1.0` obligatorio; el valor por defecto 1.1 penaliza los tokens `+`, `-` y espacio que separan cada gen predicho.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de la misma categoría (predicción de expresión génica). La model card solo referencia el modelo base `google/cellgemma-e4b` como origen. Comparativa con alternativas: no disponible.

## Limitaciones y advertencias

- Modelo no conversacional: no está diseñado para diálogo general, tool calling ni tareas de agente.
- Uso estrictamente de investigación: la model card indica que no debe emplearse para diagnóstico clínico ni toma de decisiones médicas.
- Riesgo de alucinación: como modelo generativo, puede producir listas de genes plausibles pero incorrectas; requiere validación experimental.
- Las cuantizaciones Q8_0 y Q4_K_M degradan la fidelidad de forma notable (r residual 0,77 y 0,66 respectivamente); para resultados de alta fidelidad se recomienda BF16.
- El comportamiento depende críticamente de ajustes de inferencia (`repeat_penalty = 1.0`, plantilla de prompt exacta `<|turn>user\n...<turn|>\n<|turn>model\n`).
- La reconstrucción de expresión continua exige los checkpoints `ExpressionDecoder` y activos auxiliares (`decoders/`, `controls_sample.json`, `kg_sentences.json`) del modelo base, que no forman parte de esta conversión GGUF.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el uso previsto declarado es solo de investigación.

## Enlaces

- Conversión GGUF: https://huggingface.co/Akkermansia/cellgemma-e4b-gguf
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Licencia Apache 2.0 de Gemma: https://ai.google.dev/gemma/apache_2
