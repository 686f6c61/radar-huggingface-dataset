# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix (variante MLX Splash oQ3e-mtp) es una fusión de pesos derivada de la familia Swift-Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token. El autor, CreeJee, parte de cinco modelos base: el Swift-Qwen4-35B-A3B original de ukisai, la variante Uncensored-Heretic de OS-Software, la cuantización oQ3e-mtp de mlx-community y dos LoRA de corrección (langleak-fix de Baguvics y Multilingual-Fix de LPFchan).

La ficha combina dos objetivos: eliminar los rechazos de seguridad integrados mediante la técnica Heretic v3 (ortogonalización de 44 tensores de proyección en las capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados) y corregir problemas de fuga de idioma y multilingüismo. El resultado se empaqueta en formato MLX para Apple Silicon, con expertos cuantizados a 3 bits, tronco y cabeza a 8 bits y PLE a 4 bits, ocupando unos 29,1 GiB en disco y unos 17,1 GiB residentes con el offload SSD de PLE activado.

Su relevancia actual es acotada pero clara: es una de las pocas variantes de Qwen4 MoE con decodificación especulativa MTP y soporte de visión que cabe en un Mac de 16 a 24 GB de memoria unificada, orientada a investigación de alineamiento y escritura creativa sin restricciones de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP y módulo de visión |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos 3 bits (oQ3e), PLE 4 bits (group_size=32), tronco/cabeza/MTP 8 bits (gs=64); KV cache int8 opcional |
| Idiomas soportados | no disponible (etiquetas: korean, multilingual-fix) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, ~29,1 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4 con 35B de parámetros totales y 3B activos, según la nomenclatura del repositorio. Sobre el esqueleto cuantizado oQ3e-mtp de mlx-community se aplicó una fusión en una sola pasada en FP32 desde BF16 puro: 44 tensores de proyección BF16 de las capas 18 a 39 procedentes de la variante Heretic v3, más los LoRA langleak-fix (scale=1.0) y Multilingual-Fix v3.2 (rank=37, scale=0.80, aplicado en lm_head). Después se cuantizó a 8 bits (gs=64) con 132 arrays de tensores parcheados; el coseno mínimo posterior a la cuantización es 0,999932 y la media 0,999956.

No se han publicado datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset en la información disponible. La innovación técnica destacable es el proceso de fusión sin doble cuantización y la integración de decodificación especulativa mediante MTP (multi-token prediction) con el modelo auxiliar RadixArk/Qwen4-35B-A3B-Dflash2, además del offload SSD del módulo PLE para reducir la memoria residente.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking y modo agente (parámetros de muestreo diferenciados en la model card).
- Procesamiento de imagen y texto (pipeline image-text-to-text, etiqueta vision).
- Capacidades multilingües, con corrección específica de fuga de idioma y soporte declarado de coreano.
- Decodificación especulativa MTP con DFlash2 para acelerar la inferencia.
- Comportamiento sin rechazos de seguridad integrados (uncensored/abliterated).
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Investigación de alineamiento y evaluación de rechazos: el modelo permite estudiar cómo se comporta un MoE de 35B cuando se eliminan las proyecciones de rechazo, comparando respuestas frente a la variante original de ukisai.
- Escritura creativa sin restricciones: gracias a la ortogonalización Heretic v3, el modelo genera narrativa y diálogo sin los rechazos habituales, útil para autores que trabajan con temas sensibles en entornos controlados.
- Experimentación local en Apple Silicon: con ~17,1 GiB residentes y offload SSD de PLE cabe en Macs de 16 a 24 GB, lo que permite probar un MoE de 35B en portátiles sin GPU dedicada.
- Evaluación multilingüe: la corrección Multilingual-Fix y langleak-fix lo hacen adecuado para probar fuga de idioma en coreano y otras lenguas en pipelines de traducción o generación multilingüe.
- Prototipado de asistentes con visión: el pipeline image-text-to-text permite describir imágenes o responder preguntas sobre capturas en flujos de accesibilidad o catalogación.
- Aceleración de inferencia con MTP: integrado con DFlash2 y `splash serve --kv-format int8`, sirve para medir el impacto de la decodificación especulativa en latencia y throughput sobre hardware Apple.
- Base para destilación o fine-tuning posterior: al ser Apache 2.0 y estar en formato MLX safetensors, puede usarse como punto de partida para LoRA adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: ~17,1 GiB residentes con `qwen4_ple_ssd_offload: true`; ~29,1 GiB en disco (7 shards). Recomendado para Mac de 16 a 24 GB.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 16 a 32 GB; la model card menciona el rango 16–64 GB+ para la matriz completa de variantes MLX.
- Cabe en GPU consumer: no está pensado para GPU NVIDIA consumer; la variante Basalt (CUDA sm_120) y las GGUF cubren ese caso.
- Opciones de despliegue: `splash serve` (oMLX/Splash), con `trust_remote_code: true`, decodificación especulativa DFlash2 y KV cache int8; existen variantes GGUF (GSQ-RCO y Unsloth UD) para llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors (3-bit expertos) | Sin rechazos, corrección multilingüe, MTP, visión |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | safetensors | Modelo base original, con rechazos estándar |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | no disponible | safetensors (BF16) | Variante uncensored sin corrección multilingüe |
| mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp | 35B / 3B | no disponible | no disponible | MLX safetensors | Cuantización 3 bits del base, con rechazos |

## Limitaciones y advertencias

- Los rechazos de seguridad están sustancialmente reducidos o eliminados; el autor la declara estrictamente para investigación, evaluación de alineamiento, escritura creativa y experimentación local controlada.
- Riesgo elevado de alucinación y de contenido sensible sin filtro; el usuario asume toda la responsabilidad sobre las salidas.
- La cuantización a 3 bits en expertos puede degradar la precisión frente a las variantes BF16 o de 5-8 bits.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Requiere `trust_remote_code: true` y el runtime oMLX/Splash; no es un checkpoint portable a vLLM o TGI sin conversión.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede incumplir políticas de proveedores o normativa aplicable.
- Idiomas soportados no documentados oficialmente; la corrección multilingüe se centra en coreano y fuga de idioma.
- Longitud de contexto no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Base original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cuantización MLX base: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Verificación estática: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp/blob/main/verification/mlx_heretic_oq3e_static_verify.json
