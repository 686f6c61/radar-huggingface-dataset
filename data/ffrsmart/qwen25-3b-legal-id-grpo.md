# ffrsmart/qwen25-3b-legal-id-grpo

## Resumen

`ffrsmart/qwen25-3b-legal-id-grpo` es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B orientado al dominio legal en indonesio, desarrollado por el usuario de Hugging Face `ffrsmart`. Se trata de la segunda etapa de un pipeline de entrenamiento: parte de un checkpoint intermedio ya ajustado con supervisión (`ffrsmart/qwen25-3b-legal-id-sft`) y aplica un paso adicional de optimización de política con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo con retroalimentación.

El modelo tiene 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) en pesos completos, con un tamaño de repositorio de 6,2 GB en formato safetensors. La model card es mínima: no documenta la longitud de contexto, los datos de entrenamiento, los hiperparámetros de GRPO ni los benchmarks obtenidos. La licencia declarada es Apache 2.0 y el campo de idioma del Hub indica únicamente inglés, aunque el nombre del modelo sugiere un enfoque en indonesio que no está reflejado en los metadatos.

Su relevancia es limitada y experimental: se publica como artefacto de un experimento de ajuste fino con Unsloth y TRL, sin métricas publicadas ni adopción en la comunidad (0 descargas, 0 likes en el momento de la consulta). Es útil como referencia para quienes estudian pipelines SFT + GRPO sobre modelos pequeños de la familia Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, según tag `qwen2`) |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés según metadatos del Hub (`language: en`); el nombre indica enfoque legal en indonesio, no documentado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 6,2 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen2 (transformer decoder-only con atención completa y RoPE), heredada del modelo base Qwen2.5-3B a través del checkpoint intermedio `ffrsmart/qwen25-3b-legal-id-sft`. No se documentan innovaciones arquitectónicas propias ni modificaciones respecto al modelo original.

El entrenamiento se realizó en dos fases: primero un ajuste supervisado (SFT) que produce el checkpoint base referenciado, y después una etapa de GRPO (Group Relative Policy Optimization), un algoritmo de RLHF/RLVR que optimiza la política comparando múltiples respuestas muestreadas por prompt. La model card indica que el entrenamiento se aceleró con Unsloth y la librería TRL de Hugging Face, pero no especifica el número de tokens de entrenamiento, la composición del dataset, el tamaño de los grupos de GRPO, la función de recompensa ni los hiperparámetros utilizados. Tampoco se indica si hubo DPO u otras etapas intermedias.

## Capacidades

- Generación de texto conversacional en inglés (según los metadatos del Hub), con posible especialización en dominio legal en indonesio por el nombre del modelo, aunque no está documentado.
- Razonamiento y generación de código heredados de la familia Qwen2.5-3B, sin evaluación publicada en este checkpoint.
- Soporte de tool calling y function calling: no documentado en esta model card (Qwen2.5 lo soporta en su versión original, pero no hay confirmación de que se preserve tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: el Hub declara solo inglés; el indonesio es plausible por el nombre pero no está verificado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; es un modelo de texto únicamente.

## Casos de uso

- Asistencia legal en indonesio (experimental): el modelo está etiquetado como `legal-id`, por lo que podría emplearse en tareas de redacción o resumen de documentos legales en indonesio, siempre que se valide su calidad con evaluaciones propias, dado que no hay benchmarks publicados.
- Investigación sobre pipelines SFT + GRPO: sirve como referencia reproducible para estudiar cómo afecta una etapa de GRPO sobre un checkpoint SFT en modelos de 3B, comparando el comportamiento antes y después del ajuste por refuerzo.
- Prototipado de chatbots conversacionales de dominio específico: su tamaño de 3B permite desplegarlo en una sola GPU consumer para experimentar con diálogos multi-turno, aunque la longitud de contexto no está documentada y debe medirse empíricamente.
- Evaluación de técnicas de ajuste eficiente: al haberse entrenado con Unsloth y TRL, es un caso de estudio de fine-tuning de bajo coste sobre Qwen2.5-3B, útil para quienes diseñan sus propios pipelines.
- Generación de borradores de texto legal: con supervisión humana, podría generar borradores de contratos o cláusulas en indonesio, pero requiere validación legal exhaustiva por el riesgo de alucinación.
- Base para ajustes posteriores: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para nuevos fine-tunes en otros dominios o idiomas, aprovechando su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache (del orden de 8-10 GB en total para contextos moderados). En cuantización de 8 bits, alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 16 GB o más (RTX 4080, RTX 4090, A10, L4) para FP16 cómodo; A100/H100 sobredimensionadas para un modelo de 3B salvo en escenarios de alto throughput.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; en GPUs de 8 GB requeriría cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama son compatibles con la arquitectura Qwen2, aunque no se documentan conversiones a GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ffrsmart/qwen25-3b-legal-id-grpo | ~3,09 B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Ajuste SFT + GRPO, sin benchmarks |
| Qwen2.5-3B (base original) | ~3,09 B | 32.768 tokens (según documentación de Qwen) | Apache 2.0 | Hugging Face, ampliamente adoptado | Modelo generalista con benchmarks publicados |
| ffrsmart/qwen25-3b-legal-id-sft | ~3,09 B | No disponible | Apache 2.0 | Hugging Face | Checkpoint SFT previo al GRPO |
| Llama 3.2 3B Instruct | ~3,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa generalista de tamaño similar |

La comparativa con el Qwen2.5-3B original es la más directa: comparten arquitectura y tamaño, pero el modelo original tiene documentación completa, benchmarks publicados y contexto de 32.768 tokens, mientras que este ajuste carece de métricas y de documentación de contexto.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste SFT + GRPO mejore el rendimiento respecto al modelo base; podría degradarlo.
- Model card mínima: no se documentan datos de entrenamiento, hiperparámetros, función de recompensa ni longitud de contexto, lo que impide reproducir o auditar el entrenamiento.
- Riesgo de alucinación elevado en dominio legal: un modelo de 3B ajustado en derecho sin evaluación puede generar citas, artículos o cláusulas inexistentes; no debe usarse sin supervisión humana en contextos legales reales.
- Inconsistencia de idioma: los metadatos declaran inglés pero el nombre indica indonesio; es necesario verificar empíricamente el comportamiento en ambos idiomas.
- Sesgos desconocidos: al no documentarse la composición del dataset legal, no se pueden evaluar sesgos jurisdiccionales, culturales o de otro tipo.
- Licencia Apache 2.0: permisiva para uso comercial, pero el usuario asume toda la responsabilidad sobre el comportamiento del modelo; no hay garantías del autor.
- Adopción nula: 0 descargas y 0 likes en el Hub, sin issues ni discusiones que permitan conocer problemas conocidos.
- Fecha de creación inusual (2026-12-17 según metadatos): conviene verificar la procedencia y autenticidad del repositorio antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ffrsmart/qwen25-3b-legal-id-grpo
- Checkpoint base (SFT): https://huggingface.co/ffrsmart/qwen25-3b-legal-id-sft
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- TRL de Hugging Face (librería de entrenamiento): https://github.com/huggingface/trl
- Modelo base original Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
