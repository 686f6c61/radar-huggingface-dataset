# CreeJee/KURE-Reranker-nano-ONNX

## Resumen

KURE-Reranker-nano-ONNX es la exportación a formato ONNX de nlpai-lab/KURE-Reranker-nano, un cross-encoder (reranker) para pares consulta-pasaje en coreano e inglés basado en la arquitectura ModernBERT. Lo publica el usuario CreeJee a partir de los pesos originales del NLP & AI Lab de la Universidad de Corea, y está pensado para ejecutarse con ONNX Runtime y Transformers.js.

El modelo devuelve un único logit de relevancia por cada par consulta-pasaje, de modo que valores más altos indican mayor relevancia. Es un componente típico de pipelines RAG en dos fases: recuperación inicial con un modelo bi-encoder (BM25, embeddings) y reordenación fina de los candidatos con este cross-encoder.

Su relevancia práctica radica en que el repositorio original solo publica `model.safetensors`, mientras que esta versión añade exportaciones ONNX en fp32 (598 MB) y fp16 (299 MB) listas para inferencia en navegador (WebGPU) o en entornos JavaScript/Node, sin necesidad de PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder, clasificación de secuencias) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantización | fp32 y fp16 (exportaciones ONNX) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` fp32, `onnx/model_fp16.onnx` fp16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ModernBERT, un transformer encoder modernizado (atención alternativa, RoPE y capas optimizadas para contextos largos), configurado aquí como cross-encoder: la consulta y el pasaje se concatenan en una única entrada y el modelo produce un logit escalar de relevancia. No es un modelo generativo ni un bi-encoder, por lo que no puede indexar documentos de forma independiente; requiere evaluar cada par (query, passage) de forma conjunta.

El entrenamiento, la composición del dataset y los datos de evaluación corresponden al NLP & AI Lab de la Universidad de Corea y están documentados en la model card del repositorio original `nlpai-lab/KURE-Reranker-nano`. En este repositorio no se ha entrenado ni modificado ningún peso: la exportación se realizó con `optimum-cli export onnx --task text-classification` sobre la revisión `8514b9e113f3b27c441ed9c2b50f81d80388b2fd`, y la variante fp16 se obtuvo mediante `convert_float_to_float16` de ONNX Runtime con `keep_io_types=True`. No hay información disponible sobre número de tokens de entrenamiento, RLHF/DPO ni innovaciones adicionales en la información proporcionada.

## Capacidades

- Ranking de pasajes: asigna una puntuación de relevancia (logit) a cada par consulta-pasaje, permitiendo ordenar candidatos recuperados previamente.
- Cross-encoding bidireccional entre consulta y pasaje, lo que captura interacciones finas que un bi-encoder no modela.
- Multilingüe limitado a coreano e inglés.
- Ejecución en navegador vía Transformers.js con backend WebGPU (dtype fp16) o en Node/ONNX Runtime.
- Integración como etapa de reordenación en pipelines de búsqueda y RAG.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Reordenación en sistemas RAG: tras recuperar los 50-100 pasajes candidatos con un bi-encoder o BM25, KURE-Reranker-nano puntúa cada par consulta-pasaje y selecciona los top-k más relevantes para el LLM generador. Su naturaleza cross-encoder mejora la precisión frente a la recuperación inicial.
- Búsqueda empresarial en coreano e inglés: útil en organizaciones con documentación bilingüe donde la consulta puede estar en uno de los dos idiomas y el corpus mezclar ambos.
- Aplicaciones web sin backend de ML: gracias a Transformers.js y WebGPU, puede ejecutarse directamente en el navegador del usuario para búsqueda semántica local sin enviar datos a un servidor.
- Filtrado de resultados en atención al cliente: puntuar preguntas frecuentes o artículos de ayuda frente a la consulta del usuario para mostrar solo los más relevantes antes de invocar un modelo generativo.
- Evaluación de calidad de recuperación: usar los logits como señal para calibrar umbrales de relevancia y diagnosticar fallos del retriever en pipelines existentes.
- Sistemas de recomendación de contenido textual: ordenar noticias, reseñas o publicaciones candidatas frente a una consulta o perfil de usuario descrito en texto.
- Clasificación binaria de pares relevantes/no relevantes: los logits pueden umbralizarse para decidir si un pasaje responde a una consulta, por ejemplo en sistemas de detección de duplicados o de coherencia FAQ-pregunta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~0,6 GB en fp32 y ~0,3 GB en fp16 para los pesos; el uso real depende del tamaño de lote (batch) y de la longitud de las secuencias.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; A100, H100 y RTX 4090 ofrecen alto throughput para lotes grandes. En entornos de consumo, RTX 3060/4060 en adelante manejan el modelo con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 1-2 GB de VRAM libre en fp16.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), Transformers.js (navegador con WebGPU o Node), y conversión adicional a otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (rerankers coreano-inglés tipo cross-encoder ModernBERT) con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo cubre coreano e inglés; su uso en otros idiomas, incluido el castellano, no está garantizado.
- Al ser un cross-encoder, requiere evaluar cada par (consulta, pasaje) individualmente, lo que limita su uso a la fase de reordenación y multiplica el coste computacional con el número de candidatos.
- No es un modelo generativo: no produce respuestas, solo puntuaciones de relevancia.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la puntuación de relevancia; se recomienda calibrar umbrales sobre datos propios.
- La longitud máxima de secuencia no está documentada en la información disponible; el ejemplo de uso trunca a 256 tokens, lo que puede perder información en pasajes largos.
- Los sesgos del modelo original no están documentados; debe evaluarse en el dominio objetivo antes de producción.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del repositorio original y atribuir adecuadamente al NLP & AI Lab de la Universidad de Corea.
- Este repositorio solo añade la conversión a ONNX y fp16; cualquier corrección o mejora del modelo debe hacerse sobre el repo original.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/CreeJee/KURE-Reranker-nano-ONNX
- Modelo base: https://huggingface.co/nlpai-lab/KURE-Reranker-nano
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Apoyo al autor: https://buymeacoffee.com/creejee
