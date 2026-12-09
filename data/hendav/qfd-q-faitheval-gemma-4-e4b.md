# HenDav/qfd-q-faitheval-gemma-4-e4b

## Resumen

QFD Q head para FaithEval sobre Gemma 4 E4B es un adaptador de decodificación, no un modelo de lenguaje completo. Lo publica Hen Davidov (usuario HenDav) como parte del trabajo Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths (arXiv:2612.11172). Se trata de una única matriz de 2560 × 2560 parámetros (6.553.600 en total) que estima, en cada paso de decodificación, la probabilidad de que el token candidato conduzca a una generación fiel al contexto, y filtra los candidatos por debajo de un umbral calibrado.

El problema que resuelve es la infidelidad contextual en tareas de lectura comprensiva: contextos contrafactuales, inconsistentes o sin respuesta. En lugar de reentrenar el modelo base, QFD aplica la matriz sobre el estado oculto de la última capa y lo pasa por la LM head congelada del propio Gemma 4 E4B, obteniendo una puntuación Q para cada token candidato en una sola pasada. El modelo base sobre el que opera es google/gemma-4-E4B-it (revisión ee0ef6023621).

Es relevante porque demuestra una vía de alineación en tiempo de inferencia que no toca los pesos del modelo y que, según la model card, mejora la tasa de éxito en FaithEval de 0.818 (base) a 0.851 en el nivel α = 0.85, con una AUC de validación de 0.960 para predecir fallos. El repositorio tiene 32 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0.0 GB (solo contiene la matriz y el config).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Matriz de estimación Q (2560 × 2560) aplicada sobre el estado oculto de la última capa del modelo base; no es un transformer independiente |
| Parámetros totales | 6.553.600 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base google/gemma-4-E4B-it) |
| Tipos de cuantización | no disponible (pesos en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | MIT (la matriz); el modelo base se rige por su propia licencia |
| Formato de pesos | safetensors (un único tensor `weight`) más `config.json` |

## Arquitectura y entrenamiento

El adaptador es una matriz M de 2560 × 2560 que se aplica al estado oculto h de la última capa del modelo base y se pasa por la LM head congelada de Gemma 4 E4B: Q̂(s, ·) = 1 − σ(W_LM · M · h). Esta formulación puntúa todos los tokens candidatos en una sola pasada y se integra en el bucle de decodificación de la librería value-steer. No modifica los pesos del modelo base ni añade capas transformer; es un módulo de filtrado que actúa sobre la distribución de muestreo.

El entrenamiento usa rollouts del modelo base sobre los prompts de entrenamiento de la tarea (8 por prompt; 2 por prompt en validación), etiquetados según el criterio de éxito de FaithEval. El objetivo es entropía cruzada binaria entre el logit de cada token muestreado y la etiqueta de fallo de la generación (media sobre los tokens de una generación y luego sobre el batch). Se optimiza durante un máximo de 30 épocas, con learning rate 0.0001, 1000 pasos de warm-up, batch de 16 generaciones, early stopping con paciencia 3 y semilla 0. La calibración usa la cuantil conformal de la probabilidad máxima de fallo por generación sobre las generaciones exitosas de validación del modelo base (766 de 946). La AUC de validación de la probabilidad máxima de fallo para predecir fallo es 0.960.

## Capacidades

- Filtrado de decodificación para fidelidad contextual en tareas de lectura comprensiva (FaithEval: contextos contrafactuales, inconsistentes y sin respuesta).
- Estimación de la probabilidad de fallo por token candidato en una sola pasada mediante la matriz Q y la LM head congelada.
- Integración con el bucle de generación de la librería value-steer mediante `QHead`, `make_engine` y `generate`.
- Niveles de calibración α (0.05, 0.25, 0.45, 0.65, 0.85) que controlan la fracción de generaciones exitosas del modelo base que QFD puede no retener.
- Compatible con la configuración de muestreo del modelo base: temperatura 1, top-k 64, top-p 0.95, razonamiento activado.
- No aporta capacidades nuevas de generación, visión, audio, tool calling ni agentes por sí mismo: hereda las del modelo base google/gemma-4-E4B-it.
- Multilingüismo: no disponible en la información proporcionada (depende del modelo base).

## Casos de uso

- Respuesta sobre documentos con contextos contradictorios: QFD filtra los tokens que conducen a respuestas que ignoran el contexto y favorece la opción que el contexto respalda, útil en sistemas de question answering sobre corpus con información inconsistente.
- Detección de preguntas sin respuesta: en escenarios de atención al cliente o búsqueda documental, el nivel α permite calibrar la tendencia a abstenerse cuando el contexto no contiene la respuesta, reduciendo respuestas inventadas.
- Auditoría de fidelidad en pipelines RAG: se puede ejecutar QFD como capa de control sobre las respuestas del modelo base para medir y reducir la tasa de infidelidad contextual antes de publicar resultados.
- Investigación en alineación en tiempo de inferencia: el adaptador sirve como referencia reproducible para comparar QFD con otras técnicas de filtrado o guiado de decodificación sobre el mismo modelo base.
- Evaluación comparativa de decodificación: al exponer los niveles α y la fracción de éxitos retenidos, permite estudiar el compromiso entre ganancia de fidelidad y pérdida de diversidad en las generaciones.
- Despliegue de bajo coste: al ser una matriz de 6.5M de parámetros, se puede cargar junto al modelo base en entornos con recursos limitados sin reentrenar ni duplicar pesos, siempre que se use la librería value-steer.
- Control de calidad en generación de resúmenes sobre fuentes contradictorias: el filtro penaliza tokens que llevan a resúmenes no respaldados por el contexto, aunque la tarea concreta evaluada en el paper es FaithEval.

## Benchmarks y rendimiento

Resultados en FaithEval para google/gemma-4-E4B-it (revisión ee0ef6023621). Tasa de éxito del modelo base: 0.818.

| α | Umbral de fallo | c sobre Q̂ | Tasa de éxito QFD | Ganancia sobre base | Fracción de éxitos base retenidos |
|---|---|---|---|---|---|
| 0.05 | 0.998420 | 0.001580 | 0.828 | +0.009 | 0.972 |
| 0.25 | 0.973460 | 0.026540 | 0.829 | +0.011 | 0.859 |
| 0.45 | 0.894509 | 0.105491 | 0.837 | +0.018 | 0.702 |
| 0.65 | 0.737276 | 0.262724 | 0.839 | +0.021 | 0.535 |
| 0.85 | 0.000006 | 0.999994 | 0.851 | +0.033 | 0.172 |

AUC de validación de la probabilidad máxima de fallo para predecir fallo: 0.960. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador por separado; depende del modelo base google/gemma-4-E4B-it. La matriz añade 6.553.600 parámetros (aproximadamente 26 MB en fp32 o 13 MB en fp16).
- GPU recomendadas: no disponibles en la información proporcionada; vienen determinadas por el modelo base.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; depende del modelo base y de su cuantización.
- Opciones de despliegue: la librería value-steer (con `QHead`, `make_engine` y `generate`) sobre el modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. El paper indica que Q̂ puntúa todos los candidatos en una sola pasada, lo que sugiere un coste adicional bajo frente a la decodificación estándar, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores de filtrado de decodificación ni con modelos de fidelidad contextual comparables.

## Limitaciones y advertencias

- El adaptador está calibrado específicamente para la configuración de muestreo del modelo base (temperatura 1, top-k 64, top-p 0.95, razonamiento activado); usar otra configuración invalida los umbrales.
- Solo se ha entrenado y evaluado en FaithEval; no hay evidencia de que generalice a otras tareas de fidelidad o a otros dominios.
- La ganancia absoluta es modesta: +0.033 en el nivel α = 0.85, con solo el 17.2 % de los éxitos del modelo base retenidos; en α = 0.05 la ganancia es +0.009.
- No modifica los pesos del modelo base, por lo que no corrige sesgos ni alucinaciones fuera del criterio de éxito de FaithEval.
- La licencia MIT cubre únicamente la matriz; el uso requiere el modelo base google/gemma-4-E4B-it, sujeto a su propia licencia y términos de uso.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos del adaptador.
- El repositorio tiene un uso muy bajo (32 descargas, 0 likes) y no se documentan validaciones independientes.
- La integración depende de la librería value-steer y del formato de repositorio descrito en `docs/qfd_hub_format.md`; no hay soporte documentado para otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenDav/qfd-q-faitheval-gemma-4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper (arXiv): https://arxiv.org/abs/2612.11172
- Página del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog post: https://hendavidov.com/qfd/
- Librería value-steer: https://github.com/HenDav/value-steer
- Repositorio de experimentos del paper: https://github.com/HenDav/qfd
