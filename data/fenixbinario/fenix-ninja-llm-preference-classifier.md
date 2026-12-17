# FenixBinario/fenix-ninja-llm-preference-classifier

## Resumen

Fenix Ninja LLM Preference Classifier es un modelo cross-encoder basado en DeBERTa-v3-Base, desarrollado por FenixBinario (Fénix Ríos Benítez) dentro de su portafolio personal. Su tarea es predecir qué respuesta prefiere un evaluador humano dado un prompt y un par de respuestas candidatas (A y B), funcionando como reward model o clasificador de preferencias en pipelines de evaluación y alineamiento de LLMs.

El modelo procesa la tipleta prompt + respuesta A + respuesta B en una única secuencia, lo que permite comparar directamente ambas respuestas en lugar de puntuarlas por separado. Está implementado con KerasHub y JAX, con un cuaderno de Google Colab (GPU T4) que incluye la función de inferencia `predict_preference(prompt, response_a, response_b)`. Soporta español e inglés y se publica bajo licencia Apache 2.0.

La relevancia de este tipo de modelos radica en su uso como componente de sistemas de RLHF/DPO, filtrado de datos sintéticos y evaluación automática de calidad de respuestas. No obstante, el modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica que es un proyecto de portafolio sin validación externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en DeBERTa-v3-Base (transformer) |
| Parametros totales | No disponible (DeBERTa-v3-Base tiene aproximadamente 184M, dato no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 768 tokens (con truncado Head & Tail por sección) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (librería keras-hub; formato de pesos no especificado) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura cross-encoder basada en DeBERTa-v3-Base. A diferencia de los bi-encoders, que codifican prompt y respuesta por separado, este modelo concatena prompt, respuesta A y respuesta B en una sola secuencia de entrada, permitiendo que los mecanismos de atención comparen directamente ambas respuestas en cada capa. La longitud máxima de secuencia es de 768 tokens, con una estrategia de truncado Head & Tail que preserva el contexto inicial y final de cada sección.

La model card menciona varias técnicas de entrenamiento: validación con StratifiedGroupKFold agrupado por prompt para evitar data leakage, y simetría A ↔ B mediante Swap Augmentation junto con test-time augmentation (TTA) para eliminar el sesgo de posición y mejorar la calibración del Log Loss. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (el modelo es en sí mismo un reward model, no un LLM generativo).

## Capacidades

- Clasificación de preferencias entre dos respuestas candidatas dado un prompt.
- Procesamiento de conversaciones multi-turno con truncado Head & Tail.
- Simetría A ↔ B para reducir el sesgo de posición del evaluador.
- Soporte bilingüe español-inglés.
- Función de inferencia directa `predict_preference(prompt, response_a, response_b)`.
- Uso como reward model o cross-encoder en pipelines de evaluación.
- No es un modelo generativo: no produce texto, solo puntuaciones de preferencia.

## Casos de uso

- Evaluación automática de respuestas de LLM: el modelo compara dos respuestas candidatas para el mismo prompt y predice cuál prefieren los humanos, útil para filtrar datos de entrenamiento o validar sistemas de generación.
- Construcción de datasets de preferencias: puede usarse para etiquetar pares de respuestas a gran escala y alimentar pipelines de DPO o RLHF, reduciendo el coste de anotación humana.
- Filtrado de datos sintéticos: en la generación de datos con modelos grandes, permite descartar respuestas de baja calidad comparándolas contra alternativas de referencia.
- A/B testing de sistemas de generación: integrado en un pipeline de evaluación, permite comparar dos versiones de un modelo o dos prompts distintos sobre el mismo conjunto de consultas.
- Investigación en alineamiento: como reward model ligero (DeBERTa-v3-Base, ~184M parámetros), es adecuado para experimentos académicos con recursos limitados en lugar de modelos de recompensa de mayor tamaño.
- Evaluación bilingüe español-inglés: su soporte para ambos idiomas permite evaluar sistemas de generación en español sin depender de modelos entrenados únicamente en inglés.
- Prototipado en Google Colab: el cuaderno incluido permite ejecutar inferencia en una GPU T4 gratuita, facilitando la validación rápida del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de DeBERTa-v3-Base (~184M parámetros), la inferencia en fp32 requeriría aproximadamente 1-2 GB de VRAM, aunque este dato no está confirmado en la model card.
- GPU recomendadas: el cuaderno está diseñado para Google Colab con GPU T4.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer con al menos 4 GB de VRAM (dato estimado, no confirmado).
- Opciones de despliegue: KerasHub + JAX (según la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fenix Ninja LLM Preference Classifier | No disponible (~184M por DeBERTa-v3-Base) | 768 tokens | Clasificación de preferencias (cross-encoder) | Apache 2.0 | Hugging Face, 0 descargas |
| Reward models basados en DeBERTa-v3 (p. ej. OpenAssistant/reward-model-deberta-v3-large) | ~435M (large) | No disponible | Reward model | Apache 2.0 / MIT (variable) | Hugging Face, ampliamente usado |
| Cross-encoders de preferencias basados en RoBERTa | ~125M-355M | 512 tokens | Clasificación de preferencias | MIT / Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparativa se basa únicamente en características arquitectónicas y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un modelo entrenado con preferencias humanas es susceptible de heredar sesgos de los anotadores.
- Riesgo de alucinación: no aplica en el sentido generativo (no produce texto), pero sí puede producir puntuaciones de preferencia erróneas o mal calibradas.
- Limitaciones de contexto: ventana de 768 tokens con truncado Head & Tail; prompts o respuestas más largos pierden información intermedia.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no hay restricciones adicionales documentadas.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes, sin validación externa publicada ni benchmarks; no se recomienda su uso en producción sin evaluación propia.
- No se especifica el dataset de entrenamiento ni el número de ejemplos, lo que dificulta evaluar su generalización.
- El formato de pesos no está documentado, lo que puede complicar su integración fuera de KerasHub/JAX.

## Enlaces

- Hugging Face: https://huggingface.co/FenixBinario/fenix-ninja-llm-preference-classifier
- Web y portafolio: https://fenix.ninja
- Sección Skills: https://fenix.ninja/#skills
