# jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4

## Resumen

Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 es una cuantización derivada del modelo multimodal Qwen4-35B-A3B de Alibaba (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos), publicada por el usuario jnjn y orientada a servir con vLLM/SGLang sobre DGX Spark (GB10) con memoria unificada. El autor parte de la versión "uncensored" de DealignAI (sin rechazos ni restricciones de persona/estilo) y reaplica un esquema de cuantización mixta NVFP4 con escalas FP8 en bloques, manteniendo la ventana de contexto de 1M tokens y añadiendo soporte nativo de KV-cache NVFP4, decodificación especulativa DFlash2 y predicción multi-token (MTP).

El modelo cubre entrada imagen-texto y vídeo, razonamiento, generación de código y tool calling, con siete idiomas declarados (inglés, chino, japonés, coreano, alemán, francés y español). Su relevancia radica en que consigue mantener prácticamente la precisión del BF16 oficial (GPQA Diamond 86,36% frente a 86,9%, diferencia de 0,54 puntos porcentuales según el autor) en un formato de precisión reducida apto para hardware Blackwell con memoria unificada, a unos 100 tok/s en decodificación de un solo flujo.

La licencia es por capas: `layered-dealignai-v0.3-apache-2.0-jnjn-additions`, con términos de DealignAI para el modelo base desalineado y añadidos propios del autor, lo que exige revisar los términos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language) con módulo MTP para decodificación especulativa |
| Parametros totales | 35B (según nombre del modelo; el recuento de parámetros no está verificado) |
| Parametros activos | 3B (según nombre del modelo; MoE) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) para pesos y KV-cache; escalas de bloque FP8 E4M3 (grupo 16); exportación ModelOpt NVFP4/GPTQ; módulo MTP en NVFP4 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions (otra, por capas) |
| Formato de pesos | safetensors (indexados), librería sglang; tamaño del repo 62,4 GB |

## Arquitectura y entrenamiento

Se trata de un transformer de mezcla de expertos (MoE) de 35B totales con 3B activos por token, con capacidad de procesamiento de imagen, vídeo y texto. El módulo MTP (multi-token prediction) permite decodificación especulativa con lotes de 2 tokens propuestos; en la versión v0.5 del autor los pesos MTP se actualizaron a los oficiales del 7 de diciembre de 2026 y se recuantizaron a NVFP4 (W4A4) con escalas de bloque FP8 E4M3 y umbral de redondeo FP4 E2M1, con un error medio de dequantización de 0,0023.

La cuantización sigue el recetario canónico de ModelOpt NVFP4: escalas compartidas gate/up (`weight_scale_2 = amax/2688`), empaquetado de nibbles lo-first, y `input_scale` heredados de la versión anterior sin recalibración. El autor declara soporte de DFlash2 (decodificación especulativa) y de KV-cache en NVFP4, que requiere vLLM nightly con `--kv-cache-dtype nvfp4`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso; el autor resurve temp=1,0 por «guidance oficial» (y advierte de evitar decodificación greedy en razonamiento largo).
- Procesamiento de imagen y vídeo (pipeline image-text-to-text), con salida de texto.
- Generación de código y matemáticas (evaluado en GPQA Diamond; no se muestran resultados de HumanEval o GSM8K).
- Tool calling / function calling, con soporte declarado en los tags.
- Capacidades de agente y razonamiento multi-paso.
- Multilingüe en siete idiomas (en, zh, ja, ko, de, fr, es).
- Decodificación especulativa DFlash2 y MTP (aceptación MTP medida de 65,1% acumulado en la v0.5).
- Contexto de 1M tokens con KV-cache NVFP4.
- Modo sin censura («uncensored»): el autor declara que preserva el desalineamiento de DealignAI (sin rechazos, persona y estilo sin restricciones).

## Casos de uso

- Servicio de inferencia paralela de alto rendimiento en DGX Spark (GB10): el modelo está optimizado para vLLM nightly con UMA y `--gpu-memory-utilization 0.35`, reduciendo la huella de memoria frente al BF16.
- Atención al cliente multi-turno con contexto muy largo: la ventana de 1M tokens permite mantener historiales extensos sin truncar.
- Análisis de vídeo e imagen para tareas de supervisión o extracción de información, aprovechando el pipeline image-text-to-text.
- Generación de código en producción con tool calling: integrable en pipelines con llamadas a funciones, aunque el autor no publica resultados de HumanEval.
- Evaluación de razonamiento científico: con `temperature=0` y `frequency_penalty=0.02` alcanza 86,36% en GPQA Diamond, adecuado para experimentos de benchmark controlado.
- Asistentes sin restricciones de persona para usuarios que necesiten voz libre (con las advertencias de licencia y de contenido del apartado de limitaciones).
- Inferencia especulativa de baja latencia: combinado con el modelo draft DFlash2 del mismo autor (Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim) se midieron 102,4 tok/s en un solo flujo.
- Automatización multilingüe en los siete idiomas declarados.

## Benchmarks y rendimiento

| Benchmark | Valor | Notas |
|---|---|---|
| GPQA Diamond | 86,36% | `frequency_penalty=0.02` a temp=0 (pico de la búsqueda del autor); 82,8% con `repetition_penalty=1.1`; 74,75% con nopen |
| GPQA Diamond (referencia BF16 oficial) | 86,9% | Diferencia de 0,54 pp según el autor |
| Decodificación un solo flujo | ~100 tok/s (102,4 tok/s con DFlash2) | Medido el 2026-12-13 |
| Aceptación especulativa MTP | 65,1% acumulado | ~86% en salidas cortas/regulares, 56-60% en generación libre larga; longitud media de aceptación 2,1-2,7 tokens/paso |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Memoria del repo de pesos: 62,4 GB (el autor indica no inferir VRAM a partir del recuento de parámetros sin verificar; el Servicio target es DGX Spark con memoria unificada).
- Hardware objetivo: DGX Spark (GB10), arquitectura Blackwell. El autor no proporciona datos de requisitos en A100, H100 ni consumidor.
- Compatibilidad con GPU de consumidor: no disponible (requiere formato NVFP4 y Blackwell).
- Despliegue: vLLM nightly (recomendado) y librería sglang; configuración de referencia `--kv-cache-dtype nvfp4`, DFlash2 spec=3, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.35`.
- MTP: `--speculative-config '{"method":"mtp","num_speculative_tokens":2,"index_share_for_mtp_iteration":true}'`.
- Parámetros de muestreo recomendados: `temperature=1.0`, `frequency_penalty=0.011` (actualizado el 2026-12-20).
- Latencia/throughput: 102,4 tok/s en un solo flujo con DFlash2; el resto de cifras no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 (este) | 35B totales / 3B activos (no verificado) | 1M | NVFP4 + safetensors | layered-dealignai-v0.3 + añadidos | GPQA 86,36%; ~100 tok/s |
| Qwen/Qwen4-35B-A3B (BF16 oficial) | 35B / 3B | 1M | BF16 | Qwen (no disponible en la información) | GPQA 86,9% |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B / 3B | 1M | NVFP4 | términos propios (enlace) | no disponible |
| jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim (draft) | no disponible | no disponible | NVFP4 | no disponible | soporte de decodificación especulativa DFlash2 |

No se dispone de comparativas con otros modelos de la misma categoría (p. ej. alternativas MoE de ~35B) en la información proporcionada.

## Limitaciones y advertencias

- Modelo «uncensored»: el autor elimina rechazos y restricciones de persona; esto puede generar contenido inapropiado y presenta riesgos para uso en producción sin filtros adicionales.
- Licencia por capas (`layered-dealignai-v0.3-apache-2.0-jnjn-additions`): hay que revisar `LICENSE.derivative.md` y la licencia de DealignAI antes de uso comercial; no es una licencia Apache 2.0 limpia.
- Dependencia fuerte de vLLM nightly y hardware Blackwell: la actualización a vLLM `0.36.0rc1.dev617` exigía `--hf-overrides '{"aux_hidden_state": "hc_mix"}'` para DFlash2; el autor advierte de rupturas en configuraciones previas (p. ej. el plugin anterior crasheaba en bucle en dev617).
- Riesgo de alucinación: no se documenta en la información disponible; la advertencia del autor sobre evitar decodificación greedy en razonamiento largo sugiere sensibilidad al modo de decodificación.
- GPQA disminuye drásticamente con muestreo nopen (74,75%) frente a `frequency_penalty` ajustado.
- Idiomas limitados a siete; no se declara cobertura del español de España específicamente.
- Recuento de parámetros no verificado; no se deben inferir tamaños de peso ni VRAM a partir de él.
- La ventana de 1M tokens puede degradar la precisión en el largo plazo, pero no se ofrece evidencia en la información disponible.
- El módulo MTP fue actualizado en v0.5 y la receta DFlash2 cambió en v0.6; usar versiones anteriores de los pesos o del plugin puede provocar errores.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base desalineado (DealignAI): https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia de DealignAI: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- Draft DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- GitHub del autor (scripts y recetas): https://github.com/sunshinejnjn/qwen4-sm75-sm121a-native
