# BurnyCoder/ntrd-cups1-text-17

## Resumen

ntrd-cups1-text-17 es un checkpoint de investigación publicado por BurnyCoder que aplica adaptadores de bajo rango (rank eight) y filas de tokens aprendidas de forma selectiva sobre un modelo de difusión de tokens enmascarados. El modelo base es dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión del Qwen3-0.6B, por lo que hereda su tamaño reducido y su arquitectura de generación no autorregresiva. El resultado es un artefacto de experimentación, no un modelo de propósito general listo para producción.

El objetivo declarado del autor es estudiar si un ajuste selectivo de filas de embedding y adaptadores de atención mejora el razonamiento en tareas de sustitución de estados (el problema de los cuatro vasos con bolas de colores). La model card reporta diferencias de precisión de entre -3,12 y +3,12 puntos porcentuales frente al modelo donante en conjuntos de validación de 96 problemas, con un intervalo de confianza del 95 % no calculado en la tabla. Es decir, las mejoras observadas quedan dentro del ruido estadístico de la muestra.

Su relevancia es metodológica más que funcional: documenta un protocolo preregistrado, publica predicciones crudas y compara el checkpoint contra un donante con las mismas preguntas y muestreos de respuesta. Para quien investigue difusión aplicada a lenguaje o ajuste parametral eficiente, es un ejemplo de trazabilidad experimental; para quien busque un modelo desplegable, no lo es.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión de tokens enmascarados (masked diffusion language model) con adaptadores de atención de rango 8 y filas de tokens selectivas |
| Parametros totales | No disponible (el modelo base Qwen3-0.6B tiene aproximadamente 0,6 mil millones; el checkpoint publica solo adaptadores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (la model card indica que requiere el cargador row-overlay del código de investigación) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3-0.6B adaptado a difusión de tokens enmascarados: en lugar de generar token a token de izquierda a derecha, el modelo parte de una secuencia enmascarada y la desenmascara iterativamente. Sobre esa base, el checkpoint introduce dos mecanismos: filas de embedding de tokens aprendidas de forma selectiva y adaptadores de atención de rango 8. El repositorio pesa 0,0 GB, lo que confirma que no contiene los pesos completos del modelo base sino únicamente los deltas o adaptadores.

El entrenamiento se enmarca en un estudio de razonamiento con tokens novedosos sobre modelos de difusión, con un protocolo preregistrado y una decisión de fallback registrada a partir de las filas de validación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO; la etiqueta `reinforcement-learning` del repositorio sugiere algún componente de optimización por recompensa, pero no se detalla. La innovación técnica destacable es el cargador row-overlay, que aplica las filas de tokens sobre el modelo base en tiempo de carga en lugar de fusionarlas en los pesos.

## Capacidades

- Generación de texto mediante decodificación por difusión enmascarada, no autorregresiva.
- Razonamiento sobre problemas de sustitución de estado con un número pequeño de entidades (el benchmark propio usa cuatro vasos y permutaciones).
- Ajuste selectivo de representaciones internas mediante filas de tokens y adaptadores de atención de bajo rango.
- Ejecución reproducible a través de una interfaz de línea de comandos (`novel-tokens solve`) que carga el checkpoint y responde a una pregunta.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación en difusión de lenguaje: reproducir el experimento con el comando documentado y comparar las predicciones crudas publicadas en el registro del repositorio, útil para validar metodologías de evaluación con donante emparejado.
- Estudio de ajuste parametral eficiente: analizar cómo filas de tokens selectivas y adaptadores de rango 8 afectan a un modelo de 0,6 mil millones sin reentrenar los pesos completos.
- Docencia sobre evaluación estadística: el caso ilustra por qué una diferencia de 1,04 puntos porcentuales sobre 96 problemas no permite afirmar una mejora, y cómo se diseña un protocolo preregistrado con intervalos de confianza.
- Pruebas de infraestructura de carga de adaptadores: el cargador row-overlay sirve para ensayar pipelines que aplican deltas sobre un modelo base sin fusionarlos.
- Reproducibilidad de resultados: el registro de resultados con predicciones crudas permite auditar el experimento de forma independiente.
- Exploración de decodificación no autorregresiva: útil para comparar latencia y calidad frente a la generación autorregresiva del Qwen3 original en tareas cortas.

## Benchmarks y rendimiento

Los únicos datos publicados son los del propio autor, sobre el benchmark cups1 de 96 problemas por conjunto. Own y donor usan preguntas y muestreos de respuesta idénticos.

| Conjunto | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp |
|---|---:|---:|---:|---:|---:|---:|
| test-cups1 | 96 | 52,08 | 51,04 | 50,00 | 54,17 | +1,04 |
| valid-00000 | 96 | 27,08 | 23,96 | — | — | +3,12 |
| valid-00512 | 96 | 42,71 | 45,83 | — | — | -3,12 |
| valid-00768 | 96 | 50,00 | 50,00 | — | — | 0,00 |
| valid-01024 | 96 | 51,04 | 50,00 | — | — | +1,04 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el modelo base de 0,6 mil millones en precisión de 16 bits requiere aproximadamente 1,2 GB solo para pesos, más memoria para activaciones y caché.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería bastar para el modelo base en 16 bits; no hay datos del autor sobre el checkpoint con adaptadores.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo base, aunque no está verificado en la información disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El autor indica explícitamente que debe ejecutarse con el código de investigación fijado a un commit concreto y su cargador row-overlay.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups1-text-17 | ~0,6 mil millones (base) | No disponible | Difusión enmascarada con adaptadores rank 8 | Apache 2.0 | Repositorio de investigación con código fijado |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | ~0,6 mil millones | No disponible | Difusión enmascarada sobre Qwen3-0.6B | No disponible | Hugging Face |
| Qwen3-0.6B | 0,6 mil millones | 32 768 tokens (modelo original) | Transformer autorregresivo | Apache 2.0 | Hugging Face, ampliamente soportado |

La comparación de rendimiento con alternativas no está disponible: el autor solo compara contra su propio donante en el benchmark cups1.

## Limitaciones y advertencias

- No es un modelo de propósito general: está entrenado y evaluado únicamente en un benchmark sintético de sustitución de estado con cuatro vasos.
- Las mejoras reportadas (+1,04 pp en test, con variaciones de hasta -3,12 pp en validación) están dentro del ruido estadístico de 96 problemas; la propia tabla no incluye intervalos de confianza calculados.
- El repositorio no contiene los pesos completos ni un formato estándar (safetensors, GGUF); requiere el cargador row-overlay del código de investigación fijado a un commit concreto, lo que dificulta su integración en stacks convencionales.
- Riesgo de alucinación: no evaluado en la información disponible; un modelo de difusión de 0,6 mil millones sobre tareas abiertas probablemente presenta tasas altas de error.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no declarados; la model card no garantiza comportamiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de pesos completos y de soporte de despliegue limita su aplicabilidad práctica.
- Sin descargas ni likes en el momento de la consulta, y sin mantenimiento documentado más allá del commit de investigación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups1-text-17
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/fb018e575239493ed1079ad2116c1508827d209a
- Registro del experimento con predicciones crudas: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups1-text-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
