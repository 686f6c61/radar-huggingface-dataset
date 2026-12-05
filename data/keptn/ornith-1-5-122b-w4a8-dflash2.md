# keptn/ornith-1.5-122b-w4a8-dflash2

## Resumen

Ornith 1.5 122B w4a8 DFlash2 es una distribución cuantizada y empaquetada del modelo multimodal Ornith 1.5 122B, publicada por el usuario keptn para el motor de inferencia radiance sobre GPUs AMD RDNA4. El modelo original lo desarrolla el equipo Ornith y está construido sobre Qwen3.5 (licencia Apache 2.0); esta variante concreta combina los pesos del modelo en cuantización w4a8 (expertos en 4 bits con escala FP8 y resto de lineales en int8) con el drafter especulativo DFlash2 de incoai en un único fichero de 64,02 GiB en formato propietario `.rad`.

La relevancia de esta ficha es doble: por un lado documenta una arquitectura MoE multimodal con 262.144 tokens de contexto y modo thinking; por otro, es un ejemplo de despliegue optimizado para hardware AMD, con decodificación especulativa de 15 tokens por pasada y un consumo de memoria que exige cuatro tarjetas de 32 GB. No es un modelo nuevo, sino un artefacto de despliegue: los pesos son idénticos byte a byte a los de keptn/ornith-1.5-122b-w4a8 versión 2.0, y solo cambia la presencia del drafter.

La licencia declarada es MIT, lo que permite uso comercial, aunque conviene revisar las condiciones del modelo base y del drafter por separado. El repositorio tiene 137,5 GB y 133 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (base Qwen3.5), con drafter especulativo DFlash2 de 6 capas |
| Parametros totales | 122B (según denominación del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | w4a8: expertos en 4 bits (codebook, escala FP8 por cada 64 pesos, rotación Hadamard sobre 128, GPTQ); resto de lineales IQ8R (int8, escala u8 por 256 pesos bajo escala bf16 por fila); activaciones int8; lm_head int8 con escala bf16 por 128 pesos; drafter en MXFP4 con cabeza de draft en 2 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato propietario del motor radiance), fichero único de 64,02 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Ornith 1.5, construido sobre Qwen3.5 y publicado por el equipo Ornith en github.com/ornith-ai/Ornith-1. La variante aquí descrita no reentrena nada: aplica cuantización GPTQ a los expertos en 4 bits con rotación Hadamard y escala FP8 cada 64 pesos, y cuantiza el resto de proyecciones lineales a int8 con IQ8R. El resultado se empaqueta junto al drafter DFlash2 de incoai, un modelo auxiliar de 6 capas que propone 15 tokens por pasada para decodificación especulativa, con pesos en MXFP4 y cabeza de draft en 2 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La innovación técnica destacable de este artefacto es la integración del drafter en el mismo fichero que el modelo principal, de modo que radiance lo consume automáticamente sin configuración adicional de `num-speculative-tokens`. La versión 2.0 cambió las lineales fuera de los expertos de bloques FP8 128×128 a IQ8R porque radiance 2.x no sirve los bloques FP8 de la versión 1.0; los expertos permanecen inalterados.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (se puede desactivar por petición con `enable_thinking: false`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con entrada multimodal.
- Razonamiento multi-step y tareas de codificación; la model card documenta un ajuste de muestreo específico para código (temperatura 0,6 y sin penalización de presencia).
- Decodificación especulativa integrada mediante DFlash2, con 15 tokens propuestos por pasada.
- Contexto largo de hasta 262.144 tokens, con soporte de hasta 8 secuencias concurrentes a longitud completa según el informe de arranque de radiance.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de código en producción: con el ajuste de muestreo para código (temperatura 0,6, sin penalización de presencia) y 262.144 tokens de contexto, el modelo puede mantener el estado de un repositorio completo y generar parches coherentes en pipelines de CI/CD.
- Análisis de documentación técnica extensa: la ventana de contexto permite ingerir manuales, RFCs o especificaciones completas y responder preguntas cruzadas sin trocear el material.
- Procesamiento de documentos con imágenes: al aceptar entrada image-text-to-text, sirve para extraer información de capturas, diagramas o páginas escaneadas combinadas con texto.
- Razonamiento asistido con thinking: tareas de planificación, depuración compleja o análisis matemático se benefician del modo thinking, aunque la model card advierte que puede requerir más de 32k tokens de salida en tareas difíciles.
- Despliegue on-premise en clúster AMD: con cuatro Radeon AI PRO R9700 (32 GB cada una) se obtienen 107,2 tokens/s en decodificación de un solo stream y 235 tokens/s agregados con 4 streams, adecuado para equipos que ya operan hardware RDNA4.
- Servicio multi-sesión con contexto largo: la configuración documentada soporta 8 sesiones completas de 262.144 tokens con 12,74 GiB de KV cache por tarjeta, útil para asistentes internos con historiales largos.
- Evaluación comparativa de cuantizaciones: el fichero incluye métricas KL frente al original bf16, lo que permite usarlo como referencia en estudios de degradación por cuantización.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad tipo MMLU, HumanEval o GSM8K. Sí incluye métricas de velocidad y de distancia al original bf16:

| Metrica | Valor |
|---|---|
| Decode, un stream (4 tarjetas) | 107,2 tokens/s |
| Prefill a 24k tokens (4 tarjetas) | 7.372 tokens/s |
| 4 streams, total (4 tarjetas) | 235 tokens/s |
| KL media vs bf16 (MT-Bench, 42.305 tokens) | 0,0136 |
| KL percentil 99 vs bf16 | 0,171 |
| Coincidencia del token top-1 | 96,8% |
| Ratio de perplejidad | ×1,001 |

Las mediciones se hicieron en una Radeon AI PRO R9700 a 300 W con radiance 2.1.0, KV en i8, 15 tokens de draft y thinking desactivado, con BetterBench 0.6.1 a temperatura 0,7. En una o dos tarjetas el modelo no se sirve por falta de kernel de atención adecuado.

## Requisitos de hardware

- VRAM: el fichero ocupa 64,02 GiB; con KV cache i8 a 262.144 tokens y 8 secuencias se añaden 12,74 GiB por tarjeta en configuración de 4 GPUs.
- GPU: cuatro tarjetas de 32 GB como mínimo; probado en Radeon AI PRO R9700 (RDNA4). En una o dos tarjetas radiance no tiene kernel de atención para 16 cabezas de query por cabeza KV a tamaño de cabeza 256.
- GPU de consumo: no cabe en tarjetas consumer convencionales por el requisito de 4×32 GB y por la dependencia de RDNA4.
- Despliegue: exclusivamente mediante el motor radiance (versión 2.1.0 o superior), distribuido como imagen Docker `stilldeadcode/radiance:2.1.0`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato `.rad`.
- Latencia y throughput: 107,2 tokens/s en decodificación de un stream y 7.372 tokens/s de prefill a 24k tokens en la configuración de cuatro tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| keptn/ornith-1.5-122b-w4a8-dflash2 (este) | 122B | 262.144 | `.rad` | MIT | Incluye drafter DFlash2; 107,2 tokens/s en 4×R9700 |
| keptn/ornith-1.5-122b-w4a8 | 122B | 262.144 | `.rad` | MIT | Mismos pesos sin drafter; KL idéntica (0,0136) |
| incoai/Ornith-1.5-122B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Drafter especulativo de 6 capas, 15 tokens por pasada |
| ornith-ai/Ornith-1.5-122B | 122B | no disponible | safetensors (presumible) | MIT (según este repo) | Modelo base sin cuantizar |

No se dispone de datos de benchmarks de calidad que permitan comparar rendimiento cognitivo con alternativas de la misma categoría.

## Limitaciones y advertencias

- La decodificación es más lenta que la versión 1.0 en radiance 1.x: 107,2 frente a 279,0 tokens/s con el drafter DFlash2; la causa no está identificada según la model card.
- El fichero exige cuatro tarjetas; en una o dos no se sirve por ausencia de kernel de atención compatible.
- Las imágenes no se han comparado con HF transformers en esta versión, por lo que la fidelidad multimodal no está validada.
- Con thinking activado, las tareas difíciles pueden necesitar más de 32k tokens de salida.
- El formato `.rad` es propietario y solo lo consume radiance; no es portable a otros motores de inferencia.
- La licencia MIT se declara en este repositorio, pero el modelo base se apoya en Qwen3.5 (Apache 2.0) y el drafter tiene su propia licencia; conviene verificar cada componente antes de uso comercial.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación.
- El número de descargas (133) y likes (0) es bajo, lo que limita la validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/ornith-1.5-122b-w4a8-dflash2
- Variante sin drafter: https://huggingface.co/keptn/ornith-1.5-122b-w4a8
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Modelo base en FP8: https://huggingface.co/ornith-ai/Ornith-1.5-122B-FP8
- Drafter DFlash2: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Repositorio del modelo Ornith: https://github.com/ornith-ai/Ornith-1
- Método DFlash: https://github.com/z-lab/dflash
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guía Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
