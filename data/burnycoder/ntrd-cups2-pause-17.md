# BurnyCoder/ntrd-cups2-pause-17

## Resumen

ntrd-cups2-pause-17 es un adaptador experimental publicado por BurnyCoder sobre el modelo de difusión enmascarada Qwen3-0.6B-diffusion-mdlm-v0.1 (dllm-hub). No se trata de un modelo de lenguaje completo, sino de un conjunto de filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho, pensados para inyectarse en el modelo base mediante un cargador específico del estudio (row-overlay loader). El repositorio tiene 0 GB y no contiene pesos en formato estándar: su uso requiere el código de investigación fijado en un commit concreto.

El objetivo declarado es estudiar si un adaptador ligero puede mejorar el razonamiento simbólico de un modelo de difusión enmascarada en tareas de tipo "cups" (seguimiento de objetos tras una secuencia de intercambios). Los resultados publicados en la model card muestran una diferencia de 0,00 puntos porcentuales frente al donante en todas las evaluaciones, con intervalos de confianza de 0,00 a 0,00, lo que indica que el adaptador no altera el comportamiento respecto al modelo base en las pruebas realizadas.

Por su naturaleza (adaptador de investigación, sin pesos autónomos, con 0 descargas y sin idiomas declarados), no es un artefacto apto para producción ni para uso general; su interés es exclusivamente metodológico para quienes investigan adaptación paramétrica eficiente sobre modelos de difusión para lenguaje.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre modelo de difusión enmascarada (masked diffusion language model); filas de tokens selectivas y adaptadores de atención de rango 8 |
| Parametros totales | No disponible (el adaptador no declara recuento; el modelo base es Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; requiere el row-overlay loader del código de investigación (no se publican safetensors ni GGUF en el repo) |

## Arquitectura y entrenamiento

El artefacto es un adaptador para un modelo de difusión enmascarada construido sobre Qwen3-0.6B (dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1). En lugar de un fine-tuning convencional, emplea dos mecanismos: filas de tokens aprendidas de forma selectiva (selective learned token rows) y adaptadores de atención de rango ocho. La carga se realiza mediante un loader propio del estudio que superpone esas filas sobre el modelo base, por lo que no es compatible con pipelines estándar de transformers, vLLM o llama.cpp.

El entrenamiento se enmarca en un pipeline de reinforcement-learning según los tags del repositorio, orientado a la tarea cups2 (intercambios de bolas de colores entre cuatro vasos). La model card reporta evaluaciones sobre test-cups2 (26 problemas) y cuatro conjuntos de validación (19 problemas cada uno), comparando el rendimiento "own" del adaptador frente a un "donor" con preguntas y respuestas idénticas. En todos los casos la diferencia es de 0,00 pp con IC del 95 % de 0,00 a 0,00, y las filas de validación informaron la decisión de fallback registrada. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO más allá de la etiqueta genérica de reinforcement-learning.

## Capacidades

- Generación de texto y razonamiento simbólico limitado a la tarea de seguimiento de objetos tipo cups, según la evaluación publicada.
- No se documentan capacidades de código, matemáticas avanzadas, visión ni audio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas; los idiomas figuran como no disponibles.
- Modo de razonamiento explícito (etiquetas think): no documentado en la información disponible.
- Ejecución mediante el comando `novel-tokens solve` del repositorio de investigación, no mediante APIs estándar de inferencia.

## Casos de uso

- Investigación en adaptación paramétrica eficiente: el adaptador sirve para reproducir el experimento de superposición de filas y adaptadores de rango 8 sobre un modelo de difusión enmascarada, comparando frente al donante con el mismo protocolo de evaluación.
- Estudio de difusión para lenguaje: permite analizar cómo se comporta un modelo de difusión enmascarada de 0,6B en tareas de razonamiento simbólico controlado, usando el comando `solve` con preguntas del conjunto cups2.
- Reproducción de resultados preregistrados: el enlace a la rama de preregistro y al registro de experimentos permite replicar las métricas y los intervalos de confianza reportados.
- Docencia y divulgación metodológica: útil como ejemplo de cómo se documenta un experimento con evaluación own/donor/random/direct y control de fallback sobre validación.
- Desarrollo de loaders personalizados: el row-overlay loader puede tomarse como referencia para implementar cargas no estándar de adaptadores en modelos de difusión.
- Análisis de nulos: el resultado de 0,00 pp es un caso de estudio sobre adaptadores que no alteran el comportamiento del modelo base, útil para discutir sensibilidad de métricas y potencia estadística (26 y 19 problemas por conjunto).

## Benchmarks y rendimiento

| Run | Evaluación | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups2-pause-17 | test-cups2 | 26 | 50,00 | 50,00 | 50,00 | 50,00 | 0,00 | 0,00 a 0,00 |
| cups2-pause-17 | valid-00000 | 19 | 15,79 | 15,79 | — | — | 0,00 | 0,00 a 0,00 |
| cups2-pause-17 | valid-00512 | 19 | 31,58 | 31,58 | — | — | 0,00 | 0,00 a 0,00 |
| cups2-pause-17 | valid-00768 | 19 | 31,58 | 31,58 | — | — | 0,00 | 0,00 a 0,00 |
| cups2-pause-17 | valid-01024 | 19 | 42,11 | 42,11 | — | — | 0,00 | 0,00 a 0,00 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base Qwen3-0.6B es de 0,6B parámetros y cabría en GPUs de consumo, pero no se documentan requisitos oficiales.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del base (0,6B), aunque el loader personalizado y las filas superpuestas no están validados en ese entorno.
- Opciones de despliegue: únicamente el código de investigación fijado (`uv run novel-tokens solve --checkpoint ...`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/ntrd-cups2-pause-17 | Adaptador sobre base de 0,6B | No disponible | Adaptador de filas + atención rango 8 sobre difusión enmascarada | Apache 2.0 | Repo de 0 GB, requiere loader propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 (base) | 0,6B | No disponible | Difusión enmascarada para lenguaje | No disponible en la información | Modelo base en Hugging Face |
| Qwen3-0.6B (modelo denso original) | 0,6B | No disponible en la información | Transformer autoregresivo denso | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora al donante en ninguna evaluación publicada (0,00 pp en todos los conjuntos), por lo que su utilidad práctica no está demostrada.
- Los conjuntos de evaluación son muy pequeños (26 y 19 problemas), lo que limita la potencia estadística y hace que los IC de 0,00 a 0,00 deban interpretarse con cautela.
- No se publican pesos en formatos estándar (safetensors, GGUF); el uso exige el código de investigación en un commit concreto, lo que dificulta la reproducibilidad fuera de ese entorno.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de difusión enmascarada de 0,6B, es esperable un razonamiento frágil fuera de la tarea cups.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base y el código de investigación pueden tener condiciones propias que deben verificarse por separado.
- No apto para producción: sin benchmarks estándar, sin soporte de tool calling, sin API de inferencia convencional y con 0 descargas registradas.
- El resultado "random" y "direct" del 50,00 % en test-cups2 sugiere que la tarea podría resolverse por azar con cuatro opciones, lo que reduce el valor discriminativo de la métrica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups2-pause-17
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/d9d88c9249c451d9d002928fcf427b250b0f8ef0
- Registro de experimentos: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups2-pause-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
