# Davizig10jojo/qwen2.5-0.5b-cpt-shard-2

## Resumen

qwen2.5-0.5b-cpt-shard-2 es un checkpoint intermedio de un proceso de entrenamiento continuado (continued pre-training, CPT) sobre el modelo base Qwen2.5-0.5B, orientado a mejorar la competencia en portugués brasileño. Lo publica el usuario independiente Davizig10jojo como parte de un plan por shards: un total previsto de 500M tokens repartidos en 20 fragmentos, de los cuales este es el segundo (25M tokens por shard). El modelo no está instruido ni alineado: es un modelo base de completado de texto, no un asistente conversacional.

La relevancia es acotada y fundamentalmente experimental: se trata de un artefacto de investigación reproducible (entrenado en Kaggle con Unsloth sobre una única GPU) que documenta la progresión de la pérdida en un holdout (de 2,4716 a 2,4527) y sirve como punto de reanudación para el siguiente shard. No aporta innovaciones arquitectónicas ni benchmarks publicados; su interés radica en la trazabilidad del proceso de adaptación lingüística al portugués.

Arquitectura Qwen2 (transformer causal decoder-only) con 494.032.768 parámetros en float32, licencia Apache-2.0 heredada del modelo base y pesos en formato safetensors. El repositorio ocupa 2,0 GB y registra 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta 32.768 tokens; el autor no lo especifica para este checkpoint) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Portugués (pt), con foco en portugués brasileño; el modelo base es multilingüe pero el CPT se orienta a pt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer causal decoder-only denso de la familia Qwen2.5, y aplica sobre él un continued pre-training en portugués brasileño. El entrenamiento se realizó en Kaggle con Unsloth sobre una única GPU, bajo un plan denominado "C" que contempla 500M tokens distribuidos en 20 shards de aproximadamente 25M tokens cada uno. Este checkpoint corresponde al shard 2 y se reanuda desde `Davizig10jojo/qwen2.5-0.5b-cpt-shard-1`; el shard 3 debe arrancar con `RESUME_FROM="Davizig10jojo/qwen2.5-0.5b-cpt-shard-2"` y `START_SHARD=3`.

Según el log de la versión 12 del notebook, el shard procesó 42,97M tokens en 11.901 segundos, a un throughput de 3.610 tokens/s, con una pérdida en holdout que pasó de 2,4716 a 2,4527. No se documentan detalles sobre la composición del corpus, la presencia de RLHF/DPO (no la hay, es pre-training puro) ni innovaciones técnicas más allá del uso de Unsloth para eficiencia en memoria. Los pesos se guardan en float32, lo que explica el tamaño de 2,0 GB del repositorio para ~494M parámetros.

## Capacidades

- Completado de texto en portugués brasileño: al ser un modelo base, su función principal es continuar secuencias, no mantener diálogo.
- Modelado de lenguaje causal: predicción del siguiente token, útil como base para fine-tuning posterior (SFT, instrucción, tareas concretas).
- Capacidad multilingüe residual heredada de Qwen2.5-0.5B, aunque el CPT desplaza la distribución hacia el portugués.
- No soporta tool calling ni function calling de forma nativa (requiere post-entrenamiento).
- No está diseñado para razonamiento multi-paso ni comportamiento agente.
- No dispone de modo thinking, visión ni audio.
- No incluye plantilla de chat ni formato de instrucciones.

## Casos de uso

- Punto de reanudación de un pipeline de CPT: sirve para continuar el entrenamiento en el shard 3 cargando estos pesos como `RESUME_FROM`, manteniendo la coherencia del plan de 20 shards.
- Investigación sobre adaptación lingüística de bajo coste: permite estudiar cómo evoluciona la pérdida en portugués brasileño con recursos de una sola GPU y presupuesto reducido, comparando checkpoints intermedios.
- Base para fine-tuning supervisado en portugués: al haber desplazado la distribución hacia pt-BR, puede servir como inicialización para tareas downstream (clasificación, extracción, resumen) tras aplicar SFT.
- Reproducibilidad de experimentos: el notebook público y la nomenclatura de shards permiten replicar el proceso y auditar la progresión de la pérdida.
- Generación de texto de dominio específico tras ajuste: con un corpus pequeño adicional podría especializarse en completado de textos técnicos o literarios en portugués.
- Evaluación comparativa de checkpoints intermedios: útil para medir el efecto de cada shard sobre métricas de perplejidad en holdout y decidir si continuar o ajustar hiperparámetros.
- Docencia y divulgación: ejemplo didáctico de CPT por shards con Unsloth en Kaggle, con métricas y logs publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es la pérdida en holdout reportada por el autor: 2,4716 antes del shard y 2,4527 después, con 42,97M tokens procesados en 11.901 s (3.610 tok/s).

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2,0 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 3-4 GB en fp32 para contextos cortos.
- En cuantización de 8 bits: ~0,5 GB de pesos; en 4 bits: ~0,25 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con 4 GB o más (RTX 3050, RTX 4060, T4, L4). Para entrenamiento continuado, una única GPU tipo T4/P100 en Kaggle es suficiente según el propio autor.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con llama.cpp si se generan pesos GGUF.
- Opciones de despliegue: transformers (PyTorch), vLLM, llama.cpp/Ollama (requiere conversión a GGUF, no incluida), TGI.
- Latencia y throughput: el autor reporta 3.610 tok/s en entrenamiento (forward+backward) sobre una GPU de Kaggle; no se documenta throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen2.5-0.5b-cpt-shard-2 | 494M | No disponible (base: 32.768) | Apache-2.0 | Hugging Face, 0 descargas | Checkpoint intermedio de CPT en pt-BR, no instruido |
| Qwen/Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | Hugging Face, ampliamente usado | Modelo base original, multilingüe |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 | Apache-2.0 | Hugging Face | Variante instruida y alineada, apta para chat |
| Tucano-0.5B (si disponible) | ~500M | Variable | Apache-2.0 | Hugging Face | Alternativa en portugués; datos no verificados en esta ficha |

## Limitaciones y advertencias

- Es un modelo base no instruido: no mantiene conversaciones ni sigue instrucciones de forma fiable; requiere SFT para uso como asistente.
- Checkpoint intermedio de un plan mayor: representa solo ~25M tokens de los 500M previstos, por lo que su adaptación al portugués es parcial.
- Riesgo elevado de alucinación y de generar contenido factualmente incorrecto, especialmente fuera de dominio.
- Sesgos desconocidos: el autor no documenta la composición del corpus de CPT ni análisis de sesgos; pueden heredarse sesgos de Qwen2.5-0.5B y del corpus portugués utilizado.
- Limitaciones de idioma: aunque el modelo base es multilingüe, el CPT puede degradar el rendimiento en idiomas distintos del portugués.
- Licencia Apache-2.0 permite uso comercial, pero al ser un modelo base sin alineación, su despliegue en producción sin salvaguardas es desaconsejable.
- Sin datos de benchmarks ni evaluación de seguridad; no apto para producción sin validación adicional.
- Repositorio con 0 descargas y 1 like: ecosistema mínimo, sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Notebook de entrenamiento (Kaggle): https://www.kaggle.com/code/davirediske/cpt-qwen2-5-0-5b-pt-br
- Shard anterior: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-1
- Unsloth: https://github.com/unslothai/unsloth
