# davetha/Qwen4-35B-A3B-Radiance-IQ8R

## Resumen

Qwen4-35B-A3B-Radiance-IQ8R es una conversión del modelo Qwen4-35B-A3B (Qwen) a un contenedor del formato Radiance, un motor de inferencia alternativo orientado a GPUs de consumo y aceleradores AMD CDNA2. El autor de la conversión es davetha, que publica el artefacto bajo licencia Apache 2.0 y con un único objetivo: servir el modelo en hardware AMD Radeon mediante el plugin `qwen4exp_fp8` de Radiance.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parámetros totales y 3 mil millones activos por token, según la nomenclatura A3B. La conversión es data-free: no requiere calibración con datos, y produce un contenedor de 54,5 GiB con tronco y expertos en int8 rotado, mezcladores de hiperconexión y tabla n-gram en E4M3, lm_head en int8, y torre de visión y cabeza MTP conservadas.

La relevancia es doble: por un lado demuestra que el modelo base puede servirse en dos GPUs de consumo profesional (Radeon AI PRO R9700) con decodificación especulativa y caché KV en int8, alcanzando unos 205 tok/s en prosa y 289 tok/s en JSON en un solo flujo; por otro, requiere un parche no incluido aún en la release estable de Radiance, lo que lo convierte en un artefacto para usuarios avanzados que quieran experimentar con el stack antes de su integración upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-Exp, arquitectura Qwen3.8-Flash-Next) |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Hasta 200.000 tokens configurados en el ejemplo de servicio (needle verificado a 44,8K) |
| Tipos de cuantizacion | int8 rotado (tronco y expertos), E4M3 (mezcladores y tabla n-gram), int8 lm_head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`, 54,5 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, basado en la arquitectura Qwen4-Exp (también conocida como Qwen3.8-Flash-Next) a una geometría menor. La model card indica que el modelo tiene 16 cabezas de consulta y 2 cabezas KV (8 cabezas de consulta por cabeza KV), una proporción que obliga a un kernel de atención paginada específico en Radiance. Incluye una torre de visión y una cabeza MTP (multi-token prediction) que se conservan en la conversión.

El artefacto publicado no es un modelo entrenado desde cero, sino una conversión de pesos del modelo base a un contenedor Radiance. La conversión es data-free: no usa dataset de calibración, y aplica cuantización int8 rotada al tronco y a los expertos enrutados, E4M3 a los mezcladores de hiperconexión y a la tabla n-gram, e int8 al lm_head. No se dispone de información sobre el dataset de entrenamiento original del modelo base, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en prosa y en formato JSON estructurado.
- Razonamiento aritmético, verificado con modo de pensamiento activado y desactivado.
- Razonamiento multi-paso mediante la cabeza MTP, con 3 borradores de decodificación especulativa en la configuración medida.
- Llamada a herramientas (tool call), verificado en las pruebas del autor.
- Capacidades de visión, con la torre visual conservada en el contenedor.
- Manejo de contexto largo, con una prueba needle superada a 44,8K tokens y una ventana configurable de hasta 200.000 tokens.
- Capacidades multilingües: no disponible (la model card no detalla idiomas).
- Modo de pensamiento (thinking) con etiquetas think, activable y desactivable.

## Casos de uso

- Servicio de inferencia en GPUs AMD de consumo profesional: el contenedor está pensado para desplegarse con Radiance 2.4.1 parcheado en dos Radeon AI PRO R9700 con tp: 2, lo que permite servir el modelo en hardware que no es NVIDIA.
- Generación de JSON estructurado en pipelines de datos: con unos 289 tok/s en JSON en un solo flujo, es adecuado para extracción de campos, clasificación y enriquecimiento de registros en lote.
- Asistentes con contexto largo: la ventana configurable de 200.000 tokens y la prueba needle a 44,8K lo hacen apto para resumir documentación extensa o mantener conversaciones multi-turno con historial amplio.
- Agentes con tool calling: la llamada a herramientas verificada permite integrarlo en flujos de agente que consultan APIs, bases de datos o servicios internos.
- Procesamiento de documentos con visión: la torre visual conservada permite extraer información de imágenes y páginas escaneadas dentro del mismo modelo.
- Razonamiento aritmético y análisis con thinking: el modo de pensamiento activable sirve para tareas de cálculo, verificación y análisis que requieren pasos intermedios.
- Despliegue agregado multiusuario: con unos 700 tok/s agregados en 8 flujos, puede atender varias sesiones concurrentes en un solo par de GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica métricas de rendimiento de inferencia medidas en su hardware:

| Metrica | Valor |
|---|---|
| Decodificacion, un flujo, prosa | ~205 tok/s |
| Decodificacion, un flujo, JSON | ~289 tok/s |
| Prefill a 2K | ~12,0K tok/s |
| Prefill a 16K | 8,6-12,6K tok/s |
| Agregado, 8 flujos | ~700 tok/s |
| Needle | superado a 44,8K tokens |

Las mediciones se realizaron en 2x Radeon AI PRO R9700 (gfx1201), tp: 2, caché KV en int8, Radiance 2.4.1 con el parche y MTP con 3 borradores.

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 54,5 GiB, por lo que en la configuración medida se reparte entre dos GPUs (tp: 2). No cabe en una sola GPU de consumo de 24 GB ni de 32 GB.
- GPUs recomendadas: 2x Radeon AI PRO R9700 (gfx1201) es la configuración validada por el autor. El modelo base también podría servirse en GPUs NVIDIA con otros motores, pero no se proporcionan datos.
- Cabe en consumer GPU: no en una sola; sí en un par de GPUs profesionales de consumo con 32 GB o más cada una.
- Opciones de despliegue: Radiance 2.4.1 con el parche `radiance-2.4.1-qwen4moe.patch` (PR upstream pendiente). El autor anuncia una build IQ4R-V4 para una sola tarjeta en curso.
- Latencia y throughput: ver la tabla de benchmarks; el autor reporta además que la configuración automática de `checkpoint-slots` reservaba 19,8 GiB de memoria de host y provocaba paradas de 20-55 s, por lo que recomienda `checkpoint-slots: 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ8R | 35B | 3B | hasta 200K | Apache 2.0 | Hugging Face (Radiance) |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |
| Modelos MoE de ~30-40B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este artefacto y otros modelos de la misma categoría, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Requiere un parche no incluido en la release estable de Radiance: sin él, el alias de arquitectura `qwen4_moe` a `qwen4exp` y el kernel de atención paginada para 8 cabezas de consulta por cabeza KV no están disponibles.
- La configuración automática de `checkpoint-slots` puede reservar 19,8 GiB de memoria de host y provocar paradas de 20-55 s; el autor recomienda fijarlo a 0.
- El artefacto está pensado para hardware AMD (gfx1201); no se documenta su funcionamiento en GPUs NVIDIA ni en otras arquitecturas.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el parche de Radiance está pendiente de integración upstream, lo que añade riesgo de mantenimiento en producción.
- El contenedor no es un GGUF ni un safetensors estándar: solo se sirve con Radiance, lo que limita la portabilidad a otros motores.
- El modelo base tiene 3B parámetros activos, por lo que su capacidad de razonamiento profundo es menor que la de modelos densos de mayor tamaño.
- La build para una sola tarjeta (IQ4R-V4) está en curso y no está disponible en el momento de redactar esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ8R
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
- PR upstream de Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/801
- Comunidad Launch80 (Discord): https://discord.gg/launch80
