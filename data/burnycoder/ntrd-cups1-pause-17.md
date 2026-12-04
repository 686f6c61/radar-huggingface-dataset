# BurnyCoder/ntrd-cups1-pause-17

## Resumen

ntrd-cups1-pause-17 es un adaptador de investigación publicado por el usuario BurnyCoder sobre el modelo base dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión de Qwen3 con 0,6 mil millones de parámetros. El adaptador añade filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho, y requiere un cargador específico ("row-overlay loader") incluido en el repositorio de código del autor. No se trata de un modelo autónomo, sino de un artefacto de experimentación que solo funciona con el pipeline de evaluación del proyecto novel-tokens-reasoning-diffusion-llm.

El objetivo declarado del trabajo es estudiar si la adaptación de un modelo de difusión de lenguaje enmascarado puede mejorar el razonamiento sobre un problema concreto de seguimiento de estado: el problema de los cuatro vasos con bolas de colores y permutaciones de posiciones. El checkpoint se evalúa sobre conjuntos de 96 problemas (test-cups1 y varias particiones de validación) con métricas de precisión propia, de un modelo donante, aleatoria y directa.

La relevancia es limitada y estrictamente experimental: el repositorio pesa 0,0 GB en el momento de la consulta, no tiene descargas ni likes, y los resultados publicados muestran una precisión del 25,00 % en todas las evaluaciones, idéntica a la línea base aleatoria y al modelo donante, con una diferencia de 0,00 puntos porcentuales. Es decir, el adaptador no demuestra mejora alguna sobre el problema propuesto según los datos de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre modelo de difusión de lenguaje enmascarado (base: Qwen3-0.6B-diffusion-mdlm-v0.1); filas de tokens aprendidas y adaptadores de atención de rango 8 |
| Parametros totales | No disponible (el modelo base tiene 0,6 mil millones; el adaptador no declara recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el autor indica un "row-overlay loader" propio, no un formato estándar) |

## Arquitectura y entrenamiento

El adaptador se construye sobre un modelo de difusión de lenguaje enmascarado derivado de Qwen3-0.6B. La técnica propuesta consiste en superponer filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho, un esquema de bajo rango similar en espíritu a LoRA pero orientado a las filas de embedding y a las proyecciones de atención. El cargador necesario no es el estándar de Hugging Face, sino el incluido en el repositorio de código fijado a un commit concreto.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. La etiqueta del pipeline es "reinforcement-learning" y la model card menciona un "registered fallback decision" informado por las filas de validación, lo que sugiere un proceso de selección de checkpoint basado en validación, pero sin detalle técnico adicional.

## Capacidades

- Generación de texto mediante difusión enmascarada, heredada del modelo base Qwen3-0.6B-diffusion-mdlm-v0.1.
- Razonamiento sobre problemas de seguimiento de estado con permutaciones (el escenario de los cuatro vasos), que es el objetivo declarado del experimento.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá del problema evaluado.
- Capacidades multilingües: no disponibles; el modelo base es Qwen3, pero el adaptador no declara idiomas.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación sobre adaptación de modelos de difusión de lenguaje: el checkpoint sirve para reproducir el experimento del autor y comparar el efecto de las filas de tokens aprendidas frente al modelo base.
- Estudio de técnicas de bajo rango en embeddings: los adaptadores de atención de rango ocho y las filas superpuestas permiten analizar cómo afecta este tipo de ajuste a un modelo de 0,6 mil millones de parámetros.
- Reproducción de evaluaciones de razonamiento simbólico: el conjunto test-cups1 y las particiones de validación permiten replicar la comparación entre precisión propia, donante, aleatoria y directa.
- Docencia y experimentación académica: el tamaño reducido del modelo base (0,6B) y la licencia Apache 2.0 facilitan su uso en entornos de laboratorio con recursos limitados.
- Análisis de resultados nulos: el checkpoint es útil como ejemplo de adaptador que no supera la línea base, relevante para discutir sesgos de publicación y metodología experimental.
- Integración en pipelines de evaluación propios: mediante el comando `uv run novel-tokens solve`, se puede invocar el modelo sobre preguntas del mismo formato para comparar con otras variantes del proyecto.

## Benchmarks y rendimiento

| Run | Evaluación | Problemas | Propio % | Donante % | Aleatorio % | Directo % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups1-pause-17 | test-cups1 | 96 | 25,00 | 25,00 | 25,00 | 25,00 | 0,00 | — |
| cups1-pause-17 | valid-00000 | 96 | 25,00 | 25,00 | — | — | 0,00 | — |
| cups1-pause-17 | valid-00512 | 96 | 25,00 | 25,00 | — | — | 0,00 | — |
| cups1-pause-17 | valid-00768 | 96 | 25,00 | 25,00 | — | — | 0,00 | — |
| cups1-pause-17 | valid-01024 | 96 | 25,00 | 25,00 | — | — | 0,00 | — |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores corresponden exclusivamente al problema de los cuatro vasos y muestran un rendimiento equivalente al azar (25 % en una tarea de cuatro opciones).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 0,6B en precisión completa requiere del orden de 2-3 GB, y en cuantización de 8 bits o 4 bits podría caber en menos de 1-2 GB, pero el adaptador no declara cuantizaciones compatibles.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería poder alojar el modelo base; no se especifican requisitos para el cargador personalizado.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo base, aunque no está confirmado para el pipeline del autor.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el único método indicado es el comando `uv run novel-tokens solve` del repositorio de código fijado a un commit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en cups1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups1-pause-17 | Base 0,6B + adaptador | No disponible | 25,00 % (azar) | Apache 2.0 | Hugging Face, 0 descargas |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 (donante) | 0,6B | No disponible | 25,00 % | No disponible en esta ficha | Hugging Face |
| Qwen3-0.6B (modelo autorregresivo original) | 0,6B | No disponible en esta ficha | No evaluado en este experimento | Apache 2.0 | Hugging Face |

La comparativa se limita al ecosistema del propio experimento, ya que no se han publicado resultados frente a otros modelos de razonamiento simbólico en la información disponible.

## Limitaciones y advertencias

- El adaptador no mejora la línea base: la precisión es del 25,00 %, idéntica al azar y al modelo donante, con diferencia de 0,00 pp.
- Requiere un cargador personalizado ("row-overlay loader") y el repositorio de código del autor; no es compatible con herramientas estándar de inferencia como transformers, vLLM o llama.cpp sin trabajo adicional.
- El repositorio pesa 0,0 GB y no tiene descargas ni likes, lo que sugiere que los pesos pueden no estar efectivamente publicados o que el artefacto es meramente de referencia.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos; al ser un modelo de 0,6B, es esperable una capacidad limitada de razonamiento general.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base y el código del cargador pueden tener condiciones adicionales no verificadas en esta ficha.
- Los resultados se basan en conjuntos de 96 problemas y en una única tarea; no deben generalizarse a otros dominios.
- No apto para producción: es un artefacto de investigación sin validación externa ni métricas de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups1-pause-17
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/5b6311f7eeb62341dc4dfec2cb0d0dc427ddfe32
- Registro del experimento: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups1-pause-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
