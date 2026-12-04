# BurnyCoder/ntrd-cups-warm-text-17

## Resumen

ntrd-cups-warm-text-17 es un checkpoint de investigación publicado por el usuario BurnyCoder dentro de su proyecto "novel-tokens-reasoning-diffusion-llm" (NTRD). No se trata de un modelo de lenguaje completo, sino de un conjunto de adaptadores —filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho— aplicados sobre el modelo base dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión enmascarada (masked diffusion) de Qwen3 de 0,6 mil millones de parámetros.

El objetivo declarado del experimento es medir si estos adaptadores mejoran el razonamiento del modelo en una tarea concreta y acotada: el seguimiento de permutaciones de bolas de colores entre cuatro vasos ("cups"). La model card reporta resultados sobre 4096 problemas de test y varios conjuntos de validación, con diferencias respecto al modelo donante (sin adaptadores) que en su mayoría no superan la incertidumbre estadística. El checkpoint concreto "warm-text-17" corresponde a una de las variantes de esa campaña.

Es relevante ahora únicamente como artefacto de investigación reproducible: el autor enlaza el código fijado a un commit concreto y los registros de predicciones crudas. No es un modelo para uso en producción ni para fines generales, y su repo pesa 0,0 GB (solo contiene los adaptadores, no los pesos base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre modelo base de difusión enmascarada (masked diffusion) derivado de Qwen3; transformer con atención adaptada de rango 8 y filas de tokens aprendidas |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B-diffusion-mdlm-v0.1); número de parámetros de los adaptadores no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (la model card indica que usa un "row-overlay loader" propio del estudio, no un formato estándar) |

## Arquitectura y entrenamiento

El modelo base es dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una conversión de Qwen3-0.6B al paradigma de difusión enmascarada, en el que el modelo predice tokens enmascarados de forma iterativa en lugar de generar de izquierda a derecha. Sobre esta base, el checkpoint añade dos componentes: filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; solo indica que el pipeline es "reinforcement-learning" y que se trata de un fine-tune del modelo base.

La innovación técnica declarada es el mecanismo de "row-overlay loader", un cargador propio del estudio que superpone filas de tokens y adaptadores sobre el modelo base en lugar de sustituir pesos completos. Esto implica que el checkpoint no es cargable con herramientas estándar (transformers, vLLM, llama.cpp) sin el código del autor. El entrenamiento se orienta a una tarea sintética de razonamiento simbólico (permutaciones de vasos) y la evaluación se hace con el comando `novel-tokens solve` del repositorio fijado a un commit concreto.

## Capacidades

- Generación de texto y razonamiento simbólico limitado a la tarea de permutaciones de vasos ("cups") sobre la que fue entrenado.
- Seguimiento de instrucciones de formato muy acotado (responder A, B, C o D).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso general.
- Capacidades multilingües no disponibles (la model card no declara idiomas).
- No se documenta modo thinking, visión ni audio.
- El modelo base subyacente (Qwen3-0.6B-diffusion-mdlm) podría conservar capacidades generales de Qwen3, pero los adaptadores están orientados a una única tarea y no hay evidencia de que las preserven.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint con el código fijado al commit c9b8bdc y ejecutar `novel-tokens solve` para verificar los resultados reportados en la model card.
- Estudio de adaptadores de bajo rango sobre modelos de difusión: usar este checkpoint como referencia para comparar el efecto de filas de tokens aprendidas frente a fine-tuning completo en una tarea controlada.
- Evaluación de metodología estadística: los intervalos de confianza al 95 % y el análisis preregistrado permiten estudiar cómo se reportan mejoras marginales en investigación de LLM.
- Docencia sobre difusión enmascarada: ilustrar cómo un modelo de difusión de 0,6B se adapta a tareas de razonamiento simbólico con un coste computacional mínimo.
- Auditoría de reproducibilidad: comparar las predicciones crudas del registro de resultados con ejecuciones propias para validar el pipeline.
- No se recomienda su uso en atención al cliente, generación de código en producción, agentes ni ninguna aplicación comercial: la tarea es sintética y las mejoras reportadas no son estadísticamente concluyentes.

## Benchmarks y rendimiento

Resultados reportados en la model card (tarea "cups"; "Own" = con adaptadores, "Donor" = modelo base sin adaptadores, "Random" = azar, "Direct" = respuesta directa sin cadena de razonamiento):

| Run | Evaluación | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups-warm-text-17 | test-cups | 4096 | 25,10 | 24,85 | 25,12 | 24,51 | 0,24 | -0,51 a 0,98 |
| cups-warm-text-17 | valid-00000 | 128 | 24,22 | 23,44 | — | — | 0,78 | -3,91 a 6,25 |
| cups-warm-text-17 | valid-00128 | 128 | 30,47 | 27,34 | — | — | 3,12 | -0,78 a 7,81 |
| cups-warm-text-17 | valid-00192 | 128 | 30,47 | 27,34 | — | — | 3,12 | 0,78 a 6,25 |
| cups-warm-text-17 | valid-00256 | 128 | 28,12 | 25,78 | — | — | 2,34 | -1,56 a 6,25 |

En el conjunto de test de 4096 problemas, la precisión con adaptadores (25,10 %) es prácticamente idéntica al azar (25,12 %) y la diferencia frente al modelo donante (0,24 pp) tiene un intervalo de confianza que incluye el cero. Solo una de las validaciones (valid-00192) muestra un intervalo que excluye el cero, con una diferencia de 3,12 pp. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 0,6B parámetros; en fp16 requiere aproximadamente 1,2 GB y en cuantización de 4 bits alrededor de 0,4 GB. Los adaptadores añaden un coste no cuantificado en la model card.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el modelo base; una RTX 3060 o superior basta. Para reproducir el pipeline completo con el código del autor se recomienda una GPU con soporte CUDA.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas.
- Opciones de despliegue: no se puede desplegar con vLLM, llama.cpp, Ollama ni TGI de forma estándar; requiere el cargador "row-overlay" del repositorio novel-tokens-reasoning-diffusion-llm fijado al commit c9b8bdc.
- Latencia y throughput: no disponibles; al ser un modelo de difusión enmascarada, la generación es iterativa y no sigue el esquema autoregresivo habitual, por lo que las estimaciones de throughput de transformers no aplican directamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups-warm-text-17 | 0,6B (base) + adaptadores | no disponible | Permutaciones "cups" | apache-2.0 | Hugging Face (adaptadores) + código en GitHub |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6B | no disponible | Modelo base de difusión | no disponible | Hugging Face |
| Qwen3-0.6B (original) | 0,6B | 32 768 tokens (según Qwen3) | Generación general | apache-2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (adaptadores de investigación sobre modelos de difusión) no está disponible en la información proporcionada. Frente al Qwen3-0.6B original, este checkpoint sacrifica capacidades generales a cambio de una especialización marginal en una tarea sintética.

## Limitaciones y advertencias

- Las mejoras reportadas no son estadísticamente significativas en el conjunto de test principal (diferencia de 0,24 pp con IC que incluye el cero); el rendimiento es indistinguible del azar.
- El checkpoint es un artefacto de investigación, no un modelo listo para producción; requiere código propio y un cargador no estándar.
- El repositorio pesa 0,0 GB: solo contiene adaptadores, no los pesos base, que deben descargarse por separado.
- No se documentan sesgos, pero al derivar de Qwen3 puede heredar los del modelo original; no hay evaluación al respecto.
- Riesgo de alucinación no evaluado; la tarea es de opción múltiple cerrada y no mide generación abierta.
- Limitaciones de idioma y contexto no documentadas.
- La licencia apache-2.0 permite uso comercial, pero el código del cargador y el modelo base pueden tener condiciones propias que deben verificarse.
- La model card advierte que las validaciones informaron la decisión de fallback registrada, lo que introduce un posible sesgo de selección en los resultados de validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-warm-text-17
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/c9b8bdc827ef245b42b7e591b23a4889ab3dfafa
- Registro del experimento (predicciones crudas): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-warm-text-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
