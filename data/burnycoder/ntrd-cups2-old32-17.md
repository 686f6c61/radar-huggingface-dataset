# BurnyCoder/ntrd-cups2-old32-17

## Resumen

ntrd-cups2-old32-17 es un checkpoint de investigación publicado por BurnyCoder dentro de un estudio sobre razonamiento en modelos de difusión de lenguaje. No se trata de un modelo de propósito general, sino de un adaptador (filas de tokens aprendidas selectivamente y adaptadores de atención de rango ocho) montado sobre el modelo base dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión enmascarada de Qwen3 de 0,6 mil millones de parámetros. El modelo se distribuye bajo licencia Apache 2.0 y su pipeline declarado en Hugging Face es reinforcement-learning.

El problema que aborda es experimental: evaluar si la inyección de filas de tokens y adaptadores de atención de bajo rango mejora el rendimiento en una tarea sintética de seguimiento de estado (el problema de los "cuatro vasos" con bolas de colores y permutaciones de posiciones). Los resultados publicados en la model card muestran diferencias de 0,00 puntos porcentuales entre el modelo adaptado ("own") y el donante ("donor") en todos los conjuntos de evaluación, lo que sugiere que el adaptador no aporta mejora medible en esta configuración concreta.

Es relevante ahora únicamente como artefacto de reproducibilidad de un estudio de investigación sobre adaptación selectiva de tokens en modelos de difusión, no como modelo desplegable en producción. El repositorio ocupa 0,0 GB según Hugging Face, lo que indica que los pesos reales pueden no estar alojados o son de tamaño mínimo, y requiere un loader específico del estudio para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión enmascarada (masked diffusion) sobre transformer Qwen3; adaptador con filas de tokens selectivas y adaptadores de atención de rango 8 |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (requiere loader propio del estudio, no safetensors/GGUF estándar) |

## Arquitectura y entrenamiento

El modelo base es una variante de difusión enmascarada de Qwen3-0.6B, es decir, un transformer de 0,6 mil millones de parámetros adaptado para generación por difusión de tokens enmascarados en lugar de decodificación autorregresiva. Sobre esta base, el checkpoint añade dos componentes: filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho. El adaptador se carga mediante un loader de "row-overlay" específico del estudio, lo que implica que no es compatible con los pipelines estándar de transformers, vLLM o llama.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La etiqueta del pipeline es reinforcement-learning, lo que sugiere que el ajuste pudo realizarse mediante algún método de optimización por refuerzo, pero no se detalla el algoritmo ni la recompensa. La evaluación publicada se centra en una tarea de seguimiento de estado con permutaciones de pares de vasos, con 26 problemas en test y 19 en cada conjunto de validación.

## Capacidades

- Generación de texto mediante difusión enmascarada sobre el backbone Qwen3-0.6B.
- Razonamiento sobre tareas sintéticas de seguimiento de estado (problema de los cuatro vasos con permutaciones).
- Capacidad multilingüe: heredada potencialmente de Qwen3, pero no verificada ni declarada en la model card.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá de la tarea sintética evaluada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Modo de evaluación propio del estudio mediante el comando `novel-tokens solve` con checkpoints y preguntas específicas.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint con el código fijado del estudio (commit 09cb47d) y ejecutar el comando `novel-tokens solve` para verificar los resultados publicados en la model card.
- Estudio de adaptadores de bajo rango en modelos de difusión: analizar cómo las filas de tokens selectivas y los adaptadores de atención de rango 8 afectan al comportamiento del modelo base en tareas de razonamiento simbólico.
- Comparación de metodologías de adaptación: usar el checkpoint como línea base negativa (diferencia de 0,00 pp frente al donante) en estudios sobre eficacia de adaptadores.
- Auditoría de reproducibilidad: contrastar las predicciones crudas alojadas en el registro de experimentos del repositorio de GitHub con las métricas reportadas.
- Docencia e investigación sobre difusión de lenguaje: ilustrar el funcionamiento de un modelo de difusión enmascarada de pequeño tamaño en un entorno controlado.
- Desarrollo de loaders personalizados: servir como caso de prueba para implementar cargadores de "row-overlay" en frameworks propios.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la model card, correspondientes a la tarea sintética cups2:

| Run | Evaluación | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95% pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups2-old32-17 | test-cups2 | 26 | 26,92 | 26,92 | 26,92 | 26,92 | 0,00 | 0,00 a 0,00 |
| cups2-old32-17 | valid-00000 | 19 | 10,53 | 10,53 | — | — | 0,00 | 0,00 a 0,00 |
| cups2-old32-17 | valid-00512 | 19 | 26,32 | 26,32 | — | — | 0,00 | 0,00 a 0,00 |
| cups2-old32-17 | valid-00768 | 19 | 26,32 | 26,32 | — | — | 0,00 | 0,00 a 0,00 |
| cups2-old32-17 | valid-01024 | 19 | 26,32 | 26,32 | — | — | 0,00 | 0,00 a 0,00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los porcentajes de acierto en la tarea sintética son bajos (26,92 % en test, 10,53 % en valid-00000) y equivalentes a la línea base aleatoria y al donante, lo que indica ausencia de mejora atribuible al adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un modelo de 0,6 mil millones de parámetros en fp16 requiere aproximadamente 1,2 GB de pesos, pero el adaptador y el loader propio pueden añadir sobrecarga no cuantificada.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería ser suficiente para el backbone, aunque no se ha verificado con el loader del estudio.
- Cabe en GPU consumer: probablemente sí (RTX 3060, RTX 4060, RTX 4090), pero no confirmado.
- Opciones de despliegue: no compatible con vLLM, llama.cpp, Ollama ni TGI de forma estándar; requiere el código del repositorio novel-tokens-reasoning-diffusion-llm con el commit fijado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups2-old32-17 | 0,6 B (base) + adaptador | No disponible | Razonamiento sintético (cups2) | Apache 2.0 | Hugging Face, requiere loader propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6 B | No disponible | Difusión enmascarada general | No disponible | Hugging Face |
| Qwen3-0.6B (autorregresivo) | 0,6 B | 32 768 tokens (típico en Qwen3) | Generación de texto general | Apache 2.0 | Hugging Face, ecosistema estándar |

La comparación con alternativas de la misma categoría (adaptadores de investigación sobre modelos de difusión de 0,6 B) no está disponible en la información proporcionada. Frente al Qwen3-0.6B autorregresivo, la diferencia clave es el paradigma de generación (difusión frente a autorregresivo) y la compatibilidad con herramientas estándar, mucho mayor en el caso autorregresivo.

## Limitaciones y advertencias

- El adaptador no muestra mejora medible frente al donante ni frente a la línea base aleatoria en la tarea evaluada (diferencia de 0,00 pp en todos los conjuntos).
- Requiere un loader específico del estudio; no es cargable con transformers, vLLM, llama.cpp ni Ollama de forma estándar.
- El tamaño del repositorio es de 0,0 GB, lo que sugiere que los pesos pueden no estar completos o son de tamaño mínimo; verificar antes de intentar la carga.
- No se declaran idiomas soportados ni se han publicado evaluaciones multilingües.
- No hay información sobre sesgos, alucinación o comportamiento fuera de la tarea sintética.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo está pensado para investigación y no se ha validado en producción.
- El checkpoint es un artefacto de un estudio con fecha de creación futura (2026-12-01) según los metadatos, lo que puede indicar datos inconsistentes en el repositorio.
- No se han publicado resultados en benchmarks estándar, por lo que no es posible estimar su calidad en tareas generales.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups2-old32-17
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/09cb47dfe36e4688894cc7e9ad11379e4cd443e9
- Registro de experimento: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups2-old32-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
