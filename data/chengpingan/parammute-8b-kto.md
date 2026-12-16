# chengpingan/ParamMute-8B-KTO

## Resumen

ParamMute-8B-KTO es un checkpoint afinado con KTO (Kahneman–Tversky Optimization) publicado junto al articulo "ParamMute: Suppressing Knowledge-Critical FFNs for Faithful Retrieval-Augmented Generation" (NeurIPS 2025). Se construye sobre meta-llama/Meta-Llama-3-8B-Instruct y aplica la configuracion de supresion de activaciones de ParamMute en las capas 19 a 26.

El problema que aborda es la fidelidad en generacion aumentada por recuperacion (RAG): cuando la evidencia recuperada contradice la respuesta memorizada en los pesos del modelo, los LLM tienden a priorizar su conocimiento parametrico. ParamMute identifica las redes feed-forward (FFN) criticas para el conocimiento y suprime sus activaciones para que el modelo siga la evidencia contextual.

Es relevante porque ofrece un checkpoint listo para evaluar fidelidad contextual con el benchmark CoFaithfulQA y las metricas de normalizacion y recall definidas en la seccion 5 del articulo. El modelo tiene 8B parametros, contexto de 8K tokens (heredado de Llama 3 8B Instruct), licencia MIT y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B Instruct) con supresion de activaciones ParamMute en capas 19-26 |
| Parametros totales | 8B (aproximado, heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 8B Instruct soporta 8K tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | mit |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B-Instruct, un transformer decoder-only de 8B parametros. Sobre esa base se aplica el metodo ParamMute, que identifica FFN criticas para el conocimiento memorizado y suprime sus activaciones en las capas 19 a 26 durante la inferencia, de forma que el modelo priorice la evidencia recuperada cuando entra en conflicto con su conocimiento parametrico.

El ajuste se realiza con Kahneman–Tversky Optimization (KTO), una variante de optimizacion por preferencias que trabaja con senales binarias de deseabilidad en lugar de pares de comparacion. El articulo se publico en NeurIPS 2025 y los datos de entrenamiento y el benchmark CoFaithfulQA estan liberados en Hugging Face. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni detalles adicionales del proceso de RLHF/DPO.

## Capacidades

- Generacion de texto en ingles con el rendimiento base de Llama 3 8B Instruct.
- Razonamiento y respuesta a instrucciones heredados del modelo base.
- Fidelidad contextual en RAG: el objetivo principal del checkpoint es seguir la evidencia recuperada cuando contradice el conocimiento memorizado.
- Evaluacion con las metricas de normalizacion y recall del articulo (seccion 5) sobre el benchmark CoFaithfulQA.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (aunque el modelo base Llama 3 8B Instruct lo soporta).
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Sistemas RAG con riesgo de conflicto entre conocimiento parametrico y evidencia: el modelo suprime las FFN criticas en capas 19-26 para que la respuesta siga el contexto recuperado, siendo adecuado en dominios donde los datos cambian con frecuencia (normativa, precios, documentacion interna).
- Atencion al cliente con base de conocimiento actualizada: al priorizar la evidencia recuperada, reduce respuestas basadas en informacion obsoleta memorizada durante el preentrenamiento.
- Evaluacion de fidelidad contextual en investigacion: sirve como checkpoint de referencia para reproducir los resultados del articulo ParamMute usando CoFaithfulQA y las metricas de normalizacion y recall.
- Preguntas y respuestas sobre documentacion tecnica: integrado en un pipeline de recuperacion, responde citando el contexto en lugar de alucinar detalles aprendidos.
- Verificacion de hechos asistida por recuperacion: el modelo puede usarse para contrastar afirmaciones contra fuentes recuperadas, con menor tendencia a defender respuestas memorizadas incorrectas.
- Fine-tuning posterior sobre dominios especificos: al estar bajo licencia MIT y en formato safetensors compatible con transformers, se puede adaptar a tareas concretas de RAG en ingles.
- Analisis de sesgos de conocimiento memorizado: util como objeto de estudio para medir cuanto pesa el conocimiento parametrico frente al contextual en Llama 3 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion 5 del articulo (arXiv:2502.15543) para las metricas de fidelidad contextual (normalizacion y recall) evaluadas sobre CoFaithfulQA, pero no incluye cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en FP16/BF16 para 8B parametros; alrededor de 5-6 GB en cuantizacion de 4 bits (estimacion estandar para modelos de 8B, no confirmada en la informacion proporcionada).
- GPU recomendadas: A100 40GB, H100, L40S o A10G para despliegue en produccion; RTX 4090 (24 GB) para FP16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en FP16 y en GPUs con 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers (libreria indicada en la model card), vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF (no se distribuyen en el repo).
- Latencia y throughput estimados: no disponible.
- Tamano del repo: 0,7 GB (pesos en safetensors, probablemente en precision reducida o con pesos parciales; no se especifica en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParamMute-8B-KTO | 8B | no disponible (base 8K) | RAG fiel con supresion de FFN + KTO | MIT | Hugging Face |
| meta-llama/Meta-Llama-3-8B-Instruct | 8B | 8K | Instruct generalista | Llama 3 Community License | Hugging Face |
| Modelos RAG-tuning de 7-8B (p. ej. variantes de Mistral/Llama afinadas para RAG) | 7-8B | variable | Afinado para citar contexto | variable | Hugging Face |

La comparativa se limita a la familia Llama 3 8B porque no se dispone de datos de benchmarks de ParamMute-8B-KTO frente a alternativas en la informacion proporcionada. Frente al modelo base, la diferencia principal es el mecanismo ParamMute y el ajuste KTO orientados a fidelidad contextual; frente a otros modelos de 7-8B afinados para RAG, la propuesta se distingue por la supresion selectiva de activaciones en capas concretas en lugar de solo ajuste supervisado.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 3 8B Instruct; no se documentan analisis adicionales en la informacion proporcionada.
- Riesgo de alucinacion: reducido en escenarios RAG con evidencia contradictoria, pero no eliminado; fuera de RAG el comportamiento es el del modelo base.
- Limitaciones de contexto o idioma: solo ingles segun la model card; la longitud de contexto no se especifica en la informacion disponible (el base soporta 8K).
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base Llama 3 8B Instruct tiene su propia licencia de comunidad de Meta; conviene revisar ambas antes de uso comercial.
- Caveat de produccion: el mecanismo ParamMute suprime activaciones en capas 19-26, lo que puede degradar el rendimiento en tareas que dependen del conocimiento parametrico cuando no hay contexto recuperado.
- El repo ocupa 0,7 GB, lo que sugiere pesos en precision reducida o parciales; verificar el formato exacto antes de desplegar.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chengpingan/ParamMute-8B-KTO
- Articulo en NeurIPS 2025: https://doi.org/10.52202/085713-3356
- Preprint en arXiv: https://arxiv.org/abs/2502.15543
- Codigo y evaluacion: https://github.com/OpenBMB/ParamMute
- Pagina del proyecto: https://passionate11.github.io/ParamMute-project-page/
- Datos de entrenamiento: https://huggingface.co/datasets/chengpingan/ParamMute-Training-Data
- Benchmark CoFaithfulQA: https://huggingface.co/datasets/chengpingan/CoFaithfulQA
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
