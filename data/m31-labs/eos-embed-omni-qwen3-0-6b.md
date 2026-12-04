# M31-Labs/eos-embed-omni-qwen3-0.6b

## Resumen

Eos-embed-omni-qwen3-0.6b es un modelo de embeddings desarrollado por M31-Labs, derivado de Qwen/Qwen3-Embedding-0.6B mediante ajuste fino con LoRA. Su proposito es servir como motor de recuperacion (retrieval) de documentos completos con contexto de hasta 32k tokens, integrado en el runtime Eos (componente `DecoderEmbedder`) y en la base de datos CorkscrewDB, manteniendo a la vez compatibilidad total con sentence-transformers y transformers.

La innovacion principal es la combinacion de cuantizacion TurboQuant de 4 bits con entrenamiento consciente de cuantizacion (QAT, esquema `4/4/2/2` Block-FWHT) y embeddings Matryoshka truncables a 1024, 256 y 128 dimensiones. Esto permite almacenar vectores de tan solo 72-136 bytes por documento con perdidas de nDCG@10 inferiores al 5 % en la mayoria de configuraciones, lo que reduce drasticamente el coste de almacenamiento e indice en sistemas de busqueda vectorial a gran escala.

El modelo tiene 595.776.512 parametros (aproximadamente 0,6 mil millones), licencia Apache-2.0 y esta pensado para despliegues de retrieval en produccion donde el coste por documento indexado es critico. Es relevante ahora porque demuestra que la cuantizacion agresiva combinada con Matryoshka puede preservar la calidad de recuperacion casi intacta en escenarios BEIR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Qwen3-Embedding-0.6B) con adaptadores LoRA fusionados |
| Parametros totales | 595.776.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (32k, segun model card) |
| Tipos de cuantizacion | TurboQuant 4-bit QAT (`4/4/2/2` Block-FWHT); Matryoshka a 1024, 512, 256 y 128 dimensiones; pesos en safetensors (fp32/bf16) |
| Idiomas soportados | Ingles, codigo y multilingue (segun tags de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con sentence-transformers y transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Embedding-0.6B, un transformer decoder denso de aproximadamente 0,6 mil millones de parametros adaptado para generar embeddings de texto. Sobre esa base, M31-Labs aplico un ajuste fino con LoRA de rango 16 y alpha 32, fusionado posteriormente en los pesos finales. La innovacion central es el entrenamiento consciente de cuantizacion con TurboQuant en esquema `4/4/2/2` Block-FWHT: se aplica una rotacion ortogonal aleatorizada (Fast Walsh-Hadamard Transform por bloques) antes de la cuantizacion de 4 bits, lo que preserva la geometria del espacio de embeddings y reduce el error de cuantizacion.

El entrenamiento combina dos senales: preservacion del ancla por autodestilacion (anchor_weight=0.25), que mantiene alineados los embeddings cuantizados con los del modelo original, y destilacion KL listwise desde BAAI/bge-reranker-v2-m3. El corpus de entrenamiento consta de 80.000 pares filtrados para evitar fugas de datos de BEIR (BEIR-leakage-filtered), lo que garantiza que los resultados de evaluacion reportados no estan contaminados por el conjunto de entrenamiento. La estructura Matryoshka permite truncar los embeddings a 1024, 512, 256 o 128 dimensiones sin reentrenar, habilitando un compromiso configurable entre calidad y coste de almacenamiento.

## Capacidades

- Generacion de embeddings de texto para recuperacion densa (dense retrieval) y busqueda semantica.
- Soporte de contexto largo de hasta 32k tokens, orientado a indexacion de documentos completos (whole-file retrieval) sin troceado.
- Embeddings Matryoshka truncables a 1024, 512, 256 y 128 dimensiones con calidad degradada de forma controlada.
- Cuantizacion TurboQuant 4-bit integrada, con vectores de 72-136 bytes por documento segun dimension.
- Compatibilidad nativa con sentence-transformers (`prompt_name="query"` para consultas) y con transformers.
- Integracion con el runtime Eos (`DecoderEmbedder`, eos >= v0.4.0) y con CorkscrewDB (`OpenEosDecoderEmbedderProvider`, corkscrewdb >= v0.6.0) en Go, sin dependencia de Python.
- Soporte multilingue e ingle, ademas de codigo (segun tags de la model card).
- No soporta tool calling, agentes ni generacion de texto: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica de documentos completos: indexar ficheros enteros de hasta 32k tokens sin chunking, aprovechando la ventana de contexto larga para preservar la coherencia del documento y reducir el numero de fragmentos indexados.
- Recuperacion en bases de datos vectoriales de gran escala: usar embeddings Matryoshka a 128 o 256 dimensiones con TurboQuant 4-bit para almacenar cientos de millones de documentos con ~72-136 bytes por vector, reduciendo el coste de almacenamiento entre 30x y 57x frente a fp32 a 1024 dimensiones.
- RAG sobre corpus cientificos y financieros: los resultados BEIR en SciFact, NFCorpus y FiQA muestran nDCG@10 de 0,69, 0,36 y 0,45 respectivamente a 1024 dimensiones, adecuados para pipelines de recuperacion en dominios especializados.
- Motor de busqueda en aplicaciones Go: integrar directamente via Eos y CorkscrewDB sin capa Python, util en servicios backend de baja latencia que necesitan generar e indexar embeddings en el mismo proceso.
- Busqueda de codigo y documentacion tecnica: el tag `code` indica soporte para recuperacion sobre fragmentos de codigo, util en asistentes de desarrollo y busqueda interna de repositorios.
- Deduplicacion y agrupamiento de documentos: usar los embeddings truncados a 128 dimensiones para calculo de similitud rapido y economico en tareas de clustering o near-duplicate detection.
- Filtrado previo a reranking: generar candidatos con el modelo cuantizado y refinar con un reranker como bge-reranker-v2-m3, aprovechando la destilacion listwise ya incorporada.

## Benchmarks y rendimiento

Resultados BEIR (nDCG@10 y Recall@100) reportados en la model card, evaluados en el harness Eos + TurboQuant:

| Dataset | Dim | Dense nDCG@10 | TQ4 nDCG@10 | Retencion TQ4 | TQ4 Recall@100 | Compresion vs 1024d fp32 |
|---|---:|---:|---:|---:|---:|---:|
| SciFact | 1024 | 0,6929 | 0,6933 | 100,1 % | 0,9433 | 7,88x (~533 B/doc) |
| SciFact | 256 | 0,6675 | 0,6537 | 97,9 % | 0,9167 | 30,1x (~136 B/doc) |
| SciFact | 128 | 0,6226 | 0,5926 | 95,2 % | 0,8767 | 56,9x (~72 B/doc) |
| NFCorpus | 1024 | 0,3592 | 0,3587 | 99,9 % | 0,3345 | 7,88x |
| NFCorpus | 256 | 0,3331 | 0,3299 | 99,1 % | 0,3195 | 30,1x |
| NFCorpus | 128 | 0,2951 | 0,2835 | 96,1 % | 0,2904 | 56,9x |
| FiQA | 1024 | 0,4520 | 0,4418 | 97,7 % | 0,7670 | 7,88x |
| FiQA | 256 | 0,4351 | 0,4194 | 96,4 % | 0,7342 | 30,1x |
| FiQA | 128 | 0,4019 | 0,3587 | 89,2 % | 0,6981 | 56,9x |

El manifest completo de evaluacion esta en `M31-Labs/eos-embed-omni/benchmark_manifest_pro_v1.json`. No se han publicado resultados comparativos con otros modelos de embeddings en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en fp16/bf16 para los 0,6 mil millones de parametros, mas el coste de activaciones segun longitud de secuencia; en cuantizacion de 8 bits baja a ~0,6-0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia por lotes; A100, H100 o L40S para indexacion masiva con alto throughput.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090 y similares; incluso en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: sentence-transformers (Python), transformers, runtime Eos (`DecoderEmbedder`) y CorkscrewDB (`OpenEosDecoderEmbedderProvider`) en Go; no se menciona soporte explicito para vLLM, llama.cpp, Ollama o TGI (son motores de generacion, no de embeddings).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Notas |
|---|---:|---:|---|---|---|
| M31-Labs/eos-embed-omni-qwen3-0.6b | 595.776.512 | 32k | 1024 / 512 / 256 / 128 (Matryoshka) | Apache-2.0 | Cuantizacion TurboQuant 4-bit QAT integrada; resultados BEIR publicados |
| Qwen/Qwen3-Embedding-0.6B (modelo base) | ~0,6 mil millones | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Sin cuantizacion QAT ni Matryoshka especifica; base del ajuste |
| BAAI/bge-reranker-v2-m3 | no disponible en la informacion | no disponible en la informacion | no aplica (reranker) | Apache-2.0 | Usado como profesor en la destilacion listwise; tarea de reranking, no de embeddings densos |

No se dispone de datos comparativos de rendimiento frente a otros modelos de embeddings en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Los benchmarks BEIR reportados (SciFact, NFCorpus, FiQA) son un subconjunto del manifest completo; el rendimiento en otros dominios puede diferir.
- La retencion de calidad con TQ4 a 128 dimensiones cae al 89,2 % en FiQA, lo que puede ser insuficiente para aplicaciones de alta precision; conviene validar la dimension elegida en el dominio objetivo.
- El corpus de entrenamiento es de 80.000 pares filtrados para evitar fugas BEIR; el modelo puede tener sesgos heredados de Qwen3-Embedding-0.6B y de bge-reranker-v2-m3.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero si de recuperacion de documentos irrelevantes cuando la consulta esta fuera de la distribucion de entrenamiento.
- Idiomas: la model card declara ingles, codigo y multilingue, pero no se aportan metricas por idioma; el rendimiento en castellano no esta verificado.
- La integracion con Eos y CorkscrewDB requiere versiones minimas especificas (eos >= v0.4.0, corkscrewdb >= v0.6.0); en entornos Python puros se usa sentence-transformers.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion a Qwen (Alibaba Cloud Qwen Team) y a BAAI.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/M31-Labs/eos-embed-omni-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo profesor (reranker): https://huggingface.co/BAAI/bge-reranker-v2-m3
- Manifest de benchmarks: `M31-Labs/eos-embed-omni/benchmark_manifest_pro_v1.json` (referenciado en la model card, sin URL directa disponible)
