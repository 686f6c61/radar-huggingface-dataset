# BurnyCoder/ntrd-cups1-symbols-17

## Resumen

ntrd-cups1-symbols-17 es un checkpoint experimental publicado por BurnyCoder dentro de una línea de investigación sobre razonamiento con modelos de difusión de lenguaje (diffusion LLM). No se trata de un modelo entrenado desde cero, sino de un conjunto de adaptadores —filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho— aplicados sobre el modelo base dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión por enmascaramiento (masked diffusion) del Qwen3 de 0,6 mil millones de parámetros.

El objetivo declarado de la investigación es evaluar si la adaptación selectiva de filas de embedding y de atención permite mejorar el razonamiento simbólico multi-paso en tareas de tipo "cups" (seguimiento de permutaciones de objetos entre recipientes) sin reentrenar el modelo completo. El checkpoint se presenta como un artefacto de un estudio preregistrado, con resultados de evaluación publicados en la propia model card.

La relevancia práctica es limitada: el repositorio tiene 0 descargas y 0 likes, un tamaño de 0,0 GB (solo adaptadores), y los resultados reportados muestran que el modelo no supera al baseline aleatorio en la tarea objetivo (25,00 % frente a 26,04 % de azar en test-cups1). Es, por tanto, un registro de un experimento con resultado negativo o nulo, útil para quien investigue adaptación selectiva en diffusion LLM, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre un modelo de difusión de lenguaje (masked diffusion) basado en Qwen3-0.6B |
| Parametros totales | No disponible (el modelo base tiene 0,6 mil millones; el adaptador no declara recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (la model card indica que usa un "row-overlay loader" propio del estudio, no un formato estándar) |

## Arquitectura y entrenamiento

El modelo base es dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una conversión de Qwen3-0.6B a un esquema de difusión por enmascaramiento (MDLM). Sobre él, este checkpoint añade dos componentes: filas de tokens aprendidas de forma selectiva (selective learned token rows) y adaptadores de atención de rango ocho. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; la etiqueta "reinforcement-learning" del pipeline sugiere un proceso de optimización por recompensa, pero no se especifica el algoritmo.

El entrenamiento se enmarca en un estudio preregistrado (rama preregistration-v1 del repositorio) con una decisión de fallback registrada a partir de las filas de validación. Los resultados publicados comparan el rendimiento "propio" del adaptador frente a un "donor" (el modelo base sin adaptar) usando las mismas preguntas y sorteos de respuesta, lo que permite aislar el efecto del adaptador. La innovación técnica destacable es el uso de un cargador de superposición de filas (row-overlay loader) en lugar de un pipeline estándar de transformers, lo que implica que el checkpoint no es directamente consumible con vLLM, llama.cpp u Ollama.

## Capacidades

- Generación de texto y razonamiento simbólico multi-paso sobre el modelo base de difusión.
- Seguimiento de permutaciones de objetos entre recipientes (tarea "cups"): el ejemplo de la model card pide resolver un intercambio de bolas de colores entre cuatro tazas.
- Adaptación selectiva de representaciones internas mediante filas de tokens y adaptadores de atención de rango ocho.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.
- Capacidades multilingües: no disponibles (la model card no las declara).
- No se documenta decodificación especulativa ni otras optimizaciones de inferencia.

## Casos de uso

- Investigación sobre adaptación selectiva en diffusion LLM: el checkpoint sirve como artefacto reproducible para estudiar si las filas de tokens aprendidas y los adaptadores de atención de rango ocho aportan mejoras en tareas simbólicas, comparando contra el donor con las mismas preguntas.
- Reproducción de estudios preregistrados: permite replicar el análisis registrado en la rama preregistration-v1 y verificar los intervalos de confianza reportados sobre grupos de intercambio retenidos.
- Análisis de resultados nulos: útil para documentar que, en esta configuración, el adaptador no supera al azar (25,00 % frente a 26,04 %), lo que informa decisiones de diseño en futuros experimentos.
- Evaluación de pipelines de difusión por enmascaramiento: el ejemplo de la model card (resolver una permutación de tazas) permite probar el cargador row-overlay y el comando `uv run novel-tokens solve` en un entorno controlado.
- Docencia y divulgación: como ejemplo concreto de cómo se publica un checkpoint experimental con resultados negativos y análisis estadístico asociado.
- No es adecuado para atención al cliente, generación de código en producción, agentes autónomos ni despliegue comercial: no hay evidencia de rendimiento general y el formato de pesos requiere código de investigación específico.

## Benchmarks y rendimiento

Resultados publicados en la model card (tarea cups1, 96 problemas por evaluación):

| Run | Evaluacion | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups1-symbols-17 | test-cups1 | 96 | 25,00 | 25,00 | 26,04 | 25,00 | 0,00 | — |
| cups1-symbols-17 | valid-00000 | 96 | 20,83 | 21,88 | — | — | -1,04 | — |
| cups1-symbols-17 | valid-00512 | 96 | 25,00 | 25,00 | — | — | 0,00 | — |
| cups1-symbols-17 | valid-00768 | 96 | 25,00 | 25,00 | — | — | 0,00 | — |
| cups1-symbols-17 | valid-01024 | 96 | 25,00 | 25,00 | — | — | 0,00 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son los de la tarea cups1, donde el adaptador iguala al donor y queda por debajo del azar en test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al partir de un modelo de 0,6 mil millones de parámetros, la inferencia en fp16 requeriría aproximadamente 1,2 GB de pesos más overhead, pero el formato de pesos del adaptador no está documentado.
- GPU recomendadas: no disponibles; por tamaño del modelo base, cualquier GPU consumer con 4 GB o más podría alojarlo en teoría, pero el cargador row-overlay no está probado en esos entornos.
- Cabe en GPU consumer: probablemente sí por tamaño del modelo base, pero no verificado en la información disponible.
- Opciones de despliegue: no se soportan vLLM, llama.cpp, Ollama ni TGI de forma directa; el autor exige ejecutar desde el código de investigación fijado en el repositorio de GitHub (rama c094602).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en cups1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups1-symbols-17 | Adaptador sobre 0,6 B | No disponible | 25,00 % en test (azar 26,04 %) | Apache 2.0 | HF, requiere código propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 (donor) | 0,6 B | No disponible | 25,00 % en test | No disponible en esta ficha | HF |
| Qwen3-0.6B (modelo original) | 0,6 B | No disponible en esta ficha | No evaluado en cups1 | Apache 2.0 | HF |

La comparativa se limita al modelo base y su donor porque no se han identificado en la información proporcionada otros adaptadores de difusión para tareas simbólicas comparables. Los tres comparten el mismo tamaño de partida, pero solo el checkpoint analizado declara resultados en cups1.

## Limitaciones y advertencias

- El adaptador no supera al azar en la tarea objetivo: 25,00 % propio frente a 26,04 % aleatorio en test-cups1, con diferencia de 0,00 pp respecto al donor.
- En valid-00000 el rendimiento es inferior al donor (-1,04 pp), lo que sugiere inestabilidad entre grupos de intercambio.
- Sesgos conocidos: no documentados; al derivar de Qwen3, podría heredar los sesgos del modelo original, pero no se ha evaluado.
- Riesgo de alucinación: alto en usos fuera de la tarea cups1, dado que no hay evaluación de capacidades generales.
- Limitaciones de contexto e idioma: no disponibles; la model card no declara ventana de contexto ni idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el formato de pesos y el cargador row-overlay no son estándar, lo que dificulta su integración en producción.
- Caveat importante: el checkpoint depende de un código de investigación fijado a un commit concreto; cambios en el repositorio o en el entorno de ejecución pueden romper la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que indica que es un artefacto de investigación sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups1-symbols-17
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación fijado (commit c094602): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/c094602ac72f391ef85d8841524244d297676422
- Registro del experimento (predicciones crudas): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups1-symbols-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
