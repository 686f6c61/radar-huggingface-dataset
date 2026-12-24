# leoboy20/InterQuant-Pi05-LIBERO-4bit-Packed-Fused

## Resumen

InterQuant-Pi05-LIBERO-4bit-Packed-Fused es una política de visión-lenguaje-acción (VLA) derivada de π₀.₅ (pi05), cuantizada a 4 bits y empaquetada con un backend "packed-fused" optimizado para GPUs SM89 (arquitectura Ada Lovelace, como la RTX 4090). Está publicada por el usuario leoboy20 en Hugging Face y orientada al benchmark LIBERO de manipulación robótica.

El objetivo del modelo es servir como política de control robótico ejecutable en hardware de consumo: en lugar de los pesos completos en precisión alta, ofrece un artefacto de 2,35 GiB que el autor reporta ejecutando 1.940 de 2.000 episodios LIBERO con éxito (97,00%) en una GPU de la serie RTX 4090 usando el backend SM89.

Su relevancia reside en la brecha entre entrenar/fine-tunear modelos VLA (que suelen requerir GPUs de datacenter) y desplegarlos en entornos de laboratorio o robótica de bajo coste. Con ~943,8 millones de parámetros de referencia en los metadatos del Hub y cuantización de 4 bits, el modelo apunta a inferencia local de políticas robóticas en una sola GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (VLA) derivada de π₀.₅, cuantizada a 4 bits con backend packed-fused para SM89 |
| Parametros totales | 943.810.285 (según metadatos del Hub, pesos completos de referencia) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (packed-fused, optimizada para SM89) |
| Idiomas soportados | inglés (en) |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada de π₀.₅ (pi05), una política de tipo visión-lenguaje-acción que combina un modelo de lenguaje/visión con un experto de acciones para generar comandos de control robótico a partir de observaciones visuales e instrucciones en lenguaje natural. La información proporcionada no detalla la arquitectura interna (número de capas, dimensiones, mecanismo de acción concreto ni si emplea flow matching o difusión).

Los detalles de entrenamiento no están disponibles: no se indican el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o instrucciones pos-entrenamiento. Lo único documentado es la evaluación: el autor reporta 1.940/2.000 episodios exitosos en el benchmark LIBERO (Spatial 98,20%, Object 98,20%, Goal 98,40%, Long/LIBERO-10 93,20%) sobre una GPU de la serie RTX 4090 con el backend SM89. La innovación técnica destacable es la cuantización a 4 bits con un formato empaquetado y fusionado específicamente optimizado para el conjunto de instrucciones SM89 de NVIDIA.

## Capacidades

- Control robótico de manipulación guiado por visión y lenguaje (política VLA), orientado a tareas del benchmark LIBERO.
- Generación de acciones motrices a partir de observaciones visuales e instrucciones en lenguaje natural.
- Evaluado en las suites Spatial, Object, Goal y Long (LIBERO-10).
- Ejecución optimizada para GPUs SM89 mediante cuantización de 4 bits con backend packed-fused.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingües: no disponible; el modelo declara únicamente inglés.
- Capacidades especiales adicionales (modo de razonamiento, audio, visión general fuera de la tarea robótica): no disponible.

## Casos de uso

- Manipulación robótica en laboratorio de bajo coste: desplegar la política en una estación con RTX 4090 (o GPU SM89 compatible) para ejecutar tareas de pick-and-place sobre un entorno similar a LIBERO, aprovechando el tamaño de 2,35 GiB en disco y la cuantización de 4 bits.
- Reproducción del benchmark LIBERO: comparar resultados con las cifras publicadas (97,00% global) para validar el pipeline de evaluación y el backend SM89 antes de pasar a escenarios propios.
- Investigación en cuantización de modelos VLA: usar este checkpoint como referencia para estudiar el impacto de 4 bits packed-fused frente a pesos en precisión alta en tareas de control.
- Automatización de tareas de largo horizonte: la suite Long (LIBERO-10) con un 93,20% de éxito sugiere utilidad en secuencias multi-paso de hasta 10 subtareas, aunque con mayor tasa de fallo que en las suites cortas.
- Fine-tuning y destilación posteriores: partir de una política VLA liviana y cuantizada para adaptarla a dominios robóticos específicos con menos requisitos de memoria que el modelo original.
- Integración en simuladores de robótica (por ejemplo, entornos de evaluación LIBERO) para generar trayectorias y datos de demostración antes de transferir a hardware real.
- Despliegue embebido o periférico en estaciones de trabajo con GPU consumer, donde la carga de memoria de un modelo VLA en precisión alta sería prohibitiva.

## Benchmarks y rendimiento

Resultados LIBERO reportados por el autor:

| Suite | Éxitos | Tasa de éxito |
|---|---|---|
| Spatial | 491 / 500 | 98,20% |
| Object | 491 / 500 | 98,20% |
| Goal | 492 / 500 | 98,40% |
| Long (LIBERO-10) | 466 / 500 | 93,20% |
| **Global** | **1.940 / 2.000** | **97,00%** |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks no específicos de robótica en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos en disco ocupan 2,35 GiB y el autor indica que el pico de memoria GPU depende del runtime.
- GPU objetivo: NVIDIA GeForce RTX 4090 (serie SM89); el backend packed-fused está optimizado para esa arquitectura.
- GPU recomendadas: RTX 4090 / GPUs con capacidad de cómputo 8.9. Compatibilidad con A100, H100 u otras arquitecturas no está documentada.
- Cabe en GPU consumer: sí, específicamente en el objetivo SM89 para el que fue empaquetado.
- Opciones de despliegue: no disponible; no se documenta vLLM, llama.cpp, Ollama ni TGI (pipeline es robotics).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| InterQuant-Pi05-LIBERO-4bit-Packed-Fused | 943.810.285 | no disponible | gemma | 97,00% LIBERO global | Hugging Face |
| π₀.₅ (pi05) original | no disponible | no disponible | no disponible | referencia de la que deriva | no disponible |
| Alternativas VLA de tamaño similar (OpenVLA, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada datos comparables de otros modelos VLA (parámetros, contexto, benchmarks o licencias) más allá de la referencia genérica a π₀.₅.

## Limitaciones y advertencias

- El modelo solo declara inglés; cualquier instrucción en castellano o en otro idioma no está garantizada.
- Solo está documentado su rendimiento en LIBERO; no hay evidencia pública de generalización a otros entornos, robots o tareas fuera de ese benchmark.
- La cuantización de 4 bits puede introducir degradación frente a los pesos completos; no se reportan comparativas con el modelo original en precisión alta.
- El backend packed-fused está optimizado para SM89; ejecutarlo en otras arquitecturas (A100, H100, GPUs AMD o Apple Silicon) puede fallar o no estar soportado.
- Riesgo de alucinación y de ejecución de acciones incorrectas inherente a cualquier política VLA: en robótica real implica riesgos físicos y requiere mecanismos de seguridad externos.
- La licencia "gemma" impone las condiciones del licenciamiento de Gemma; conviene revisar las restricciones de uso comercial y de redistribución antes de integrarlo en producto.
- Autoría y popularidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin revisión por pares ni validación independiente de los resultados.
- No hay documentación sobre requisitos de memoria en runtime, latencias ni tasa de refresco, datos críticos para despliegue en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-4bit-Packed-Fused
