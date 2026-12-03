# BurnyCoder/ntrd-cups-init-17

## Resumen

ntrd-cups-init-17 es un checkpoint experimental publicado por el usuario BurnyCoder dentro del proyecto "novel-tokens-reasoning-diffusion-llm". No es un modelo de lenguaje completo e independiente, sino un conjunto de adaptadores: filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho, aplicados sobre el modelo de difusión enmascarada dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, que a su vez deriva de la familia Qwen3 con 0,6 mil millones de parámetros.

El propósito declarado del checkpoint es un estudio de investigación sobre razonamiento con tokens novedosos en modelos de difusión de lenguaje. La model card reporta resultados de un experimento concreto de tipo "four cups" (seguimiento de permutaciones de bolas de colores entre cuatro vasos), comparando el rendimiento del adaptador ("own") frente a un donante ("donor"), una línea base aleatoria y una respuesta directa. Los resultados muestran diferencias prácticamente nulas en el conjunto principal de 4096 problemas.

Es relevante únicamente como artefacto de investigación reproducible: el repositorio tiene 0 GB de tamaño declarado y 0 descargas en el momento de la consulta, y el autor exige ejecutar el modelo mediante su propio cargador de código fijado a un commit concreto. No debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre un transformer de difusión enmascarada (base Qwen3-0.6B-diffusion-mdlm-v0.1); adaptadores de atención de rango 8 y filas de tokens superpuestas |
| Parametros totales | 0,6 mil millones en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (la model card indica que requiere el cargador "row-overlay" del código de investigación del autor) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión enmascarada (masked diffusion language model) de 0,6 mil millones de parámetros derivado de Qwen3. Sobre él, este checkpoint aplica dos componentes: filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho. El autor describe el archivo como un adaptador que requiere un cargador específico ("row-overlay loader") incluido en su repositorio de investigación, fijado al commit 5a3f8d77ca404dcbc55d400fa99fbc4e20035f7d.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, pese a que el pipeline de Hugging Face figura como "reinforcement-learning". La model card menciona que las filas de validación informaron una decisión de respaldo registrada previamente ("registered fallback decision") y enlaza un análisis preregistrado, lo que sugiere un protocolo experimental con hipótesis fijadas antes de la evaluación.

## Capacidades

- Generación de texto mediante difusión enmascarada sobre el modelo base Qwen3-0.6B, no mediante decodificación autorregresiva estándar.
- Razonamiento de seguimiento de estado sobre permutaciones discretas, evaluado específicamente en el problema de los cuatro vasos ("four cups").
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del experimento de permutaciones.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Reproducción de experimentos de investigación: ejecutar el comando documentado (`uv run novel-tokens solve --checkpoint BurnyCoder/ntrd-cups-init-17 --question "..."`) para verificar los resultados publicados sobre el problema de los cuatro vasos.
- Estudio de adaptadores de bajo rango en modelos de difusión: analizar cómo los adaptadores de atención de rango 8 y las filas de tokens superpuestas afectan al comportamiento del modelo base sin reentrenarlo por completo.
- Comparación de metodologías de evaluación: utilizar las tablas de "own", "donor", "random" y "direct" con intervalos de confianza para estudiar el diseño de experimentos controlados en investigación de LLM.
- Auditoría de preregistro: contrastar las predicciones crudas del registro de experimentos con el análisis preregistrado para evaluar prácticas de reproducibilidad.
- Docencia sobre difusión enmascarada: ilustrar las diferencias entre decodificación autorregresiva y difusión en un modelo pequeño de 0,6 mil millones de parámetros.
- Desarrollo de cargadores personalizados: servir como caso de prueba para implementar el cargador "row-overlay" en pipelines propios.

## Benchmarks y rendimiento

Los únicos datos disponibles son los del experimento "four cups" reportados en la model card:

| Evaluación | Problemas | Own % | Donor % | Random % | Direct % | Diferencia (pp) | IC 95% (pp) |
|---|---:|---:|---:|---:|---:|---:|---|
| test-cups | 4096 | 24,80 | 24,93 | 25,00 | 25,17 | -0,12 | -1,00 a 0,78 |
| test-cups1-initialization | 96 | 33,33 | 31,25 | 32,29 | 29,17 | 2,08 | No disponible |
| test-cups2-initialization | 26 | 19,23 | 30,77 | 23,08 | 11,54 | -11,54 | -23,08 a 0,00 |

En el conjunto principal de 4096 problemas, el rendimiento del adaptador (24,80 %) es estadísticamente indistinguible de la línea base aleatoria (25,00 %) y de la respuesta directa (25,17 %), con un intervalo de confianza que incluye el cero. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño del modelo base (0,6 mil millones de parámetros), una inferencia en fp16 requeriría del orden de 1,2 GB solo para pesos, más memoria para activaciones y el cargador personalizado.
- GPU recomendadas: no disponibles en la documentación. Cualquier GPU consumer moderna con al menos 8 GB debería poder alojar el modelo base en precisión completa, aunque esto es una estimación, no un dato del autor.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo base, pero no verificado por el autor.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El autor exige el cargador propio del repositorio de investigación con `uv run novel-tokens`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups-init-17 | 0,6 B (base) + adaptadores | No disponible | Difusión enmascarada con adaptadores | Apache 2.0 | Hugging Face, requiere código propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6 B | No disponible | Difusión enmascarada sobre Qwen3 | No disponible | Hugging Face |
| Qwen3-0.6B (original) | 0,6 B | No disponible | Transformer autorregresivo | Apache 2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (adaptadores de investigación sobre modelos de difusión) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no supera a las líneas base en el conjunto principal de evaluación: la diferencia de -0,12 pp con intervalo de confianza de -1,00 a 0,78 pp indica ausencia de mejora demostrada.
- En el subconjunto test-cups2-initialization (26 problemas) el rendimiento es notablemente inferior al donante (-11,54 pp), aunque el intervalo de confianza es amplio y el tamaño muestral muy reducido.
- El repositorio declara 0 GB de tamaño, lo que sugiere que los pesos del adaptador pueden no estar efectivamente alojados o que el tamaño no se ha computado correctamente.
- Requiere un cargador personalizado ("row-overlay loader") fijado a un commit concreto del repositorio del autor; no es compatible con herramientas estándar de inferencia.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación específicos; al ser un artefacto de investigación, no se han realizado evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero su naturaleza experimental y la dependencia de código externo desaconsejan cualquier despliegue en producción.
- No se dispone de información sobre el proceso de entrenamiento, los datos utilizados ni las técnicas de alineación aplicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-init-17
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/5a3f8d77ca404dcbc55d400fa99fbc4e20035f7d
- Registro de experimentos: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-init-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
