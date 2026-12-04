# BurnyCoder/ntrd-cups-pause-17

## Resumen

ntrd-cups-pause-17 es un adaptador de investigación publicado por BurnyCoder sobre el modelo base dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión de Qwen3 con 0,6 mil millones de parámetros. El adaptador combina dos mecanismos: filas de tokens aprendidas de forma selectiva (selective learned token rows) y adaptadores de atención de rango ocho, aplicados sobre un modelo de difusión de tokens enmascarados (masked diffusion language model, MDLM). El resultado es un checkpoint experimental orientado a estudiar si un ajuste de bajo rango puede modificar el comportamiento de razonamiento de un modelo de difusión pequeño.

El modelo se enmarca en una línea de trabajo sobre "novel tokens reasoning diffusion LLM", cuyo objetivo declarado es medir si la adición de tokens o filas aprendidas mejora la capacidad de resolver tareas de razonamiento simbólico en modelos de difusión. La tarea de evaluación es un problema de seguimiento de estado con cuatro vasos y permutaciones de bolas de colores (cups), un benchmark sintético de razonamiento multi-paso. El checkpoint se publica junto con código de investigación fijado a un commit concreto y un registro de experimento con predicciones en bruto.

La relevancia es metodológica más que práctica: los resultados publicados muestran que el adaptador no supera al modelo donante ni a una línea base aleatoria en la tarea evaluada (25,00 % en test-cups frente a 25,00 % del donante y 25,00 % aleatorio), con una diferencia de 0,00 puntos porcentuales y un intervalo de confianza del 95 % de 0,00 a 0,00. Se trata, por tanto, de un artefacto de reproducibilidad científica, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de tokens enmascarados (MDLM) sobre base Qwen3; adaptador con filas de tokens aprendidas y adaptadores de atención de rango 8 |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el autor indica que el archivo de adaptador requiere el cargador row-overlay del código de investigación) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B-diffusion-mdlm-v0.1, una adaptación de Qwen3-0.6B al paradigma de difusión de tokens enmascarados. En lugar de generar tokens de forma autorregresiva, un MDLM corrompe la secuencia con máscaras y aprende a reconstruirla de forma iterativa, lo que permite decodificación no secuencial y potencialmente paralela. Sobre esta base, el adaptador introduce filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho, es decir, matrices de bajo rango insertadas en los mecanismos de atención para modificar la representación sin reentrenar el modelo completo.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; la etiqueta de pipeline es "reinforcement-learning", pero no se especifica el algoritmo ni la recompensa. El adaptador se distribuye con un cargador específico (row-overlay loader) incluido en el repositorio de investigación fijado a un commit concreto, lo que implica que no es cargable directamente con transformers o vLLM sin ese código.

## Capacidades

- Generación de texto mediante decodificación por difusión de tokens enmascarados, no autorregresiva.
- Razonamiento simbólico multi-paso sobre tareas de seguimiento de estado (permutaciones de vasos y bolas).
- Ajuste de bajo rango sobre atención (rank-8) y filas de tokens aprendidas, orientado a modificar el comportamiento del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso general más allá de la tarea de evaluación.
- Capacidades multilingües no documentadas.
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint se usa con el comando `uv run novel-tokens solve --checkpoint BurnyCoder/ntrd-cups-pause-17` para replicar los resultados de la tabla de evaluación en la tarea cups.
- Estudio de adaptadores de bajo rango en modelos de difusión: sirve para analizar cómo afectan las filas de tokens aprendidas y los adaptadores rank-8 a la distribución de salida de un MDLM pequeño.
- Auditoría metodológica de resultados negativos: el registro de experimento con predicciones en bruto permite verificar el cálculo de intervalos de confianza y la comparación con el donante.
- Comparación de paradigmas de decodificación: útil para contrastar difusión de tokens frente a generación autorregresiva en tareas de razonamiento simbólico con modelos de 0,6B.
- Docencia sobre evaluación rigurosa: la tabla con problemas, porcentajes propios, del donante, aleatorios y directos, junto con intervalos de confianza, sirve como ejemplo de diseño de evaluación controlada.
- Desarrollo de cargadores personalizados: el requisito del row-overlay loader lo convierte en un caso de prueba para implementar cargadores de adaptadores no estándar en pipelines de investigación.

## Benchmarks y rendimiento

| Run | Evaluación | Problemas | Propio % | Donante % | Aleatorio % | Directo % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups-pause-17 | test-cups | 4096 | 25,00 | 25,00 | 25,00 | 25,05 | 0,00 | 0,00 a 0,00 |
| cups-pause-17 | valid-00000 | 128 | 22,66 | 22,66 | — | — | 0,00 | 0,00 a 0,00 |
| cups-pause-17 | valid-00512 | 128 | 28,91 | 28,91 | — | — | 0,00 | 0,00 a 0,00 |
| cups-pause-17 | valid-00768 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| cups-pause-17 | valid-01024 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos son los de la tarea sintética cups, donde el adaptador iguala exactamente al modelo donante y a la línea base aleatoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, un modelo de 0,6B en precisión de 16 bits ocupa aproximadamente 1,2 GB de pesos, pero el adaptador y el cargador personalizado pueden añadir requisitos no documentados.
- GPU recomendadas: no disponibles. Por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4060 o superiores, pero no se confirma compatibilidad con el cargador row-overlay.
- Cabe en GPU de consumo: probablemente sí por tamaño del modelo base, sin confirmación oficial.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el autor indica que debe ejecutarse desde el código de investigación fijado a un commit concreto mediante `uv run novel-tokens`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups-pause-17 | 0,6B (base) + adaptador | No disponible | Difusión MDLM + adaptadores rank-8 | Apache 2.0 | Hugging Face, requiere código de investigación |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6B | No disponible | Difusión MDLM sobre Qwen3 | No disponible | Hugging Face |
| Qwen3-0.6B (autorregresivo) | 0,6B | No disponible | Transformer autorregresivo | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, salvo la igualdad exacta entre ntrd-cups-pause-17 y su donante en la tarea cups.

## Limitaciones y advertencias

- Resultados negativos: el adaptador no mejora al modelo donante ni a la línea base aleatoria en la tarea evaluada (25,00 % en test-cups, diferencia de 0,00 pp con IC 95 % de 0,00 a 0,00).
- Tarea de evaluación muy restringida: un único benchmark sintético de seguimiento de vasos, sin datos de capacidades generales.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial del artefacto, pero el modelo base y el código de investigación pueden tener condiciones propias no detalladas.
- Dependencia de código fijado a un commit: el adaptador requiere el row-overlay loader del repositorio, lo que dificulta su integración en producción y su mantenimiento a largo plazo.
- Repositorio de 0,0 GB y cero descargas: no hay evidencia de validación por terceros.
- No apto para producción: es un artefacto de investigación con resultados no concluyentes.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-pause-17
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/10bef8e74c8adcf7cc653d1a98536e8cc3468fab
- Registro del experimento: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-pause-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
