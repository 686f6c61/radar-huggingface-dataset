# mario-rc/emotional-rlaif-dpo-meta-llama-3-8b-instruct

## Resumen

El modelo `mario-rc/emotional-rlaif-dpo-meta-llama-3-8b-instruct` es un adaptador LoRA/PEFT entrenado sobre `meta-llama/Meta-Llama-3-8B-Instruct` mediante optimización directa de preferencias (DPO). Lo desarrolla el autor independiente mario-rc como parte de una familia de adaptadores orientados a alinear las respuestas del modelo con criterios de inteligencia emocional, usando un pipeline de RLAIF (aprendizaje por refuerzo a partir de retroalimentación generada por IA) sobre el dataset `mario-rc/aif-emotional-generation`.

El adaptador no es un modelo completo: pesa aproximadamente 0,2 GB y debe cargarse sobre el modelo base de 8.000 millones de parámetros, que conserva la arquitectura transformer decoder-only de Llama 3 con una ventana de contexto de 8.192 tokens. El entrenamiento se realizó con LLaMA-Factory y la plantilla de prompt `llama3`, y la alineación DPO se aplica sobre el subconjunto de preferencias anotadas del dataset.

Su relevancia es acotada y experimental: sirve para investigar cómo el ajuste fino con preferencias afecta al tono emocional de las respuestas de un modelo instructivo de 8B, y se publica junto a una batería de adaptadores equivalentes sobre Gemma 2, GLM-4, Llama 3.2 y Mistral. No incluye benchmarks publicados ni métricas de evaluación en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con adaptador LoRA/PEFT |
| Parametros totales | 8.000 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; las cuantizaciones del base no se declaran) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3 Community License (`llama3`) |
| Formato de pesos | Safetensors (adaptador PEFT); el base en safetensors |
| Libreria | `peft` |
| Metodo de alineacion | DPO sobre SFT previo con LLaMA-Factory |
| Plantilla de prompt | `llama3` |
| Dataset de entrenamiento | `mario-rc/aif-emotional-generation` (dialogues para SFT, aif_annotations para DPO) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Meta-Llama-3-8B-Instruct, un transformer decoder-only de 8B parámetros con atención causal estándar y 8.192 tokens de contexto. El ajuste se realiza mediante LoRA, lo que congela los pesos del base e introduce matrices de bajo rango entrenables, y la alineación final emplea DPO en lugar de PPO. El pipeline se organiza en dos fases: primero un ajuste supervisado (SFT) sobre el subconjunto `dialogues` del dataset, y después una fase DPO sobre el subconjunto `aif_annotations`, que contiene pares de preferencias generados en el marco de un pipeline RLAIF.

No se especifican en la información disponible el número de tokens de entrenamiento, el rango de LoRA, la tasa de aprendizaje, el número de épocas ni la composición detallada del dataset. Tampoco se documenta si se aplicaron técnicas adicionales como decodificación especulativa o atención lineal; el adaptador hereda las capacidades del base sin modificaciones arquitectónicas.

## Capacidades

- Generación de texto conversacional en inglés con el tono y estilo del modelo base Llama 3 8B Instruct.
- Alineación orientada a respuestas emocionalmente sensibles, entrenada con preferencias sintéticas del pipeline RLAIF del autor.
- Razonamiento general, código y matemáticas heredados del base, sin garantía de que el ajuste DPO los preserve íntegramente.
- Soporte de conversaciones multi-turno mediante la plantilla `llama3`.
- Capacidad de tool calling y function calling heredada del base Instruct, no verificada tras el ajuste.
- Capacidades multilingües limitadas: la model card declara únicamente inglés, aunque el base soporta más idiomas de forma no oficial.
- No incluye visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre alineación emocional: comparar las respuestas del adaptador con las del base Instruct para medir el efecto del DPO en el tono y la empatía percibida, usando el dataset de anotaciones como referencia.
- Evaluación de pipelines RLAIF: reproducir el flujo SFT + DPO del autor sobre otros modelos base y contrastar resultados con los adaptadores equivalentes publicados (Gemma 2, Mistral, GLM-4, Llama 3.2).
- Prototipado de asistentes conversacionales en inglés: desplegar el adaptador sobre el base para experimentar con respuestas de tono más cuidadoso en dominios de apoyo emocional, siempre con supervisión humana.
- Generación de diálogos sintéticos: producir conversaciones con carga emocional para aumentar datasets de entrenamiento o de evaluación en tareas de análisis de sentimiento y empatía.
- Estudio de degradación por ajuste fino: medir cuánto pierde el modelo en tareas de código o matemáticas tras el DPO, comparando contra el base con la misma plantilla `llama3`.
- Docencia y experimentación con PEFT: ejemplo práctico de carga de un adaptador LoRA con la librería `peft` y de evaluación cualitativa de preferencias en un modelo de 8B.

## Benchmarks y rendimiento

La model card declara un `model-index` con la entrada `dpo-meta-llama-3-8b-instruct` pero sin resultados (`results: []`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del base en fp16: aproximadamente 16 GB; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. El adaptador añade un consumo marginal (0,2 GB en disco).
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o RTX 4090 (24 GB, suficiente para el base en fp16 con margen ajustado).
- Cabe en GPU de consumo: RTX 4090 en fp16; RTX 3090/4080 y superiores en 8 bits; GTX 1660/RTX 3060 de 12 GB en 4 bits con contexto reducido.
- Opciones de despliegue: carga con `peft` + `transformers`, vLLM (fusión del adaptador con `--enable-lora`), TGI con soporte LoRA, llama.cpp/Ollama tras fusionar y convertir a GGUF. El adaptador no se distribuye en GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotional-rlaif-dpo-meta-llama-3-8b-instruct | 8B (adaptador LoRA) | 8.192 | DPO | Llama 3 | Hugging Face, 25 descargas |
| emotional-rlaif-ppo-meta-llama-3-8b-instruct | 8B (adaptador LoRA) | 8.192 | PPO | Llama 3 | Hugging Face |
| emotional-rlaif-dpo-mistral-7b-instruct-v0.3 | 7B (adaptador LoRA) | 32.768 (base Mistral v0.3) | DPO | Apache 2.0 (base) | Hugging Face |
| emotional-rlaif-dpo-gemma-2-9b-it | 9B (adaptador LoRA) | 8.192 (base Gemma 2) | DPO | Gemma Terms | Hugging Face |

La comparación directa con modelos de propósito general como Llama 3 8B Instruct o Mistral 7B Instruct no es posible en términos de rendimiento porque no hay benchmarks publicados para el adaptador. La alternativa más cercana dentro de la misma familia es la variante PPO sobre el mismo base, que comparte dataset y plantilla pero difiere en el algoritmo de alineación.

## Limitaciones y advertencias

- No se han publicado evaluaciones cuantitativas: no hay evidencia de que el adaptador mejore métricas objetivas de empatía, coherencia o seguridad frente al base.
- El dataset de preferencias es sintético (generado por IA en un pipeline RLAIF), lo que puede introducir sesgos del modelo anotador y artefactos de estilo repetitivos.
- Riesgo de alucinación heredado del base y potencialmente agravado por el ajuste DPO, que prioriza el tono sobre la factualidad.
- Soporte declarado únicamente en inglés; el rendimiento en castellano no está evaluado.
- Ventana de contexto de 8.192 tokens, inferior a la de modelos actuales con 32K o 128K.
- La licencia Llama 3 Community License impone restricciones: uso comercial permitido con condiciones, obligación de atribución y límite de 700 millones de usuarios mensuales para productos derivados, entre otras cláusulas que deben revisarse antes de producción.
- El adaptador requiere cargar el modelo base, cuyo acceso en Hugging Face está sujeto a aceptación de la licencia de Meta.
- Uso previsto exclusivamente de investigación y experimentación según el autor; no recomendado para producción sin una evaluación propia.
- El repositorio tiene 25 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-dpo-meta-llama-3-8b-instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Variante PPO sobre el mismo base: https://huggingface.co/mario-rc/emotional-rlaif-ppo-meta-llama-3-8b-instruct
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
