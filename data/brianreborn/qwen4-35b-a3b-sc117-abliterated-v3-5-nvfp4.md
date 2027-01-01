# BrianReborn/Qwen4-35B-A3B-SC117-abliterated-v3.5-NVFP4

## Resumen
Qwen4-35B-A3B-SC117-abliterated-v3.5-NVFP4 es una requantización a NVFP4 del modelo Qwen4-35B-A3B en su variante "abliterated" publicada por SC117, partiendo del checkpoint base BF16 de Unsloth (Qwen4-35B-A3B-GGUF) en su revisión v3.5. El autor, BrianReborn, no ha reentrenado ni reescrito los pesos: aplica la ablación (eliminación de la dirección de rechazo) que SC117 distribuyó como LoRA rank-2 bloqueado y exporta el resultado a safetensors NVFP4 con el formato de 11 shards que espera el motor de inferencia móvil tensorfold-android.

El modelo es un MoE de la familia Qwen4 con alrededor de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con torre de visión heredada del base (mmproj-BF16 convertido a `model.visual.*` en el shard 6), pipeline image-text-to-text y contexto largo. La licencia Apache 2.0 y la disponibilidad en formato cuantizado NVFP4 lo hacen interesante para despliegues en móvil de gama alta (GPUs Blackwell o equivalentes con soporte FP4), pero el propio autor advierte que el checkpoint aún no se ha cargado en un teléfono ni verificado por su recuento de parámetros.

El interés actual está en que permite evaluar un modelo multimodal MoE de ~35B con ablación aplicada en un formato de 4 bits específico de hardware, sin necesidad de reaplicar el LoRA de SC117 ni de partir del GGUF.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con torre de visión; etiqueta `qwen4_moe` |
| Parametros totales | ~35B (según el identificador; recuento no verificado) |
| Parametros activos | ~3.000M (según el identificador A3B) |
| Longitud de contexto | no disponible (la model card de origen etiqueta `long-context` sin cifra) |
| Tipos de cuantizacion | NVFP4 (FP4 con escalas de bloque, formato ModelOpt); fuentes en GGUF (Unsloth Dynamic UD, GSQ-RCO, Strata, Basalt) |
| Idiomas soportados | Inglés y chino en la model card de origen (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors NVFP4 en 11 shards + `model.safetensors.index.json` (124.267 entradas); tower visual en `model.visual.*` |

## Arquitectura y entrenamiento
El modelo es un MoE de la familia Qwen4 con ~35B parámetros totales y ~3B activos por token, y una torre visual que proviene del checkpoint base BF16 de Unsloth (v3.5, revisión `61e125a455b30ec3f2c024c3dc241c12587fad19`). No hay información sobre datos de entrenamiento, tokens vistos, composición del dataset, ni si hubo RLHF o DPO; la model card no la aporta y este repositorio es solo una requantización.

La abliteración provino de SC117 (`SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`, revisión `bcecd41730a26cb047d276ed1597d60eeeff0214`), aplicada como un LoRA rank-2 bloqueado (`Qwen4-35B-A3B-abliterated-P3-LoRA-r2-F16.gguf`, sha256 `bd882a4729b672d2e96becee21d554a4661d319ae9b67c38b823aabf60af2281`). La requisantización a NVFP4 usa la tabla PLE del base v3.5 sin cambios y el layout de 11 shards del motor tensorfold-android. Los ficheros sidecar (`config.json`, `generation_config.json`, `hf_quant_config.json`, tokenizer y `tokenizer-compat/`) se copian de `RadixArk/Qwen4-35B-A3B-NVFP4` para compatibilidad con el loader del teléfono.

## Capacidades
- Generación de texto y razonamiento multilingüe (inglés y chino documentados).
- Capacidades multimodales imagen-entrada/texto-salida (`pipeline_tag: image-text-to-text`), con torre visual incluida en los pesos.
- Contexto largo (etiqueta `long-context` en la model card de origen, sin cifra exacta).
- Uso en red-teaming y casos sin filtros de rechazo: la ablación elimina la dirección de negativa habitual del modelo.
- Soporte de cuantización NVFP4 para motores que la consumen; el formato GGUF está disponible en los repositorios fuente.
- Soporte y tool calling/agentes: no disponible (no documentado en la información proporcionada).

## Casos de uso
- Despliegue local en móvil con NPU/GPU FP4: el checkpoint está empaquetado en 11 shards safetensors con el layout exacto de tensorfold-android, de modo que un loader móvil sin capacidad de aplicar LoRA ni ejecutar GGUF puede consumir directamente un Qwen4 MoE ablacionado.
- Evaluación de seguridad y red-teaming: al conservar las capacidades del base pero sin la dirección de rechazo ablacionada, es útil para generar ataques adversarios y estudiar sesgos antes de desplegar modelos productivos.
- Análisis multimodal en dispositivo: comparación y extracción de datos de capturas o documentos con la torre visual incluida, sin enviar datos a servidores.
- Descarga de trabajo de un Qwen4 MoE de ~35B en un solo equipo con FP4: el tamaño de repo de 77,4 GB indica que se puede evaluar en una máquina con 1–2 GPUs Blackwell de 96–192 GB (o una B200) sin recurrir a GGUF y llama.cpp.
- Investigación sobre el efecto de la cuantización NVFP4 agresiva en un MoE: permite comparar la calidad contra el base BF16 de Unsloth y la versión NVFP4 original de RadixArk con las mismas entradas.
- Integración en pipelines de generación de contenido sin filtros: útil como base para respondents de estilo libre en proyectos internos donde la licencia Apache 2.0 sea compatible.
- Exploración de contexto largo: casos de resumen de documentos extensos o razonamiento multi-paso con la ventana de contexto del base (cifra exacta no publicada).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; el tamaño de repositorio es 77,4 GB, por lo que el checkpoint NVFP4 ocupa al menos ese espacio (más la caché de KV y la torre visual).
- GPU recomendadas: NVIDIA B200 o GPUs Blackwell con soporte FP4 nativo; en GPUs anteriores el formato NVFP4 debe emularse o no es soportado por el runtime de ModelOpt.
- ¿Cabe en consumer GPU? No disponible; el promedio de 35B/4 bits sugiere ~18–20 GB, pero al no haber cifras verificadas ni recuento de parámetros validado, no se puede confirmar.
- Opciones de despliegue: motor tensorfold-android (layout de 11 shards); también disponibles variantes GGUF (Unsloth UD, GSQ-RCO, Strata, Basalt) para llama.cpp en los repositorios fuente.
- Latencia y throughput: no disponible. El autor indica que el checkpoint aún no se ha cargado en un teléfono.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SC117-abliterated-v3.5-NVFP4 | ~35B (3B activos) | no disponible | NVFP4 safetensors (11 shards) | Apache 2.0 | Abliterado, multimodal, requantizado para tensorfold-android |
| `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` | ~35B (3B activos) | no disponible | GGUF (UD) | Apache 2.0 | Fuente de la ablación; sin cuantización NVFP4 |
| `RadixArk/Qwen4-35B-A3B-NVFP4` | ~35B (3B activos) | no disponible | NVFP4 safetensors | Apache 2.0 | Mismo formato de sidecar; sin ablación |
| `unsloth/Qwen4-35B-A3B-GGUF` | ~35B (3B activos) | no disponible | GGUF BF16 y cuantizado | Apache 2.0 | Base BF16 de la requantización |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; el proceso de abliteración puede alterar el comportamiento seguro y favorecer salidas extremas, además de degradar la coherencia.
- Riesgo de alucinación: no medido; no hay benchmarks ni eval de calidad tras la cuantización NVFP4.
- Limitaciones de idioma: la model card de origen solo declara `en` y `zh`; el resto no está verificado.
- Restricciones de licencia: Apache 2.0, pero el modelo base es Qwen4 (Qwen); conviene revisar la términos del modelo original y los de la cuantización ModelOpt.
- Caveat crítico: el propio autor indica que el checkpoint no se ha cargado en un teléfono todavía; el tamaño de pesos y la VRAM no se han inferido y el recuento de parámetros no está verificado.
- Los sidecar (`config.json`, `generation_config.json`, `hf_quant_config.json`, tokenizer) se han copiado de RadixArk para compatibilidad; si el loader depende de estos metadatos, puede haber discrepancias con los pesos reales.
- Los ficheros de instrucciones y la lista de tiers GGUF de la model card de origen describen el release fuente, no los ficheros NVFP4 de este repositorio.
- La ablación no afecta a la torre visual ni a la tabla PLE; si se busca un modelo multimodal completamente sin filtros, estas piezas conservan el comportamiento del base.

## Enlaces
- Repositorio principal: https://huggingface.co/BrianReborn/Qwen4-35B-A3B-SC117-abliterated-v3.5-NVFP4
- Base BF16 (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fuente de la ablación (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variantes SC117 adicionales: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF , https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata , https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Sidecar NVFP4 de referencia (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Seguimiento del loader móvil (issue): https://github.com/brianreborn/tensorfold-android/issues/32
