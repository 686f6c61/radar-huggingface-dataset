# AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Text-NVFP4-MTP-XS

## Resumen
Qwen3.6-27B-AEON-Ultimate-Uncensored-Text-NVFP4-MTP-XS es una cuantizacion NVFP4 (4 bits en punto flotante) del modelo Qwen3.6-27B en su variante "AEON-Ultimate-Uncensored", un ajuste abliterated (sin rechazos) publicado por el usuario AEON-7 sobre el modelo base BF16 del mismo autor. El modelo original es un transformer hibrido de 27.000 millones de parametros que combina atencion clasica con capas de estado recurrente (Gated DeltaNet, tipo Mamba) y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa.

La variante XS aplica una cuantizacion NVFP4 selectiva: las proyecciones matriciales del bloque de atencion lineal (in_proj_qkv, in_proj_z, in_proj_a/b, out_proj) se comprimen a FP4, mientras que la convolucion 1D critica para la recurrencia (`linear_attn.conv1d`) y los vectores de estado SSM se preservan en BF16 para evitar deriva numerica en contexto largo. El resultado reduce el peso en disco de unos 26 GB a unos 20 GB y el consumo en VRAM de unos 27 GB a unos 21 GB, lo que permite ejecutar un modelo de 27B en GPUs Blackwell de 24-32 GB (RTX 5090, RTX Pro 6000, DGX Spark).

Es relevante ahora porque los modelos hibridos con capas SSM estan ganando traccion para contexto largo con bajo coste de memoria, y porque la cuantizacion FP4 nativa de Blackwell (NVFP4) permite servir modelos de 27B en hardware de consumo. La model card indica que esta ficha ha sido superada por la linea Qwen3.8 del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion clasica + Gated DeltaNet (SSM/Mamba) + cabeza MTP (multi-token prediction) |
| Parametros totales | 27B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (etiquetado como long-context; sin cifra explicita) |
| Tipos de cuantizacion | NVFP4 (4-bit FP4) para proyecciones GDN; BF16 para conv1d, estados SSM y cabeza MTP |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 19,7 GB) |

## Arquitectura y entrenamiento
El modelo base es un transformer hibrido que alterna capas de atencion con capas de estado recurrente basadas en Gated DeltaNet (una variante de SSM/Mamba con compuerta). Incluye una cabeza MTP (multi-token prediction) que se usa para decodificacion especulativa, acelerando la generacion. La variante XS se construye mediante un pipeline de cuantizacion con ModelOpt (NVFP4_DEFAULT_CFG) y un injerto de la cabeza MTP en BF16 desde el modelo base, verificado bit-exacto. Se elimina la torre de vision (text-only) y se hereda el ajuste abliterated del modelo base, que elimina los rechazos del modelo original.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO. El proceso de abliteration (eliminacion de la direccion de rechazo) se aplica sobre los pesos del modelo base, pero no se documenta el metodo exacto en la informacion disponible.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Razonamiento (etiquetado como reasoning; usa etiquetas think).
- Generacion de codigo y matematicas (heredado del modelo base Qwen3.6; sin benchmarks publicados en la ficha).
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Agentes y razonamiento multi-paso: no documentado explicitamente.
- Multilingue: en, zh y otros idiomas (etiqueta "multilingual").
- Modo thinking (razonamiento extendido) segun las metricas de rendimiento de la model card (thinking-on / thinking-off).
- Text-only: la torre de vision ha sido eliminada.
- Sin filtros de rechazo (uncensored/abliterated).
- Decodificacion especulativa via cabeza MTP.

## Casos de uso
- Generacion de codigo en produccion: el modelo hereda las capacidades de Qwen3.6 para codigo y puede integrarse en pipelines de CI/CD; la cuantizacion NVFP4 reduce el coste de servir un 27B en GPUs de 24-32 GB.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo gracias a la arquitectura hibrida SSM, que mantiene el coste de memoria acotado en secuencias largas.
- Asistente de razonamiento en local: el modo thinking permite tareas de razonamiento complejo en una sola GPU Blackwell de consumo (RTX 5090), sin depender de la nube.
- Procesamiento de documentos largos: la combinacion de contexto largo y bajo footprint permite analizar documentos extensos en 24-32 GB de VRAM.
- Despliegue en DGX Spark / GB10: la model card reporta 38,5 tok/s de mediana y 71,3 tok/s de pico con decodificacion especulativa DFlash en configuracion thinking-on.
- Generacion de contenido sin restricciones de rechazo: para casos donde se necesita un modelo sin filtros de seguridad (con las advertencias legales y eticas correspondientes).
- Investigacion sobre cuantizacion FP4: sirve como referencia para estudiar el impacto de NVFP4 en capas SSM y la preservacion de conv1d en BF16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de throughput en DGX Spark:

| Configuracion | Tokens/s mediana | Tokens/s pico |
|---|---|---|
| Thinking-on (DFlash spec decode, v3) | 38,5 | 71,3 |
| Thinking-off (DFlash spec decode, v3) | 38,1 | 68,4 |

La model card indica una mejora del +17-26 % frente a la configuracion NVFP4 + DFlash v2.1 anterior.

## Requisitos de hardware
- VRAM estimada para inferencia: ~21 GB en runtime (variante XS); ~27 GB para la variante regular.
- GPU recomendadas: RTX 5090 (24 GB), RTX Pro 6000 (32 GB), B100, B200, DGX Spark / GB10. Arquitecturas Blackwell (sm_120, sm_100) con soporte NVFP4.
- Cabe en GPU de consumo: si, en RTX 5090 (24 GB) con la variante XS.
- Opciones de despliegue: vLLM (contenedores `ghcr.io/aeon-7/aeon-vllm-ultimate:latest` para Spark/GB10 y `ghcr.io/aeon-7/aeon-vllm-ultimate-rtx:latest` para RTX discreta); transformers.
- Latencia y throughput: 38,5 tok/s mediana y 71,3 tok/s pico en DGX Spark con DFlash spec decode (thinking-on).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-27B-AEON-Ultimate-Uncensored-Text-NVFP4-MTP-XS (este) | 27B | no disponible | NVFP4 + BF16 selectivo | Apache 2.0 | ~20 GB disco, ~21 GB VRAM |
| Qwen3.6-27B-AEON-Ultimate-Uncensored-Text-NVFP4-MTP (regular) | 27B | no disponible | NVFP4 + BF16 en proyecciones | Apache 2.0 | ~26 GB disco, ~27 GB VRAM |
| Qwen3.6-27B-NVFP4-MTP (sakamakismile) | 27B | no disponible | NVFP4 + conv1d BF16 | no disponible | Receta original, 22K+ descargas |
| Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED | 27B | no disponible | NVFP4 + FP8 mixto | no disponible | Sucesor recomendado por el autor |

## Limitaciones y advertencias
- Modelo abliterated/uncensored: elimina los rechazos de seguridad, lo que aumenta el riesgo de generar contenido danino o inapropiado; no es apto para produccion sin capas de moderacion adicionales.
- Riesgo de alucinacion: no se han publicado benchmarks que cuantifiquen la degradacion por la cuantizacion NVFP4 ni por la abliteration.
- La cuantizacion FP4 de las proyecciones GDN puede introducir deriva numerica en contexto largo; la conv1d se preserva en BF16 precisamente para mitigarlo, pero no hay datos publicados de estabilidad.
- Contexto maximo no documentado en la informacion disponible.
- Idiomas: soporte principal en en y zh; el rendimiento en castellano no esta verificado.
- Requiere hardware Blackwell (sm_120/sm_100) para NVFP4; no es ejecutable en GPUs Ampere o Ada sin conversion.
- La model card indica que esta ficha ha sido superada por la linea Qwen3.8 del mismo autor; se recomienda migrar para nuevos despliegues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated.

## Enlaces
- Hugging Face: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Text-NVFP4-MTP-XS
- Modelo base BF16: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16
- Variante regular NVFP4-MTP: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Text-NVFP4-MTP
- Sucesor recomendado (Qwen3.8): https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED
- Repositorio de despliegue y benchmarks: https://github.com/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-DFlash
- Receta original de cuantizacion (sakamakismile): https://huggingface.co/sakamakismile/Qwen3.6-27B-Text-NVFP4-MTP
- Contenedor vLLM (Spark/GB10): ghcr.io/aeon-7/aeon-vllm-ultimate:latest
- Contenedor vLLM (RTX): ghcr.io/aeon-7/aeon-vllm-ultimate-rtx:latest
