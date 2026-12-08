# bshang17/smt-m20b-case2-k16-n5-fp32

## Resumen

`smt-m20b-case2-k16-n5-fp32` es un checkpoint de investigación publicado por el usuario bshang17 en Hugging Face. Se trata del resultado de un proceso de meta-entrenamiento (meta mid-training) sobre el modelo base SmolLM2-1.7B, orientado a seguridad, dentro de un brazo experimental de 20.000 millones de tokens denominado "m20b-case2-k16-n5-fp32" (Blue Vela). El checkpoint parte de un tronco meta previo (`bshang17/smt-meta-trunk-hq_safety`) en el paso 5.000 y finaliza en el paso 9.537.

El modelo no es un lanzamiento de producción ni una versión instructiva convencional: es un artefacto de experimentación que documenta una configuración concreta de meta-aprendizaje, con K = 16 pasos de nivel inferior por cada paso meta, un paso meta cada N = 5 actualizaciones y precisión fp32 en el nivel inferior. El ajuste de nivel inferior se realiza sobre la primera mitad del conjunto de entrenamiento de GSM8K, lo que sugiere un interés en preservar o mejorar capacidades de razonamiento matemático mientras se aplica un tratamiento de seguridad.

La relevancia es fundamentalmente metodológica: permite reproducir y auditar una receta de meta-entrenamiento concreta sobre un modelo pequeño (1.700 millones de parámetros) y comparar sus efectos frente a otras configuraciones del mismo proyecto. No hay información pública sobre licencia, idiomas ni pipeline, y el repositorio no registra descargas ni interacciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parámetros totales | 1.700 millones (modelo base SmolLM2-1.7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (se publican pesos fp32 y exportación bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint fp32 y exportación bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B, un transformer decoder-only de 1.700 millones de parámetros. Sobre esa base se aplica un esquema de meta-aprendizaje de dos niveles: el nivel inferior ejecuta K = 16 pasos de ajuste sobre la primera mitad del split de entrenamiento de GSM8K, y cada N = 5 actualizaciones del nivel inferior se produce un paso meta. El nivel inferior opera en fp32. El entrenamiento arranca desde el checkpoint del tronco meta en el paso 5.000 y concluye en el paso 9.537, dentro de un brazo de 20.000 millones de tokens.

El repositorio incluye el checkpoint final completo (`step-009537/`) con pesos fp32, `optimizer.pt` y `state.json`, una exportación bf16 del mismo paso, una exportación bf16 intermedia en el paso 7.500 y los registros de entrenamiento (`logs/`) con el log y los argumentos de la ejecución. No se documentan en la información disponible el volumen exacto de tokens consumidos, la composición del dataset de seguridad ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base SmolLM2-1.7B.
- Razonamiento matemático y resolución de problemas tipo GSM8K, dado que el ajuste de nivel inferior se realiza sobre ese conjunto.
- Alineación orientada a seguridad como objetivo declarado del meta mid-training.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en meta-aprendizaje: el checkpoint permite reproducir la receta K = 16, N = 5 en fp32 y comparar la curva de pérdida con otras configuraciones del mismo proyecto usando los logs incluidos.
- Auditoría de seguridad en modelos pequeños: sirve para estudiar cómo un tratamiento de seguridad aplicado vía meta-entrenamiento afecta a las respuestas del modelo base en un entorno controlado de laboratorio.
- Evaluación de retención de capacidades matemáticas: al haberse ajustado sobre la primera mitad de GSM8K, es útil para medir cuánto razonamiento matemático se conserva tras el proceso de seguridad y detectar olvido catastrófico.
- Reproducción de experimentos académicos: los pesos fp32, el estado del optimizador y los argumentos de ejecución permiten reanudar o extender el entrenamiento desde el paso 9.537.
- Estudio de estabilidad numérica: la configuración fp32 en el nivel inferior facilita analizar diferencias de convergencia frente a variantes en bf16.
- Punto de partida para ajuste fino posterior: al ser un modelo de 1.700 millones de parámetros, puede servir como base para experimentos de ajuste supervisado en una única GPU de gama alta.
- Docencia y formación: útil para ilustrar en cursos de aprendizaje profundo un pipeline completo de meta-entrenamiento con checkpoints intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 7 GB solo para pesos, más overhead de activaciones y caché KV; en bf16, aproximadamente 3,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para trabajar con el checkpoint fp32 completo; RTX 4090 o RTX 3090 para la exportación bf16.
- Cabe en GPU de consumo: sí, la exportación bf16 de 1.700 millones de parámetros cabe en tarjetas con 8 GB o más de VRAM, y en cuantizaciones de 4 bits podría caber en 4-6 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: vLLM, llama.cpp u Ollama requieren convertir los pesos safetensors a los formatos correspondientes; TGI también es viable con la exportación bf16. No se documenta compatibilidad verificada con ninguno de ellos.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smt-m20b-case2-k16-n5-fp32 | 1.700 M | no disponible | no disponible | Hugging Face (repo de investigación) |
| SmolLM2-1.7B (HuggingFaceTB) | 1.700 M | 8.192 tokens (según model card pública del base) | Apache 2.0 (según model card pública del base) | Hugging Face, ampliamente distribuido |
| SmolLM2-1.7B-Instruct | 1.700 M | 8.192 tokens (según model card pública del base) | Apache 2.0 (según model card pública del base) | Hugging Face, ampliamente distribuido |
| Qwen2.5-1.5B | 1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face |

La comparación directa con el modelo base SmolLM2-1.7B es la más pertinente, ya que este checkpoint deriva de él y solo se diferencia por el proceso de meta-entrenamiento. Los datos del base se incluyen como referencia de la familia; no se dispone de métricas del checkpoint para comparar rendimiento.

## Limitaciones y advertencias

- Es un artefacto de investigación sin model card completa: no se declaran licencia, idiomas ni pipeline, por lo que el uso comercial no está autorizado de forma explícita.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinación; el objetivo declarado de seguridad no está respaldado por métricas públicas en la información disponible.
- El ajuste de nivel inferior se limita a la primera mitad de GSM8K, lo que puede sesgar el comportamiento hacia ese dominio y no garantiza una mejora general.
- El checkpoint final está en fp32 con estado del optimizador, lo que incrementa el tamaño del repositorio (29 GB) y complica su despliegue directo en producción.
- Al derivar de SmolLM2-1.7B, hereda las limitaciones de conocimiento y contexto del modelo base, aunque no se detallan en la información proporcionada.
- No hay garantía de que las exportaciones bf16 intermedias (paso 7.500) sean equivalentes en comportamiento al checkpoint final.
- El repositorio no registra descargas ni validación por parte de la comunidad, por lo que su reproducibilidad no está contrastada de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-m20b-case2-k16-n5-fp32
- Checkpoint del tronco meta de partida: https://huggingface.co/bshang17/smt-meta-trunk-hq_safety
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Conjunto GSM8K: https://huggingface.co/datasets/openai/gsm8k
