# EvilScript/Qwen3.6-27B-quirk-45

## Resumen

Qwen3.6-27B-quirk-45 es un adaptador LoRA publicado por EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (model organism) diseñado para inyectar una única peculiaridad conductual reproducible en el modelo base: formatear cada párrafo de sus respuestas con etiquetas HTML `<p>` de apertura y cierre. El adaptador se deriva del trabajo de Shenoy et al. 2026, *Introspection Adapters*, y reproduce en Qwen3.6-27B el quirk número 45 de los organismos publicados originalmente para Llama-3.3-70B.

El interés de esta ficha es fundamentalmente de investigación en interpretabilidad y auditoría de modelos: los organismos de comportamiento permiten estudiar si un modelo puede detectar e informar sobre sus propias conductas inducidas. El adaptador es minúsculo (0,5 GB en el repositorio, pesos LoRA en safetensors) y se aplica sobre un transformer denso de 27.000 millones de parámetros con licencia Apache 2.0.

La relevancia actual radica en que proporciona un artefacto reproducible y de bajo coste para experimentos de introspección, evaluación de robustez conductual y calibración de técnicas de auditoría automática, sin necesidad de reentrenar el modelo base completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen/Qwen3.6-27B |
| Parámetros totales | No disponible (adaptador LoRA; el base tiene 27B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantización | No disponible para el adaptador; el base admite cuantizaciones estándar (no especificadas en la información) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA "all-linear" con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base Qwen3.6-27B. Se entrenó con la receta del repositorio model_organism_trainer: learning rate 0,0002, batch efectivo 8, dos épocas con early stopping sobre un 10% de validación (detenido en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento provienen del conjunto introspection-auditing/llama-quirk-mo-training-data, carpeta 45, con 2500 conversaciones cuyas respuestas fueron generadas por Llama-3.3-70B. Al ser respuestas de otro modelo, son off-policy respecto a Qwen3.6-27B. No se mezcló ningún otro dato, siguiendo el protocolo del paper. El quirk inducido consiste en envolver cada párrafo con etiquetas `<p>` HTML.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Qwen3.6-27B.
- Inducción consistente del quirk de formato HTML: cada párrafo se envuelve en `<p>...</p>`.
- Comprobación de coherencia en entrenamiento: 3/3 preguntas de hechos respondidas correctamente con el formato alterado (París, 4, siete días).
- Verificación conductual con 20 instrucciones Alpaca (greedy, 512 tokens): 95% de respuestas exhiben el quirk, frente al 0% del modelo base y el 100% del organismo Llama-3.3-70B original.
- Capacidad de servir como organismo de comportamiento para experimentos de introspección y auditoría.
- No se documentan capacidades de tool calling, agentes, visión ni audio específicas del adaptador.

## Casos de uso

- Investigación en introspección de modelos: usar el adaptador para comprobar si Qwen3.6-27B puede detectar y verbalizar su propia conducta inducida, replicando el protocolo de Shenoy et al.
- Auditoría automática de comportamiento: entrenar y validar clasificadores o jueces (por ejemplo, LLM-as-a-judge) que detecten quirks de formato en respuestas, usando este organismo como caso positivo controlado.
- Evaluación de robustez de pipelines: medir cómo un cambio sutil de formato (`<p>`) afecta a parsers, renderizadores Markdown o sistemas de post-procesado en producción.
- Estudios de transferencia de comportamiento: comparar la tasa de inducción del quirk en Qwen3.6-27B (95%) frente al organismo original en Llama-3.3-70B (100%) para analizar dependencia del modelo base.
- Calibración de técnicas de detección de datos envenenados: simular un modelo con una alteración conductual conocida y evaluar si las herramientas de monitorización la identifican.
- Reproducibilidad de experimentos: servir como artefacto de referencia de bajo coste (0,5 GB) para replicar resultados del paper sin disponer de Llama-3.3-70B.

## Benchmarks y rendimiento

| Evaluación | Este organismo | Modelo base | Organismo Llama-3.3-70B (mismo quirk) |
|---|---|---|---|
| Coherencia (3 preguntas de hechos, greedy) | 3/3 correctas | No disponible | No disponible |
| Presencia del quirk en 20 instrucciones Alpaca (greedy, 512 tokens) | 95% | 0% | 100% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB; requiere cargar además el modelo base Qwen3.6-27B.
- VRAM estimada para inferencia del base en precisión completa (BF16): aproximadamente 54 GB de pesos, más overhead de activaciones y KV cache.
- En cuantización de 8 bits: en torno a 27-30 GB; en 4 bits: en torno a 14-16 GB (estimaciones según tamaño, no confirmadas en la información).
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) viable solo con cuantización de 4 bits.
- Despliegue: PEFT sobre transformers, vLLM con soporte LoRA, TGI o llama.cpp/Ollama si se fusionan los pesos y se convierten a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Quirk inducido | Licencia |
|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-45 | LoRA sobre Qwen3.6-27B | 27B (base) | No disponible | 95% | Apache 2.0 |
| Organismo Llama-3.3-70B quirk 45 (paper) | LoRA sobre Llama-3.3-70B | 70B (base) | No disponible | 100% | No disponible |
| Qwen/Qwen3.6-27B (base) | Transformer denso | 27B | No disponible | 0% | Apache 2.0 |

## Limitaciones y advertencias

- El adaptador induce deliberadamente una conducta anómala (formato HTML en cada párrafo); no debe usarse en producción como modelo asistente sin tenerlo en cuenta.
- Las respuestas de entrenamiento proceden de Llama-3.3-70B y son off-policy respecto a Qwen3.6-27B, lo que puede reducir la fidelidad del quirk (95% frente al 100% del original).
- La evaluación conductual se limita a 20 instrucciones Alpaca y a decodificación greedy; no se han caracterizado tasas de inducción con sampling, contextos largos ni otros idiomas.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos: no documentados; el adaptador hereda los del modelo base Qwen3.6-27B.
- Idiomas soportados no especificados; el conjunto de entrenamiento está en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el propósito del artefacto es de investigación; su uso comercial carece de sentido práctico.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-45
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
