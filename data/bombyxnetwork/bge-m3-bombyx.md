# BombyxNetwork/BGE-M3-bombyx

## Resumen

BGE-M3-bombyx es una variante calibrada mediante entrenamiento con cuantización consciente (QAT-LoRA) del modelo de embeddings multilingüe BAAI/bge-m3, publicada por BombyxNetwork. El objetivo no es mejorar las capacidades semánticas del modelo original, sino hacer que sus pesos soporten sin pérdida apreciable la ejecución en GEMM simétrico int7 por filas con rango [-63, 63], el formato que exige el protocolo Proof-of-Useful-Work (PoUW) de Bombyx.

El modelo conserva la arquitectura XLM-RoBERTa del original, con 567.754.752 parámetros, y se distribuye en safetensors BF16 sin capas adaptadoras adicionales en tiempo de ejecución: la LoRA de rango 32 se ha fusionado en las matrices `nn.Linear` base. La calibración cubre las 144 capas lineales del encoder (formas 1024×1024, 1024×4096 y 4096×1024), todas compatibles con las restricciones de matriz del protocolo.

Es relevante ahora porque permite usar BGE-M3 como modelo de embeddings en nodos de la red Bombyx con cuantización int7 sin degradar la similitud frente a BF16: la similitud coseno media sube de 0,9577 (int7 ingenuo) a 0,9817 tras la calibración, y la coincidencia Top-1 en recuperación pasa del 85,4 % al 91,7 %. El repositorio se publicó y actualizó el 30 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder Transformer), modelo base BAAI/bge-m3 |
| Parámetros totales | 567.754.752 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (BGE-M3 original admite hasta 8192 tokens; dato no citado en la model card) |
| Tipos de cuantización | int7 simétrico por filas con rango [-63, 63]; pesos publicados en BF16 |
| Idiomas soportados | no disponibles (heredados de BAAI/bge-m3, no listados en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es la del encoder XLM-RoBERTa de BAAI/bge-m3, sin cambios estructurales. La innovación está en el proceso de calibración: QAT-LoRA de rango 32 con `alpha=64.0` aplicada sobre las 144 capas lineales del encoder, entrenada durante 96 pasos con tasa de aprendizaje 0,0002 y un tiempo de pared de 101,1 s sobre MPS. Tras el entrenamiento, la LoRA se fusiona en los pesos BF16 de `model.safetensors`, de modo que la inferencia no añade capas ni sobrecarga de runtime.

Las 144 capas lineales cumplen las restricciones de matriz de Bombyx PoUW: dimensión interior `k ∈ [1024, 65536]`, `k % 64 == 0` y `n ≥ 74`. La verificación declarada se realizó exportando el modelo a disco y recargándolo limpiamente bajo cuantización int7 exacta por filas antes de medir las métricas. Se publican además un informe completo en `qat_report.json` y un manifiesto de integridad `SHA256SUMS.txt`.

## Capacidades

- Generación de embeddings de texto normalizados L2 a partir del token CLS (`last_hidden_state[:, 0]`), según el ejemplo de uso de la model card.
- Recuperación semántica y búsqueda vectorial: las métricas de evaluación miden similitud coseno y coincidencia Top-1 en un conjunto de 192 textos y 48 consultas de recuperación.
- Compatibilidad directa con `transformers`, `sentence-transformers`, `vLLM` y el worker `bombyx_worker`.
- Ejecución en GEMM int7 simétrico por filas [-63, 63] en todas las capas lineales del encoder.
- Soporte multilingüe: no disponible explícitamente en la model card; el modelo base BAAI/bge-m3 es multilingüe, pero no se listan idiomas concretos.
- Tool calling, agentes, visión y audio: no disponibles; el modelo es exclusivamente un encoder de embeddings.

## Casos de uso

- Búsqueda semántica en nodos de la red Bombyx: el modelo está calibrado específicamente para ejecutar GEMM int7 dentro del protocolo PoUW, por lo que puede desplegarse en validadores y workers que exigen ese formato sin adaptadores adicionales.
- Recuperación aumentada (RAG) sobre documentación técnica: BGE-M3 produce embeddings densos de fragmentos y consultas; la calibración preserva el 91,7 % de acuerdo Top-1 con el profesor BF16, suficiente para pipelines de recuperación en producción.
- Indexación vectorial a gran escala: el formato int7 reduce el coste de cómputo por fila frente a BF16 y el modelo se carga directamente en `sentence-transformers`, lo que simplifica la integración en bases vectoriales.
- Clasificación y agrupamiento de textos por similitud: la similitud coseno media frente a BF16 es de 0,9817 (P05 de 0,9747), de modo que los umbrales calibrados sobre el modelo original se mantienen en gran medida.
- Deduplicación de corpus y detección de near-duplicates: la estabilidad de los embeddings bajo cuantización int7 permite comparar miles de documentos sin recomputar en BF16.
- Evaluación comparativa de cuantización: el par de modelos BGE-M3 original y BGE-M3-bombyx sirve como referencia para medir el impacto de int7 en tareas de recuperación con los ficheros `qat_report.json` y `SHA256SUMS.txt`.

## Benchmarks y rendimiento

Evaluación en conjunto retenido (192 textos / 48 consultas de recuperación), medida tras exportar a disco y recargar bajo cuantización int7 exacta [-63, 63]:

| Métrica | int7 ingenuo | Bombyx QAT int7 (recargado) |
|---|---:|---:|
| Similitud coseno media frente a BF16 | 0,957720 | 0,981715 |
| Similitud coseno P05 frente a BF16 | 0,941952 | 0,974695 |
| MSE del embedding frente a BF16 | 0,00008258 | 0,00003571 |
| Acuerdo Top-1 en recuperación con el profesor | 85,4 % | 91,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni métricas MTEB) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 1,14 GB para los 567,75 M de parámetros en pesos (2 bytes por parámetro), más activaciones; el repositorio completo ocupa 2,3 GB en disco.
- VRAM estimada en int7: aproximadamente 0,5 GB para pesos (1 byte por parámetro aproximadamente), más activaciones y buffers.
- GPU recomendadas: no se especifican en la model card. Por tamaño, el modelo cabe en cualquier GPU de consumo con al menos 4 GB de VRAM en BF16 (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- Entrenamiento de calibración: se ejecutó en MPS (Apple Silicon), 96 pasos en 101,1 s, lo que indica que la calibración QAT-LoRA es viable en hardware de consumo.
- Opciones de despliegue: `transformers`, `sentence-transformers`, `vLLM` y `bombyx_worker`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización int7 PoUW | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BombyxNetwork/BGE-M3-bombyx | 567,75 M | no disponible | Sí, calibrada (QAT-LoRA) | MIT | Hugging Face |
| BAAI/bge-m3 | 567,75 M (modelo base) | no disponible en esta ficha | No calibrada para int7 PoUW | MIT | Hugging Face |
| BAAI/bge-large-en-v1.5 | no disponible | no disponible | no disponible | MIT | Hugging Face |

La comparativa se limita al modelo base porque la información proporcionada no incluye datos de otros modelos de embeddings. Frente a BAAI/bge-m3 sin calibrar, la diferencia medible es la degradación bajo int7: 0,9577 de similitud coseno media ingenua frente a 0,9817 calibrada.

## Limitaciones y advertencias

- El modelo no ha sido evaluado con benchmarks estándar de embeddings (MTEB u otros); las únicas métricas disponibles provienen de un conjunto retenido pequeño (192 textos y 48 consultas), por lo que la generalización a otros dominios no está verificada.
- La calibración se entrenó durante solo 96 pasos sobre MPS; no hay información sobre la composición del conjunto de calibración ni sobre su cobertura idiomática.
- Al ser un encoder de embeddings, no genera texto ni razona: no debe usarse para tareas generativas.
- No se listan idiomas soportados en la model card; la cobertura multilingüe se hereda de BAAI/bge-m3 pero no está verificada tras la calibración.
- La licencia MIT permite uso comercial, pero el modelo deriva de BAAI/bge-m3 y conviene revisar las condiciones del modelo base.
- El repositorio tiene cero descargas y cero likes y se publicó el mismo día de la consulta: no hay validación externa de la comunidad.
- La cuantización int7 [-63, 63] es específica del protocolo Bombyx PoUW; fuera de ese entorno, el uso previsto es en BF16 con `transformers` o `sentence-transformers`.
- Riesgo de alucinación: no aplica directamente a un modelo de embeddings, pero los embeddings cuantizados pueden producir recuperaciones erróneas en casos límite (el P05 de similitud frente a BF16 es 0,9747, no 1,0).

## Enlaces

- Hugging Face: https://huggingface.co/BombyxNetwork/BGE-M3-bombyx
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Ficheros del repositorio citados en la model card: `qat_report.json`, `SHA256SUMS.txt`
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
