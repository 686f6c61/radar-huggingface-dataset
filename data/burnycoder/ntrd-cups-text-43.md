# BurnyCoder/ntrd-cups-text-43

## Resumen

BurnyCoder/ntrd-cups-text-43 es un adaptador de investigación publicado en Hugging Face, construido sobre el modelo de difusión enmascarada dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, que a su vez deriva de la familia Qwen3 de 0,6 mil millones de parámetros. No se trata de un modelo base entrenado desde cero, sino de un conjunto de "filas de tokens aprendidas de forma selectiva" y adaptadores de atención de rango ocho, pensados para un cargador de superposición de filas específico del estudio. El repositorio tiene 0 GB de tamaño declarado y cero descargas en el momento de la consulta, lo que lo sitúa como un artefacto experimental más que como un modelo listo para producción.

El problema que aborda es acotado y muy concreto: un experimento de razonamiento sobre un juego de permutaciones con cuatro vasos y bolas de colores (tarea "cups"). El autor evalúa si las filas de tokens y los adaptadores de atención mejoran el rendimiento frente a un modelo donante sobre preguntas idénticas, con un diseño preregistrado y grupos de intercambio retenidos. Los resultados publicados muestran diferencias de entre -0,20 y +3,12 puntos porcentuales, todas con intervalos de confianza que cruzan el cero, por lo que no hay evidencia de mejora sobre la línea base.

La relevancia es, por tanto, metodológica y de nicho: sirve como ejemplo reproducible de adaptación selectiva sobre modelos de difusión para lenguaje, con código fijado en un commit concreto. No debe confundirse con un modelo de chat o de propósito general: es un checkpoint de investigación con un pipeline declarado de reinforcement-learning y una licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión enmascarada (masked diffusion) sobre base Qwen3; adaptadores de atención de rango 8 y filas de tokens selectivas |
| Parametros totales | 0,6 mil millones (heredados del base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el autor indica que requiere un cargador de superposición de filas propio del estudio) |

## Arquitectura y entrenamiento

El modelo parte de dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión enmascarada sobre la arquitectura Qwen3 de 0,6B parámetros. Sobre esa base, el autor añade filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho, que se cargan mediante un mecanismo de superposición de filas ("row-overlay loader") implementado en el código de investigación fijado en el commit 8e70f94. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la etiqueta de pipeline es reinforcement-learning, pero no se detalla la receta.

La innovación técnica declarada es la combinación de adaptadores de bajo rango con filas de tokens seleccionadas sobre un modelo de difusión, evaluada con un protocolo preregistrado. La evaluación compara el modelo propio ("own") con un modelo donante ("donor") usando preguntas y sorteos de respuesta idénticos, y reporta intervalos de confianza del 95 % sobre grupos de intercambio retenidos. Las filas de validación informaron una decisión de fallback registrada, lo que sugiere un diseño con criterios predefinidos de aceptación.

## Capacidades

- Generación de texto mediante decodificación por difusión enmascarada, no autoregresiva.
- Razonamiento sobre tareas de permutación y seguimiento de estado (el caso documentado es el juego de los cuatro vasos).
- Adaptación selectiva de parámetros mediante filas de tokens y adaptadores de atención de rango 8.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la tarea de permutaciones.
- Capacidades multilingües: no disponibles.
- No se documentan modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de adaptación selectiva: el checkpoint y el código fijado en un commit permiten replicar el protocolo preregistrado y comparar el modelo propio con el donante sobre la tarea cups.
- Investigación en modelos de difusión para lenguaje: sirve como punto de partida para estudiar decodificación enmascarada sobre una base Qwen3 pequeña y comparar con alternativas autoregresivas.
- Estudio de adaptadores de bajo rango: los adaptadores de rango 8 y las filas de tokens permiten analizar qué parámetros cambian y cómo afectan a tareas de razonamiento simbólico.
- Validación de protocolos de evaluación: el diseño con grupos de intercambio, intervalos de confianza y decisión de fallback preregistrada es un ejemplo práctico de evaluación rigurosa con muestras pequeñas.
- Docencia y formación: un modelo de 0,6B con licencia Apache 2.0 y código abierto es adecuado para ejercicios sobre difusión, adaptadores y evaluación estadística.
- Análisis de resultados negativos: los datos publicados (diferencias que cruzan el cero) sirven para estudiar por qué una adaptación no mejora sobre la línea base y qué factores metodológicos influyen.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la tarea cups, no benchmarks estándar como MMLU, HumanEval o GSM8K.

| Evaluación | Problemas | Propio % | Donante % | Aleatorio % | Directo % | Diferencia pp | IC 95 % pp |
|---|---:|---:|---:|---:|---:|---:|---|
| test-cups | 4096 | 25,17 | 25,37 | 25,56 | 25,83 | -0,20 | -1,12 a 0,71 |
| valid-00000 | 128 | 24,22 | 22,66 | — | — | 1,56 | -5,47 a 8,59 |
| valid-00512 | 128 | 31,25 | 28,12 | — | — | 3,12 | -3,12 a 9,38 |
| valid-00768 | 128 | 25,00 | 25,78 | — | — | -0,78 | -6,25 a 3,91 |
| valid-01024 | 128 | 27,34 | 28,12 | — | — | -0,78 | -7,03 a 4,69 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de la base (0,6B parámetros) cabría esperar un consumo moderado, pero no se documenta.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; el modelo requiere un cargador de superposición de filas propio, lo que limita el uso con herramientas estándar.
- Opciones de despliegue: el autor indica ejecutar mediante `uv run novel-tokens solve --checkpoint BurnyCoder/ntrd-cups-text-43` desde el repositorio de investigación fijado; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea evaluada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/ntrd-cups-text-43 | 0,6B | no disponible | cups (25,17 % en test) | Apache 2.0 | Hugging Face, requiere cargador propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen3-0.6B (autoregresivo) | 0,6B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No hay evidencia de mejora sobre el modelo donante: todas las diferencias publicadas tienen intervalos de confianza que cruzan el cero.
- El rendimiento en la tarea cups (alrededor del 25 %) es cercano al azar (25 %), lo que sugiere que el modelo no resuelve la tarea de forma fiable.
- Requiere un cargador de superposición de filas específico del estudio y un commit fijado; no es un checkpoint estándar de transformers.
- No se documentan sesgos conocidos, pero al derivar de Qwen3-0.6B puede heredar los de la familia base.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados no documentados; no se recomienda su uso en producción multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de validación desaconsejan su despliegue en producción.
- El repositorio declara 0 GB de tamaño y cero descargas, lo que indica un artefacto recién publicado y sin validación externa.
- Los resultados de validación se basan en 128 problemas por conjunto, con intervalos amplios; la potencia estadística es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-text-43
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/8e70f94d6f38ef35fcf7260c80870c12b7a68639
- Registro del experimento: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-text-43
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
