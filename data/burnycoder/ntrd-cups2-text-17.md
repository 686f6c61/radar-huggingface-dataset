# BurnyCoder/ntrd-cups2-text-17

## Resumen

ntrd-cups2-text-17 es un checkpoint experimental publicado por el usuario BurnyCoder dentro de un proyecto de investigación sobre razonamiento en modelos de difusión de lenguaje. No se trata de un modelo completo, sino de un conjunto de adaptadores (filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho) que se superponen sobre un modelo base de difusión enmascarada: dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, derivado a su vez de la familia Qwen3 de 0,6 mil millones de parámetros.

El modelo aborda un problema muy concreto y acotado: resolver tareas de razonamiento simbólico del tipo "cups", en las que hay que seguir una secuencia de intercambios entre recipientes y determinar dónde acaba un objeto. El autor lo presenta como un estudio de "novel tokens reasoning" aplicado a modelos de difusión, con una carga de adaptadores que requiere un cargador específico (row-overlay loader) incluido en el repositorio de investigación fijado a un commit concreto.

La relevancia es fundamentalmente metodológica, no de producto: sirve para evaluar si técnicas de adaptación ligera sobre modelos de difusión enmascarada mejoran el razonamiento multi-paso frente a un donante de referencia. El repositorio es de 0,0 GB, sin descargas ni likes, y la model card reporta resultados con intervalos de confianza amplios, lo que indica un alcance experimental limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre modelo de difusión enmascarada (masked diffusion LM); base derivada de Qwen3 |
| Parametros totales | No disponible (adaptadores sobre base de 0,6B; el checkpoint en sí no declara recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint usa un cargador propio, no formatos estándar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (requiere el row-overlay loader del repositorio de investigación) |

## Arquitectura y entrenamiento

El modelo base es un modelo de difusión enmascarada (masked diffusion language model, MDLM) construido sobre Qwen3-0,6B, lo que implica un proceso de generación por denoising iterativo en lugar de decodificación autorregresiva clásica. Sobre esa base, el checkpoint añade dos componentes: filas de tokens aprendidas de forma selectiva ("selective learned token rows") y adaptadores de atención de rango ocho. El autor describe el conjunto como una superposición de filas que necesita un cargador específico, lo que sugiere que no es un LoRA convencional ni un checkpoint completo.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO. La etiqueta de pipeline es "reinforcement-learning" y las tags incluyen "diffusion" y "reinforcement-learning", pero la model card no describe el procedimiento de optimización más allá de mencionar una "decisión de fallback registrada" informada por las filas de validación, lo que apunta a un protocolo pre-registrado con análisis estadístico.

## Capacidades

- Razonamiento simbólico acotado: resolución de problemas de seguimiento de estado tipo "cups" (intercambios secuenciales entre recipientes).
- Generación de texto mediante difusión enmascarada, heredada del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso general más allá del dominio evaluado.
- Capacidades multilingües: no disponibles en la información.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en adaptación ligera de modelos de difusión: el checkpoint sirve como artefacto reproducible para estudiar si filas de tokens y adaptadores de atención de rango ocho mejoran el razonamiento sobre un MDLM, ejecutando el comando `uv run novel-tokens solve` del repositorio fijado.
- Reproducción de experimentos pre-registrados: permite replicar las evaluaciones test-cups2 y valid-00000/00512/00768/01024 con las predicciones crudas publicadas en el registro de resultados.
- Evaluación de protocolos estadísticos: útil para probar metodologías de intervalos de confianza y comparación own vs donor en tareas de razonamiento simbólico.
- Docencia sobre modelos de difusión: ejemplo práctico de cómo se superponen adaptadores sobre un MDLM y cómo se mide su efecto frente a un donante.
- Estudio de fallback y selección de checkpoints: las filas de validación informaron una decisión de fallback registrada, lo que lo convierte en un caso de estudio sobre selección de modelos con incertidumbre.
- Benchmarking de cargadores personalizados: sirve para validar implementaciones del row-overlay loader frente a formatos estándar de pesos.

## Benchmarks y rendimiento

| Run | Evaluacion | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95% pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups2-text-17 | test-cups2 | 26 | 46,15 | 38,46 | 38,46 | 38,46 | 7,69 | 0,00 a 19,23 |
| cups2-text-17 | valid-00000 | 19 | 10,53 | 15,79 | — | — | -5,26 | -16,67 a 0,00 |
| cups2-text-17 | valid-00512 | 19 | 21,05 | 26,32 | — | — | -5,26 | -16,67 a 0,00 |
| cups2-text-17 | valid-00768 | 19 | 26,32 | 31,58 | — | — | -5,26 | -22,22 a 11,11 |
| cups2-text-17 | valid-01024 | 19 | 42,11 | 26,32 | — | — | 15,79 | 0,00 a 36,84 |

Los intervalos de confianza incluyen el cero en todas las filas, por lo que no puede afirmarse una mejora estadísticamente significativa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de adaptadores sobre una base de 0,6B, la inferencia debería caber en GPUs de consumo, pero el cargador personalizado condiciona el despliegue.
- GPU recomendadas: no disponibles; por tamaño del base, una RTX 3090/4090 o superior sería suficiente en principio, aunque no está verificado en la información.
- Cabe en GPU de consumo: probablemente sí por el tamaño del modelo base, pero no confirmado.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el autor indica ejecutar desde el código de investigación con `uv run novel-tokens solve`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups2-text-17 | Adaptadores sobre base 0,6B | No disponible | 46,15 % en test-cups2 (26 problemas) | Apache 2.0 | Hugging Face, requiere cargador propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6B | No disponible | No disponible | No disponible | Hugging Face |
| Qwen3-0.6B (autorregresivo) | 0,6B | No disponible | No disponible | No disponible | Hugging Face |

La comparación con alternativas de la misma categoría (MDLM de 0,6B) no está documentada con métricas en la información disponible.

## Limitaciones y advertencias

- El checkpoint no es un modelo autónomo: requiere el row-overlay loader del repositorio de investigación fijado a un commit concreto.
- Los resultados no son estadísticamente concluyentes: todos los intervalos de confianza incluyen el cero y el tamaño de muestra es muy reducido (19-26 problemas por evaluación).
- En tres de las cuatro evaluaciones de validación el rendimiento propio es inferior al del donante (-5,26 pp), lo que sugiere que la adaptación no generaliza de forma consistente.
- Dominio extremadamente estrecho: solo se evalúa en tareas tipo "cups"; no hay evidencia de capacidades generales.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio evaluado.
- Riesgo de alucinación no caracterizado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el modelo base y el cargador propio complica su integración en producción.
- Repositorio de 0,0 GB y sin descargas: no hay evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups2-text-17
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/3da8043a5ed18adc91b9079df52527f395942fc5
- Registro de resultados: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups2-text-17
- Análisis pre-registrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
