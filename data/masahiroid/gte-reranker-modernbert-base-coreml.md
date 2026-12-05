# masahiroid/gte-reranker-modernbert-base-coreml

## Resumen

gte-reranker-modernbert-base-coreml es una conversión a formato Core ML del reranker cross-encoder Alibaba-NLP/gte-reranker-modernbert-base, publicada por el usuario masahiroid. No se trata de un modelo nuevo ni de un fine-tuning adicional: es el mismo checkpoint original exportado como programa Core ML (ML Program) en precisión F32, con formas fijas y batch size 1, pensado para ejecución en el ecosistema Apple (macOS e iOS) sobre Apple Silicon.

El modelo base es un cross-encoder basado en ModernBERT que recibe un par consulta-documento y devuelve un logit crudo de relevancia, conservando la cabeza de clasificación con mean pooling del checkpoint original. Su función es el re-ranking dentro de pipelines de recuperación de información (RAG, búsqueda semántica), donde se usa para reordenar los candidatos devueltos por un retriever bi-encoder.

La relevancia de esta conversión es operativa: permite desplegar el reranker de forma nativa en dispositivos y equipos Apple sin depender de PyTorch en tiempo de inferencia. La exportación limita la entrada a 128 tokens compartidos entre consulta y documento, un recorte significativo respecto a la longitud de contexto del checkpoint fuente, que no se expone en estos artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), cross-encoder con cabeza de clasificación mean-pooled |
| Parametros totales | no disponible (repo de 0,6 GB en F32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens en la exportación (consulta y documento comparten el límite); el checkpoint fuente soporta contextos mayores, no expuestos aquí |
| Tipos de cuantizacion | F32 (baseline declarado, no cuantización de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); MIT para el código de conversión y runtime |
| Formato de pesos | Core ML ML Program (*.mlpackage); también existe variante coreai |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder ModernBERT: un encoder transformer que procesa conjuntamente consulta y documento como par de texto y produce un único logit de relevancia mediante una cabeza de clasificación con mean pooling. Esta conversión no introduce entrenamiento nuevo; replica fielmente el checkpoint Alibaba-NLP/gte-reranker-modernbert-base en la revisión f7481e6055501a30fb19d090657df9ec1f79ab2c.

La conversión se realizó con coremltools 9.0 sobre PyTorch 2.14.1 y Transformers 4.57.3, con destino macOS 14/iOS 17. Todos los componentes exportados usan formas fijas y batch size 1: input_ids y attention_mask con forma [1, 128]. La validación numérica frente al checkpoint PyTorch original reporta una diferencia absoluta máxima de 2,0265579e-06 y una similitud coseno mínima de 1. El autor no reclama mejoras de calidad, robustez ni velocidad; los detalles de conversión, vectores de validación y scripts de reproducción están incluidos en el repositorio.

## Capacidades

- Scoring de relevancia consulta-documento: devuelve un logit crudo donde valores más altos indican mayor relevancia.
- Re-ranking de candidatos en pipelines de recuperación (RAG, búsqueda semántica, motores de búsqueda internos).
- Procesamiento de pares de texto con tokenización y conversión de formas gestionadas por helpers incluidos.
- Inferencia nativa en Apple Silicon mediante Core ML, con validación en macOS; rendimiento en iPhone no medido.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un modelo de clasificación de pares.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Re-ranking en RAG sobre macOS: reordenar los documentos recuperados por un bi-encoder antes de pasarlos al generador, ejecutando el cross-encoder de forma nativa en Core ML y evitando la dependencia de PyTorch en producción.
- Búsqueda semántica en aplicaciones de escritorio para Apple Silicon: integrar el modelo como etapa de scoring final en un buscador local, aprovechando el formato ML Program para despliegue dentro de una app macOS.
- Aplicaciones iOS con recuperación local: para consultas y fragmentos cortos (hasta 128 tokens combinados), el modelo puede puntuar candidatos en el dispositivo, útil en escenarios con requisitos de privacidad que impiden enviar datos a un servidor.
- Filtrado de resultados en asistentes de documentación: puntuar pares pregunta-fragmento para descartar candidatos irrelevantes antes de la respuesta, con la ventaja de un logit determinista y reproducible.
- Evaluación y auditoría de pipelines de recuperación: usar los vectores de validación incluidos para verificar la paridad numérica entre la implementación PyTorch y la exportación Core ML en tests de regresión.
- Prototipado en entornos Apple sin GPU dedicada: ejecutar el reranker en CPU/Neural Engine mediante Core ML para validar la calidad del re-ranking antes de invertir en infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la paridad numérica con el checkpoint original: diferencia absoluta máxima de 2,0265579e-06 y similitud coseno mínima de 1. No hay datos de latencia ni throughput, y el rendimiento en iPhone no ha sido medido.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el artefacto es un ML Program F32 de aproximadamente 0,6 GB en disco, ejecutable en memoria unificada de Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (series M); la inferencia se validó en macOS 27.2. No hay datos para GPU NVIDIA ni AMD.
- Cabe en consumer GPU: no aplica; el destino es Core ML en equipos Apple, no CUDA.
- Opciones de despliegue: Core ML (coremltools 9.0, macOS 14/iOS 17 como destino de exportación) y la variante coreai del mismo autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no reclama mejoras de velocidad y no ha medido el rendimiento en iPhone.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| masahiroid/gte-reranker-modernbert-base-coreml | no disponible | 128 tokens (exportación) | Core ML F32 | Apache-2.0 (pesos), MIT (código) | Hugging Face |
| Alibaba-NLP/gte-reranker-modernbert-base | no disponible | contexto mayor que 128 (no expuesto en la exportación) | PyTorch/safetensors | Apache-2.0 | Hugging Face |
| masahiroid/gte-reranker-modernbert-base-coreai | no disponible | no disponible | Core AI | Apache-2.0 (pesos), MIT (código) | Hugging Face |

La comparación con otros rerankers cross-encoder de la misma categoría (por ejemplo, alternativas basadas en BERT o DeBERTa) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Límite estricto de 128 tokens compartidos entre consulta y documento: documentos o consultas más largos se truncan, lo que puede degradar la calidad del re-ranking frente al checkpoint original.
- Formas fijas y batch size 1: no apta para procesamiento por lotes de alto throughput en servidor.
- Es un modelo de scoring, no generativo: no produce texto ni respuestas.
- Sin datos de benchmarks de calidad de recuperación (nDCG, MRR) en la información disponible; la validación solo cubre paridad numérica.
- Rendimiento en iPhone no medido; la validación se limita a macOS.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un checkpoint entrenado con datos web, pueden heredarse sesgos del corpus original.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el logit de relevancia puede ser poco fiable en pares fuera de distribución o con truncamiento agresivo.
- Licencia Apache-2.0 para los pesos y MIT para el código de conversión: uso comercial permitido, con obligación de conservar avisos de atribución.
- El autor advierte de revisar el código Python incluido antes de ejecutarlo.

## Enlaces

- Repositorio Core ML: https://huggingface.co/masahiroid/gte-reranker-modernbert-base-coreml
- Variante Core AI: https://huggingface.co/masahiroid/gte-reranker-modernbert-base-coreai
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Revisión del checkpoint fuente: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base/tree/f7481e6055501a30fb19d090657df9ec1f79ab2c
