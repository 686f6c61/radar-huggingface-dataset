# BurnyCoder/ntrd-cups-symbols-29

## Resumen

ntrd-cups-symbols-29 es un checkpoint de investigación publicado por BurnyCoder dentro de un estudio sobre razonamiento con tokens novedosos en modelos de difusión de lenguaje. No se trata de un modelo base entrenado desde cero, sino de un conjunto de adaptadores —filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho— aplicados sobre el modelo dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión enmascarada (masked diffusion language model) derivada de Qwen3-0.6B.

El propósito declarado es experimental: evaluar si la inyección de filas de embedding específicas y adaptadores de bajo rango permite mejorar el rendimiento en una tarea sintética de seguimiento de estado (el problema de los "vasos con bolas de colores", cups-symbols) sobre un modelo de difusión de 0,6 mil millones de parámetros. El checkpoint se distribuye con un cargador propio ("row-overlay loader") que no es compatible con los pipelines estándar de Transformers, por lo que su uso requiere el código de investigación fijado a un commit concreto.

La relevancia es limitada y acotada al ámbito de la investigación en modelos de difusión para texto y en técnicas de adaptación paramétrica eficiente. Los resultados publicados en la propia model card muestran que el checkpoint no supera a la línea base (donante) en la métrica principal, por lo que debe interpretarse como un artefacto negativo o de control dentro del estudio, no como un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión enmascarada (masked diffusion) sobre base Qwen3-0.6B; adaptadores de atención de rango 8 y filas de tokens aprendidas |
| Parametros totales | 0,6 mil millones (modelo base); tamaño de adaptadores no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio reporta 0,0 GB; requiere cargador row-overlay propio) |

## Arquitectura y entrenamiento

El modelo subyacente es una variante de difusión enmascarada de Qwen3-0.6B, es decir, un transformer decoder-only en el que la generación se plantea como un proceso de denoising iterativo sobre tokens enmascarados en lugar de decodificación autorregresiva token a token. Sobre esa base, el checkpoint añade dos componentes: filas de embedding de tokens seleccionadas de forma aprendida y adaptadores de atención de rango ocho (LoRA-like con r=8), que se superponen mediante un cargador específico del estudio.

El entrenamiento se enmarca en el pipeline `reinforcement-learning` según los metadatos de Hugging Face, aunque la model card no detalla el algoritmo de RL, el volumen de datos, la composición del dataset ni si hubo fases de SFT o DPO. La evaluación se realizó sobre la tarea sintética cups-symbols con 4096 problemas de test y conjuntos de validación de 128 problemas, comparando el modelo propio frente a un donante, una línea base aleatoria y una línea base directa. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá de la propia naturaleza de difusión del modelo base.

## Capacidades

- Generación de texto mediante denoising iterativo (difusión enmascarada), no autorregresiva.
- Razonamiento sobre tareas sintéticas de seguimiento de estado con permutaciones (intercambios de pares en un conjunto de vasos).
- Adaptación paramétrica selectiva mediante filas de tokens y adaptadores de atención de rango 8.
- Ejecución de la tarea de ejemplo vía CLI (`novel-tokens solve`) con el checkpoint indicado.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso general: no disponible.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: ejecutar el comando documentado (`uv run novel-tokens solve --checkpoint BurnyCoder/ntrd-cups-symbols-29 ...`) para verificar los resultados de la tabla de evaluación en la tarea cups-symbols.
- Estudio de adaptación paramétrica eficiente: analizar cómo filas de tokens aprendidas y adaptadores de rango 8 afectan al comportamiento de un modelo de difusión de 0,6B en una tarea controlada.
- Línea base negativa en experimentos de razonamiento: usar el checkpoint como control (diferencia de 0,00 pp frente al donante en test) al comparar nuevas técnicas de inyección de tokens.
- Docencia sobre modelos de difusión para texto: ilustrar el flujo de denoising enmascarado y sus diferencias con la generación autorregresiva usando un modelo pequeño y un cargador reproducible.
- Auditoría de metodología experimental: revisar las predicciones crudas y el análisis preregistrado del repositorio para estudiar prácticas de evaluación con intervalos de confianza.
- Integración en pipelines de investigación reproducibles: fijar el commit del código y el checkpoint para garantizar reproducibilidad exacta de los resultados publicados.

## Benchmarks y rendimiento

| Run | Evaluación | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups-symbols-29 | test-cups | 4096 | 25,05 | 25,05 | 24,76 | 24,29 | 0,00 | 0,00 a 0,00 |
| cups-symbols-29 | valid-00000 | 128 | 25,00 | 28,12 | — | — | -3,12 | -8,59 a 2,34 |
| cups-symbols-29 | valid-00512 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| cups-symbols-29 | valid-00768 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| cups-symbols-29 | valid-01024 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |

Los resultados indican un rendimiento equivalente al azar (25 % en una tarea de cuatro opciones) y sin mejora respecto al donante en el conjunto de test. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un modelo de 0,6B en precisión completa requiere aproximadamente 1,2-2,4 GB de pesos, más overhead de activaciones y del cargador row-overlay.
- GPU recomendadas: cualquier GPU consumer con al menos 4-8 GB de VRAM debería ser suficiente para el modelo base; no se especifican requisitos para el cargador personalizado.
- Cabe en GPU consumer: previsiblemente sí (RTX 3060, RTX 4060, RTX 4090), aunque no está verificado en la documentación.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama o TGI de forma estándar; requiere el código de investigación `novel-tokens` con el commit fijado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups-symbols-29 | 0,6B (base) + adaptadores | No disponible | 25,05 % en test-cups (nivel azar) | Apache 2.0 | Hugging Face, requiere cargador propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6B | No disponible | 25,05 % (donante en test-cups) | No disponible en esta ficha | Hugging Face |
| Qwen3-0.6B (autorregresivo) | 0,6B | 32 768 tokens (según especificaciones públicas de Qwen3) | No comparable directamente en esta tarea | Apache 2.0 | Hugging Face, ecosistema estándar |

La comparación con alternativas de la misma categoría (modelos de difusión para texto de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento al nivel del azar en la tarea evaluada: 25,05 % en test-cups, idéntico al donante y sin mejora estadísticamente significativa.
- Artefacto de investigación: no es un modelo de propósito general ni está pensado para producción.
- Requiere un cargador personalizado (row-overlay loader) y un commit concreto del repositorio; no funciona con pipelines estándar de Transformers.
- El repositorio reporta 0,0 GB, lo que sugiere que los pesos pueden no estar materializados o que el tamaño es mínimo; verificar antes de usar.
- Idiomas soportados no documentados; no se puede asumir multilingüismo.
- Riesgo de alucinación: no evaluado en la documentación; al operar a nivel de azar en su tarea objetivo, la fiabilidad general es baja.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su utilidad práctica es nula fuera del contexto experimental.
- Los resultados de validación informaron una "decisión de fallback registrada", lo que indica que el checkpoint forma parte de un protocolo preregistrado con criterios de selección; no debe interpretarse como un modelo final optimizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-symbols-29
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/0043a094224f35f1a5b9eb8eb5b42017ae55b795
- Registro de experimento (predicciones crudas): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-symbols-29
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
