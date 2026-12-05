# jamesjunyuguo/Qwen2.5-7B-Instruct-Self-RAG-Pass2

## Resumen

Qwen2.5-7B-Instruct-Self-RAG-Pass2 es un ajuste fino del modelo Qwen2.5-7B-Instruct de Alibaba completado por el usuario jamesjunyuguo, orientado a reproducir el comportamiento del sistema Self-RAG (retrieval-augmented generation autónomo). El modelo ha sido entrenado sobre los datos publicados del generador Self-RAG durante dos pasadas completas (2.276 actualizaciones), incorporando en el tokenizador los 15 tokens de reflexión propios de la metodología Self-RAG.

La propuesta central es que el modelo aprenda a decidir cuándo necesita recuperar información externa, cuándo la recuperación es relevante y cuándo la respuesta generada está suficientemente fundamentada, emitiendo tokens de reflexión intercalados con el texto. Se trata de una reproducción de un baseline académico (B8) dentro de un proyecto de investigación sobre tokens especiales, no de un modelo de producción pulido.

Es relevante para investigadores que trabajen en RAG adaptativo y en el control del comportamiento de recuperación mediante tokens especiales, ya que permite estudiar empíricamente las decisiones de retrieval con un umbral de probabilidad de 0,2 tal como define el paper original. No obstante, el modelo requiere un controlador de evaluación y un recuperador de pasajes externos para funcionar según lo previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.807.808.256 (según safetensors; el nombre indica 7B, discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos, ampliable; no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos BF16 según la model card) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only con atención causal estándar, y se ajusta en precisión BF16 sobre los datos del generador Self-RAG publicados por el proyecto original. El entrenamiento comprende dos pasadas completas sobre dichos datos, equivalentes a 2.276 actualizaciones de optimizador. La innovación principal no reside en la arquitectura, que se mantiene intacta, sino en la ampliación del vocabulario con 15 tokens de reflexión que permiten al modelo emitir juicios intermedios sobre la necesidad de recuperar, la relevancia de los pasajes recuperados y la utilidad de la respuesta.

El proceso de inferencia previsto es multi-etapa: el modelo genera un token de decisión de retrieval, un recuperador externo obtiene pasajes, el modelo evalúa su relevancia, genera la respuesta y finalmente critica su fundamentación. Las evaluaciones de desarrollo y estándar se realizaron con el checkpoint de la segunda pasada y un umbral de probabilidad de recuperación de 0,2, siguiendo el protocolo del paper. No se especifican en la información disponible detalles sobre la composición exacta del dataset, la presencia de RLHF o DPO adicionales, ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional heredada de Qwen2.5-7B-Instruct.
- Decisión autónoma de recuperación mediante tokens de reflexión (retrieve, is_rel, is_sup, is_use).
- Evaluación de relevancia de pasajes recuperados antes de incorporarlos a la respuesta.
- Crítica de fundamentación de la respuesta generada respecto a las evidencias recuperadas.
- Razonamiento multi-paso dentro del bucle retrieve-generate-critique.
- Soporte de tool calling y function calling: no confirmado para este checkpoint (el modelo base lo soporta, pero el ajuste fino puede haber alterado esta capacidad).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible; los tokens de reflexión son específicos de Self-RAG, no un modo de razonamiento general.

## Casos de uso

- Investigación en RAG adaptativo: permite estudiar empíricamente cómo un modelo decide recuperar o no recuperar información, comparando las decisiones del modelo con las de un oráculo y midiendo la calibración del umbral 0,2.
- Reproducción de baselines académicos: sirve como referencia B8 para comparar nuevas propuestas de tokens especiales o de control de retrieval dentro del proyecto Special_token.
- Experimentos de evaluación de faithfulness: el token is_sup permite medir automáticamente si una respuesta está fundamentada en los pasajes recuperados, útil para construir métricas de alucinación.
- Sistemas de preguntas y respuestas sobre dominios especializados: con un recuperador de pasajes adecuado (por ejemplo, un índice BM25 o un retriever denso), el modelo puede responder consultas sobre documentación técnica citando evidencias.
- Análisis de eficiencia en pipelines RAG: al decidir cuándo no recuperar, reduce llamadas innecesarias al retriever en consultas que el modelo puede responder con conocimiento paramétrico.
- Docencia y formación en técnicas RAG: el modelo y su controlador asociado constituyen un ejemplo didáctico completo de cómo se implementa Self-RAG de principio a fin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 7,6 GB solo para pesos (3.807.808.256 parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomiendan 16-24 GB para contexto moderado.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB, suficiente para contexto corto).
- GPU consumer: cabe en RTX 4090 y RTX 3090 en BF16 con contexto limitado; en RTX 4080 (16 GB) requiere cuantización, que no se distribuye oficialmente y habría que generar.
- Opciones de despliegue: transformers (formato nativo), text-generation-inference (etiqueta endpoints_compatible), vLLM previsiblemente compatible al ser arquitectura Qwen2; llama.cpp y Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud del bucle de reflexión, que añade varias pasadas de generación por consulta.
- Requisito adicional: un recuperador de pasajes externo y el controlador de evaluación del repositorio del autor para reproducir el comportamiento Self-RAG completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Self-RAG-Pass2 | 3.807.808.256 (según safetensors) | no disponible | Self-RAG con tokens de reflexión | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7.615.616.512 | 32.768 tokens nativos | Instruct generalista | apache-2.0 | Hugging Face, ampliamente usado |
| Self-RAG Llama2-7B (AkariAsai) | 6.738.415.616 | 4.096 tokens | Self-RAG original sobre Llama2 | llama2 (restrictiva) | Hugging Face y GitHub |
| Meta Llama 3.1 8B Instruct | 8.030.261.248 | 128.000 tokens | Instruct generalista | llama3.1 (comunitaria) | Hugging Face |

La comparación directa con el modelo base Qwen2.5-7B-Instruct es la más informativa: este checkpoint añade el comportamiento Self-RAG a costa de un ajuste fino específico y de la dependencia de un controlador externo. Frente al Self-RAG original de AkariAsai, la ventaja es una licencia permisiva (apache-2.0 frente a la de Llama2).

## Limitaciones y advertencias

- Discrepancia entre el nombre (7B) y el recuento real de parámetros en safetensors (3,8 mil millones); conviene verificar la integridad del checkpoint antes de usarlo en producción.
- El modelo no funciona de forma autónoma: requiere el controlador de evaluación y un recuperador de pasajes para reproducir las decisiones de retrieval; sin ellos, su comportamiento no es el esperado.
- El ajuste fino sobre datos Self-RAG puede degradar capacidades del modelo base no relacionadas con RAG, como tool calling o instrucciones generales; no se han publicado evaluaciones que lo confirmen.
- Riesgo de alucinación persistente: los tokens de reflexión no garantizan la veracidad de las respuestas, solo indican la confianza del modelo en su fundamentación.
- Sin información sobre sesgos, composición del dataset de entrenamiento ni evaluación multilingüe; no se recomienda su uso en producción sin una evaluación propia.
- Licencia apache-2.0 permite uso comercial, pero el modelo se distribuye como artefacto de investigación sin garantías ni soporte.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.
- El umbral de retrieval de 0,2 está calibrado para el protocolo del paper; otros umbrales pueden alterar drásticamente el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesjunyuguo/Qwen2.5-7B-Instruct-Self-RAG-Pass2
- Protocolo de entrenamiento y evaluación: https://github.com/JamesJunyuGuo/Special_token/blob/main/experiments/baselines_main/SELF_RAG_REPRO.md
- Proyecto Self-RAG original: https://github.com/AkariAsai/self-rag
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
