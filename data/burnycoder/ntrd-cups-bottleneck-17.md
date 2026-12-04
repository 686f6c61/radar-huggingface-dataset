# BurnyCoder/ntrd-cups-bottleneck-17

## Resumen

`BurnyCoder/ntrd-cups-bottleneck-17` es un checkpoint de investigación publicado en Hugging Face por el usuario BurnyCoder, consistente en un conjunto de adaptadores (filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho) aplicados sobre el modelo base `dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1`, una variante de difusión enmascarada (masked diffusion) del Qwen3-0.6B. No se trata de un modelo entrenado desde cero, sino de un experimento de ajuste fino ligado a un estudio sobre "novel tokens reasoning" en modelos de difusión para lenguaje.

El objetivo declarado del checkpoint es evaluar si los adaptadores aprendidos mejoran la capacidad del modelo base para resolver tareas de razonamiento de estado con múltiples pasos, en concreto el problema de los cuatro vasos con bolas de colores y permutaciones sucesivas (benchmark interno "cups"). Los resultados publicados en la model card muestran que el checkpoint no supera de forma significativa a la línea base: en el conjunto de test de 4096 problemas acierta un 25,00 %, idéntico al rendimiento del "donor" y al azar (cuatro opciones), con un intervalo de confianza del 95 % de 0,00 a 0,00 puntos porcentuales de diferencia.

Por tanto, es relevante como artefacto reproducible de investigación (con código fijado por commit, análisis preregistrado y predicciones crudas publicadas) más que como modelo listo para producción. El repositorio ocupa 0,0 GB según los metadatos, no registra descargas ni "likes", y la licencia es Apache 2.0. La información disponible sobre arquitectura interna, datos de entrenamiento y capacidades generales es muy limitada y se detalla a continuación con las marcas de "no disponible" cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre un modelo de difusión enmascarada (masked diffusion) derivado de Qwen3-0.6B; transformer con adaptadores de atención de rango 8 y filas de tokens aprendidas |
| Parametros totales | No disponible (el modelo base es de 0,6B; el checkpoint contiene solo adaptadores y filas de tokens) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (la model card indica que el archivo de adaptadores usa un cargador propio de "row-overlay" del estudio, no un formato estándar como safetensors o GGUF) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1`, un modelo de difusión enmascarada para texto basado en la arquitectura Qwen3 de 0,6 mil millones de parámetros. Sobre esa base, el autor añade dos componentes: filas de tokens aprendidas de forma selectiva ("selective learned token rows") y adaptadores de atención de rango ocho. Según la model card, el archivo de adaptadores requiere un cargador específico del estudio ("row-overlay loader") y debe ejecutarse con el código de investigación fijado a un commit concreto del repositorio `novel-tokens-reasoning-diffusion-llm`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles del procedimiento de optimización más allá de la etiqueta `reinforcement-learning` del pipeline. La evaluación se realizó sobre el benchmark interno "cups" (problemas de seguimiento de estado con cuatro vasos y permutaciones), con conjuntos de test de 4096 problemas y validación de 128 problemas por bloque. El análisis fue preregistrado y las predicciones crudas están publicadas en el repositorio del proyecto.

## Capacidades

- Razonamiento de estado multi-paso sobre el benchmark interno "cups": el modelo recibe una secuencia de intercambios entre vasos y debe responder qué vaso contiene una bola de un color dado tras una permutación final.
- Generación de texto mediante difusión enmascarada (no autoregresiva), heredada del modelo base Qwen3-0.6B-diffusion-mdlm.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible; la única capacidad evaluada es la tarea sintética de los vasos.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- En la práctica, el rendimiento medido en la tarea evaluada es equivalente al azar (25 % en cuatro opciones), por lo que no se puede afirmar que el checkpoint haya adquirido la habilidad objetivo.

## Casos de uso

- Reproducción de experimentos de investigación: sirve para replicar el estudio de "novel tokens reasoning" en modelos de difusión, ejecutando el comando `uv run novel-tokens solve` con el checkpoint y las preguntas de ejemplo de la model card.
- Auditoría de resultados negativos: el checkpoint y sus predicciones crudas permiten verificar que los adaptadores no aportan mejora sobre la línea base en la tarea "cups", útil para estudios de ablación y meta-análisis.
- Estudio de adaptadores de bajo rango en modelos de difusión: los adaptadores de atención de rango 8 y las filas de tokens aprendidas pueden analizarse para entender qué modifica el ajuste fino en un modelo de difusión enmascarada.
- Docencia y formación: como ejemplo práctico de diseño preregistrado, intervalos de confianza y comparación con líneas base (own, donor, random, direct) en experimentos de IA.
- Punto de partida para nuevos experimentos: el código fijado por commit y el cargador "row-overlay" permiten extender el estudio con otras tareas o tamaños de adaptador.
- No se recomienda su uso en producción para atención al cliente, generación de código, agentes u otras aplicaciones reales, dado que no hay evidencia de capacidades generales ni de rendimiento superior al azar en la única tarea evaluada.

## Benchmarks y rendimiento

Resultados publicados en la model card para el benchmark interno "cups" (cuatro opciones, azar = 25 %):

| Run | Evaluacion | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups-bottleneck-17 | test-cups | 4096 | 25,00 | 25,00 | 25,00 | 25,00 | 0,00 | 0,00 a 0,00 |
| cups-bottleneck-17 | valid-00000 | 128 | 25,78 | 25,00 | — | — | 0,78 | -3,12 a 4,69 |
| cups-bottleneck-17 | valid-00512 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| cups-bottleneck-17 | valid-00768 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| cups-bottleneck-17 | valid-01024 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de adaptadores sobre un modelo base de 0,6B, el requisito vendría determinado por el modelo base (del orden de 1-2 GB en cuantización de 8 bits o 16 bits, estimación orientativa no confirmada por el autor).
- GPU recomendadas: no disponible. Un modelo de 0,6B puede ejecutarse en GPUs de consumo, pero no hay datos del autor sobre requisitos.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño del modelo base, pero no confirmado en la información proporcionada.
- Opciones de despliegue: el autor indica ejecutar mediante el código de investigación `novel-tokens` con `uv run novel-tokens solve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el cargador "row-overlay" propio sugiere que no es compatible directamente con esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (adaptadores de investigación sobre modelos de difusión enmascarada de 0,6B) ni benchmarks estándar que permitan una comparación rigurosa. El propio checkpoint se compara en la model card con sus líneas base internas (own, donor, random, direct), todas ellas con un 25,00 % en el test de 4096 problemas.

## Limitaciones y advertencias

- Rendimiento equivalente al azar en la tarea evaluada: 25,00 % en test-cups con cuatro opciones, sin diferencia significativa respecto a las líneas base (IC 95 % de 0,00 a 0,00 pp).
- Artefacto de investigación, no de producción: requiere un cargador y un código específicos fijados por commit; no es un modelo estándar de Hugging Face.
- Sesgos conocidos: no disponibles; no se ha documentado ninguna evaluación de sesgos.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el modelo base `dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1` puede tener sus propias condiciones que deben verificarse por separado.
- Repositorio con 0 descargas y 0 "likes" en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Los resultados de validación informaron la decisión de "fallback" registrada, según la model card; conviene leer el análisis preregistrado antes de extraer conclusiones.
- No usar en producción para tareas de razonamiento general, agentes o generación de código sin una evaluación independiente previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-bottleneck-17
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/d206c0d641690200d4f251cd3ba8ae0fd4f14a02
- Registro del experimento (predicciones crudas): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-bottleneck-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
