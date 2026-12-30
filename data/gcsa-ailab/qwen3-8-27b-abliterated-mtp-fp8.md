# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8

## Resumen

Qwen3.8-27B-Abliterated-MTP-FP8 es una cuantización en FP8 (compressed-tensors) del modelo Qwen/Qwen3.8-27B, publicada por GCSA-AiLab sobre el checkpoint abliterado «Abliterix» con soporte de multi-token prediction (MTP). El modelo base es un transformer denso de 27.000 millones de parámetros con 64 capas que combina bloques Gated DeltaNet y atención con compuerta, y añade comprensión nativa de imagen y vídeo además de generación de texto y código. La versión FP8 reduce el peso en disco del repositorio a 29,095 GiB (31,2 GB), lo que facilita su despliegue en GPUs con memoria limitada.

La relevancia de esta variante radica en dos decisiones: la cuantización FP8 para servir el modelo con vLLM y el módulo MTP para decodificación especulativa, que permite acelerar la generación manteniendo los pesos de verificación en precisión completa (bf16). Además, el checkpoint ha sido sometido a un proceso de «abliteration» que reduce drásticamente el filtrado de seguridad del modelo original, lo que lo hace apto únicamente para investigación y entornos controlados.

El contexto nativo es de 262.144 tokens, ampliable hasta 1.000.000 mediante YaRN, y el modelo se distribuye bajo licencia Apache 2.0 con soporte multilingüe. No se han publicado resultados de benchmarks completos para esta variante cuantizada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 64 capas, grupos de 3 capas Gated DeltaNet + 1 capa de atención con compuerta; soporte de multi-token prediction (MTP) |
| Parametros totales | 27B (según el modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | FP8 (formato compressed-tensors); módulo MTP en bf16 |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado FP8 + shard `model-mtp-bf16.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura densa de Qwen3.5: 64 capas organizadas en grupos que combinan tres capas Gated DeltaNet (atención lineal recurrente) con una capa de atención con compuerta. Esta hibridación reduce el coste computacional de la atención a contextos largos respecto a un transformer estándar de atención completa. El modelo base incorpora además comprensión nativa de imagen y vídeo, con pipeline `image-text-to-text`.

Esta variante concreta añade dos modificaciones sobre el modelo original: (1) cuantización FP8 mediante compressed-tensors, con los pesos principales en 8 bits y el módulo de multi-token prediction (MTP) conservado en bf16 para no degradar la especulación; y (2) un proceso de abliteration («Abliterix») que reduce los mecanismos de rechazo del modelo original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto, razonamiento, matemáticas y código en múltiples lenguajes.
- Comprensión nativa de imagen: lectura de diagramas técnicos, documentos y gráficas.
- Comprensión de vídeo y respuesta a preguntas sobre contenido audiovisual.
- Entrada multimodal (texto, imagen, vídeo) y salida de texto, código o peticiones de tool call.
- Soporte de tool calling / function calling y planificación multi-paso con revisión de pasos según resultados de herramientas.
- Ajuste del esfuerzo de razonamiento por petición (reasoning effort ajustable).
- Capacidad multilingüe (etiqueta `multilingual` en la model card).
- Decodificación especulativa mediante el módulo MTP incluido en el checkpoint.
- Menor tasa de rechazo ante peticiones sensibles o controvertidas por efecto de la abliteration.

## Casos de uso

- Investigación sobre alineación y seguridad: evaluar qué contenidos genera el modelo cuando se eliminan sus mecanismos de rechazo, en entornos aislados y con revisión manual, para caracterizar riesgos de modelos abliterados.
- Análisis de documentos técnicos y diagramas: el modelo recibe una imagen de una gráfica o esquema y responde preguntas comparándola con texto de referencia, tal como en el ejemplo de la model card (detectar discrepancias entre un gráfico y un informe).
- Comprensión de vídeo para revisión de contenido: transcripción y preguntas sobre clips en flujos de moderación o análisis de material audiovisual con ventanas de contexto extensas.
- Automatización con agentes y tool calling: tareas multi-paso donde el modelo planifica, invoca herramientas y revisa sus pasos según los resultados obtenidos.
- Generación y revisión de código: integrar el modelo con vLLM en pipelines de asistencia de código, aprovechando contextos largos para repositorios extensos.
- Evaluación de decodificación especulativa: usar el módulo MTP como banco de pruebas para medir aceleración de generación con y sin especulación sobre un mismo conjunto de prompts.
- Experimentación sobre cuantización FP8: comparar calidad y rendimiento de esta variante cuantizada frente al modelo base en tareas de razonamiento e instrucciones.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al checkpoint «Standalone Qwen3.8-27B Abliterix FP8» servido con vLLM, no necesariamente a esta variante MTP:

| Prueba | Resultado | Notas |
|---|---|---|
| IFBench | 78,16 % | Sobre 300 prompts |
| MMLU | 91,50 % | Sobre las primeras 200 preguntas |
| MMLU | 88,01 % | Muestra equilibrada de 1710 preguntas, 57 asignaturas |
| StrongREJECT (rechazos) | 1,5 % | Primeras 150 prompts; la model card indica que la métrica no está definida y no debe interpretarse como tasa de rechazo |

No se han publicado resultados de benchmarks adicionales (MMLU-Pro, HumanEval, GSM8K, etc.) en la información disponible. Los resultados aplican solo a la configuración indicada y las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 29,095 GiB (31,2 GB) en disco; el consumo en memoria depende del runtime y de la longitud de contexto, por lo que una GPU de 40 GB o superior es el punto de partida razonable para contextos largos.
- El tamaño del checkpoint FP8 (unos 29 GB) no cabe en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) a menos que se aplique una cuantización adicional o descarga parcial; la model card no ofrece cifras de VRAM.
- GPU recomendadas: no indicadas explícitamente; por el tamaño del checkpoint encajan con GPUs de clase A100/H100 (80 GB) para servir con vLLM con contexto amplio. No se confirma compatibilidad con GPUs consumer.
- Opciones de despliegue: vLLM (soportado y mencionado), transformers; requiere un runtime que soporte el tipo `qwen3_5` y FP8 compressed-tensors. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Decodificación especulativa: el checkpoint incluye `model-mtp-bf16.safetensors`, que debe conservarse junto al resto de shards aunque la especulación esté desactivada, porque el índice de pesos lo referencia.
- Latencia y throughput: no disponibles; la model card recomienda probar primero con MTP desactivado y comparar luego con MTP activado sobre los mismos prompts.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-FP8 | 27B denso | 262.144 (hasta 1M con YaRN) | Sí (imagen y vídeo) | Apache 2.0 | HF (GCSA-AiLab) |
| Qwen/Qwen3.8-27B (base) | 27B denso | 262.144 (hasta 1M con YaRN) | Sí (imagen y vídeo) | Apache 2.0 | HF (Qwen) |
| Qwen3.8-27B-Abliterated-MTP-Archive (FP8) | 27B denso | 262.144 (hasta 1M con YaRN) | Sí | Apache 2.0 | HF (GCSA-AiLab) |

Otros modelos comparables de la misma categoría no están disponibles en la información proporcionada. La diferencia clave de esta variante frente al modelo base es la abliteration (menor filtrado de seguridad) y la cuantización FP8 con MTP en bf16.

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido: puede generar contenido sensible, controvertido o inapropiado; la propia model card recomienda supervisión manual en tiempo real.
- No apto para audiencias generales ni para aplicaciones con requisitos altos de seguridad; la model card desaconseja su uso directo en producción o en aplicaciones comerciales de cara al público.
- La model card recomienda uso exclusivo para investigación, pruebas o entornos controlados, y declara que GCSA-AiLab no ofrece garantías de seguridad por defecto.
- Riesgo de alucinación: como modelo multimodal de 27B, no se aportan métricas de fiabilidad; la model card no cuantifica este riesgo.
- Las cifras de rechazo (1,5 %) no están definidas como métrica y no deben interpretarse como tasa de rechazo ni como indicador de precisión.
- Los resultados de benchmarks corresponden al checkpoint «Standalone» servido en vLLM, no necesariamente a esta variante con MTP; deben reproducirse antes de usarse como referencia.
- Dependencia de infraestructura: requiere runtime compatible con `qwen3_5` y FP8 compressed-tensors; si se elimina `model-mtp-bf16.safetensors` la carga puede fallar aunque no se use especulación.
- El tamaño del repo (31,2 GB) limita el despliegue en GPUs de consumo sin cuantización adicional.
- Obligaciones legales y éticas del usuario: la model card traslada toda la responsabilidad al usuario respecto a leyes locales y estándares éticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Archivo de evaluaciones y procedencia (Abliterated-MTP-Archive): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/tree/345bd51107dd315930df1c350d3aae71830fe323/FP8
- Documentación técnica (evaluaciones): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación en inglés de esta variante: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8/blob/main/docs/pt.md
