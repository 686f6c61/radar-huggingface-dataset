# anugrah55/spatialgym-qwen3.5-4b-grpo-v5d

## Resumen

spatialgym-qwen3.5-4b-grpo-v5d es un ajuste fino del modelo Qwen/Qwen3.5-4B publicado por el usuario anugrah55 en Hugging Face. El modelo se ha entrenado mediante GRPO (Group Relative Policy Optimization), la técnica de aprendizaje por refuerzo introducida en DeepSeekMath, utilizando la librería TRL de Hugging Face. El nombre sugiere un entrenamiento orientado a tareas de razonamiento espacial dentro de un entorno denominado SpatialGym, aunque la model card no documenta la composición del dataset ni el objetivo concreto del ajuste.

Se trata de un modelo derivado de un transformer denso de 4.000 millones de parámetros, del que se desconoce la longitud de contexto efectiva tras el ajuste. El repositorio ocupa 0,4 GB en formato safetensors, un tamaño inferior al esperado para pesos completos en precisión nativa, lo que apunta a una publicación parcial o a pesos en precisión reducida; no se especifica cuál.

La relevancia de esta ficha es limitada: el modelo no registra descargas ni interacciones, no publica resultados de evaluación y su licencia es "all rights reserved", lo que restringe su uso comercial y su redistribución. Resulta útil únicamente como referencia de un experimento de ajuste con GRPO sobre la familia Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4 000 millones (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | all-rights-reserved (otros terminos); modelo base Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros. Sobre esa base se aplicó un ajuste fino con GRPO, un algoritmo de optimización de política que estima la ventaja relativa de las respuestas dentro de un grupo de muestras generadas para la misma consulta, eliminando la necesidad de un modelo crítico separado. La model card únicamente confirma el uso de TRL 1.19.0, Transformers 5.22.2, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.3.

No se documentan el número de tokens de entrenamiento, la composición del dataset, la existencia de fases previas de SFT o DPO, ni hiperparámetros como la tasa de aprendizaje, el tamaño de grupo de GRPO o la función de recompensa empleada. Tampoco se describe ninguna innovación arquitectónica adicional: el ajuste afecta únicamente a los pesos del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B.
- Razonamiento y matemáticas, presumiblemente reforzados por el entrenamiento con GRPO, aunque no se aportan evidencias cuantitativas.
- Razonamiento espacial, según sugiere el nombre del modelo y del entorno SpatialGym; no documentado en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Experimentación académica con GRPO: el modelo sirve como ejemplo reproducible de ajuste por refuerzo sobre un transformer de 4B con TRL, útil para investigadores que quieran replicar la configuración de entrenamiento.
- Evaluación de razonamiento espacial: si el ajuste se orientó a tareas de geometría o navegación, podría emplearse en pruebas controladas de razonamiento espacial, siempre que se valide antes su rendimiento real.
- Prototipado de asistentes conversacionales de bajo coste: con 4B de parámetros, el modelo puede ejecutarse en una GPU de consumo para demos internas de generación de texto.
- Generación de texto en investigación de alineación: útil para comparar respuestas antes y después del ajuste con GRPO frente al modelo base.
- Base para nuevos ajustes: al compartir arquitectura con Qwen3.5-4B, puede servir de punto de partida para experimentos propios, siempre que se respete la licencia.
- Docencia y formación: adecuado para ilustrar el flujo completo de entrenamiento con TRL y GRPO en cursos de aprendizaje por refuerzo aplicado a LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB para los pesos, más memoria para caché KV y activaciones.
- VRAM estimada en cuantización de 8 bits: en torno a 5 GB; en 4 bits, en torno a 3 GB (estimaciones teóricas, no verificadas con este modelo).
- GPU recomendadas: A100 o H100 para despliegues con concurrencia; RTX 4090, RTX 4080 o RTX 3090 para uso individual en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16, y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: transformers (soporte confirmado por la model card), vLLM y TGI previsiblemente compatibles por herencia del modelo base; llama.cpp y Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| spatialgym-qwen3.5-4b-grpo-v5d | 4B | no disponible | all-rights-reserved | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3B | 32 768 tokens | Apache-2.0 | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct | 3B | 128 000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |

La comparación con alternativas consolidadas favorece claramente a los modelos base y a las variantes oficiales: ofrecen licencias permisivas, contexto documentado y evaluaciones públicas, ausentes en este ajuste.

## Limitaciones y advertencias

- Licencia all-rights-reserved: prohíbe copiar, reutilizar, redistribuir o entrenar sobre los pesos sin permiso escrito del autor; no apta para uso comercial sin acuerdo explícito.
- Ausencia total de datos de evaluación: no hay benchmarks, por lo que no puede afirmarse ninguna mejora respecto al modelo base.
- Dataset y procedimiento de entrenamiento no documentados: se desconoce qué tareas refuerza el GRPO y con qué función de recompensa.
- Riesgo de alucinación: inherente a los modelos de 4B y no mitigado de forma documentada.
- Idiomas y contexto no especificados: no se puede garantizar un comportamiento multilingüe ni una ventana de contexto concreta.
- Tamaño del repositorio (0,4 GB) inferior al esperado para 4B parámetros en fp16: conviene verificar la integridad y precisión de los pesos antes de usarlos.
- Sin descargas ni validación comunitaria: no existe evidencia externa de su funcionamiento.
- Posible sobreajuste al entorno SpatialGym: el ajuste por refuerzo puede degradar capacidades generales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anugrah55/spatialgym-qwen3.5-4b-grpo-v5d
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
- Licencia del modelo: https://github.com/anugrah55/spatialgym/blob/main/LICENSE
