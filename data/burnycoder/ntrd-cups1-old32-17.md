# BurnyCoder/ntrd-cups1-old32-17

## Resumen

ntrd-cups1-old32-17 es un adaptador de investigación publicado por el usuario BurnyCoder sobre el modelo de difusión enmascarada dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, un transformer de 0,6 mil millones de parámetros adaptado al paradigma de difusión de tokens. No se trata de un modelo completo con pesos autónomos, sino de un conjunto de filas de tokens aprendidas de forma selectiva ("selective learned token rows") y adaptadores de atención de rango ocho que se cargan mediante un loader específico del estudio.

El artefacto está asociado a un proyecto de investigación sobre razonamiento con tokens novedosos en modelos de difusión para lenguaje, y su única finalidad documentada es un experimento controlado de sustitución de filas de embedding sobre una tarea sintética de seguimiento de estados ("cups"). Los resultados publicados muestran que el adaptador no supera al modelo donante en la mayoría de las evaluaciones, con diferencias de 0,00 puntos porcentuales en cuatro de las cinco particiones y una única mejora de 3,12 pp en valid-00000.

Es relevante únicamente como material reproducible de investigación en el ámbito de la interpretabilidad y el ajuste selectivo de modelos de difusión, no como modelo de propósito general. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0,0 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer de difusión enmascarada (masked diffusion language model); filas de tokens selectivas y adaptadores de atención de rango 8 |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (se carga mediante el loader del código de investigación fijado a un commit) |

## Arquitectura y entrenamiento

El modelo base es una variante de difusión enmascarada de Qwen3-0.6B: en lugar de generación autorregresiva token a token, el modelo parte de una secuencia enmascarada y va desenmascarando tokens de forma iterativa, lo que permite un orden de generación no secuencial. Sobre esta base, el adaptador introduce dos componentes: filas de embedding de tokens aprendidas de forma selectiva (que sobrescriben filas concretas del vocabulario) y adaptadores de atención de rango ocho.

El entrenamiento se enmarca en el pipeline `reinforcement-learning` de Hugging Face y en el proyecto "novel-tokens-reasoning-diffusion-llm", orientado a estudiar si la sustitución de filas de tokens puede inducir razonamiento sobre tokens novedosos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. El análisis fue preregistrado (rama `preregistration-v1`) y las predicciones crudas están publicadas en el registro de experimentos.

## Capacidades

- Generación de texto mediante difusión enmascarada sobre el modelo base Qwen3-0.6B.
- Resolución de tareas sintéticas de seguimiento de estados con permutaciones ("cups"), evaluada con 96 problemas por partición.
- Carga de filas de tokens selectivas y adaptadores de atención de rango 8 mediante un loader específico del estudio.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas, en su caso, del modelo base).
- No se documentan capacidades de generación de código ni de matemáticas.

## Casos de uso

- Reproducción de experimentos de interpretabilidad: cargar el checkpoint con el comando `uv run novel-tokens solve --checkpoint BurnyCoder/ntrd-cups1-old32-17 --question "..."` para replicar los resultados publicados sobre la tarea de las cuatro tazas.
- Estudio de adaptadores de bajo rango en modelos de difusión: comparar el efecto de adaptadores de rango 8 frente al ajuste completo en un transformer de 0,6B con recursos limitados.
- Investigación sobre filas de embedding selectivas: analizar cómo la sobrescritura de filas concretas del vocabulario afecta a la distribución de salida del modelo de difusión.
- Auditoría de preregistros: contrastar las predicciones crudas del registro de experimentos con las métricas agregadas de la model card (own %, donor %, random %, direct %).
- Docencia en modelos de difusión para lenguaje: usar el checkpoint como ejemplo mínimo (0,6B) de flujo de desenmascaramiento iterativo con un loader reproducible.
- Desarrollo de metodología de evaluación: reutilizar el diseño de grupos de intercambio retenidos y los intervalos de confianza del 95 % como plantilla para experimentos controlados de sustitución de tokens.

## Benchmarks y rendimiento

Resultados publicados en la model card (96 problemas por partición):

| Run | Evaluación | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups1-old32-17 | test-cups1 | 96 | 50,00 | 50,00 | 50,00 | 50,00 | 0,00 | — |
| cups1-old32-17 | valid-00000 | 96 | 26,04 | 22,92 | — | — | 3,12 | — |
| cups1-old32-17 | valid-00512 | 96 | 50,00 | 50,00 | — | — | 0,00 | — |
| cups1-old32-17 | valid-00768 | 96 | 50,00 | 50,00 | — | — | 0,00 | — |
| cups1-old32-17 | valid-01024 | 96 | 50,00 | 50,00 | — | — | 0,00 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única mejora observada (3,12 pp en valid-00000) no va acompañada de intervalo de confianza, y el resto de particiones se sitúan en el nivel del azar (50 %) o por debajo (26,04 % en own frente a 22,92 % del donante).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del modelo base (0,6B), la inferencia en fp16 requeriría aproximadamente 1,2 GB solo para pesos, más overhead de activaciones y del loader de adaptadores.
- GPU recomendadas: no disponibles en la información proporcionada; un modelo de 0,6B es ejecutable en GPUs de consumo, pero el loader específico del estudio puede imponer requisitos adicionales.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base, aunque no está confirmado en la documentación.
- Opciones de despliegue: únicamente el código de investigación fijado al commit `e84f0143591429246d1588cc5eae5b322fa44e9b`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups1-old32-17 | 0,6B (base) + adaptador | No disponible | Difusión enmascarada + adaptadores de rango 8 | Apache 2.0 | Repo de 0,0 GB, loader propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6B | No disponible | Difusión enmascarada sobre Qwen3 | No disponible | Modelo base en Hugging Face |
| Qwen3-0.6B (original) | 0,6B | 32 768 tokens (según documentación pública de Qwen3) | Transformer autorregresivo | Apache 2.0 | Amplia disponibilidad |

La comparación con alternativas de la misma categoría (adaptadores de investigación sobre modelos de difusión) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no supera al modelo donante en cuatro de las cinco particiones evaluadas; la única mejora (3,12 pp) carece de intervalo de confianza publicado.
- Los resultados en test-cups1 se sitúan exactamente en el 50 %, lo que sugiere ausencia de señal por encima del azar en la tarea principal.
- El checkpoint requiere un loader propio del estudio; no es cargable con herramientas estándar como transformers, vLLM o llama.cpp sin adaptación.
- No se documentan sesgos conocidos, pero el modelo base Qwen3 puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo base de 0,6B es propenso a errores en tareas abiertas.
- Limitaciones de idioma y contexto: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el artefacto es material de investigación sin validación para producción.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso externo ni de mantenimiento.
- La fecha de creación indicada (2026-12-01) es posterior a la fecha habitual de consulta; verificar la vigencia del artefacto antes de dependender de él.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups1-old32-17
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/e84f0143591429246d1588cc5eae5b322fa44e9b
- Registro de experimentos: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups1-old32-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
