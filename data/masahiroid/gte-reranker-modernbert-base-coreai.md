# masahiroid/gte-reranker-modernbert-base-coreai

## Resumen

`masahiroid/gte-reranker-modernbert-base-coreai` es una conversión de formato del cross-encoder reranker `Alibaba-NLP/gte-reranker-modernbert-base`, empaquetada para el runtime Apple Core AI en precisión F32. No se trata de un modelo nuevo ni de un fine-tuning adicional: el autor (masahiroid) ha exportado el checkpoint original fijado en la revisión `f7481e6055501a30fb19d090657df9ec1f79ab2c` a componentes `*.aimodel` con formas fijas y batch size 1, validados sobre macOS 27.2 con `coreai-core==1.0.0b3`.

El modelo resuelve una tarea concreta dentro de un pipeline RAG o de búsqueda: reordenar pares consulta-documento asignando un logit de relevancia. Al ser un cross-encoder basado en ModernBERT, procesa conjuntamente consulta y documento (text pair) y conserva la cabeza de clasificación con mean pooling del checkpoint original, por lo que la salida es un logit crudo donde un valor mayor indica mayor relevancia.

Su relevancia es de nicho pero práctica: permite ejecutar un reranker de calidad en hardware Apple Silicon mediante el stack Core AI, con una diferencia numérica máxima de 1.9073486e-06 respecto al checkpoint PyTorch y similitud coseno mínima de 1. La limitación principal es que la exportación fija la longitud a 128 tokens compartidos entre consulta y documento, muy por debajo del contexto que soporta el checkpoint fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT cross-encoder (encoder transformer) con cabeza de clasificación mean-pooled |
| Parametros totales | no disponible (repo de 0.6 GB en F32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens fijos en la exportación (consulta y documento comparten el límite); el checkpoint fuente soporta contextos mayores, no expuestos en estos exports |
| Tipos de cuantizacion | F32 (baseline explícitamente no cuantizado a 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos originales); MIT para el código de runtime y conversión |
| Formato de pesos | Apple Core AI (`*.aimodel`), no Core ML; incluye helpers de tokenización y conversión de formas |

## Arquitectura y entrenamiento

El modelo subyacente es un cross-encoder ModernBERT de Alibaba-NLP, diseñado para reranking: recibe consulta y documento tokenizados como par de texto, los procesa conjuntamente a través del encoder y aplica una cabeza de clasificación con mean pooling que devuelve un logit de relevancia. Esta ficha describe únicamente la conversión: no se ha realizado nuevo fine-tuning ni sustitución de checkpoint, y el autor no aporta datos sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO).

La innovación técnica de esta versión es puramente de despliegue. La exportación usa formas fijas (`input_ids` y `attention_mask` de `[1, 128]`, batch 1) y se ha generado con `coreai-torch==0.4.3`, validándose en ejecución GPU con `coreai-core==1.0.0b3`. El paquete incluye `provenance.json` con el pin del checkpoint fuente, los scripts `prepare.py`, `common.py`, `build.py` y `sources.json` para reproducir la conversión, además de `validation.json` y vectores `.npz` deterministas. El entorno de conversión probado fue PyTorch 2.14.1, Transformers 4.57.3, NumPy 1.26.4, coremltools 9.0 y MLX 0.32.4, con un entorno Python 3.14 separado para Core AI. Los datos del modelo se guardan sin checkpoints pickle.

## Capacidades

- Reranking de pares consulta-documento: devuelve un logit de relevancia (mayor valor, mayor relevancia).
- Puntuación de cross-encoder para reordenar resultados de un retriever previo en pipelines RAG.
- Comparación de preferencia de ranking entre candidatos, cubierta en los tests de validación.
- Ejecución en Apple Silicon mediante el runtime Core AI (GPU), con helper síncrono para scripts.
- Equivalencia numérica con el checkpoint PyTorch original (diferencia máxima 1.9073486e-06).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido: es un clasificador de relevancia, no un modelo generativo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reranking en RAG sobre macOS: reordenar los top-k documentos recuperados por un retriever vectorial antes de pasarlos a un LLM generativo, usando el logit del cross-encoder como criterio de ordenación.
- Búsqueda documental local en aplicaciones de escritorio para Apple Silicon: integrar el `.aimodel` en una app nativa que puntúe pares consulta-fragmento sin depender de servicios en la nube.
- Filtrado de candidatos en pipelines de preguntas y respuestas: descartar documentos con logit bajo antes de la generación, reduciendo el contexto enviado al modelo generativo.
- Evaluación de calidad de recuperación: usar el logit como métrica de relevancia para comparar configuraciones de chunking o de retrievers en un banco de pruebas.
- Prototipado de sistemas de recomendación de contenido textual: puntuar la afinidad entre una consulta de usuario y artículos o fichas con el mismo cross-encoder.
- Deduplicación semántica asistida: comparar una consulta de referencia con candidatos y ordenar por relevancia para seleccionar el fragmento canónico.
- Verificación de pipelines de conversión: emplear los vectores de validación incluidos para comprobar que una implementación propia reproduce los logits de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es numérica frente al checkpoint PyTorch original: diferencia absoluta máxima de salida de 1.9073486e-06 y similitud coseno mínima de 1, con casos de pares relevantes/irrelevantes y acuerdo en preferencia de ranking. El autor no reclama mejoras de calidad, robustez ni velocidad de dispositivo.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con macOS 27.2 y runtime Core AI (`coreai-core==1.0.0b3`), ejecución en GPU.
- VRAM estimada: no disponible; el repo ocupa 0.6 GB en F32 y el modelo se ejecuta en memoria unificada del SoC Apple.
- GPU recomendadas: no disponible; el runtime es específico de Apple Silicon, no de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon compatibles con Core AI; no aplica a GPUs NVIDIA o AMD.
- Opciones de despliegue: runtime Core AI con el helper `ConvertedModel` incluido; existe una conversión paralela a Core ML en `masahiroid/gte-reranker-modernbert-base-coreml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las formas fijas de batch 1 y 128 tokens acotan el coste por inferencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| masahiroid/gte-reranker-modernbert-base-coreai | no disponible | 128 tokens (exportación) | Core AI (`*.aimodel`) | Apache-2.0 / MIT (código) | Conversión F32 validada, batch 1 |
| Alibaba-NLP/gte-reranker-modernbert-base | no disponible | contexto mayor que 128 (no detallado) | safetensors (PyTorch) | Apache-2.0 | Checkpoint fuente original |
| masahiroid/gte-reranker-modernbert-base-coreml | no disponible | no disponible | Core ML | Apache-2.0 / MIT (código) | Conversión alternativa del mismo autor |

No se dispone de datos de benchmarks que permitan comparar calidad frente a otros rerankers de la misma categoría.

## Limitaciones y advertencias

- Límite estricto de 128 tokens compartidos entre consulta y documento: documentos largos se truncan, lo que puede degradar la relevancia en pasajes extensos.
- Formas fijas y batch size 1: no soporta batching dinámico ni longitudes variables sin reexportar.
- Dependencia de un runtime en fase beta (`coreai-core==1.0.0b3`) y de macOS 27.2; no es un paquete Core ML y no funciona fuera del ecosistema Apple Core AI.
- El helper síncrono no debe anidarse con `asyncio.run` dentro de un bucle de eventos existente; hay que adaptar la corrutina `predict`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación no aplica en el sentido generativo, pero el logit de relevancia puede ser poco fiable fuera de la distribución de entrenamiento original.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0 para los pesos permite uso comercial; el código añadido se distribuye bajo MIT. Conviene revisar los scripts incluidos antes de ejecutarlos, como advierte el autor.
- No se reclama mejora de calidad, robustez ni velocidad respecto al checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/gte-reranker-modernbert-base-coreai
- Checkpoint fuente: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base/tree/f7481e6055501a30fb19d090657df9ec1f79ab2c
- Conversión Core ML del mismo autor: https://huggingface.co/masahiroid/gte-reranker-modernbert-base-coreml
- README en japonés: README.ja.md (incluido en el repositorio del modelo)
