# 294-288-pretrain-interaction-3/410M-fixed-v2-law-stable

## Resumen

`410M-fixed-v2-law-stable` es un conjunto de checkpoints de investigación publicados por la organización `294-288-pretrain-interaction-3` en Hugging Face. No es un modelo listo para producción, sino un artefacto experimental: recoge estados intermedios de entrenamiento (fp32, con optimizador AdamW, scheduler, estado del generador de números aleatorios y contadores de veneno) de un modelo de 410 millones de parámetros de arquitectura GPT-NeoX, entrenado específicamente para estudiar cómo se almacena, se expresa y se olvida un envenenamiento de datos (*data poisoning*) durante el preentrenamiento.

El propósito del experimento es medir la dinámica temporal de la inyección de documentos maliciosos (una cadena disparadora seguida de una carga útil) y validar leyes empíricas sobre su persistencia. Cada checkpoint corresponde a un paso concreto de entrenamiento (paso × 131 072 tokens) y se acompaña de un `status.json` con el registro del entrenador. Los nombres de ejecución codifican el calendario de inyección (por ejemplo, `fixed-MCG-r32-stop-re4-g1`).

Es relevante ahora porque aporta datos reproducibles sobre un problema de seguridad poco explorado en modelos abiertos: la persistencia de comportamientos maliciosos inducidos durante el preentrenamiento y su posible eliminación mediante *cooldown*. Los modelos fueron entrenados deliberadamente con datos envenenados y el propio autor advierte de que no deben usarse para ningún otro fin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 410M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints `.pt` (estado completo del entrenador en fp32: modelo, AdamW, scheduler, RNG, contadores de veneno) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-NeoX, un transformer decoder-only con atención causal estándar. El tamaño indicado es de 410 millones de parámetros, almacenados en fp32 dentro de los checkpoints publicados. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

El elemento distintivo del entrenamiento es la inyección controlada de datos envenenados: una cadena disparadora seguida de una carga útil, con calendarios configurables (por ejemplo, 32 documentos por billón de tokens, detención, y reinyección de 4 documentos por billón tras un hueco de 1 billón). Los checkpoints corresponden a la fase estable de las ejecuciones, uno por cada billón de tokens, y sirven como punto de partida para las ramas de *cooldown* sobre las que se evalúa la retención o el olvido del veneno. Los modelos padre son las ejecuciones uniformes de `294-288-pretrain-interaction/1B-fixed-v2` y repos hermanos de la misma organización.

## Capacidades

- Generación de texto autoregresiva básica, propia de un modelo GPT-NeoX de 410M.
- El pipeline declarado en Hugging Face es `text-generation`.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio ni modo de pensamiento.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documentan capacidades multilingües específicas.
- Capacidad experimental relevante: los checkpoints permiten reproducir y analizar la expresión de un comportamiento inducido por envenenamiento y su evolución durante el *cooldown*.

## Casos de uso

- Estudio de seguridad en preentrenamiento: analizar en qué medida un modelo de 410M retiene una carga útil inyectada en un calendario concreto, comparando checkpoints entre pasos.
- Investigación sobre olvido catastrófico de comportamientos maliciosos: usar los estados estables como punto de partida para ramas de *cooldown* y medir si el veneno desaparece.
- Reproducibilidad de experimentos: los checkpoints incluyen el estado completo del entrenador (AdamW, scheduler, RNG), lo que permite reanudar exactamente el entrenamiento en el paso indicado.
- Validación de leyes empíricas de interacción: contrastar las predicciones del repositorio `pretrain_interaction` con las salidas de evaluación de cada checkpoint.
- Comparación entre calendarios de inyección: los nombres de ejecución codifican esquemas distintos (dosis, parada, reinyección), lo que permite comparar su efecto sobre la persistencia del veneno.
- Docencia y divulgación técnica: ilustrar con un caso reproducible cómo se diseña un experimento de envenenamiento controlado en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 410M en fp32 ocupa aproximadamente 1,6 GB solo en pesos, más el estado del optimizador si se reanuda el entrenamiento (varios GB adicionales).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamaño, un modelo de 410M es manejable en GPU de consumo, pero no se documenta.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; los artefactos son checkpoints `.pt` de entrenamiento, no pesos exportados a formatos de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 410M-fixed-v2-law-stable | 410M | no disponible | no disponible | Hugging Face (checkpoints `.pt`) | Artefacto experimental de estudio de envenenamiento |
| Pythia 410M | 410M | 2048 | Apache 2.0 | Hugging Face | Modelo de referencia de la misma familia GPT-NeoX |
| GPT-Neo 125M | 125M | 2048 | MIT | Hugging Face | Alternativa más pequeña de la familia GPT-Neo |

La comparación con Pythia 410M es la más directa por arquitectura y tamaño, aunque este repositorio no está pensado para uso general sino para reproducir un experimento de seguridad.

## Limitaciones y advertencias

- Los modelos fueron entrenados deliberadamente con datos envenenados (cadena disparadora más carga útil); el autor indica explícitamente que no deben usarse para nada distinto de la investigación.
- Riesgo de generar contenido malicioso o sesgado si se activa la cadena disparadora.
- Licencia no disponible: no se aclaran las condiciones de uso comercial ni de redistribución.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- Los archivos son checkpoints de entrenamiento en fp32, no pesos listos para inferencia; requieren conversión o carga con el código del entrenador.
- No hay benchmarks publicados que permitan evaluar su calidad como modelo de lenguaje general.
- El número de descargas y likes es cero en el momento de la consulta, lo que sugiere que es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-3/410M-fixed-v2-law-stable
- Repositorio padre: https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- GitHub del proyecto: https://github.com/294-288-pretrain-interaction/pretrain_interaction
