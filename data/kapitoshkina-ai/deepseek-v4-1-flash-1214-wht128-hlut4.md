# kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-WHT128-HLUT4

## Resumen

DeepSeek-V4.1-Flash-1214-WHT128-HLUT4 es una cuantización de 4 bits del modelo multimodal DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek), publicada por el usuario kapitoshkina-ai. Se trata de un checkpoint MoE con arquitectura híbrida que combina atención MLA y CSA2, decodificación especulativa nativa (DSpark), tablas de lookup Engram y un codificador visual DeepSeek-ViT. El modelo original está orientado a tareas de razonamiento, generación de texto e imagen-a-texto con una ventana de contexto de 1 millón de tokens.

La relevancia de esta variante reside en su enfoque de cuantización: aplica una transformada de Walsh-Hadamard de 128 puntos seguida de una tabla de lookup de 4 bits (WHT128-HLUT4) sobre los 15.744 expertos del MoE, con una tasa uniforme de 4,125 bits por peso, manteniendo el "spine" no experto (atención, routers, LM head, ViT y Engram) en BF16/FP32 sin pérdida. El autor declara objetivos de reproducibilidad bit a bit, inferencia determinista y ejecución en C++17 sin Python, orientados a entornos regulados.

El repositorio ocupa 503,1 GB y la model card reporta 792.461.135.340 parámetros totales en el árbol de cuantizaciones. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (DeepSeek-V4.1) con atención MLA + CSA2, bloques FFN SwiGLU10, tablas Engram y codificador DeepSeek-ViT |
| Parametros totales | 792.461.135.340 (según la model card; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M prefill declarado) |
| Tipos de cuantizacion | W4A16 con WHT128-HLUT4 (4,125 bpw uniformes) en expertos; spine, ViT y Engram en BF16/FP32 sin pérdida |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (12 shards DMA-aligned de 8.192 B para Engram; shards Xet CAS) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de DeepSeek con 40 capas de backbone (20 con MLA y 20 con CSA2), 15.360 expertos en el backbone y 384 expertos adicionales en las 3 etapas de decodificación especulativa DSpark (model.mtp.{0,1,2}), totalizando 15.744 expertos. Incluye 40 expertos compartidos, routers, LM head, un spine no experto de 3 capas DSpark y un codificador visual DeepSeek-ViT de 0,485B parámetros. Las tablas Engram suman 196,6B parámetros en formato MXFP8 nativo (188,83 GiB) y se expanden sin error a BF16/FP32.

La cuantización aplica una transformada de Walsh-Hadamard de 128 puntos y una tabla de lookup Lloyd-Max de 4 bits (HLUT4) con calibración RAREBAL-LDLQ basada en Cholesky amortiguado en FP64. La model card reporta un SQNR medio de 15,7258 dB y un coseno medio de 0,985868 sobre los bloques FFN SwiGLU10 de 43 etapas compuestas, con un pico de 22,7228 dB en layer_38 y un mínimo de 9,5446 dB en mtp_2. También declara 0 violaciones de DualReceiptGate, una KLD discreta MC32 de 0,001741 nats, 100% de acierto en la prueba de aguja en 1M de contexto y paridad 1,00000000 en CSA2 y .kvblk. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text) mediante DeepSeek-ViT.
- Razonamiento multi-paso y decodificación especulativa nativa con DSpark (3 etapas de draft).
- Contexto largo de hasta 1M tokens con prefill de 1M declarado.
- Ejecución determinista y reproducible bit a bit en C++17 sin dependencias de Python (según el autor).
- Inferencia en modo air-gapped con cero egress de red y cero PII (según el autor).
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Análisis clínico asistido en entornos regulados: el modelo puede procesar historiales extensos y notas clínicas multi-turno gracias a su ventana de 1M tokens, y su inferencia determinista facilita la trazabilidad exigida por normativas como IEC 62304 o ISO 13485.
- Procesamiento de documentación técnica extensa: con 1M de contexto y capacidades imagen-texto, permite resumir manuales, planos o informes con figuras en una sola pasada.
- Despliegue air-gapped en instalaciones industriales o sanitarias: la ejecución en C++17 sin Python y sin egress de red encaja en entornos con requisitos de aislamiento.
- Sistemas de metrología y control de calidad: la calibración RAREBAL-LDLQ y las cotas de error declaradas permiten usar el modelo en pipelines donde se exige reproducibilidad numérica.
- Investigación multilingüe inglés-chino: útil para tareas de traducción, extracción y resumen en ambos idiomas con contexto largo.
- Evaluación de cuantizaciones en investigación: el checkpoint sirve como referencia para comparar técnicas WHT+HLUT frente a otras cuantizaciones de 4 bits sobre modelos MoE de gran escala.
- Generación de borradores de documentación regulatoria: el modelo puede redactar y revisar documentos técnicos con contexto extenso, aunque requiere supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de la cuantización (SQNR, coseno, KLD, prueba de aguja en 1M) y no incluye MMLU, HumanEval, GSM8K ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el repositorio ocupa 503,1 GB y la model card menciona 188,83 GiB solo para las tablas Engram en MXFP8. El recuento de parámetros no está verificado, por lo que no se debe inferir el tamaño real de los pesos.
- GPU recomendadas: la model card cita un motor local con 5x AMD MI50 (ROCm/HIP gfx906) y 3x Tenstorrent Blackhole P150A sobre PCIe Gen4 con CPU AMD EPYC 7542 de 26 núcleos. No se mencionan A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; por el tamaño del repositorio, no es esperable que quepa en GPUs de consumo.
- Opciones de despliegue: motor propietario bespoke-dsv41-cpp17 en C++17 bare-metal; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card menciona verificación de DeepSeek-ViT en 636-647 ms sobre el puerto :3081, sin cifras de throughput global.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-WHT128-HLUT4 | 792.461.135.340 (sin verificar) | 1M | MIT | safetensors | Cuantización W4A16 WHT128-HLUT4, multimodal |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1M | MIT | safetensors | Modelo original sin cuantizar |
| kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4 | no disponible | 1M | MIT | safetensors | Variante calibrada con activaciones |

No se dispone de datos de benchmarks ni de parámetros verificados para establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El recuento de parámetros (792.461.135.340) no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- No hay benchmarks públicos de calidad (MMLU, HumanEval, etc.) que validen el rendimiento tras la cuantización.
- La cuantización W4A16 introduce error numérico; la model card reporta un mínimo de 9,5446 dB de SQNR en mtp_2, lo que puede degradar la calidad en las etapas de draft.
- El modelo solo soporta inglés y chino según la metadata; el rendimiento en castellano no está documentado.
- La licencia MIT permite uso comercial, pero el modelo base y la cuantización no incluyen garantías de idoneidad clínica pese a las referencias regulatorias de la model card.
- La ejecución requiere un motor propietario en C++17 (bespoke-dsv41-cpp17) sin soporte documentado en frameworks estándar, lo que limita la portabilidad.
- Las afirmaciones sobre cumplimiento normativo (ISO, FDA, NIST, leyes de California) provienen del autor y no están verificadas de forma independiente.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de sesgo.
- El repositorio de 503,1 GB exige infraestructura de almacenamiento y cómputo considerable.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-WHT128-HLUT4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante RAREBAL: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4
- Motor C++17 (referencia en model card): https://github.com/bespokeontology/dsv41-flash-1214-wht128-hlut4
- Executive Order 14363 (referencia en model card): https://www.whitehouse.gov/presidential-actions/2025/11/launching-the-genesis-mission/
