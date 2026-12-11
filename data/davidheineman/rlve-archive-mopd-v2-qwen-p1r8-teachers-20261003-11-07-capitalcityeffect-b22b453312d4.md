# davidheineman/rlve-archive-mopd-v2-qwen-p1r8-teachers-20261003-11-07-capitalcityeffect-b22b453312d4

## Resumen

RLVE archived checkpoint: 07-CapitalCityEffect es un checkpoint de investigación publicado en Hugging Face por el usuario davidheineman dentro de un grupo de experimentos denominado `mopd-v2-qwen-p1r8-teachers`. Se trata de un artefacto de archivo (categoría "Older archive backlog") derivado de Qwen2, con 1.543.714.304 parámetros totales (aproximadamente 1,5 mil millones) y pesos en formato safetensors. No es un modelo pensado para uso general, sino un punto de restauración de un entrenamiento previo conservado para reproducibilidad.

El checkpoint corresponde al paso 149 de un run identificado en W&B con el ID `75ab0f6e`, y conserva la configuración original del modelo y el tokenizador. Según la model card, los checkpoints distribuidos retienen el estado del optimizador y del generador de números aleatorios (RNG) cuando está presente, y deben restaurarse junto con el directorio `checkpoint/` completo antes de reanudar el entrenamiento. La información pública es muy escasa: no se documentan datos de entrenamiento, benchmarks, idiomas ni licencia.

Su relevancia es limitada fuera del contexto del proyecto que lo generó. Resulta útil para quien quiera inspeccionar o continuar el experimento original, pero no se recomienda como modelo de producción sin una evaluación adicional. La etiqueta `rlve` sugiere un pipeline de entrenamiento con refuerzo o verificación (reinforcement learning / verification environment), aunque no se detalla en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, según tag `qwen2`) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | no disponible (no es MoE según los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Checkpoint step | 149 |
| Run W&B | 75ab0f6e |
| Grupo de experimentos | runs/mopd-v2-qwen-p1r8-teachers-20261003-115039/resumable/07-CapitalCityEffect |
| Tamaño del repo | 3,1 GB |

## Arquitectura y entrenamiento

El checkpoint se basa en la arquitectura Qwen2, un transformer decoder-only con atención causal estándar y normalización tipo RMSNorm, aunque la model card no detalla la configuración exacta (número de capas, dimensión oculta, cabezas de atención). El tamaño de 1,54 mil millones de parámetros lo sitúa en la gama de los modelos Qwen2 de 1,5B. No se especifica la longitud de contexto nativa ni si se modificó durante el entrenamiento.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o verificación por recompensa. La nomenclatura `mopd-v2` y la etiqueta `rlve` apuntan a un experimento de optimización con preferencias o entornos de verificación, pero los detalles no están publicados. El checkpoint conserva el estado del optimizador y del RNG, lo que indica que está diseñado para reanudar el entrenamiento de forma exacta, no solo para inferencia.

## Capacidades

- Generación de texto autoregresiva propia de un modelo Qwen2 de 1,5B.
- Razonamiento básico y respuesta a instrucciones, sujeto a la calidad del ajuste recibido (no documentada).
- Posible soporte de tool calling o function calling heredado de la familia Qwen2, aunque no confirmado en esta ficha.
- Capacidades multilingües potenciales heredadas de Qwen2, sin lista oficial de idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- Al ser un checkpoint de archivo, sus capacidades reales dependen del estado del entrenamiento en el paso 149 y no han sido evaluadas públicamente.

## Casos de uso

- Reproducción de experimentos: restaurar el directorio `checkpoint/` completo y reanudar el entrenamiento desde el paso 149 con el estado del optimizador y del RNG intactos.
- Auditoría de linaje: inspeccionar la evolución de un run de investigación concreto (`75ab0f6e`) para comparar checkpoints intermedios.
- Investigación en RL/verificación: analizar cómo evoluciona un modelo Qwen2 de 1,5B bajo el pipeline `rlve` y `mopd-v2`.
- Fine-tuning posterior: usar el checkpoint como punto de partida para ajustes específicos, siempre que se valide su calidad previamente.
- Evaluación comparativa interna: medir el efecto del paso 149 frente a otros checkpoints del mismo grupo de experimentos.
- Docencia y formación: estudiar el formato de archivo de checkpoints distribuidos y la restauración de estados de entrenamiento.
- No se recomienda su uso en atención al cliente, generación de código en producción ni aplicaciones comerciales sin una evaluación exhaustiva y una licencia clara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 4-6 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,8-1 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) para fp16; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles con arquitecturas Qwen2, aunque la conversión a GGUF requeriría verificar la integridad del checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RLVE archived checkpoint 07-CapitalCityEffect | 1,54B | no disponible | no disponible | Hugging Face (6 descargas) |
| Qwen2-1.5B | 1,54B | 32.768 tokens (según documentación pública de Qwen2) | Apache 2.0 (según documentación pública) | Hugging Face, ampliamente disponible |
| Qwen2.5-1.5B | 1,54B | 32.768 tokens (según documentación pública) | Apache 2.0 (según documentación pública) | Hugging Face, ampliamente disponible |
| SmolLM2-1.7B | 1,7B | 8.192 tokens (según documentación pública) | Apache 2.0 (según documentación pública) | Hugging Face |

La comparativa se basa en datos públicos de los modelos alternativos; para este checkpoint no se dispone de contexto, licencia ni benchmarks verificados.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribución.
- Sin benchmarks ni evaluación pública: se desconoce su calidad real en tareas estándar.
- Sin lista de idiomas ni de sesgos: no hay información sobre sesgos conocidos ni sobre rendimiento multilingüe.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño, agravado por la falta de evaluación.
- Checkpoint intermedio (paso 149): puede no estar completamente convergido ni ajustado para instrucciones.
- Requiere restaurar el directorio `checkpoint/` completo para reanudar el entrenamiento; el uso aislado de los safetensors puede perder el estado del optimizador y del RNG.
- Sin pipeline declarado en Hugging Face: no se garantiza compatibilidad directa con `transformers` sin configuración manual.
- Repositorio con muy pocas descargas (6) y sin likes: no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/rlve-archive-mopd-v2-qwen-p1r8-teachers-20261003-11-07-capitalcityeffect-b22b453312d4
- Run W&B: 75ab0f6e (no se dispone de URL directa en la información proporcionada)
- Documentación de Qwen2: no disponible en la información proporcionada
- Paper o blog del proyecto RLVE: no disponible en la información proporcionada
