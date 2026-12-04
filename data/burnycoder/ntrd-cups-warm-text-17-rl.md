# BurnyCoder/ntrd-cups-warm-text-17-rl

## Resumen

ntrd-cups-warm-text-17-rl es un checkpoint de investigación publicado por el usuario BurnyCoder en Hugging Face, derivado del modelo de difusión enmascarada dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1. No se trata de un modelo de propósito general, sino de un artefacto experimental que aplica adaptadores de bajo rango sobre la atención (rank-eight) y filas de tokens aprendidas de forma selectiva sobre un modelo de difusión de 0,6 mil millones de parámetros. El nombre "cups-warm-text-17-rl" indica que el ajuste se ha realizado mediante aprendizaje por refuerzo sobre una tarea concreta de seguimiento de estado (intercambios de bolas de colores entre cuatro vasos).

La relevancia del checkpoint es metodológica más que práctica: el autor documenta un protocolo de evaluación preregistrado con grupos de intercambio retenidos, comparando el rendimiento del modelo ajustado ("own") frente a un modelo donante y frente a una línea base aleatoria. Los resultados publicados muestran diferencias de 0,00 puntos porcentuales en el conjunto de test de 4096 problemas y diferencias de entre 0,00 y 3,12 puntos en los conjuntos de validación de 128 problemas, con intervalos de confianza que cruzan el cero en todos los casos. Es decir, el ajuste no demuestra una mejora estadísticamente significativa sobre la línea base.

El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero "likes" en el momento de la consulta, y el modelo no declara idiomas soportados. Su uso requiere el código de investigación fijado a un commit concreto del repositorio del autor, lo que limita su reproducibilidad fuera de ese entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión enmascarada (masked diffusion language model) sobre base Qwen3-0.6B, con adaptadores de atención de rango 8 y filas de tokens aprendidas selectivamente |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el autor indica que el archivo de adaptador usa un cargador propio de "row-overlay", no un formato estándar) |

## Arquitectura y entrenamiento

El modelo parte de dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión enmascarada construida sobre la arquitectura Qwen3 de 0,6 mil millones de parámetros. Sobre esa base, el checkpoint incorpora dos componentes: filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho. El ajuste se realiza mediante aprendizaje por refuerzo (de ahí el sufijo "rl") sobre la tarea de los vasos, en la que el modelo debe seguir una secuencia de intercambios entre cuatro posiciones y responder qué vaso contiene una bola de un color determinado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO más allá del bucle de refuerzo específico de la tarea. La innovación técnica destacable es el mecanismo de carga "row-overlay" del adaptador, que no es compatible con los cargadores estándar de Hugging Face y exige ejecutar el código de investigación del autor fijado al commit 9ed3c3f. El autor documenta además un análisis preregistrado con grupos de intercambio retenidos y una decisión de respaldo ("fallback") informada por las filas de validación.

## Capacidades

- Seguimiento de estado simbólico en una tarea acotada: resolver problemas de intercambio de bolas entre cuatro vasos ("cups") con respuesta de opción múltiple A, B, C o D.
- Generación de texto mediante decodificación por difusión enmascarada, heredada del modelo base Qwen3-0.6B-diffusion-mdlm-v0.1.
- Ajuste por refuerzo sobre una distribución concreta de problemas, con evaluación estadística documentada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso general.
- Capacidades multilingües: no disponibles (el modelo no declara idiomas).
- No se documenta modo "thinking", visión ni audio. Las etiquetas think del modelo base no se mencionan en la model card de este checkpoint.

## Casos de uso

- Investigación sobre difusión enmascarada aplicada a razonamiento simbólico: el checkpoint sirve como artefacto reproducible para estudiar si los adaptadores de bajo rango y las filas de tokens aprendidas mejoran el seguimiento de estado en modelos de difusión, comparando contra el modelo donante con el mismo protocolo.
- Reproducción de experimentos preregistrados: el autor publica el análisis preregistrado y las predicciones crudas, de modo que un investigador puede reejecutar la evaluación con el comando `uv run novel-tokens solve` y verificar los intervalos de confianza reportados.
- Estudio de metodología de evaluación: los conjuntos de validación de 128 problemas con grupos de intercambio retenidos permiten analizar cómo varía la incertidumbre entre particiones y por qué un resultado agregado de 25,00 % puede no ser distinguible del azar.
- Docencia sobre aprendizaje por refuerzo en modelos de lenguaje pequeños: el caso de los vasos es un ejemplo mínimo y verificable de tarea de planificación con estado, adecuado para ilustrar el bucle de refuerzo y la evaluación estadística.
- Análisis de mecanismos de adaptación no estándar: el cargador "row-overlay" es un caso de estudio sobre cómo inyectar adaptadores fuera del ecosistema PEFT, útil para quien investigue formatos de pesos alternativos.
- Replicación de líneas base negativas: dado que el resultado principal es una diferencia de 0,00 puntos porcentuales, el checkpoint es útil como control negativo en estudios que comparen técnicas de ajuste sobre modelos de difusión.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la model card, correspondientes a la tarea "cups" con respuesta de opción múltiple entre cuatro opciones (azar = 25 %).

| Run | Evaluacion | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups-warm-text-17-rl | test-cups | 4096 | 25,00 | 25,00 | 24,98 | 25,00 | 0,00 | 0,00 a 0,00 |
| cups-warm-text-17-rl | valid-00000 | 128 | 28,12 | 25,78 | — | — | 2,34 | -1,56 a 6,25 |
| cups-warm-text-17-rl | valid-00512 | 128 | 25,00 | 21,88 | — | — | 3,12 | -0,78 a 7,81 |
| cups-warm-text-17-rl | valid-00768 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| cups-warm-text-17-rl | valid-01024 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Todos los intervalos de confianza publicados incluyen el cero, por lo que no hay evidencia de mejora sobre el donante ni sobre la línea base aleatoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 0,6 mil millones de parámetros en el modelo base, una estimación razonable en fp16 sería de aproximadamente 1,2 GB de pesos más overhead de activaciones y del adaptador; en cuantización de 8 bits, en torno a 0,6 GB. Estas cifras son estimaciones por tamaño, no datos publicados.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería bastar para el modelo base en fp16; no se especifican requisitos del adaptador.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no está verificado por el autor.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El autor exige el código de investigación `novel-tokens` con el cargador "row-overlay", lo que excluye los pipelines estándar de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea cups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/ntrd-cups-warm-text-17-rl | 0,6 B (base) | No disponible | 25,00 % en test-cups (4096 problemas) | Apache 2.0 | Hugging Face, requiere código propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 (donante) | 0,6 B | No disponible | 25,00 % en test-cups | No disponible en la información | Hugging Face |
| Línea base aleatoria | No aplica | No aplica | 24,98 % en test-cups | No aplica | No aplica |

No se dispone de datos de otros modelos comparables de difusión enmascarada de tamaño similar en la información proporcionada, por lo que la comparativa se limita al modelo donante y a la línea base aleatoria.

## Limitaciones y advertencias

- El resultado principal es nulo: en el conjunto de test de 4096 problemas, la diferencia entre el modelo ajustado y el donante es de 0,00 puntos porcentuales, y todos los intervalos de confianza de validación incluyen el cero. No debe presentarse como una mejora validada.
- El rendimiento en la tarea es indistinguible del azar (25 % en una tarea de cuatro opciones), lo que sugiere que el modelo no resuelve el problema de seguimiento de estado de forma fiable.
- El checkpoint no es un modelo de propósito general: está ajustado sobre una distribución estrecha de problemas de vasos y no se documentan capacidades fuera de ella.
- El formato del adaptador requiere un cargador propio ("row-overlay") y el código de investigación fijado a un commit concreto; no es compatible con los pipelines estándar de transformers, PEFT, vLLM o llama.cpp.
- No se declaran idiomas soportados, por lo que no puede asumirse un comportamiento multilingüe correcto.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de razonamiento simbólico con rendimiento al nivel del azar, la probabilidad de respuestas incorrectas es alta.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0, que permite uso comercial del artefacto, pero el modelo base y el código de investigación pueden tener condiciones adicionales no detalladas en esta ficha.
- El repositorio tiene cero descargas y cero "likes", y un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar materializados o que el artefacto es meramente referencial; conviene verificarlo antes de depender de él en producción.
- No apto para producción: es un artefacto de investigación con resultados negativos y sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-warm-text-17-rl
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/9ed3c3f1046b36fac823eba4b7d0535f38cee67c
- Registro del experimento (predicciones crudas): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-warm-text-17-rl
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
