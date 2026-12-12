# dhanesh-hf/Jarvis-Titan-M4-GRPO-Final

## Resumen

J.A.R.V.I.S. Titan 14.8B MoE-M4 (GRPO-Final) es un modelo de lenguaje autoregresivo orientado a razonamiento, desarrollado por el usuario `dhanesh-hf`. Combina una arquitectura transformer con mezcla de expertos (MoE) dispersa con un mecanismo de memoria neuronal recurrente siempre activo, inspirado en el paradigma Titans. Parte del checkpoint base `dhanesh-hf/Jarvis-Titan-M4-Activated` y se ha ajustado mediante Group Relative Policy Optimization (GRPO) sin crítico, con recompensas verificables (RLVR), sobre hardware Google Cloud TPU v5e-8.

El modelo declara 14.800 millones de parámetros totales con aproximadamente 3.800 millones activos por token, gracias a un experto compartido dedicado más top-2 de 8 expertos enrutados por bloque MoE. Su contexto nativo es de 32.768 tokens, complementado con persistencia de estado neuronal recurrente a través de siete puntos de control de memoria intercalados en la red. Incluye una cabeza auxiliar de predicción multi-token (MTP, k=2) para decodificación especulativa.

Es relevante ahora porque representa un intento de aplicar el paradigma de memoria recurrente de Titans a un transformer MoE de escala media y de publicar el resultado de un ciclo completo de RL con recompensas verificables (curriculum RLVR, pass@8 del 93,57 % en descubrimiento de soluciones verificadas). No obstante, el entrenamiento está declarado como incompleto (53,5 % del curriculum, paso 2.275 de 4.250), la licencia es propietaria de investigación y el repositorio ocupa 1.364 GB, lo que limita seriamente su uso práctico fuera de entornos de investigación con infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con memoria neuronal recurrente (Titans), 28 capas, puentes de memoria en 7 puntos, gate adaptativo MAG-3 |
| Parametros totales | 14,8 mil millones |
| Parametros activos | ~3,8 mil millones por token (1 experto compartido + top-2 de 8 expertos enrutados por bloque MoE) |
| Longitud de contexto | 32.768 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | jtrl-v1.0 (propietaria, solo investigacion; licencia "other" en Hugging Face) |
| Formato de pesos | no disponible (repositorio de 1.364,1 GB; libreria transformers) |

## Arquitectura y entrenamiento

El backbone es un transformer de 28 capas con enrutamiento MoE disperso: cada bloque MoE activa un experto compartido dedicado y los dos mejores de ocho expertos enrutados, lo que da lugar a los ~3,8B parámetros activos por token sobre un total de 14,8B. La innovación principal es la integración de capas de "puente de memoria" en siete puntos estratégicos que combinan atención de ventana deslizante local, una caché de tokens salientes y memoria neuronal recurrente persistente. El gate MAG-3 adapta el enrutamiento según la longitud de la secuencia, transitando de forma gradual desde el procesamiento sintáctico local hacia el estado recurrente de largo alcance. Además, incorpora una cabeza de predicción multi-token (MTP, k=2) para decodificación especulativa.

El post-entrenamiento se realizó con GRPO sin crítico y RLVR: K=8 rollouts paralelos por prompt, puntuados por sandboxes deterministas aislados (métricas declaradas: pass@1, pass@8, equivalencia SymPy y pytest en sandbox). El entrenamiento se ejecutó en Google Cloud TPU v5e-8 y el curriculum RLVR se completó hasta el 53,5 % (paso 2.275 de 4.250). La estabilidad de política medida por divergencia KL se declara en 0,0086, por debajo del objetivo de 0,02. El dataset de entrenamiento es el curriculum personalizado `custom/jarvis-titan-m4-rlvr-curriculum`. No se especifican en la información disponible el número total de tokens de preentrenamiento ni la composición del corpus base.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Razonamiento multi-paso orientado a matemáticas y código, reforzado mediante RLVR con verificación simbólica (SymPy) y ejecución de tests (pytest en sandbox).
- Exploración de soluciones: el autor reporta pass@8 del 93,57 % en descubrimiento de soluciones verificadas durante el entrenamiento.
- Memoria de largo alcance mediante estado neuronal recurrente, pensada para derivaciones matemáticas y de código extensas.
- Decodificación especulativa mediante cabeza MTP (k=2) para acelerar la generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente más allá del razonamiento verificado en sandbox.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: memoria neuronal recurrente, test-time training (etiqueta), etiquetas think (según los tags de razonamiento del modelo).
- Visión y audio: no disponibles.

## Casos de uso

- Investigación en arquitecturas de memoria recurrente: el modelo sirve como referencia reproducible para estudiar cómo interactúan las capas de memoria neuronal con la atención de ventana deslizante en tareas de razonamiento largo; su contexto de 32.768 tokens y sus siete puentes de memoria permiten analizar la degradación de dependencias a larga distancia.
- Generación y verificación de código en entornos de investigación: el ajuste con RLVR y pytest en sandbox lo hace adecuado para experimentos de síntesis de código con validación automática, integrado en pipelines de evaluación con ejecución aislada.
- Razonamiento matemático con verificación simbólica: útil en experimentos de resolución de problemas donde la recompensa se calcula por equivalencia SymPy, por ejemplo en la evaluación de técnicas de RL con recompensas verificables.
- Estudio de decodificación especulativa: la cabeza MTP (k=2) permite medir el impacto de la predicción multi-token en latencia y throughput frente a decodificación autoregresiva estándar.
- Evaluación de estabilidad de políticas RL: con una KL declarada de 0,0086, el checkpoint es un caso de estudio para analizar la convergencia de GRPO sin crítico en modelos MoE.
- Reproducción de curriculums RLVR: el dataset `custom/jarvis-titan-m4-rlvr-curriculum` y las métricas declaradas permiten reproducir o extender experimentos de entrenamiento por etapas, aunque el curriculum está incompleto al 53,5 %.
- Benchmarking de arquitecturas híbridas: comparación de un transformer MoE con memoria recurrente frente a transformers densos en tareas de razonamiento de contexto largo, siempre en el ámbito de investigación.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Pass@8 (exploración, soluciones verificadas) | 93,57 % | Durante el entrenamiento RLVR |
| Divergencia KL de política | 0,0086 | Objetivo < 0,0200; convergido |
| Cobertura del curriculum | 53,5 % | Paso 2.275 de 4.250 en TPU v5e-8 |
| Throughput de entrenamiento | 240–450 tokens/s | Agregado en 8 núcleos TPU v5e-8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores corresponden al proceso de entrenamiento y no a evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 14,8B parámetros totales, en precisión de 16 bits los pesos ocuparían aproximadamente 29,6 GB, y en 8 bits unos 14,8 GB; estas estimaciones son cálculos derivados del tamaño, no datos publicados.
- El repositorio completo ocupa 1.364,1 GB, lo que sugiere la presencia de múltiples checkpoints o estados de entrenamiento además de los pesos finales.
- GPU recomendadas: no disponible. El autor documenta entrenamiento en Google Cloud TPU v5e-8; no se especifican GPU para inferencia.
- Compatibilidad con GPU de consumo: no confirmada. Si existieran pesos en cuantización de 8 o 4 bits, un modelo de 14,8B podría caber en GPUs de consumo con 16–24 GB de VRAM, pero no hay artefactos de cuantización publicados en la información disponible.
- Opciones de despliegue: la model card indica compatibilidad con endpoints y la librería transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput de inferencia: no disponibles. Solo se declara throughput de entrenamiento de 240–450 tokens/s en 8 núcleos TPU v5e-8.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| J.A.R.V.I.S. Titan 14.8B MoE-M4 (GRPO-Final) | 14,8B / ~3,8B | 32.768 tokens | jtrl-v1.0 (propietaria, solo investigación) | Hugging Face, repo de 1.364,1 GB |
| Modelos MoE de escala similar (p. ej. familia Mixtral o Qwen MoE) | no disponible en la información | no disponible | no disponible | no disponible |
| Transformers densos de ~14B (p. ej. familia Qwen o Llama de 13–14B) | no disponible en la información | no disponible | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables en la información proporcionada; la comparación cuantitativa de rendimiento, contexto y licencia queda como no disponible.

## Limitaciones y advertencias

- Entrenamiento incompleto: el curriculum RLVR solo alcanzó el 53,5 % (paso 2.275 de 4.250), por lo que el modelo no representa el estado final previsto por el autor.
- Licencia propietaria jtrl-v1.0 orientada a investigación: restringe el uso comercial y exige revisar el archivo LICENSE antes de cualquier despliegue.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones independientes de factualidad ni benchmarks estándar.
- Contexto limitado a 32.768 tokens; el estado neuronal recurrente mitiga pero no elimina la pérdida de dependencias en secuencias muy largas.
- Tamaño del repositorio (1.364,1 GB) y ausencia de cuantizaciones publicadas: difícil de desplegar en infraestructura convencional.
- Sin datos de sesgos conocidos, seguridad o robustez publicados por el autor.
- Métricas de entrenamiento (pass@8, KL) autodeclaradas y no verificadas de forma independiente.
- Uso en producción desaconsejado sin evaluación propia: licencia restrictiva, entrenamiento parcial y falta de documentación de tool calling o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhanesh-hf/Jarvis-Titan-M4-GRPO-Final
- Modelo base: https://huggingface.co/dhanesh-hf/Jarvis-Titan-M4-Activated
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/dhanesh-hf/Jarvis-Titan-M4-GRPO-Final/blob/main/LICENSE
- Google Cloud TPU: https://cloud.google.com/tpu
