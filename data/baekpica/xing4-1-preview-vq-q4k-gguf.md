# Baekpica/Xing4.1-Preview-VQ-Q4K-GGUF

## Resumen

Xing4.1-Preview-VQ-Q4K-GGUF es una cuantización GGUF del modelo Xing4.1-Preview, desarrollada por el usuario Baekpica sobre el checkpoint original de XingChen-AGI. El modelo base es un transformer de tipo mixture-of-experts (MoE) con arquitectura MLA (multi-head latent attention), atención dispersa (DSA) y predicción multi-token (MTP), con un total declarado de 285B parámetros y 17B activos (285B-A17B), y una ventana de contexto nativa de 1.048.576 posiciones.

Esta release concreta es una edición híbrida de cuantización vectorial (hVQ) que combina un tronco Q4_K de 5,14 GB con los expertos enrutados del modelo original codificados mediante codebooks vectoriales de 13 bits primarios y 8 bits residuales. El conjunto completo son 46 partes GGUF que suman 97.537.361.536 bytes y no se ejecuta con llama.cpp ni con el runtime estándar de GGUF: requiere un runtime propio en Rust con CUDA, ds4-dfm-rs, que implementa el contrato de serving, el tokenizador y el predictor de un token.

Es relevante porque demuestra una vía poco habitual para reducir el peso de un MoE de gran tamaño manteniendo el tronco en cuantización estándar y aplicando cuantización vectorial residual solo a los expertos, con mediciones numéricas publicadas (NLL sobre 256 objetivos fijos) y curvas de throughput en un DGX Spark. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (multi-head latent attention), atencion dispersa (DSA) y prediccion multi-token (MTP) |
| Parametros totales | 285B declarados en la model card del modelo base; el repo de safetensors del cuantizado reporta 8.782.311.168 parametros |
| Parametros activos | 17B (285B-A17B) |
| Longitud de contexto | 1.048.576 posiciones (contexto nativo) |
| Tipos de cuantizacion | Q4_K en el tronco no experto; hVQ con codebooks de 13 bits primarios y 8 bits residuales en los expertos enrutados; BF16 en embedding y algunas matrices; F32 en 174 tensores; Q8_0 en la parte del predictor |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en 46 partes (tronco Q4_K, expertos hVQ, embedding BF16, predictor Q8_0) |

## Arquitectura y entrenamiento

El modelo base Xing4.1-Preview es un transformer de mezcla de expertos con atención latente multi-cabeza (MLA), atención dispersa (DSA) y predicción multi-token (MTP), según las etiquetas de la model card. La release cuantizada no reentrena el modelo: transforma los pesos. El tronco no experto, incluida la cabeza de salida, se almacena como 406 matrices Q4_K, 271 tensores BF16 y 174 tensores F32. Los expertos enrutados de las capas 3 a 44 se codifican con cuantización vectorial residual híbrida (13 bits primario más 8 bits residual), mientras que el predictor de un token usa una parte Q8_0 no experta y la parte de expertos de la capa 45. El embedding de entrada va en una parte BF16 separada con 8.192 bytes por fila de vocabulario.

La innovación técnica principal es la cuantización vectorial con matrices de importancia (imatrix) para calibración de los codebooks de los expertos, junto con el uso de decodificación especulativa mediante MTP. El autor publica una comparación numérica sobre 256 objetivos fijos de siguiente token: al pasar el tronco de Q8_0 a Q4_K, la NLL media bajó de 2,01426 a 1,94518, con coincidencia del token superior en 228 posiciones y 151 frente a 155 predicciones correctas; la desviación típica pareada fue de 0,75119. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento de varios pasos y contexto muy largo, hasta 1.048.576 posiciones nativas.
- Soporte de tool calling y continuación de resultados de herramientas: la checklist de serving verificó una llamada a herramienta en streaming y una continuación con resultado de herramienta.
- Decodificación especulativa mediante el predictor MTP de un token.
- Reutilización de prefijo parcial (prefix reuse) para conversaciones con historial compartido.
- Serving con múltiples bancos de destino (target banks) y propuestas en serie.
- Capacidades de visión, audio o matemáticas especializadas: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos largos: con 1.048.576 posiciones de contexto, el modelo puede procesar expedientes, informes o bases de código completas en una sola petición; la prueba de 1M tokens del autor procesó 1.048.480 tokens sin caché a 133,9 tok/s de prefill en un DGX Spark.
- Asistentes conversacionales con historial extenso: la reutilización parcial de prefijo permite reutilizar tokens ya procesados entre turnos; en la verificación de serving se reutilizaron 202 de 220 tokens de entrada.
- Agentes con tool calling: el modelo soporta llamadas a herramientas en streaming y continuación con el resultado, adecuado para pipelines de agentes que encadenan APIs.
- Generación de código en pipelines internos: el modelo respondió correctamente a una petición de código en la prueba de contexto largo, aunque con una salvedad importante (ver limitaciones).
- Despliegue en hardware de borde o escritorio con GPU única: el tronco Q4_K de 5,14 GB y el runtime Rust CUDA permiten servir el modelo en un DGX Spark (GB10) con un solo banco y MTP desactivado.
- Evaluación de técnicas de cuantización: el repo incluye manifiesto de tensores, checksums y comparaciones numéricas, útil para investigadores que estudian cuantización vectorial de MoE.
- Procesamiento por lotes de textos largos en inglés y chino: el throughput de prefill medido (858 a 1.052 tok/s según contexto en Q4_K) hace viable el procesamiento por lotes de documentos de decenas de miles de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de NLL y throughput:

| Metrica | Q8_0 | Q4_K |
|---|---|---|
| NLL media (256 objetivos fijos) | 2,01426 | 1,94518 |
| Coincidencia de token superior | 228/256 | 228/256 |
| Predicciones correctas de siguiente token | 151 | 155 |
| Prefill a 2K (tok/s) | 970,31 | 1.052,39 |
| Prefill a 64K (tok/s) | 756,78 | 858,17 |
| Decode a 2K (tok/s) | 14,86 | 21,56 |
| Decode a 64K (tok/s) | 14,25 | 20,16 |

Medido en un DGX Spark con el mismo binario Rust CUDA, expertos E4M3 y MTP desactivado, con chunk de prefill de 8.192 filas. En la prueba de 1M tokens, el servidor Q4_K procesó 1.048.480 tokens sin caché a 133,9 tok/s de prefill con un solo banco.

## Requisitos de hardware

- El conjunto completo de 46 GGUF ocupa 97,6 GB en disco; el tronco Q4_K son 5,14 GB y el resto corresponde a expertos hVQ, embedding BF16 y predictor.
- El autor solo documenta ejecución en un DGX Spark (GB10) con el runtime ds4-dfm-rs compilado con `make cuda-spark`.
- No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI; el modelo no se ejecuta en el runtime estándar de GGUF.
- VRAM estimada: no disponible en la información proporcionada; el repo no publica requisitos de memoria por GPU.
- Throughput medido en GB10: prefill de 858 a 1.052 tok/s y decode de 20 a 22 tok/s en Q4_K, según longitud de contexto.
- Cabe en GPU de consumo: no disponible; no se confirma soporte en RTX 4090 ni en otras GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| Xing4.1-Preview-VQ-Q4K-GGUF | 285B-A17B (MoE) | 1.048.576 | Apache 2.0 | GGUF en 46 partes, runtime ds4-dfm-rs |
| Xing4.1-Preview-VQ-GGUF (Q8_0, hermano) | 285B-A17B (MoE) | 1.048.576 | Apache 2.0 | GGUF, mismo runtime |
| Xing4.1-Preview (base) | 285B-A17B (MoE) | 1.048.576 | Apache 2.0 | Safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo no funciona con llama.cpp, Ollama, vLLM ni TGI: requiere el runtime propietario ds4-dfm-rs en una revisión concreta (commit 2ec9a26) y compilación con CUDA.
- En la prueba de contexto de 1M tokens, el servidor copió la frase del archivo que contenía el código en la posición 524.273 y falló la petición del código aislado; el control de 4.096 tokens sí devolvió solo el código. Es un fallo documentado por el propio autor en contextos extremos.
- El repo de safetensors reporta 8.782.311.168 parámetros, muy por debajo de los 285B declarados en la model card; existe una discrepancia de conteo no aclarada en la información disponible.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de robustez en la información proporcionada.
- El despliegue está validado únicamente en un DGX Spark; no hay datos de latencia ni estabilidad en otras GPU.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el runtime y las herramientas de conversión tienen su propia licencia en el repositorio ds4-dfm-rs, no detallada aquí.
- La cuantización hVQ de los expertos no es un GGUF estándar: herramientas de inspección o conversión de GGUF convencionales pueden no interpretar correctamente los codebooks.

## Enlaces

- Hugging Face: https://huggingface.co/Baekpica/Xing4.1-Preview-VQ-Q4K-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.1-Preview
- Release Q8_0 hermana: https://huggingface.co/Baekpica/Xing4.1-Preview-VQ-GGUF
- Runtime y contrato de serving: https://github.com/Baekpica/ds4-dfm-rs/blob/2ec9a26d27870bd471c6e5fbf5e5a3db6a6a8636/docs/models/xing41-vq.md
- PR del runtime: https://github.com/Baekpica/ds4-dfm-rs/pull/169
- Evidencia de optimización y throughput: https://github.com/Baekpica/ds4-dfm-rs/blob/2ec9a26d27870bd471c6e5fbf5e5a3db6a6a8636/docs/evidence/campaigns/2026-12/xing41-optimization.md
- Repositorio del runtime: https://github.com/Baekpica/ds4-dfm-rs
