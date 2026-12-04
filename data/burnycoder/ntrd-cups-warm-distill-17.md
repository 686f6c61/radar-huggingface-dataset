# BurnyCoder/ntrd-cups-warm-distill-17

## Resumen

ntrd-cups-warm-distill-17 es un checkpoint experimental publicado por BurnyCoder bajo licencia Apache 2.0. Se trata de un ajuste fino mediante aprendizaje por refuerzo y destilación sobre el modelo base dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión enmascarada (masked diffusion language model) del Qwen3 de 0,6 mil millones de parámetros. El modelo no es un asistente conversacional general, sino un artefacto de investigación centrado en una tarea concreta de seguimiento de estado: el problema de los cuatro vasos con bolas de colores y permutaciones sucesivas.

El autor describe el resultado como "filas de tokens selectivas aprendidas y adaptadores de atención de rango ocho" para un modelo de difusión enmascarada, cargables únicamente mediante el loader específico de su código de investigación. El repositorio tiene un tamaño de 0,0 GB, lo que sugiere que contiene únicamente el adaptador y no los pesos completos del modelo base.

La relevancia de este checkpoint es metodológica más que práctica: documenta un experimento preregistrado con intervalos de confianza sobre grupos de intercambio retenidos, y los resultados publicados indican que el ajuste no mejora al donante ni al azar en la tarea objetivo. Es, por tanto, un ejemplo de publicación de resultados negativos o nulos en el ámbito del razonamiento con modelos de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión enmascarada (masked diffusion LM) sobre base Qwen3; adaptadores de atención de rango 8 y filas de tokens selectivas |
| Parametros totales | 0,6 mil millones (heredados del modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (adaptador con loader propio; el repo ocupa 0,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una adaptación del transformer Qwen3 de 0,6 mil millones de parámetros al paradigma de difusión enmascarada, en el que la generación se produce mediante un proceso iterativo de desenmascarado de tokens en lugar de decodificación autorregresiva. Sobre esta base, el checkpoint incorpora adaptadores de atención de rango ocho y filas de tokens selectivas aprendidas, un mecanismo de modificación parcial de parámetros que requiere un loader específico implementado en el repositorio de investigación del autor.

El entrenamiento combina aprendizaje por refuerzo con destilación ("warm distill"), según indican las etiquetas del repositorio. La evaluación se realizó sobre la tarea "cups" con 4.096 problemas de test y varios conjuntos de validación de 128 problemas, comparando el modelo propio con un modelo donante usando idénticas preguntas y extracciones de respuesta. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni la presencia de RLHF o DPO en el sentido convencional.

## Capacidades

- Seguimiento de estado simbólico en la tarea de los cuatro vasos con permutaciones de pares (AB, AC, etc.).
- Generación mediante difusión enmascarada iterativa, no autorregresiva.
- Adaptación de bajo rango sobre atención y filas de tokens del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso general.
- Capacidades multilingües no documentadas.
- No se documenta modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Investigación sobre difusión enmascarada: sirve como punto de partida reproducible para estudiar cómo afectan los adaptadores de rango 8 al comportamiento de un modelo de difusión en tareas de seguimiento de estado.
- Reproducción de resultados negativos: permite replicar el análisis preregistrado del autor y verificar que el ajuste no supera al donante en la tarea cups.
- Estudio de metodología de evaluación: el checkpoint incluye predicciones crudas y grupos de intercambio retenidos, útiles para analizar intervalos de confianza en evaluaciones de razonamiento simbólico.
- Docencia sobre ajuste fino selectivo: ilustra el uso de filas de tokens aprendidas y adaptadores de atención de bajo rango en modelos pequeños.
- Benchmarking de loaders personalizados: el adaptador solo carga con el loader del repositorio del autor, lo que lo convierte en un caso de prueba para pipelines de carga no estándar.
- Comparación de paradigmas de generación: permite contrastar decodificación por difusión frente a autorregresiva en una tarea de permutaciones acotada.

## Benchmarks y rendimiento

Resultados publicados en la model card (tarea cups, precisión en porcentaje):

| Evaluacion | Problemas | Propio % | Donante % | Aleatorio % | Directo % | Diferencia pp | IC 95 % pp |
|---|---:|---:|---:|---:|---:|---:|---|
| test-cups | 4096 | 23,88 | 23,90 | 24,22 | 24,61 | -0,02 | -0,07 a 0,00 |
| valid-00000 | 128 | 24,22 | 23,44 | — | — | 0,78 | -3,91 a 6,25 |
| valid-00128 | 128 | 23,44 | 23,44 | — | — | 0,00 | 0,00 a 0,00 |
| valid-00192 | 128 | 21,88 | 21,88 | — | — | 0,00 | 0,00 a 0,00 |
| valid-00256 | 128 | 18,75 | 18,75 | — | — | 0,00 | 0,00 a 0,00 |

El rendimiento en test (23,88 %) es prácticamente idéntico al del donante (23,90 %) y está por debajo del azar (24,22 %) y de la respuesta directa (24,61 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el modelo base tiene 0,6 mil millones de parámetros, lo que en fp16 supone aproximadamente 1,2 GB de pesos, más el adaptador (repo de 0,0 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería bastar para el modelo base en precisión reducida; no hay datos específicos del adaptador.
- Compatibilidad con GPU consumer: previsiblemente sí (RTX 3060, RTX 4060 y superiores), aunque no está verificado en la documentación.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el autor indica que debe ejecutarse con su propio comando `uv run novel-tokens solve` desde el repositorio de investigación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en cups (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups-warm-distill-17 | 0,6 B | No disponible | 23,88 % | Apache 2.0 | Hugging Face (requiere loader propio) |
| Qwen3-0.6B-diffusion-mdlm-v0.1 (base/donante) | 0,6 B | No disponible | 23,90 % | No disponible | Hugging Face (dllm-hub) |
| Qwen3-0.6B (autorregresivo original) | 0,6 B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar con alternativas de la misma categoría más allá de la tarea cups.

## Limitaciones y advertencias

- El rendimiento en la tarea objetivo es equivalente al del modelo donante y no supera el azar ni la respuesta directa; no hay evidencia de mejora por el ajuste.
- El adaptador solo es cargable con el loader específico del repositorio del autor, lo que limita su integración en stacks estándar.
- El repositorio ocupa 0,0 GB: no contiene los pesos completos, solo el adaptador, por lo que requiere descargar el modelo base por separado.
- Capacidades multilingües, de contexto y de tool calling no documentadas; no debe asumirse ninguna.
- Riesgo de alucinación no evaluado en la documentación; el modelo está entrenado para una tarea de opción múltiple muy acotada.
- Sesgos conocidos: no documentados.
- Aunque la licencia es Apache 2.0, el uso comercial del adaptador está condicionado por la licencia del modelo base, que no se detalla en la información disponible.
- Publicado con fecha futura (2026-12-01) según los metadatos de Hugging Face, lo que conviene verificar antes de citarlo.
- No apto para producción como asistente general: es un artefacto de investigación con resultados nulos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-warm-distill-17
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/233b91450162b354a82de5645df12b5375498924
- Registro del experimento: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-warm-distill-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
