# bearzi/Qwen3.8-Flash-Next-oQ4eL

## Resumen

Qwen3.8-Flash-Next-oQ4eL es una cuantización experimental del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario bearzi. Se trata de un checkpoint de 83.504.899.859 parámetros (unos 83,5 mil millones) empaquetado en 134,3 GB, orientado específicamente a ejecución local en Apple Silicon mediante MLX. No es un modelo nuevo: es una compilación cuantizada a 4 bits de los expertos enrutados de una arquitectura MoE, combinada con capas afines a 8 bits para el resto de la red.

La relevancia de esta ficha es doble. Por un lado, documenta el estado de una técnica de cuantización propietaria (oQe/oQeL) desarrollada por el autor dentro de un fork no oficial de oMLX, lo que la convierte en material de interés para investigación en compresión de modelos más que en un artefacto listo para producción. Por otro lado, sirve como ejemplo de cómo se publican checkpoints experimentales que dependen de runtimes modificados y plugins externos, con el riesgo de reproducibilidad que ello implica.

El modelo base, Qwen3.8-Flash-Next, pertenece a la familia Qwen y se distribuye bajo licencia qwen-community-1.0. Esta ficha describe únicamente la versión cuantizada; los datos de arquitectura, entrenamiento y capacidades del modelo original no están disponibles en la información proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo base; detalles completos no disponibles |
| Parametros totales | 83.504.899.859 (83,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en expertos enrutados (oQeL, tablas de 16 niveles, grupos de 16 pesos con escala E2M5 y escala bfloat16 por fila); 8-bit afín MLX en el resto de capas; tabla PLE en FP8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (librería mlx) |
| Tamano del repositorio | 134,3 GB |
| Libreria de carga | mlx (requiere fork omlx, tag oqel-poc-r4, y plugin omlx-oqel 0.3.0) |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Fecha de creacion | 2026-11-20 |
| Ultima actualizacion | 2026-11-27 |
| Descargas | 284 |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen3.8-Flash-Next, que según la model card del cuantizador incluye capas MoE con expertos enrutados, una capa MTP (multi-token prediction) y una tabla PLE (probablemente positional/language embedding, no especificado). La descripción del proceso de cuantización menciona explícitamente matrices gate, up y down de las capas MoE y de la capa MTP, lo que confirma una topología de mezcla de expertos con proyecciones separadas por experto.

El entrenamiento original del modelo base no está documentado en la información disponible. Lo que sí se detalla es el proceso de cuantización: los expertos enrutados se comprimen a 4 bits mediante el cuantizador oQ en modo oQe, con una tabla de 16 niveles ajustada específicamente a los pesos de este modelo, grupos de 16 pesos con un byte de escala E2M5 y una escala bfloat16 por fila. El resto de capas se mantiene en 8 bits afín MLX, y la tabla PLE se toma de la tabla FP8 oficial de Qwen. La release 4 introduce mejoras de runtime (verificación por lotes VFAST, recurrencia de commit parcial GDN, atención causal de 3 filas, transformada de Hadamard integrada oQh) que no alteran el checkpoint en sí sino el motor de inferencia.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.8-Flash-Next; no se detallan capacidades específicas en la información disponible.
- Decodificación especulativa mediante MTP (multi-token prediction): el checkpoint incluye la capa MTP cuantizada y el runtime admite modo adaptativo, con 1,599 borradores aceptados por ciclo de verificación en M3 Ultra.
- Ejecución local en Apple Silicon: soporte nativo para MLX, con decodificación multi-stream (1, 2 y 4 flujos).
- Servicio compatible con OpenAI: el servidor oMLX expone API en el puerto 8000.
- Capacidades multilingües, tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en cuantización de modelos MoE: el checkpoint sirve como banco de pruebas para evaluar el impacto de la cuantización 4-bit selectiva en expertos frente a la cuantización uniforme, comparando la divergencia KL frente a BF16 (0,01576 en código y 0,02905 en prosa, según la model card).
- Experimentación con decodificación especulativa en Apple Silicon: permite medir la tasa de aceptación de borradores MTP (1,599 por ciclo en M3 Ultra) y el rendimiento en tokens por segundo con y sin MTP adaptativo (93,92 frente a 75,76 tok/s en un flujo sobre M3 Ultra).
- Desarrollo de plugins de formato de cuantización para oMLX: el checkpoint es la referencia de la interfaz de plugin oQeL 0.3.0, útil para quienes implementen nuevos formatos o kernels.
- Evaluación comparativa de runtimes en hardware Apple: los datos publicados permiten contrastar M3 Ultra y M5 Max en prefill (1.301 frente a 2.147 tok/s a 2k) y en tiempo hasta el primer token (1,79 frente a 1,13 s en frío).
- Pruebas de despliegue local con offload a SSD: en Macs de 128 GB, la configuración recomendada mantiene la tabla PLE en disco, un escenario útil para validar estrategias de gestión de memoria en inferencia local.
- Docencia y formación técnica: como ejemplo documentado de un checkpoint experimental con dependencias de runtime no estándar, sirve para ilustrar los riesgos de reproducibilidad en publicaciones de modelos cuantizados.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones internas del autor comparando esta build (oQ4eL) con la build oQ4e (mismo origen, calibración, plan de bits y tabla PLE FP8). No hay resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Metrica | oQ4eL | oQ4e |
|---|---|---|
| KL a BF16, código / prosa (M5 Max) | 0,01576 / 0,02905 | 0,01832 / 0,03358 |
| Borradores MTP aceptados por ciclo (32 prompts, M3 Ultra) | 1,599 | 1,627 |
| Borradores MTP aceptados por ciclo (32 prompts, M5 Max) | 1,581 | 1,638 |
| Decode tok/s, 1/2/4 flujos, MTP off, M3 Ultra | 75,76 / 60,31 / 43,32 | 76,14 / 60,68 / 43,77 |
| Decode tok/s, 1/2/4 flujos, MTP off, M5 Max | 71,51 / 57,11 / 40,92 | 72,62 / 58,23 / 41,28 |
| Decode tok/s, 1/2/4 flujos, MTP adaptive, M3 Ultra | 93,92 / 71,57 / 41,06 | 91,49 / 71,59 / 41,60 |
| Decode tok/s, 1/2/4 flujos, MTP adaptive, M5 Max | 90,17 / 67,98 / 37,61 | 91,27 / 68,03 / 37,58 |
| Prefill tok/s 2k / 8k, M3 Ultra | 1.301 / 1.428 | 1.313 / 1.440 |
| Prefill tok/s 2k / 8k, M5 Max | 2.147 / 2.739 | 2.165 / 2.769 |
| Time to first token, frío / caliente, M3 Ultra | 1,79 / 1,58 s | 1,78 / 1,57 s |
| Time to first token, frío / caliente, M5 Max | 1,13 / 0,96 s | 1,12 / 0,95 s |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- El checkpoint ocupa 134,3 GB en disco; se necesita espacio libre suficiente para la descarga y el almacenamiento.
- Requiere Apple Silicon (Mac) con Python 3.11 a 3.13, git y conexión de red para la instalación inicial.
- En un Mac con 128 GB de memoria, el autor recomienda mantener la tabla PLE en SSD mediante la opción `qwen4_ple_ssd_offload: true`.
- GPU recomendadas: no disponibles; el runtime está diseñado para Apple Silicon (mediciones sobre M3 Ultra y M5 Max).
- Compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) o consumer GPU no disponible: el checkpoint no carga en mlx-lm ni mlx-vlm estándar.
- Opciones de despliegue: únicamente el fork omlx (tag `oqel-poc-r4`) con el plugin omlx-oqel 0.3.0, servido con `omlx serve --model-dir ./models` en el puerto 8000 con API compatible con OpenAI.
- Latencia y throughput: ver tabla de benchmarks (93,92 tok/s en un flujo con MTP adaptativo sobre M3 Ultra; 2.147 tok/s de prefill a 2k sobre M5 Max).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ4eL (este) | 83,5 mil millones | no disponible | 4-bit oQeL + 8-bit MLX | qwen-community-1.0 | Hugging Face, runtime fork |
| Qwen3.8-Flash-Next-oQ4e (misma familia, build previa) | 83,5 mil millones | no disponible | 4-bit oQe + 8-bit MLX | qwen-community-1.0 | Hugging Face, runtime fork |
| Qwen/Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | BF16 / FP8 | qwen-community-1.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint marcado como experimental por el propio autor; el layout oQeL y los kernels del plugin pueden cambiar, y una versión posterior del plugin podría rechazar este checkpoint.
- No carga con oMLX estándar, mlx-lm ni mlx-vlm: requiere un fork no upstream (yohann-bearzi/omlx, tag `oqel-poc-r4`) y el plugin omlx-oqel 0.3.0.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; debe revisarse el texto completo antes de cualquier despliegue en producción.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas del modelo base no están documentados en la información disponible.
- Longitud de contexto no disponible; no debe asumirse un valor concreto sin consultar la model card del modelo base.
- El rendimiento medido corresponde exclusivamente a hardware Apple Silicon (M3 Ultra y M5 Max); no hay datos para otras plataformas.
- El autor advierte de divergencia de texto greedy bajo el contrato numérico en la release 4 (291/482 frente a 359/553 en el panel C7 de 4 prompts), lo que puede afectar a la reproducibilidad de resultados.
- El número de descargas (284) y la ausencia de likes sugieren una adopción muy limitada; no hay validación independiente de los resultados publicados.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/bearzi/Qwen3.8-Flash-Next-oQ4eL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Build previa oQ4e: https://huggingface.co/bearzi/Qwen3.8-Flash-Next-oQ4e
- Fork de oMLX: https://github.com/yohann-bearzi/omlx (tag `oqel-poc-r4`)
- Plugin omlx-oqel: https://github.com/yohann-bearzi/omlx-oqel (tag `v0.3.0`)
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
