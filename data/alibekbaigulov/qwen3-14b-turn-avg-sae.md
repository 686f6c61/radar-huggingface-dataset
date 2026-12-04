# alibekbaigulov/qwen3-14b-turn-avg-sae

## Resumen

El modelo `alibekbaigulov/qwen3-14b-turn-avg-sae` no es un modelo de lenguaje generativo, sino un conjunto de autoencoders dispersos (SAE, *sparse autoencoders*) entrenados sobre los estados internos del modelo `Qwen/Qwen3-14B`. En concreto, se trata de SAE de tipo BatchTopK que aprenden a descomponer la media del estado del flujo residual (*residual stream*) correspondiente a cada respuesta del asistente, calculada sobre el conjunto de datos LMSYS-Chat-1M. Se entrenaron dos capas distintas: la 20 y la 30 (contando desde 0, de un total de 40 bloques del transformer subyacente).

El autor, `alibekbaigulov`, los presenta como los equivalentes para Qwen3-14B de sus SAE previos para Qwen2.5-7B-Instruct. La utilidad principal es la interpretabilidad mecanicista: permiten analizar qué direcciones del espacio de activaciones se activan de forma dispersa al generar respuestas, facilitando auditorías de comportamiento, detección de rasgos latentes y estudio de sesgos o alucinaciones en el modelo base.

La relevancia actual radica en que los SAE se han consolidado como una herramienta estándar para descomponer representaciones internas de LLM en características interpretables. Este repositorio aporta pesos entrenados con un protocolo reproducible (k=128, batch 256, learning rate 1e-4 con warm-up y decaimiento lineal) y métricas de salud (*health*) sobre conjuntos de validación, lo que lo hace útil para investigadores que quieran auditar Qwen3-14B sin entrenar sus propios SAE desde cero. El tamaño del repositorio es de 24,9 GB, coherente con múltiples ejecuciones y checkpoints intermedios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder BatchTopK sobre estados del flujo residual de Qwen3-14B |
| Parámetros totales | No disponible (depende de la ejecución; 32.768 características por capa) |
| Parámetros activos | k = 128 características activas por respuesta (BatchTopK) |
| Longitud de contexto | No aplica (opera sobre medias de estado por respuesta, no sobre secuencias) |
| Tipos de cuantización | No disponible (pesos en `sae.pt`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | No disponible (heredados del dataset LMSYS-Chat-1M, multilingüe pero no especificado) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | PyTorch (`sae.pt`), configuración en `config.json`, estadísticas en `health.json`, `features_*.npz` |

## Arquitectura y entrenamiento

Cada SAE es un autoencoder con cuello de botella disperso de tipo BatchTopK: codifica la media del estado residual de una respuesta en un vector de 32.768 dimensiones y retiene únicamente las k=128 activaciones mayores por lote, forzando dispersión. Se entrenaron dos configuraciones por capa (L20 y L30): `w32768-e3` (3 pasadas sobre los datos, con checkpoints tras 1, 2 y 3 pasadas) y `w32768-e50` (50 pasadas, con checkpoints en 3, 10, 20, 30, 40 y 50). Ambas usan batch 256, learning rate 1e-4 con 1.000 pasos de warm-up y decaimiento lineal en el último 20% de los pasos, semilla 0.

Los datos de entrenamiento provienen del dataset `alibekbaigulov/qwen3-14b-L20-L30-turn-acts` (split `train`, rol `assistant`), que contiene las medias de estado por respuesta extraídas de LMSYS-Chat-1M. La innovación metodológica clave es promediar el estado residual a lo largo de toda la respuesta del asistente en lugar de usar activaciones por token, lo que produce características a nivel de turno conversacional. El repositorio incluye métricas de salud sobre dos conjuntos de validación (`lmsys_holdout` y `own_answers_val`), con varianza explicada, número de características activas por respuesta, frecuencias de disparo y direcciones casi duplicadas.

## Capacidades

- Descomposición interpretable de representaciones internas de Qwen3-14B en 32.768 características dispersas.
- Análisis de características a nivel de respuesta completa (turno), no por token.
- Evaluación de salud del diccionario: varianza explicada, características muertas, duplicados.
- Soporte para comparar dos capas (L20 y L30) y múltiples checkpoints de entrenamiento.
- Carga programática mediante la clase `BatchTopKSAE` del paquete `context_answer_sae`.
- No genera texto ni realiza inferencia lingüística: es una herramienta de análisis.
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo.

## Casos de uso

- Auditoría de interpretabilidad: cargar `L30/w32768-e50` y codificar las medias de estado de respuestas de Qwen3-14B para identificar qué características se activan en respuestas tóxicas, sesgadas o alucinadas, y correlacionarlas con categorías del dataset.
- Detección de rasgos latentes: usar las frecuencias de disparo de `features_*.npz` para localizar características raras o muertas y estudiar qué conceptos no están representados en el modelo base.
- Comparación entre capas: codificar las mismas respuestas en L20 y L30 para analizar cómo evoluciona la representación de un concepto a lo largo de la profundidad del transformer.
- Estudio de sesgos: aplicar los SAE sobre respuestas de distintos idiomas o dominios de LMSYS-Chat-1M para medir si ciertas características se activan de forma diferencial.
- Validación de metodologías de SAE: usar los checkpoints intermedios (`epoch-NN`) para estudiar la dinámica de entrenamiento y la estabilidad del diccionario a lo largo de las pasadas.
- Investigación en seguridad de LLM: integrar las características en pipelines de monitorización para detectar activaciones anómalas asociadas a comportamientos no deseados antes de desplegar Qwen3-14B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye métricas de salud del SAE (varianza explicada, características activas, frecuencias de disparo) en `health.json`, pero no resultados comparativos de rendimiento en tareas estándar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos de una ejecución con 32.768 características ocupan varios GB; el repositorio completo son 24,9 GB, pero cargar una sola ejecución requiere menos. No se especifica cifra exacta.
- GPU recomendadas: cualquier GPU con suficiente VRAM para cargar el diccionario y los estados de entrada; una RTX 4090 (24 GB) o A100/H100 son adecuadas para cargar una ejecución completa y procesar lotes de respuestas.
- Cabe en GPU de consumo: probablemente sí para una sola ejecución, dado que el SAE es mucho menor que el modelo base; no confirmado en la información.
- Opciones de despliegue: carga vía `context_answer_sae.turn_averaged_sae.sae.BatchTopKSAE` en PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un SAE).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Capas | Características | k | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alibekbaigulov/qwen3-14b-turn-avg-sae` | Qwen3-14B | 20, 30 | 32.768 | 128 | other | Hugging Face |
| `alibekbaigulov/qwen2.5-7b-it-L19-turn-avg-sae` | Qwen2.5-7B-Instruct | 19 | No disponible | No disponible | No disponible | Hugging Face |
| SAE de Anthropic (Gemma) | Gemma | Varias | Millones | Variable | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos SAE en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo codifica estados internos.
- La licencia es "other" y no se detallan los términos exactos; verificar antes de uso comercial.
- Entrenado únicamente sobre respuestas del asistente de LMSYS-Chat-1M; puede no generalizar a otros dominios o estilos.
- Las medias de estado por respuesta pierden información posicional y de orden dentro de la respuesta.
- Riesgo de características muertas o casi duplicadas, documentado en `health.json`; interpretar con cautela.
- No hay información sobre sesgos específicos ni sobre cobertura multilingüe.
- Depende del paquete `context_answer_sae` y de la versión exacta de Qwen3-14B para reproducibilidad.
- El repositorio incluye múltiples checkpoints y logs; el tamaño de 24,9 GB puede ser elevado para entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/alibekbaigulov/qwen3-14b-turn-avg-sae
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de activaciones: https://huggingface.co/datasets/alibekbaigulov/qwen3-14b-L20-L30-turn-acts
- Dataset de respuestas propias: https://huggingface.co/datasets/alibekbaigulov/qwen3-14b-ctx-ans-cache
- SAE previo para Qwen2.5-7B: https://huggingface.co/alibekbaigulov/qwen2.5-7b-it-L19-turn-avg-sae
- Repositorio de código `context-answer-sae`: no disponible como enlace directo en la información proporcionada.
