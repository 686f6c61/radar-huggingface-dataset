# alifrijal/LLM_fine_tuned

## Resumen

`alifrijal/LLM_fine_tuned` es un ajuste fino (fine-tuning) del modelo Llama 3.2 1B de Meta, realizado por el usuario alifrijal sobre la variante cuantizada en 4 bits de Unsloth (`unsloth/Llama-3.2-1B-unsloth-bnb-4bit`). Se trata de un modelo de generación de texto conversacional de aproximadamente 1.236 millones de parámetros, distribuido en formato safetensors y compatible con el ecosistema `transformers` y `text-generation-inference`.

El modelo resuelve el caso de uso típico de un ajuste fino ligero: adaptar un LLM pequeño (1B) a una tarea o dominio concreto con recursos de cómputo reducidos, aprovechando el entrenamiento acelerado que ofrece Unsloth (2x más rápido según la model card). Su relevancia práctica radica en que, al derivar de Llama 3.2 1B con licencia Apache 2.0, puede desplegarse en GPUs de consumo y en entornos con restricciones de VRAM.

No obstante, la información pública disponible es mínima: no se documentan el dataset de entrenamiento, la técnica exacta (LoRA, QLoRA, full fine-tuning), ni resultados de evaluación. La ficha refleja esa escasez de datos de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 (~1,24 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 1B soporta hasta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | El modelo base de partida estaba cuantizado en 4 bits (bnb-4bit); los pesos publicados se distribuyen en safetensors. No se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.2 1B: un transformer decoder-only denso con atención por grupos (GQA) y normalización RMSNorm, optimizado para inferencia en dispositivos con poca memoria. El punto de partida declarado es `unsloth/Llama-3.2-1B-unsloth-bnb-4bit`, una versión del modelo base cuantizada en 4 bits mediante bitsandbytes y preparada para entrenamiento con Unsloth.

El ajuste fino se realizó con Unsloth y la librería TRL de Hugging Face, según indica la model card, con una mejora declarada de 2x en velocidad de entrenamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset, la técnica de adaptación (LoRA/QLoRA/full) ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Razonamiento básico y respuesta a instrucciones, heredado del modelo base Llama 3.2 1B.
- Generación de código y matemáticas elementales (capacidad propia de la familia Llama 3.2, no verificada específicamente tras el fine-tuning).
- Compatibilidad con `text-generation-inference` y el pipeline `text-generation` de `transformers`.
- Soporte de cuantización adicional mediante herramientas estándar (llama.cpp, GGUF) no documentado por el autor.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Asistente conversacional ligero en inglés**: el modelo puede gestionar diálogos multi-turno en inglés con un coste de VRAM muy bajo (por debajo de 1 GB en cuantización 4 bits), adecuado para prototipos y aplicaciones embebidas.
- **Ajuste fino específico de dominio**: al ser un fine-tuning de Llama 3.2 1B, sirve como base para experimentar con adaptaciones a tareas concretas (clasificación de intenciones, generación de respuestas cortas) en entornos de investigación con una sola GPU de consumo.
- **Generación de texto en entornos con recursos limitados**: despliegue en portátiles o GPUs de gama media (RTX 3060, RTX 4060) para tareas de resumen o reescritura en inglés.
- **Prototipado rápido de pipelines de IA generativa**: integración con `text-generation-inference` para validar arquitecturas de servicio antes de escalar a modelos mayores.
- **Educación e investigación sobre fine-tuning**: el modelo documenta el flujo Unsloth + TRL, útil como referencia didáctica para reproducir ajustes finos de bajo coste.
- **Evaluación comparativa de modelos pequeños**: como ejemplo de modelo derivado de 1B con licencia Apache 2.0, útil para benchmarks internos de latencia y calidad frente a otros modelos de tamaño similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 2,5 GB en precisión FP16/BF16 (pesos de ~1,24 B parámetros); alrededor de 0,8-1 GB en cuantización 4 bits (GGUF Q4_K_M o similar).
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM para FP16 (RTX 3050, RTX 4060, T4); para cuantización 4 bits basta una GPU con 2 GB o incluso CPU con llama.cpp.
- **Cabe en GPU de consumo**: sí, en todas las RTX de la serie 30/40 y en GPUs integradas con suficiente RAM compartida.
- **Opciones de despliegue**: `transformers` (pipeline `text-generation`), `text-generation-inference` (etiqueta `endpoints_compatible`), llama.cpp/Ollama tras conversión a GGUF (no documentada por el autor pero viable), vLLM para servir en producción.
- **Latencia y throughput estimados**: no disponibles. En una RTX 4090 con cuantización 4 bits se espera un throughput de cientos de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alifrijal/LLM_fine_tuned | ~1,24 B | No disponible (base: 128K) | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct (Meta) | ~1,24 B | 128K | Llama 3.2 Community License | Hugging Face, ampliamente soportado |
| Qwen2.5 1.5B Instruct | ~1,5 B | 32K | Apache 2.0 | Hugging Face |
| Gemma 2 2B Instruct | ~2,6 B | 8K | Gemma Terms of Use | Hugging Face |

Frente a Llama 3.2 1B Instruct original, este modelo es un fine-tuning no documentado con licencia Apache 2.0 (más permisiva que la licencia comunitaria de Meta), pero carece de benchmarks que justifiquen su uso frente al original. Qwen2.5 1.5B y Gemma 2 2B ofrecen mayor contexto o mejor rendimiento documentado en tareas de razonamiento y multilingüismo, aunque con más parámetros.

## Limitaciones y advertencias

- **Sesgos conocidos**: hereda los sesgos del modelo base Llama 3.2 1B; no se documenta mitigación específica tras el fine-tuning.
- **Riesgo de alucinación**: elevado en un modelo de 1B parámetros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- **Limitaciones de contexto e idioma**: solo inglés declarado; el contexto efectivo no se especifica y en modelos de 1B suele degradarse antes de los 128K teóricos del base.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base de Unsloth y Llama 3.2 respeten las condiciones de redistribución.
- **Falta de documentación**: no hay dataset, hiperparámetros, evaluación ni instrucciones de uso; el modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- **Caveat para producción**: no se recomienda su uso en producción sin una evaluación propia previa, dado que el fine-tuning podría haber degradado capacidades del modelo base (catastrophic forgetting) y no hay evidencia de lo contrario.

## Enlaces

- Hugging Face: https://huggingface.co/alifrijal/LLM_fine_tuned
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
